# kapsikkum/conrod-dealer

## Resumen

`kapsikkum/conrod-dealer` es un modelo experimental de clasificacion de imagenes publicado en Hugging Face bajo el identificador `kapsikkum/conrod-dealer`, con version interna `v0.1.0-exp` ("Conrod Dealer Shot Tagger"). Su proposito es etiquetar fotografias de vehiculos en concesionario: clasifica 38 tipos de plano (exterior, detalle, interior y otros), determina el lado fisico del vehiculo (`L` / `R`) y predice tres indicadores binarios (`plate_visible`, `reflection`, `people`). Lo desarrolla el usuario `kapsikkum` y se distribuye como un unico fichero ONNX FP32 autocontenido de 358.983.733 bytes (opset 17).

El modelo parte del backbone `PE-Spatial B/16 @512` de Facebook (Perception Models), un Vision Transformer de tipo base con parches de 16x16 y resolucion de entrada de 512x512, afinado con un pooling espacial izquierda/derecha (`spatial_lr`, vector de 2304 dimensiones) que permite separar la semantica de ambos lados del vehiculo. No se publican datos de entrenamiento, manifiestos de dataset ni fotos de evaluacion en el repositorio.

Es relevante porque muestra un caso de ingenieria de clasificacion visual muy especifica, con puertas de calidad declaradas y calibracion por bandas de confianza, pero el propio autor advierte que no supero el umbral de promocion del 95% (obtuvo 84,7% side-agnostic y 83,4% side-aware en el conjunto de test del propietario). Por tanto, solo debe usarse como prefill asistido o con filtrado por confianza, no como etiquetado automatico sin revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) base, parches 16x16, entrada 512x512, con pooling espacial izquierda/derecha (`spatial_lr`, 2304-d) |
| Parametros totales | No disponible de forma explicita; el fichero ONNX pesa 358.983.733 bytes en FP32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes); resolucion de entrada 512x512 |
| Tipos de cuantizacion | FP32 en el fichero publicado; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con caveat de metadatos upstream, ver limitaciones) |
| Formato de pesos | ONNX (opset 17), fichero unico `dealer_tagger_pespatial_v0.1.onnx` |
| Libreria | onnx |
| Tamano del repo | 0,4 GB |
| Pipeline | image-classification |
| Clases | 38 tipos de plano + lado fisico (L/R) + 3 flags binarios |
| Temperatura de calibracion | 0,8109 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `PE-Spatial B/16 @512` (cargado via `timm/vit_pe_spatial_base_patch16_512.fb`), un Vision Transformer de Facebook Research perteneciente a la familia Perception Models. Sobre ese backbone se anade un pooling espacial izquierda/derecha que produce una representacion de 2304 dimensiones, disenada para distinguir el lado fisico del vehiculo y resolver confusiones entre planos simetricos. La salida cubre 38 clases de plano, la prediccion de lado (`L` / `R`) y tres indicadores binarios (`plate_visible`, `reflection`, `people`).

El fichero ONNX emplea operadores de atencion estandar compatibles con DirectML y opset 17. La integracion documentada incluye preprocesado exacto, TTA por flip en batch 2, intercambio de lado y mapeo RHD/LHD, ademas de umbrales por bandas de confianza. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el autor indica explicitamente que no se incluyen fotos de entrenamiento ni manifiestos. La evaluacion se realizo sobre un test shoot del propietario (`n = 163`) y una muestra de calibracion sin fuga (`n = 100`).

## Capacidades

- Clasificacion de imagenes de vehiculos en 38 clases de plano, organizadas en exterior, detalle, interior y "otros".
- Prediccion del lado fisico del vehiculo (`L` / `R`) para planos que lo requieren (`ext_front34`, `ext_side`, `ext_rear34`).
- Prediccion de indicadores binarios: `plate_visible`, `reflection` y `people`.
- Salidas calibradas con temperatura (0,8109) y bandas de confianza definidas en `config.json`.
- Soporte de prefill asistido y filtrado por confianza mediante umbrales (por ejemplo, 0,60, 0,75, 0,85, 0,90).
- Inferencia TTA por flip en batch 2 y mapeo de volante RHD/LHD segun `INTEGRATION.md`.
- Compatibilidad de despliegue con ONNX Runtime y DirectML.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, audio ni vision generalista.

## Casos de uso

