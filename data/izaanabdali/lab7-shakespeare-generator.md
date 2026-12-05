# izaanabdali/lab7-shakespeare-generator

## Resumen

lab7-shakespeare-generator es un ajuste fino (fine-tuning) del modelo SmolLM2-135M de HuggingFaceTB, publicado por el usuario izaanabdali bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de pequeno tamano (134.515.008 parametros) entrenado para producir texto con estilo de Shakespeare, presumiblemente a partir de un corpus de obras del dramaturgo ingles, aunque la model card no documenta el dataset utilizado. El modelo se genero automaticamente con la libreria Trainer de Hugging Face y conserva la arquitectura original de SmolLM2.

El modelo es relevante principalmente como ejemplo didactico de fine-tuning de un LLM pequeno (probablemente un ejercicio de laboratorio, a juzgar por el prefijo "lab7" en el nombre) y como caso de estudio de las limitaciones de los ajustes finos con datos no documentados. Con solo 135M de parametros, es adecuado para experimentacion en hardware de consumo, pero no para tareas de produccion que requieran razonamiento complejo o conocimiento factual.

La informacion disponible es muy escasa: la model card esta generada automaticamente, no declara idiomas soportados, no incluye benchmarks y el dataset de entrenamiento figura como "unknown". El unico dato cuantitativo de rendimiento es la perdida de validacion final (3.2402), que sugiere un ajuste moderado sin senales claras de sobreajuste severo pero tambien sin garantias de calidad generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM2-135M; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de SmolLM2-135M, un transformer decoder-only de la familia SmolLM2 de Hugging Face. No se introduce ninguna modificacion arquitectonica respecto al modelo base: se conservan las capas de atencion y el tokenizador originales. El entrenamiento se realizo con la libreria Transformers 5.14.1 y PyTorch 2.9.1+cu128, usando el Trainer de Hugging Face con optimizador AdamW fused, learning rate de 5e-4, scheduler coseno con 50 pasos de warmup, batch size de 8 y 2 epocas completas (728 pasos totales). La perdida de entrenamiento descendio de 3.3220 a 2.4518, mientras que la de validacion se estabilizo en torno a 3.24 desde el paso 500, lo que sugiere que el modelo dejo de mejorar en validacion en la segunda mitad del entrenamiento.

No se documenta el dataset de entrenamiento (la model card indica "unknown dataset"), ni el numero de tokens, ni si hubo RLHF, DPO o cualquier etapa de alineacion. Tampoco se especifica si se aplicaron tecnicas de decodificacion especulativa, atencion lineal u otras innovaciones. Dado el nombre del modelo, es plausible que el corpus sea texto de Shakespeare, pero esto no se confirma en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva basica, condicionada por el estilo del corpus de ajuste (presumiblemente Shakespeare).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no declaradas; el modelo base SmolLM2 esta entrenado principalmente en ingles, pero el ajuste fino puede haber reducido aun mas la diversidad linguistica.
- No se documentan capacidades especiales como modo thinking, vision o audio.
- Razonamiento, codigo y matematicas: no evaluados y probablemente muy limitados dado el tamano (135M) y el ajuste especifico de estilo.

## Casos de uso

- Generacion de texto con estilo isabelino para talleres literarios o ejercicios creativos: el modelo puede producir parrafos con vocabulario y sintaxis aproximados a Shakespeare, util como generador de borradores o disparador creativo.
- Demostracion didactica de fine-tuning: sirve como ejemplo en cursos o tutoriales sobre como ajustar un LLM pequeno con el Trainer de Hugging Face, mostrando curvas de perdida y resultados.
- Pruebas de pipelines de inferencia con modelos pequenos: util para validar integraciones con vLLM, TGI o llama.cpp en entornos de desarrollo antes de escalar a modelos mayores.
- Generacion de dialogos ficticios para prototipos de videojuegos o narrativa interactiva de bajo coste computacional, aceptando la limitada coherencia del modelo.
- Experimentacion con decodificacion y prompts: permite comparar estrategias de sampling (temperatura, top-p) en un modelo ligero que cabe en cualquier GPU de consumo.
- Baseline para investigacion sobre estilos literarios: punto de partida para comparar fine-tunings con distintos corpus o hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara un `model-index` sin resultados (`results: []`). El unico dato de rendimiento es la perdida de validacion final de 3.2402, que no es comparable directamente con metricas estandar como MMLU o HumanEval.

| Metrica | Valor |
|---|---|
| Perdida de validacion final | 3.2402 |
| Perdida de entrenamiento final | 2.4518 |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | no disponibles |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,3 GB para los pesos (135M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2 GB o mas.
- En cuantizacion de 8 bits: alrededor de 0,15 GB; en 4 bits: alrededor de 0,08 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso CPUs para inferencia en llama.cpp.
- Cabe holgadamente en GPU de consumo, incluidas las integradas con suficiente memoria compartida para modelos tan pequenos.
- Opciones de despliegue: transformers (PyTorch), text-generation-inference (el tag `text-generation-inference` esta presente), llama.cpp/Ollama si se convierte a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput: no disponibles; por el tamano, se espera latencia de milisegundos por token en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lab7-shakespeare-generator | 134,5M | no disponible | Apache 2.0 | Hugging Face (83 descargas) | Fine-tuning de estilo, sin benchmarks |
| HuggingFaceTB/SmolLM2-135M | 135M | 8.192 tokens (segun model card del base) | Apache 2.0 | Hugging Face | Modelo base, entrenado en ingles, con benchmarks publicados |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | Hugging Face | Mayor capacidad general, mas coste |
| GPT-2 small | 124M | 1.024 tokens | MIT | Hugging Face | Referencia clasica de generacion de texto |

La comparativa con modelos de la misma categoria (LLM de menos de 200M) muestra que el modelo base SmolLM2-135M es la alternativa natural; el ajuste fino anade estilo pero no capacidades nuevas, y carece de la documentacion y los benchmarks del base.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce la composicion, el tamano y la procedencia de los datos, lo que impide evaluar sesgos y riesgos de contaminacion.
- Riesgo elevado de alucinacion y de generar texto incoherente o repetitivo, especialmente fuera del dominio estilistico del ajuste.
- Capacidad de razonamiento, codigo y matematicas muy limitada por el tamano (135M) y por el ajuste especifico de estilo.
- Idiomas soportados no declarados; probablemente el modelo solo funcione razonablemente en ingles y de forma degradada en castellano.
- Contexto maximo no confirmado en la model card; se hereda del base pero no se garantiza su comportamiento tras el fine-tuning.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de calidad ni soporte; el modelo parece ser un ejercicio academico sin validacion externa.
- La model card esta generada automaticamente y contiene secciones "More information needed", lo que indica falta de documentacion sobre usos previstos y limitaciones.
- Sin benchmarks publicados: no hay evidencia objetiva de que supere al modelo base en ninguna tarea estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/izaanabdali/lab7-shakespeare-generator
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Repositorio de SmolLM2 (Hugging Face): https://github.com/huggingface/smollm
- Documentacion de Transformers Trainer: https://huggingface.co/docs/transformers/main_classes/trainer
