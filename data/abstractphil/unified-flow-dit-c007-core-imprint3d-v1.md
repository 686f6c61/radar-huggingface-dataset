# AbstractPhil/unified-flow-dit-c007-core-imprint3d-v1

## Resumen

`AbstractPhil/unified-flow-dit-c007-core-imprint3d-v1` es un checkpoint experimental de un modelo de difusion transformer (DiT) con flujo rectificado (rectified flow) orientado a extraccion de caracteristicas y condicionamiento geometrico 3D. Lo desarrolla el usuario AbstractPhil dentro del ecosistema `geofractal` (`AbstractEyes/geofractal`) y se construye sobre un backbone de 512 px derivado de `Qwen/Qwen3.5-2B`, el VAE de `black-forest-labs/FLUX.2-klein-4B` y pesos base `C007`. El artefacto concreto es una prueba de aislamiento en una sola tarjeta grafica (Stage A+B) en la que se entrena un modulo `CoreImprint3D` directamente en el nucleo del modelo, sin LoRA.

El modelo resuelve un problema especifico: alinear representaciones visuales RGB con primitivas geometricas 3D analiticas (elipsoides, capsulas y cajas sobre un horizonte planar) y con mapas de profundidad inversa. Con 283.724.569 parametros y un repositorio de 1,1 GB, no es un modelo generativo de proposito general, sino un artefacto de investigacion para validar que el modelo aprende una "columna vertebral" geometrica 3D a partir de fotos reales de MS-COCO y escenas 3D sinteticas.

Su relevancia es metodologica: publica hojas de verificacion con correlaciones medibles en conjuntos no vistos, y documenta explicitamente la procedencia de los datos y las restricciones de licencia derivadas del uso de datos sinteticos generados con Qwen Image 2.1 Turbo bajo Qwen Research License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (diffusion transformer con rectified flow), backbone de 512 px derivado de Qwen3.5-2B y VAE de FLUX.2-klein-4B |
| Parametros totales | 283.724.569 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa) |
| Idiomas soportados | no disponible |
| Licencia | `other` / `qwen-research` (investigacion, no comercial) |
| Formato de pesos | safetensors |
| Pipeline en Hub | feature-extraction |
| Libreria | transformers (con `custom_code`) |
| Modelos base | Qwen/Qwen3.5-2B, AbstractPhil/qwen3.5-2b-think-symbolic-image, black-forest-labs/FLUX.2-klein-4B |
| Tamano del repositorio | 1,1 GB |
| Etiquetas | geofractal, unified-flow-dit, core-imprint3d, rectified-flow, experimental-test-artifact, custom_code |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer de flujo rectificado a 512 px. El backbone parte de `AbstractPhil/unified-flow-dit-base-coco512-lucia-2b-c007`, con pesos `CoreImprint3D` entrenados directamente en el nucleo del modelo y sin LoRA. El VAE proviene de `FLUX.2-klein-4B` y el componente de lenguaje/razonamiento simbolico de la familia `Qwen3.5-2B` (via `Lucia 2B v1.2`, que combina Qwen3.5-2B con un LoRA).

El entrenamiento se dividio en dos etapas: Stage A con 900 pasos y el tronco congelado usando el optimizador `muon_adam_readout`; Stage B con 1.500 pasos y el tronco descongelado a `0.25x` frente a `1.0x` para `CoreImprint3D`, con Muon diferencial, ponderacion equilibrada `w_3d = 0.03` y `pHEMA g = 8.0`. Los datos de entrenamiento incluyen 1.600 fotografias reales de MS-COCO `train2017` (1.514 con poligonos de segmentacion de instancias) con profundidad inversa de Depth Anything V2 y primitivas 3D analiticas ajustadas de nivel 2, mas 180 escenas 3D sinteticas de `AbstractPhil/lucia-imprint3d-spectrum-200` generadas con Qwen Image 2.1 Turbo y Fun ControlNet Union. La validacion usa 16 imagenes reales retenidas y 20 escenas 3D sinteticas no vistas.

## Capacidades

- Extraccion de caracteristicas visuales y representaciones geometricas 3D a partir de imagenes RGB.
- Prediccion de una "columna vertebral" geometrica 3D (normales, profundidad, subpredicciones de primer plano) en modo ciego a RGB.
- Condicionamiento a partir de primitivas 3D analiticas crudas (elipsoide, capsula, caja) para reconstruir o correlacionar con fotografias reales.
- Capacidad de "dial de holgura" (looseness dial) que permite morfar entre blobs de primitivas y formas mas definidas.
- Modo de omision exacta a escala `0.0` (skip bit-exacto) que garantiza un nacimiento cero sin deriva.
- Razonamiento simbolico y de lenguaje heredado del backbone Qwen3.5-2B (etiquetas think en la variante base).
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Validacion de alineacion geometrica en investigacion: usar el modelo para medir si una representacion visual conserva estructura 3D cuando se le alimentan primitivas analiticas crudas, comparando `r_raw`, `r_detrend` y `r_grad` en conjuntos no vistos.
- Reconstruccion de profundidad y normales a partir de RGB: el modelo produce una columna vertebral geometrica ciega (`normal_cos = 0.6429`, `subpred_fg_iou = 0.5311` en MS-COCO val2017) util para preprocesar escenas antes de un pipeline de reconstruccion 3D.
- Generacion de datos sinteticos condicionada por geometria: servir como referencia para estudiar como se transfieren primitivas 3D analiticas a fotografias reales, y evaluar la brecha entre render sintetico y foto real.
- Estudio de procedencia y licencias en IA abierta: el artefacto documenta un caso real de contaminacion de licencia (datos sinteticos con Qwen Research License en un modelo etiquetado como Apache-2.0 en su base), util como ejemplo de auditoria de datasets.
- Pruebas de aislamiento en una sola GPU: el checkpoint esta disenado como test de aislamiento en una tarjeta, por lo que sirve para reproducir recetas de entrenamiento diferencial (Muon, `w_3d`, `pHEMA`) en hardware limitado.
- Diagnostico de morfologia de formas: el dial de holgura permite generar visualizaciones controladas para depurar como el modelo interpola entre primitivas y formas, util en docencia e investigacion de representaciones.
- Base para experimentos de flujo rectificado: al ser un DiT de rectified flow a 512 px, puede reutilizarse como punto de partida para estudiar decodificacion y condicionamiento geometrico sin entrenar desde cero.