- Prellenado de etiquetas en el flujo de publicacion de fotos de concesionario: el modelo propone clase de plano, lado y flags, y un operador humano valida; es adecuado porque la precision en bandas altas de confianza alcanza el 98-100% frente al coste de revisar manualmente todas las imagenes.
- Filtrado automatico de fotos de baja calidad o con personas: el flag `people` y `plate_visible` permiten descartar o marcar imagenes antes de su publicacion, aunque con las limitaciones de validacion indicadas.
- Priorizacion de revision en colas de contenido: utilizar las bandas de confianza para enrutar imagenes con `p >= 0,75` a revision rapida y las de menor confianza a revision exhaustiva, reduciendo carga manual.
- Deteccion del lado del vehiculo en inventarios de concesionario: la prediccion `L`/`R` (94,6% de precision en `n = 37` fotos con lado requerido) ayuda a ordenar galerias y evitar duplicados de angulo.
- Control de calidad de datasets internos: usar el modelo como clasificador debil para agrupar y auditar lotes de imagenes, etiquetando categorias frecuentes con umbral alto y marcando las residuales.
- Integracion en pipelines de imagen con DirectML/ONNX Runtime: al ser un unico fichero ONNX de 0,36 GB y opset 17, puede desplegarse en estaciones Windows con GPU DirectML sin dependencias pesadas.
- Triaje de planos para modelos posteriores: emplear la clase de plano como etapa previa para alimentar modelos especializados (por ejemplo, OCR de matricula o deteccion de componentes) con entradas filtradas.

## Benchmarks y rendimiento

Evaluacion sobre el test shoot del propietario (`n = 163` fotos, lectura unica, TTA=1, `temp_tag = 0.8109`):

| Metrica | Resultado | Umbral de promocion |
|---|---|---:|
| Top-1 de tag (side-agnostic) | 84,7% | >= 95% (falla) |
| Top-1 de tag (side-aware, en `ext_front34`, `ext_side`, `ext_rear34`) | 83,4% | >= 95% (falla) |
| Top-3 de tag | 93,9% | no especificado |
| Precision de lado (`n = 37`) | 94,6% | no especificado |
| Precision de lado cuando el tag tambien es correcto (`n = 32`) | 93,8% | no especificado |
| Flag `plate_visible` @ 0,5 (`n = 49` positivos) | Precision 92,9% / Recall 79,6% | no especificado |

Por grupo (top-1): Exterior 87,1% (`n = 62`), Detalle 91,2% (`n = 57`), Interior 78,0% (`n = 41`), Otros 0,0% (`n = 3`).

Principales confusiones registradas: `det_badge -> oth_other` (4), `ext_rear34 -> ext_rear` (3), `oth_other -> int_pedals` (3), `ext_front34 -> ext_side` (2), `ext_low -> det_exhaust` (2), `int_door -> det_jamb_sill` (2), `int_cluster -> int_steering` (2), `int_cluster -> int_infotainment` (2), y errores unicos como `ext_front -> det_grille`, `int_seats_front -> int_console`, `int_cluster -> int_dash` e `int_door -> det_badge`. Los flags `reflection` (2 positivos, 0 predichos) y `people` (0 positivos) no tienen soporte positivo suficiente y no deben usarse sin validacion adicional.

Muestra de calibracion sin fuga (`n = 100`, ONNX Runtime, TTA=1, `temp_tag = 0.8109`):

| Confianza (`p >=`) | Cobertura | Top-1 side-agnostic | Top-1 side-aware |
|---:|---:|---:|---:|
| 0,60 | 85,0% (85/100) | 94,1% | 92,9% |
| 0,75 | 71,0% (71/100) | 98,6% | 98,6% |
| 0,85 | 50,0% (50/100) | 98,0% | 98,0% |
| 0,90 | 38,0% (38/100) | 100,0% | 100,0% |

