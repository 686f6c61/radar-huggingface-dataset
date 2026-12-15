# minhmoi2103/caries-kd-reassessed

## Resumen

Caries-kd-reassessed es un paquete de 16 modelos de deteccion de objetos basados en Faster R-CNN (backbone ResNet-50 FPN con inicializacion COCO) desarrollado por el usuario minhmoi2103 para localizar caries dental en radiografias panoramicas. Acompana al articulo "Reassessing Knowledge Distillation for Dental Caries Localization on Panoramic Radiographs Under Strong Supervised Baselines" y su objetivo es servir como material reproducible para comparar destilacion de conocimiento frente a baselines supervisados fuertemente ajustados.

El repositorio contiene 128 ficheros de pesos PyTorch (16 configuraciones x 8 semillas: 17, 29, 53, 71, 401, 409, 419 y 421), con un total de 23,5 GB. Incluye baselines supervisados, estudiantes destilados, variantes con scale jitter, estudiantes de doble flujo (two-stream) con distintas ponderaciones de perdida de objetivos suaves y destilacion de cajas. No es un modelo de lenguaje: es un detector de vision por computador especializado, de uso exclusivamente investigador y no apto como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-50 FPN, inicializado desde COCO |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pth), diccionario con clave `model` para el state dict y metadatos de entrenamiento |

## Arquitectura y entrenamiento

Se trata de detectores Faster R-CNN de dos etapas con backbone ResNet-50 FPN, inicializados con pesos preentrenados en COCO. El paquete cubre varias recetas de entrenamiento: baselines supervisados por defecto (`sup-untuned`), ajustados en el conjunto de desarrollo (`sup-tuned`) y ajustados con scale jitter como comparador principal (`sup-final`); variantes con ocho imagenes etiquetadas por actualizacion (`sup-8img`) y tras preentrenamiento LeJEPA (`ssl-pretrained`); estudiantes destilados con receta por defecto (`kd-original`), receta `sup-tuned` (`kd-recipe`) y con scale jitter (`kd-recipe-jitter`, KD-recipe+J); el estudiante de la comparacion principal (`kd-final`) y el mismo tras busqueda propia de optimizador (`kd-tuned`).

Ademas, se incluyen estudiantes de doble flujo (`2s-hard`, `2s-lab`, `2s-pool`, `2s-both`) que aplican la perdida de objetivos suaves a ninguno, a uno o a ambos flujos, y variantes de `2s-both` con ponderacion de acuerdo modificada (`2s-tw`) y con destilacion de cajas (`2s-box`). El entrenamiento se realizo sobre CariesXrays y, para los estudiantes, sobre radiografias sin etiquetar de OralXrays-9. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo tecnicas de RLHF o DPO (no aplicables en deteccion de objetos).

## Capacidades

- Deteccion de objetos en radiografias panoramicas dentales, concretamente localizacion de caries.
- Salida de cajas delimitadoras con puntuaciones de confianza por lesion.
- Reproducibilidad de resultados experimentales: el paquete permite reproducir la Tabla 3 del articulo y la parte ResNet-50 de la Tabla 4.
- Multiples semillas por configuracion (8 semillas) para analisis de varianza y robustez estadistica.
- Comparacion controlada entre destilacion de conocimiento y baselines supervisados.
- Variantes de doble flujo con perdida de objetivos suaves y destilacion de cajas para estudiar el efecto de la destilacion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un detector de vision especializado).

## Casos de uso

- Reproduccion de experimentos academicos: investigar el efecto real de la destilacion de conocimiento cuando los baselines supervisados estan fuertemente ajustados, usando los 16 modelos y 8 semillas para comparaciones estadisticamente solidas.
- Estudio de tecnicas de destilacion en vision medica: analizar las variantes `2s-*` para entender como la ponderacion de acuerdo y la destilacion de cajas afectan a la localizacion de lesiones.
- Evaluacion de preentrenamiento autosupervisado: comparar `ssl-pretrained` (LeJEPA) frente a inicializacion COCO en un dominio medico con pocas etiquetas.
- Analisis de sensibilidad a datos etiquetados: usar `sup-8img` para estudiar el rendimiento con solo ocho imagenes etiquetadas por actualizacion.
- Baseline para nuevas investigaciones en deteccion de caries: servir como punto de partida reproducible con hashes SHA256 verificables para comparar futuros metodos.
- Docencia y formacion en vision por computador medica: ilustrar el flujo completo de entrenamiento, destilacion y evaluacion con Faster R-CNN en un dominio real.
- Auditoria de robustez entre semillas: cuantificar la variabilidad de resultados entre las 8 semillas para detectar configuraciones inestables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que, en conjuntos de datos externos, el AP de lesion fue del 2-5 %, lo que refleja una generalizacion muy limitada fuera del dominio de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un Faster R-CNN con ResNet-50 FPN suele requerir entre 2 y 4 GB en inferencia con precision FP32, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Por arquitectura, cabria esperar compatibilidad con GPUs consumer (RTX 3060/4090) y profesionales (A100, H100), pero no se especifica.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del backbone ResNet-50, aunque no se confirma.
- Opciones de despliegue: no disponible. Los pesos son diccionarios PyTorch (.pth) y el codigo de carga esta en el repositorio de GitHub del autor, que omite los modulos no usados en inferencia.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio completo ocupa 23,5 GB; se puede descargar un solo modelo con `--include "kd-final/*"`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros detectores de caries ni con modelos de deteccion de objetos genericos.

## Limitaciones y advertencias

- Uso exclusivamente investigador: los checkpoints no son un dispositivo medico y no deben emplearse en diagnostico clinico.
- Generalizacion muy limitada: en conjuntos externos el AP de lesion cae al 2-5 %, segun la propia model card.
- Licencia de los datos: los modelos se entrenaron con CariesXrays y OralXrays-9, cuyas publicaciones no declaran licencia; es necesario revisar sus terminos antes de reutilizarlos.
- Licencia del modelo: Apache-2.0, pero sujeta a las restricciones de los datasets subyacentes.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion de lesiones.
- Limitaciones de contexto o idioma: no aplica (modelo de vision).
- Caveat de produccion: el state dict contiene pesos de modulos que la inferencia nunca usa; es imprescindible usar el loader del repositorio de codigo para evitar errores.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/minhmoi2103/caries-kd-reassessed
- Repositorio de codigo: https://github.com/minhmoidz/caries-kd-reassessed
