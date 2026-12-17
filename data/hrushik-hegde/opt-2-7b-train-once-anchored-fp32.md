# Hrushik-Hegde/opt-2.7b-train-once-anchored-fp32

## Resumen

`opt-2.7b-train-once-anchored-fp32` es un checkpoint derivado de `facebook/opt-2.7b` publicado por el usuario Hrushik-Hegde. Consiste en el backbone OPT-2.7B con un delta LoRA "train-once anchored" de rango 16 ya fusionado en los pesos, almacenado en precisión fp32 (la misma que usan los resultados de OPT en el articulo asociado). El modelo actúa como backbone del sistema de early-exit descrito en el trabajo *GREEN-CODE Revisited: Replication and Negative Results for Energy-Aware Early Exit in Code Completion*.

Su relevancia es acotada y de caracter experimental: no es un modelo generalista nuevo, sino un artefacto reproducible para replicar experimentos de eficiencia energética en autocompletado de código. La salida temprana (early exit) requiere, además del backbone, adaptadores por salida, una cabeza de decisión de rango 512 y un controlador, todos ellos distribuidos en el paquete de replicación y no incluidos en este repositorio de pesos.

El checkpoint tiene 2.651.596.800 parámetros, un tamaño de repositorio de 10,6 GB y está orientado a `text-generation` mediante la librería `transformers`, con compatibilidad declarada con text-generation-inference y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OPT), con delta LoRA r=16 fusionado |
| Parametros totales | 2.651.596.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en fp32) |
| Idiomas soportados | no disponible |
| Licencia | OPT-175B License Agreement (uso no comercial para investigacion) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/opt-2.7b`, un transformer decoder-only de la familia OPT con 2.700 millones de parámetros. Sobre ese backbone se aplicó un ajuste LoRA de rango 16 con una estrategia "train-once anchored", cuyo delta se ha fusionado en los pesos finales y se almacena en fp32. Los tensores resultantes son byte a byte idénticos al backbone que el código de evaluación construye a partir de `facebook/opt-2.7b` más el delta LoRA publicado, lo que garantiza reproducibilidad exacta de los experimentos.

El entrenamiento no se detalla en la información disponible: no se especifican número de tokens, composición del dataset, ni si hubo RLHF o DPO. El propósito del ajuste es servir de base a un mecanismo de early exit para autocompletado de código orientado a eficiencia energética, pero las piezas necesarias para la salida temprana (adaptadores por salida, cabeza de decisión de rango 512 y controlador) residen en el paquete de replicación, no en este repositorio.

## Capacidades

- Generación de texto autoregresiva con el tokenizador y la pipeline estándar de OPT.
- Autocompletado de código, ámbito para el que fue ajustado el delta LoRA.
- Compatibilidad con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y con text-generation-inference / endpoints.
- Punto de partida para sistemas de early exit con salida temprana por capa (requiere los artefactos adicionales del paquete de replicación).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Replicación de experimentos de eficiencia energética: el checkpoint permite reconstruir exactamente el backbone usado en *GREEN-CODE Revisited* para medir consumo y latencia con y sin salida temprana.
- Investigación en early exit para code completion: combinado con los adaptadores por salida, la cabeza de decisión de rango 512 y el controlador del paquete de replicación, sirve para evaluar políticas de salida temprana en modelos OPT.
- Línea base de comparación en estudios de eficiencia: al estar en fp32 y ser byte-idéntico al backbone de referencia, actúa como control frente a variantes cuantizadas o con salida temprana.
- Evaluación de autocompletado de código en entornos de investigación: el ajuste LoRA está orientado a código, por lo que puede usarse para generar sufijos y completar fragmentos en corpus de evaluación.
- Docencia y formación en técnicas de adaptación eficiente: ilustra el flujo de fusionar un delta LoRA en un modelo base y publicar los pesos resultantes en fp32.
- Integración en pipelines de generación de texto con `transformers` o TGI: al declarar compatibilidad con endpoints, puede servirse como modelo de generación estándar en un entorno de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 10,6 GB solo para los pesos (2.651.596.800 parámetros × 4 bytes), más memoria para el estado de la caché KV y activaciones; en la práctica se recomienda al menos 16 GB de VRAM en fp32.
- En cuantización de 16 bits (si se convierte manualmente) los pesos ocuparían unos 5,3 GB; en 8 bits, unos 2,7 GB. El repositorio no distribuye versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para fp32 con margen; en consumer, RTX 4090 (24 GB) permite fp32 con contexto moderado, y RTX 3090/4080 (16-24 GB) son viables con cuidado en la caché KV.
- No cabe en GPUs consumer de 8-12 GB en fp32 sin cuantización adicional.
- Opciones de despliegue: `transformers` (referencia del autor), text-generation-inference (declarado compatible), y potencialmente llama.cpp/Ollama si se genera una conversión GGUF, aunque no se distribuye ninguna.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `opt-2.7b-train-once-anchored-fp32` | 2.651.596.800 | no disponible | OPT-175B (no comercial) | Backbone OPT-2.7B + LoRA r=16 fusionado, fp32, orientado a early exit en código |
| `facebook/opt-2.7b` | 2.700 millones | 2048 | OPT-175B (no comercial) | Modelo base original; sin ajuste de código ni delta LoRA |
| `salesforce/codegen-2B-mono` | 2.000 millones | 2048 | Apache 2.0 (según versión) | Alternativa orientada a código, licencia más permisiva |
| `bigcode/starcoderbase-1b` | 1.000 millones | 8192 | BigCode OpenRAIL-M | Alternativa de menor tamaño y contexto mayor para código |

La comparativa se limita a modelos de tamaño y propósito cercanos; no hay datos de rendimiento publicados para el checkpoint evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia OPT-175B: restringe el uso a fines de investigación no comercial; no es apta para producción comercial sin revisión legal.
- El checkpoint no incluye las piezas necesarias para el early exit (adaptadores por salida, cabeza de decisión de rango 512 y controlador); sin ellas solo funciona como modelo de generación estándar.
- Almacenado en fp32, el consumo de memoria es alto en comparación con versiones en fp16/bf16 o cuantizadas.
- No se documentan idiomas soportados ni evaluación multilingüe.
- No hay benchmarks publicados que permitan estimar calidad o riesgo de alucinación en tareas concretas.
- Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento continuado.
- El ajuste está orientado a código; su comportamiento en dominios generales puede degradarse respecto al modelo base.
- No se especifica la longitud de contexto efectiva tras el ajuste; conviene verificar la configuración de `facebook/opt-2.7b` antes de usarlo con secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/Hrushik-Hegde/opt-2.7b-train-once-anchored-fp32
- Modelo base: https://huggingface.co/facebook/opt-2.7b
- Repositorio de código: https://github.com/Hrushik007/GREEN-CODE-Revisited
- Paquete de replicación (datos, salidas, adaptadores, cabezas de decisión, controladores): https://huggingface.co/datasets/Hrushik-Hegde/GREEN-CODE-Revisited-data
- Licencia (LICENSE.md en el repositorio del modelo): https://huggingface.co/Hrushik-Hegde/opt-2.7b-train-once-anchored-fp32/blob/main/LICENSE.md
