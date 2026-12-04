# Holocortex/Smith-Pincette-Drawings

## Resumen

Smith-Pincette-Drawings v0.1 es una familia de tres modelos compactos orientados a la lectura automatica de planos de ingenieria mecanica. Desarrollada por Holocortex, la familia descompone la tarea en tres etapas especializadas: deteccion de anotaciones y regiones (Scope), transcripcion de texto y estructuracion de tablas y cajetines (Lens) y clasificacion de relaciones entre anotaciones (Prism). El objetivo es convertir un plano renderizado (PDF, PNG o escaneo) en entidades estructuradas con clase, caja, texto y relaciones.

La relevancia de este lanzamiento radica en su enfoque modular y ligero: Scope es un detector RT-DETR v2 con backbone ResNet-50 (43,1 M de parametros) exportado a ONNX; Lens es un adaptador LoRA (27,3 M de parametros) sobre el modelo vision-lenguaje GLM-OCR; y Prism es un clasificador de relaciones entrenado desde cero con solo 0,8 M de parametros. El conjunto ocupa 0,3 GB y se distribuye bajo licencia Apache-2.0.

Se trata de una version preview (v0.1), por lo que el propio autor advierte de que los archivos y modelos pueden cambiar. No se publican datos de benchmarks ni metricas de evaluacion en la informacion disponible, y el modelo no declara idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia de tres modelos: RT-DETR v2 (ResNet-50 vd) para Scope; GLM-OCR con adaptador LoRA para Lens; clasificador propio para Prism |
| Parametros totales | Scope: 43,1 M; Lens: 27,3 M (adaptador); Prism: 0,8 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Lens genera hasta 96 tokens nuevos por anotacion en el ejemplo de la model card) |
| Tipos de cuantizacion | No disponible (Scope y Prism se distribuyen en ONNX; Lens en PEFT con pesos en bfloat16 en el ejemplo) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (Scope, Prism), safetensors/PEFT adapter (Lens) |

## Arquitectura y entrenamiento

La familia sigue un diseno en cascada. Scope es un detector de objetos basado en RT-DETR v2 con backbone ResNet-50 vd, afinado desde `PekingU/rtdetr_v2_r50vd`, que localiza 23 clases de anotaciones y regiones en la hoja, ademas de predecir orientacion y tipo de pieza. Lens parte de `zai-org/GLM-OCR`, un modelo vision-lenguaje, sobre el que se entrena un adaptador LoRA para transcribir recortes de anotaciones y devolver JSON estructurado para cajetines y tablas. Prism es un clasificador ligero (0,8 M de parametros) entrenado desde cero que recibe pares de recortes junto con 16 valores geometricos y clasifica la relacion entre dos anotaciones.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la descomposicion de la tarea en tres modulos especializados y ligeros, con Scope y Prism ejecutables en CPU o GPU via onnxruntime y Lens requiriendo PyTorch, transformers y peft. El pipeline completo (teselado de hojas grandes, fusion de cajas, enderezado de recortes, relaciones con Prism y lectura con Lens) se implementa en el paquete `smith-pincette` (v0.55.4 o superior).

## Capacidades

- Deteccion de 23 clases de anotaciones y regiones en planos: dimensiones (C01), taladros o roscas (C02), chaflanes o socavados (C03), marcos de control de caracteristica GD&T (C04), simbolos de datum (C05), datum targets (C06), rugosidad superficial (C07), simbolos de soldadura (C08), marcas de inspeccion (C09), notas (C10), dureza o tratamiento termico (C11) y especificaciones mecanicas (C12).
- Deteccion de regiones: cajetin (R01), tabla de revisiones (R02), tabla generica (R03), bloque de notas (R04) y vista del dibujo (R05).
- Prediccion de orientacion de cada anotacion y del tipo de pieza de la hoja.
- Transcripcion OCR de recortes de anotaciones individuales a texto.
- Estructuracion de cajetines y tablas como JSON.
- Clasificacion de relaciones entre pares de anotaciones encontradas.
- Procesamiento de hojas grandes mediante teselado (hasta ~2200 px en el lado largo para una sola pasada).
- Ejecucion sin PyTorch para deteccion y relaciones (`read=False`), usando solo onnxruntime.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni thinking mode.

## Casos de uso