Global en la muestra de 100 imagenes: 86,0% top-1 side-agnostic, 85,0% top-1 side-aware, 99,0% top-3 y 92,9% de precision de lado (`n = 14`). No se publican resultados de benchmarks generalistas como MMLU o HumanEval, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,36 GB de pesos mas activaciones e innecesarios de runtime; con imagenes de 512x512 y lotes pequenos es habitual trabajar en torno a 1-2 GB de memoria total.
- GPU recomendadas: cualquier GPU con soporte DirectML (por ejemplo, GPUs integradas modernas, RTX 20xx/30xx/40xx, Quadro y GPUs de centro de datos como A100/H100 si se ejecuta ONNX Runtime con CUDA o ROCm). El fichero esta disenado para compatibilidad con operadores de atencion estandar y DirectML.
- Cabe en GPU de consumo: si, en tarjetas con al menos 2-4 GB de VRAM; tambien es viable en CPU con ONNX Runtime para lotes pequenos, con mayor latencia.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, ROCm), y conversiones a otros runtimes compatibles con ONNX. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que no aplican a clasificacion de imagenes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kapsikkum/conrod-dealer` (este modelo) | Base ViT, fichero ONNX FP32 de 0,36 GB | Imagen 512x512 | Top-1 84,7% side-agnostic en test del propietario (`n = 163`) | Apache-2.0 (con caveat de metadatos upstream) | Hugging Face, 0 descargas, experimento `v0.1.0-exp` |
| `facebook/PE-Spatial-B16-512` (backbone base) | Vision Transformer base, parches 16x16 | 512x512 | No disponible en la informacion proporcionada | Apache-2.0 segun model card, con metadatos conflictivos en `setup.py` | Hugging Face / `timm` |
| `timm/vit_pe_spatial_base_patch16_512.fb` | Vision Transformer base, parches 16x16 | 512x512 | No disponible en la informacion proporcionada | Apache-2.0 segun model card | Hugging Face / `timm` |

No se dispone de alternativas especificas de clasificacion de planos de vehiculo en concesionario con las que comparar metricas; los dos modelos listados son el backbone y su referencia en `timm`, no modelos equivalentes de tarea. Para tareas de clasificacion de imagenes generals existen otros ViT base, pero no hay datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental `v0.1.0-exp`: no alcanzo el umbral del 95% exigido para promocion (84,7% side-agnostic, 83,4% side-aware). Solo apto para prefill asistido o filtrado por confianza, nunca para etiquetado automatico sin revision.
- Riesgo de confusion entre clases visualmente proximas: `det_badge` con `oth_other`, `ext_rear34` con `ext_rear`, `ext_front34` con `ext_side`, `int_cluster` con `int_steering` e `int_infotainment`, y `int_door` con `det_jamb_sill`.
- Los flags `reflection` y `people` no tienen practicamente soporte positivo en el conjunto de evaluacion (`reflection`: 2 positivos, 0 predichos; `people`: 0 positivos) y no deben usarse en produccion sin validacion adicional.
- El grupo "Otros" obtuvo 0,0% de top-1 con solo 3 imagenes, por lo que su comportamiento real es desconocido.
- No se publican fotos ni manifiestos de entrenamiento o evaluacion, lo que impide auditar sesgos, composicion del dataset o fuga de datos.
- La precision evaluada proviene de un unico test shoot del propietario (`n = 163`) y una muestra de calibracion de 100 imagenes; la generalizacion a otros concesionarios, condiciones de iluminacion o camaras no esta verificada.
- Conflicto de licencias upstream: aunque el modelo y su model card declaran Apache-2.0, el `setup.py` de `facebookresearch/perception_models` contiene metadatos obsoletos que citan "FAIR Noncommercial Research License" y "Other/Proprietary License". Escaneres automatizados de licencias pueden marcarlo como conflicto; debe revisarse la documentacion upstream antes de uso comercial.
- No se documentan idiomas soportados ni capacidades fuera de la clasificacion de imagenes de vehiculos; no debe emplearse para otro tipo de imagen sin revalidacion.
- El fichero se distribuye solo en FP32 ONNX; no hay versiones cuantizadas oficiales, lo que puede limitar el despliegue en entornos con restricciones de memoria o latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kapsikkum/conrod-dealer
- Backbone upstream en Hugging Face: https://huggingface.co/facebook/PE-Spatial-B16-512
- Referencia `timm`: https://huggingface.co/timm/vit_pe_spatial_base_patch16_512.fb
- Repositorio upstream de Perception Models: https://github.com/facebookresearch/perception_models
- Ficheros del repositorio citados en la model card: `dealer_tagger_pespatial_v0.1.onnx`, `config.json`, `INTEGRATION.md`, `SHA256SUMS`, `LICENSE-APACHE-2.0.txt` (disponibles en la misma pagina de Hugging Face)
