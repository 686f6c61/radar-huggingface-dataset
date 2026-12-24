# minhmoi2103/caries-kd-reassessed

## Resumen

`minhmoi2103/caries-kd-reassessed` es una coleccion de 128 checkpoints de deteccion de objetos (16 configuraciones × 8 semillas) para la deteccion de caries dental en radiografias panoramicas. Todos los modelos son Faster R-CNN con backbone ResNet-50 FPN inicializado en COCO, publicados por el autor `minhmoi2103` como material reproducible del articulo "Evaluating Frozen-Teacher Distillation for Panoramic Caries Detection Under Tuned Supervised Controls".

La coleccion no contiene un unico modelo, sino un estudio comparativo completo: baselines supervisados (`sup-untuned`, `sup-tuned`, `sup-final`), variantes con pocas imagenes etiquetadas (`sup-8img`, `ssl-pretrained`), estudiantes destilados con profesor congelado (`kd-original`, `kd-recipe`, `kd-recipe-jitter`, `kd-final`, `kd-tuned`) y estudiantes de dos flujos (`2s-hard`, `2s-lab`, `2s-pool`, `2s-both`, `2s-tw`, `2s-box`). El repositorio ocupa 23,5 GB y esta publicado bajo licencia Apache-2.0.

Es relevante como referencia metodologica para investigacion en destilacion de conocimiento aplicada a imagen medica con supervision limitada, y como punto de partida reproducible (codigo e hashes SHA256 incluidos) para experimentos de deteccion de lesiones en radiografia panoramica. No es un modelo listo para uso clinico: el propio autor indica que el AP de lesion en datasets externos fue del 2–5 % y que los checkpoints son solo para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-50 FPN, inicializado en COCO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `.pth`, sin versiones cuantizadas) |
| Idiomas soportados | no disponible (modelo de deteccion de imagenes; sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pth`; diccionario con clave `model` para el state dict y metadatos de entrenamiento en las demas claves) |

Especificaciones adicionales: 16 configuraciones × 8 semillas (17, 29, 53, 71, 401, 409, 419, 421), 128 ficheros en total, 23,5 GB; comprobacion de integridad mediante `SHA256SUMS`; pipeline en Hugging Face `object-detection`.

## Arquitectura y entrenamiento

Todos los checkpoints son detectores Faster R-CNN con backbone ResNet-50 FPN partiendo de pesos inicializados en COCO. El estudio compara tres familias: baselines supervisados (`sup-untuned` con receta por defecto, `sup-tuned` ajustado en el conjunto de desarrollo, `sup-final` ajustado con scale jitter y usado como comparador principal), variantes con restriccion de datos etiquetados (`sup-8img`, ocho imagenes etiquetadas por actualizacion; `ssl-pretrained`, tras preentrenamiento LeJEPA) y estudiantes destilados con profesor congelado (`kd-original`, `kd-recipe`, `kd-recipe-jitter`, `kd-final` y `kd-tuned`, este ultimo tras busqueda propia de optimizador).

La rama de dos flujos (`2s-hard`, `2s-lab`, `2s-pool`, `2s-both`, `2s-tw`, `2s-box`) anade una perdida de objetivos suaves (soft-target) aplicada a ninguno, uno o ambos flujos, con variantes de ponderacion de acuerdo (`2s-tw`) y destilacion de cajas (`2s-box`). El entrenamiento empleo CariesXrays para los datos etiquetados y radiografias sin etiquetar de OralXrays-9 para los estudiantes. No se documenta en la informacion disponible el numero de tokens (no aplica, es vision), la composicion detallada del dataset, ni si hubo RLHF/DPO.

## Capacidades

- Deteccion de caries dental en radiografias panoramicas mediante cajas delimitadoras (pipeline `object-detection`).
- Distilacion de conocimiento con profesor congelado evaluada frente a baselines supervisados ajustados.
- Variante de dos flujos con perdida de objetivos suaves y destilacion de cajas opcional.
- Entrenamiento con muy pocas etiquetas (`sup-8img`: ocho imagenes etiquetadas por actualizacion).
- Preentrenamiento auto-supervisado con LeJEPA (`ssl-pretrained`).
- Multiples semillas para estimar varianza experimental (8 semillas por configuracion).
- Reproducibilidad de resultados del articulo (Tabla 3 y parte ResNet-50 de la Tabla 4).
- No soporta generacion de texto, codigo, tool calling, agentes, vision general ni capacidades multilingues.

## Casos de uso

- Investigacion academica en destilacion de conocimiento: comparar estudiantes destilados (`kd-final`) frente a baselines supervisados ajustados (`sup-final`) con 8 semillas para medir significancia estadistica en deteccion de caries.
- Estudios de deteccion con etiquetas escasas: usar `sup-8img` o `ssl-pretrained` para evaluar cuanto rendimiento se obtiene cuando solo se dispone de ocho imagenes etiquetadas por actualizacion.
- Reproduccion de resultados publicados: descargar la coleccion completa y verificar los hashes con `SHA256SUMS` para reproducir la Tabla 3 del articulo y la parte ResNet-50 de la Tabla 4.
- Desarrollo de pipelines de preprocesado y anotacion: emplear los detectores como generador de propuestas o pre-etiquetado en un flujo de anotacion asistida sobre radiografias panoramicas.
- Benchmark interno de radiologia panoramica: servir de linea base ResNet-50 FPN para comparar nuevas arquitecturas (EfficientDet, DETR) en la misma tarea y datos.
- Investigacion de destilacion con doble flujo: explorar `2s-both`, `2s-tw` y `2s-box` para estudiar el efecto de la ponderacion de acuerdo y la destilacion de cajas sobre cajas delimitadoras.
- Validacion metodologica de semillas: cuantificar la variabilidad entre semillas en AP de lesion para disenar protocolos de evaluacion mas robustos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta un dato de rendimiento: el AP de lesion en datasets externos fue del 2–5 %. El repositorio de codigo asociado permite reproducir la Tabla 3 y la parte ResNet-50 de la Tabla 4 del articulo, pero los valores numericos no figuran en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion; al tratarse de Faster R-CNN con backbone ResNet-50 FPN, el tamano por checkpoint no se indica (los 23,5 GB corresponden a los 128 ficheros, no a un checkpoint individual).
- GPU recomendadas: no disponible; sin datos de latencia ni throughput.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: los pesos son diccionarios PyTorch (`.pth`) pensados para cargarse con el loader del repositorio de codigo (que omite modulos no usados en inferencia). No hay exportaciones a ONNX, TorchScript ni formatos de llama.cpp/Ollama por ser un modelo de vision, y no se documenta vLLM/TGI.
- Almacenamiento necesario: 23,5 GB para la coleccion completa; la descarga selectiva (`--include "kd-final/*"`) reduce el espacio a una sola configuracion.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. La comparativa interna dentro del propio repositorio es la siguiente:

| Configuracion | Papel en el articulo | Semillas | Licencia |
|---|---|---|---|
| `sup-untuned` | Baseline supervisado, receta por defecto | 8 | Apache-2.0 |
| `sup-tuned` | Baseline supervisado ajustado en desarrollo | 8 | Apache-2.0 |
| `sup-final` | Baseline ajustado con scale jitter (comparador principal) | 8 | Apache-2.0 |
| `sup-8img` | `sup-final` con 8 imagenes etiquetadas por actualizacion | 8 | Apache-2.0 |
| `ssl-pretrained` | Tras preentrenamiento LeJEPA | 8 | Apache-2.0 |
| `kd-original` | Estudiante destilado, receta por defecto | 8 | Apache-2.0 |
| `kd-recipe` | Estudiante destilado, receta `sup-tuned` | 8 | Apache-2.0 |
| `kd-recipe-jitter` | Estudiante destilado con scale jitter | 8 | Apache-2.0 |
| `kd-final` / `kd-tuned` | Estudiante principal / tras busqueda de optimizador | 8 | Apache-2.0 |
| `2s-*` (6 variantes) | Estudiantes de dos flujos con perdida de objetivos suaves y variantes | 8 | Apache-2.0 |

## Limitaciones y advertencias

- No es un dispositivo medico: el autor indica explicitamente que los checkpoints son solo para investigacion.
- Rendimiento externo bajo: el AP de lesion en datasets externos fue del 2–5 %, lo que limita su uso fuera de los datos de desarrollo.
- Licencia de los datos: los modelos se entrenaron con CariesXrays y radiografias sin etiquetar de OralXrays-9, y ninguna de las dos publicaciones del dataset declara licencia; es necesario revisar sus terminos antes de reutilizarlos.
- Uso comercial: aunque los pesos son Apache-2.0, la incertidumbre licencial de los datos de entrenamiento condiciona el uso comercial de los derivados.
- El repo contiene modulos en el state dict que no se usan en inferencia; deben omitirse con el loader del repositorio o la inferencia fallara o cargara pesos innecesarios.
- Los checkpoints son `.pth` con diccionario personalizado (clave `model` para pesos y metadatos en otras claves), no un formato estandar importable directamente por frameworks de despliegue.
- No hay datos de sesgos, alucinacion ni comportamiento multilingue (no aplica: modelo de vision).
- La informacion no detalla el preprocesado de imagen, la resolucion de entrada ni las clases detectadas, datos necesarios para una puesta en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/minhmoi2103/caries-kd-reassessed
- Repositorio de codigo: https://github.com/minhmoidz/caries-kd-reassessed
- Articulo citado: "Evaluating Frozen-Teacher Distillation for Panoramic Caries Detection Under Tuned Supervised Controls" (enlace no disponible)
- Datasets citados: CariesXrays y OralXrays-9 (enlaces no disponibles)