- Digitalizacion de archivos de planos: procesar lotes de PDFs o escaneos de planos mecanicos para extraer anotaciones, textos y relaciones, alimentando un repositorio estructurado. El teselado permite manejar hojas de gran formato.
- Extraccion de especificaciones de fabricacion: localizar cotas, tolerancias GD&T y simbolos de rugosidad para generar listas de verificacion automaticas en control de calidad.
- Poblado automatico de PLM/MES: leer cajetines (R01) y tablas de revisiones (R02) como JSON para rellenar metadatos de pieza, revision y autor en sistemas de gestion del ciclo de vida.
- Verificacion de consistencia de planos: usar las relaciones de Prism para comprobar que las anotaciones apuntan a las vistas correctas y detectar referencias huerfanas.
- Asistencia a inspeccion: extraer marcas de inspeccion (C09) y notas (C10) para generar hojas de ruta de verificacion en planta.
- Preprocesado para pipelines de IA generativa: convertir planos en texto estructurado que alimente asistentes de ingenieria o busquedas semanticas sobre documentacion tecnica.
- Indexacion y busqueda documental: catalogar grandes volumenes de planos por tipo de pieza, clases de anotaciones y contenido textual para recuperacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Scope (43,1 M de parametros, ONNX): inferencia en CPU viable con onnxruntime; GPU opcional. Entrada cuadrada de `image_size` (segun `scope/config.json`); hojas mayores requieren teselado.
- Prism (0,8 M de parametros, ONNX): muy ligero, ejecutable en CPU.
- Lens (adaptador LoRA de 27,3 M sobre GLM-OCR): requiere PyTorch, transformers y peft, y descarga el modelo base GLM-OCR en el primer uso; el ejemplo usa bfloat16, lo que sugiere GPU con soporte bf16 recomendable.
- VRAM estimada: no disponible de forma explicita; el adaptador es pequeno pero el modelo base GLM-OCR condiciona el consumo real.
- GPU recomendadas: no especificadas; por tamano, una GPU consumer (RTX 4090 o similar) es suficiente para Lens si el modelo base cabe en memoria.
- Opciones de despliegue: onnxruntime (Scope, Prism), PyTorch + transformers + peft (Lens), y el paquete `smith-pincette` para el pipeline completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, la familia se apoya en `PekingU/rtdetr_v2_r50vd` (detector RT-DETR v2) y `zai-org/GLM-OCR` (modelo vision-lenguaje), pero no se aportan metricas comparativas.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Smith-Pincette-Drawings (Scope+Lens+Prism) | 43,1 M + 27,3 M + 0,8 M | no disponible | Apache-2.0 | Deteccion + OCR + relaciones en planos |
| PekingU/rtdetr_v2_r50vd | no disponible | no disponible | no disponible | Deteccion de objetos generica |
| zai-org/GLM-OCR | no disponible | no disponible | no disponible | OCR / vision-lenguaje |

## Limitaciones y advertencias

- Version preview (v0.1): el autor advierte de asperezas y de que los modelos y archivos pueden cambiar.
- No se publican benchmarks ni metricas de evaluacion; el rendimiento real en produccion es desconocido.
- No se declaran idiomas soportados; el OCR de Lens puede tener limitaciones no documentadas en textos no latinos o en simbologia especifica.
- Riesgo de alucinacion en la transcripcion de Lens al ser un modelo generativo; conviene validar el JSON de salida.
- Las hojas de gran formato requieren teselado y fusion de cajas; errores en esa etapa afectan a toda la cascada.
- No se documentan sesgos conocidos.
- Aunque la licencia es Apache-2.0, el uso comercial depende tambien de las licencias de los modelos base (RT-DETR v2 y GLM-OCR), que no se detallan en la informacion disponible.
- Requiere instalar el paquete `smith-pincette` para el pipeline completo; el uso modular exige replicar teselado, fusion y enderezado.

## Enlaces

- Hugging Face: https://huggingface.co/Holocortex/Smith-Pincette-Drawings
- Repositorio del pipeline: https://github.com/holocortex/Smith-Pincette-Models
- Modelo base de Scope: https://huggingface.co/PekingU/rtdetr_v2_r50vd
- Modelo base de Lens: https://huggingface.co/zai-org/GLM-OCR