## Benchmarks y rendimiento

Resultados medidos por el autor en hojas de verificacion (no son benchmarks estandar como MMLU o HumanEval, sino correlaciones geometricas):

| Evaluacion | Metrica | Core | Bare | Wrong-Scene |
|---|---|---|---|---|
| 20 escenas 3D no vistas | r_raw | 0.9687 | 0.7921 | 0.7920 |
| 20 escenas 3D no vistas | r_detrend | 0.8466 | 0.4573 | 0.2795 |
| 20 escenas 3D no vistas | r_grad | 0.8394 | 0.1532 | 0.0798 |
| MS-COCO val2017 desde blobs 3D crudos (L2, looseness 0.75) | r_raw | 0.8161 | no disponible | no disponible |
| MS-COCO val2017 desde blobs 3D crudos (L2, looseness 0.75) | r_detrend | 0.5361 (+0.3195 sobre bare 0.2166) | 0.2166 | no disponible |
| MS-COCO val2017 columna RGB ciega (scale 0.0) | r_raw | 0.8886 | no disponible | no disponible |
| MS-COCO val2017 columna RGB ciega (scale 0.0) | r_detrend | 0.7612 | no disponible | no disponible |
| MS-COCO val2017 columna RGB ciega (scale 0.0) | normal_cos | 0.6429 | no disponible | no disponible |
| MS-COCO val2017 columna RGB ciega (scale 0.0) | subpred_fg_iou | 0.5311 | no disponible | no disponible |

Ademas, se reporta omision bit-exacta a `0.0` en nacimiento cero y en post-entrenamiento con `scale = 0.0`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 283,7 M de parametros en safetensors de precision completa, el peso ronda 1,1 GB y el VAE de FLUX.2-klein-4B anade overhead adicional no cuantificado en la informacion.
- GPU recomendadas: no disponible. El autor describe el run como "single-card isolation test", lo que sugiere que cabe en una unica GPU consumer o profesional, pero no se especifica el modelo.
- Cabe en GPU consumer: probablemente si (el peso es inferior a 2 GB), pero no confirmado en la documentacion.
- Opciones de despliegue: `transformers` con `custom_code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unified-flow-dit-c007-core-imprint3d-v1 | 283,7 M | no disponible | Extraccion de caracteristicas geometricas 3D con rectified flow | qwen-research (no comercial) | Hugging Face, experimental |
| Qwen3.5-2B (base) | ~2 B | no disponible | LLM multimodal / razonamiento | Apache-2.0 (segun el autor) | Hugging Face |
| FLUX.2-klein-4B (VAE usado) | no disponible | no disponible | Generacion de imagen | no disponible en la informacion | Hugging Face |
| lucia-imprint3d-spectrum-200 | no disponible | no disponible | Dataset sintetico 3D | Qwen Research License | Hugging Face |

No se dispone de comparativas con modelos de la misma categoria (DiT de condicionamiento geometrico) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto experimental de prueba (Stage A+B), no una version de produccion.
- La licencia es `other` / `qwen-research`: uso exclusivamente de investigacion, prohibido el uso comercial y prohibida la redistribucion bajo Apache-2.0, pese a que los componentes base lo fueran.
- Los datos sinteticos de entrenamiento provienen de Qwen Image 2.1 Turbo + Fun ControlNet Union, lo que impone la Qwen Research License sobre los pesos resultantes.
- Riesgo de alucinacion geometrica: las metricas se miden como correlaciones (`r_raw`, `r_detrend`, `r_grad`) y no como exactitud absoluta; `normal_cos = 0.6429` y `subpred_fg_iou = 0.5311` indican precision moderada en escenas reales.
- El modelo esta entrenado sobre MS-COCO y escenas sinteticas; el sesgo de dominio y la generalizacion fuera de esos dominios no estan medidos.
- Idiomas soportados y capacidades multilingues no disponibles; el pipeline declarado es `feature-extraction`, no generacion de texto.
- Requiere `custom_code` en `transformers`, lo que anade dependencia de codigo remoto y riesgo de seguridad en entornos de produccion.
- No se han publicado requisitos de hardware, latencia ni opciones de cuantizacion, lo que dificulta su despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-c007-core-imprint3d-v1
- Repositorio de codigo base: `AbstractEyes/geofractal` (referenciado en la model card, sin URL directa en la informacion)
- Modelo base del backbone: `AbstractPhil/unified-flow-dit-base-coco512-lucia-2b-c007` (referenciado, sin URL directa)
- Dataset sintetico: `AbstractPhil/lucia-imprint3d-spectrum-200` (referenciado, sin URL directa)
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base FLUX: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo intermedio: `AbstractPhil/qwen3.5-2b-think-symbolic-image` (referenciado, sin URL directa)
