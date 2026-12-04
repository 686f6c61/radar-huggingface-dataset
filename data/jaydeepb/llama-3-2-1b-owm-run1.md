# jaydeepb/llama-3.2-1b-owm-run1

## Resumen

llama-3.2-1b-owm-run1 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-1B, desarrollado por Jaydeep Borkar en el contexto de un trabajo de investigacion academica sobre memorizacion en modelos de lenguaje. El modelo ha sido entrenado durante una epoca sobre una muestra de 1 millon de secuencias de 128 tokens del dataset OpenWebMath, un corpus de contenido matematico extraido de la web. No se trata de un modelo orientado a produccion, sino de un artefacto de investigacion disenado para estudiar que secuencias memoriza un modelo tras el ajuste fino.

El objetivo del trabajo, titulado "Predicting Memorization Before Fine-Tuning Language Models" y presentado en EACL 2027, es entrenar un clasificador que prediga, a partir del modelo base y antes de realizar el ajuste fino, que secuencias concretas seran memorizadas. Este "Run 1" se utiliza para entrenar dicho clasificador, mientras que un "Run 2" paralelo, ajustado sobre una muestra distinta, sirve para evaluarlo. La relevancia del modelo es, por tanto, metodologica: proporciona un punto de referencia reproducible para estudiar memorizacion y privacidad en el ajuste fino de modelos pequenos.

Arquitectonicamente hereda la estructura transformer decoder-only de Llama 3.2 1B, con 1.235.814.400 parametros y una ventana de contexto nativa de 128.000 tokens en el modelo base (aunque el ajuste fino se realizo con secuencias de solo 128 tokens). Su licencia es la Llama 3.2 Community License y su uso esta restringido al marco de la investigacion para la que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; el ajuste fino uso secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp/GGUF, pero no se documentan variantes publicadas) |
| Idiomas soportados | no disponible (el modelo base soporta principalmente ingles y varios idiomas, pero la model card no lo especifica) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, con 1.235.814.400 parametros, heredado directamente de meta-llama/Llama-3.2-1B. El ajuste fino se realizo durante una epoca sobre una muestra de 1 millon de secuencias de 128 tokens extraidas de OpenWebMath, con una tasa de aprendizaje de 5e-5 y un scheduler coseno. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa; el entrenamiento es un fine-tuning supervisado estandar sobre texto matematico.

La innovacion del trabajo no reside en la arquitectura sino en el diseno experimental: se generan dos ejecuciones (Run 1 y Run 2) sobre muestras disjuntas del mismo dataset para separar el conjunto de entrenamiento del clasificador de memorizacion del conjunto de evaluacion. Este modelo constituye la primera mitad de ese diseno y su interes es permitir reproducir el analisis de que secuencias se memorizan y cuales no.

## Capacidades

- Generacion de texto autoregresiva en ingles (principalmente), con sesgo hacia contenido matematico por el dataset de ajuste.
- Razonamiento matematico basico y continuacion de expresiones y demostraciones, limitado por el tamano de 1B parametros.
- Capacidad de memorizacion de secuencias concretas del corpus OpenWebMath, que es precisamente la propiedad que el modelo esta disenado para exhibir y estudiar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el modelo base tiene cobertura limitada y el ajuste fino es en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre memorizacion: el modelo sirve como sujeto de estudio para medir que secuencias de OpenWebMath se memorizan tras una epoca de ajuste fino, comparando la salida con el corpus original.
- Entrenamiento de clasificadores de memorizacion: las secuencias memorizadas por este Run 1 se emplean como etiquetas positivas para entrenar el clasificador descrito en el paper, que predice memorizacion a partir del modelo base.
- Reproducibilidad academica: permite replicar los experimentos de EACL 2027 sin necesidad de reentrenar, ya que los pesos estan publicados en safetensors.
- Auditoria de privacidad en fine-tuning: sirve para estudiar el riesgo de filtracion de datos de entrenamiento en modelos pequenos, un caso relevante para pipelines que ajustan modelos sobre corpus web.
- Analisis de extraccion de datos (data extraction): permite evaluar tecnicas de extraccion de texto memorizado y su tasa de exito en un modelo de 1B parametros.
- Docencia y experimentacion: por su tamano reducido (2,5 GB en safetensors) puede cargarse en una GPU de consumo para demostrar empiricamente el fenomeno de memorizacion en clase o en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB de pesos mas overhead de activaciones y cache KV, en torno a 3-4 GB en total.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,3-1,5 GB; en 4 bits, en torno a 0,8-1 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoria de casos sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 8 GB o mas, e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), llama.cpp/Ollama si se convierte a GGUF, y vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama-3.2-1b-owm-run1 | 1,23 B | 128 k (base); ajuste a 128 tokens | Investigacion sobre memorizacion | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-1B | 1,23 B | 128 k | Modelo base generalista | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,23 B | 128 k | Asistente conversacional | Llama 3.2 Community | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2 k | Modelo pequeno generalista | Apache 2.0 | Hugging Face |

La comparacion con Llama-3.2-1B-Instruct y TinyLlama es solo orientativa: este modelo no compite en tareas generales, sino que es un artefacto de investigacion cuyo rendimiento debe medirse en terminos de memorizacion, no de benchmarks estandar.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion, atencion al cliente ni generacion de codigo.
- Sesgos conocidos: hereda los sesgos del corpus OpenWebMath y del modelo base Llama 3.2; el dataset esta sesgado hacia contenido matematico en ingles.
- Riesgo de alucinacion: alto en tareas generales, ya que el ajuste fino sobre un dominio estrecho degrada capacidades generales del modelo base.
- Limitaciones de contexto: aunque el modelo base soporta 128.000 tokens, el ajuste fino se realizo con secuencias de 128 tokens, por lo que el comportamiento en contextos largos no esta garantizado.
- Limitaciones de idioma: el ajuste fino es en ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Restricciones de licencia: sujeto a la Llama 3.2 Community License y a la Acceptable Use Policy de Meta; el uso comercial esta permitido bajo esa licencia, pero debe cumplirse con sus condiciones de atribucion y uso aceptable.
- Caveat de produccion: el modelo esta optimizado implicitamente para memorizar secuencias, lo que supone un riesgo de privacidad si se reutilizara con datos sensibles; no debe desplegarse como generador general.
- No se documentan datos de evaluacion de calidad, seguridad ni sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/llama-3.2-1b-owm-run1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Paper: https://arxiv.org/abs/2611.38437
- Licencia Llama 3.2: https://huggingface.co/jaydeepb/llama-3.2-1b-owm-run1/blob/main/LICENSE.txt
- Politica de uso aceptable: https://huggingface.co/jaydeepb/llama-3.2-1b-owm-run1/blob/main/USE_POLICY.md
