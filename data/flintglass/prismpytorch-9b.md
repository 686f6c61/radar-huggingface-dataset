# flintglass/PrismPyTorch-9B

## Resumen

PrismPyTorch-9B es un adaptador LoRA PEFT especializado en sistemas de aprendizaje profundo con PyTorch 2.x, desarrollado por el usuario flintglass (denominado «Wave 60») sobre el modelo base Qwen/Qwen3.5-9B. El adaptador se entrenó sobre el corpus sintético flintglass/PrismPyTorch-Hard-Corpus y está orientado a la resolución de problemas de implementación de módulos y algoritmos tensoriales en PyTorch puro, con verificación ejecutiva.

Su rasgo diferencial es que las soluciones se validan mediante ejecución real en CPU con comprobaciones de forward y backward de autograd: formas exactas de tensores, preservación de dtype/device, estabilidad numérica, comparación con torch.allclose frente a referencias ingenuas y gradientes finitos sin NaN, tanto en suites visibles como en conjuntos ocultos adversariales. El adaptador eleva la tasa de aprobación All-PyTorch Pass@1 del 11,40 % al 31,00 % respecto al modelo base idéntico, reduciendo además la longitud media de salida en un 31,8 %.

Es relevante porque demuestra una estrategia de ajuste compacto (el repositorio ocupa 0,2 GB, frente a los múltiples GB de un modelo completo) que mejora sustancialmente una capacidad técnica concreta bajo licencia Apache-2.0 íntegra y con pruebas verificables de ejecución, además de ofrecer una variante GGUF independiente para llama.cpp y Ollama. La información disponible no detalla la arquitectura interna del modelo base ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer denso (modelo base Qwen/Qwen3.5-9B); detalles internos de la arquitectura base no disponibles |
| Parametros totales | 9B en el modelo base (el adaptador LoRA no declara su número de parámetros) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M en la variante independiente PrismPyTorch-9B-GGUF (5,29 GB); otros tipos no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors, librería PEFT); GGUF en la variante independiente |

## Arquitectura y entrenamiento

PrismPyTorch-9B es un adaptador LoRA (PEFT, librería peft, formato safetensors) montado sobre Qwen/Qwen3.5-9B, un modelo denso de 9.000 millones de parámetros. El repositorio almacena únicamente el adaptador y pesa 0,2 GB, lo que permite distribuir el ajuste sin replicar los pesos completos. No se documenta la configuración del LoRA (rango, módulos objetivo, alpha) ni el esquema de entrenamiento salvo la selección estricta del checkpoint por validación (best_epoch=1).

El entrenamiento se realizó exclusivamente sobre flintglass/PrismPyTorch-Hard-Corpus, un corpus sintético generado con google/gemma-4-26b-a4b-it y verificado con arneses de PyTorch 2.x en CPU (forward y backward de autograd). El corpus es íntegramente autónomo: módulos PyTorch en memoria y algoritmos tensoriales, sin extensiones C++ personalizadas para CUDA o Triton ni E/S de disco. No se menciona el uso de RLHF o DPO. La innovación técnica central es la verificación ejecutiva de cada solución candidata durante la construcción del corpus y su evaluación, incluyendo conjuntos de prueba ocultos adversariales que penalizan soluciones memorizadas o incompletas.

## Capacidades

- Generación de código PyTorch 2.x para módulos de aprendizaje profundo: implementación de capas, bloques y algoritmos tensoriales en memoria.
- Razonamiento numérico y verificación de formas de tensor, dtypes, devices y estabilidad numérica (gradientes finitos, ausencia de NaN).
- Resolución de problemas con múltiples pruebas ocultas adversariales, orientada a soluciones completas y correctas más que a respuestas superficiales.
- Reducción de la verbosidad en las respuestas (de 1268,3 a 864,8 tokens medios en la evaluación del autor).
- Conserva las capacidades heredadas del modelo base Qwen/Qwen3.5-9B, si bien la información disponible no las detalla.
- Soporte de tool calling, function calling y flujos de agentes: no disponible en la información proporcionada.
- Capacidades multilingües y modo de razonamiento con etiquetas think: no disponibles.

## Casos de uso

- Generación asistida de módulos PyTorch para investigación: dado un enunciado con especificaciones de forma y dtype, el adaptador produce implementaciones completas de capas y bloques que el investigador puede ejecutar y validar con sus propios tests, aprovechando la especialización en autograd y estabilidad numérica.
- Revisión y corrección de implementaciones tensoriales: el modelo puede reescribir funciones de referencia ingenuas para hacerlas vectorizadas y numéricamente estables, un patrón similar al de las comprobaciones torch.allclose descritas en la model card.
- Aumento de datos y generación de ejercicios para formación: producir problemas de PyTorch con soluciones ejecutables y casos de prueba, útil para construir bancos de entrenamiento o materiales docentes.
- Integración en pipelines de evaluación automática: combinando el adaptador con arneses de ejecución en CPU, se puede evaluar su propia salida y filtrar soluciones que no pasen forward y backward antes de incorporarlas a un repositorio.
- Prototipado de algoritmos de autograd: experimentar con variantes de capas o funciones de pérdida donde la condición crítica es la corrección de los gradientes y la preservación de device, tareas directamente cubiertas por el corpus de entrenamiento.
- Desarrollo en entornos sin GPU: al entrenarse y verificarse con ejecución en CPU, el adaptador encaja en flujos de trabajo locales modestos, usando la variante GGUF Q4_K_M con llama.cpp u Ollama.
- Despliegue de asistencia técnica especializada dentro de un IDE o cuaderno: mediante la variante GGUF y un servidor local, se ofrece un asistente de código PyTorch con reducción de longitud de salida frente al modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. La evaluación tiene n=500 y comparación contra el modelo base idéntico; los nombres de los modelos comparados son los indicados en la información disponible.

| Modelo | All-PyTorch Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 59,40 % | 98,0 % | 81,4 % | 59,4 % | 1181,4 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 53,00 % | 99,0 % | 79,0 % | 53,0 % | 1046,8 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 39,80 % | 59,4 % | 51,8 % | 39,8 % | 1784,3 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 39,20 % | 76,2 % | 58,8 % | 39,2 % | 1436,8 |
| flintglass/PrismPyTorch-9B (9B denso) | 31,00 % | 73,2 % | 45,8 % | 31,0 % | 864,8 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 29,80 % | 67,2 % | 46,6 % | 29,8 % | 1530,1 |
| Base idéntico (Qwen/Qwen3.5-9B) | 11,40 % | 55,6 % | 20,6 % | 11,4 % | 1268,3 |

Mejora del adaptador frente al modelo base idéntico: +19,60 puntos en All-PyTorch Pass@1, tasa visible de 20,6 % a 45,8 %, tasa oculta de 11,4 % a 31,0 % y reducción del 31,8 % en tokens medios de salida. No hay datos publicados de MMLU, HumanEval, GSM8K ni de benchmarks de propósito general.

## Requisitos de hardware

- El adaptador PEFT no incluye los pesos del modelo base: para usarlo es necesario cargar Qwen/Qwen3.5-9B (aproximadamente 18 GB en fp16 en memoria de GPU) más el adaptador de 0,2 GB.
- VRAM estimada para la variante GGUF Q4_K_M (5,29 GB de fichero): aproximadamente 6-7 GB en ejecución, según la longitud de contexto y el tamaño del lote.
- En fp16/bf16 el modelo base de 9B requiere alrededor de 18 GB de VRAM, lo que exige GPU como A100 40/80 GB, H100, A6000 o dos GPU de 12 GB, o cuantización para reducir el requisito.
- En GPU de consumo: la variante Q4_K_M Q4_K_M encaja en tarjetas de 8 GB como RTX 3060/4060 y en cualquier GPU con 12 GB o más (RTX 4070/4080/4090) con margen para contexto adicional.
- Opciones de despliegue: llama.cpp y Ollama con la variante GGUF; vLLM, TGI, Text Generation Inference o transformers junto con PEFT para el adaptador sobre el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Enfoque | All-PyTorch Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPyTorch-9B | 9B (adaptador LoRA, base 9B) | Especialista en PyTorch 2.x con verificación ejecutiva | 31,00 % | Apache-2.0 | Hugging Face: adaptador PEFT y GGUF Q4_K_M |
| Qwen/Qwen3.5-9B | 9B | Base de propósito general | 11,40 % | No disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales, 3B activos (MoE) | Base grande con mezcla de expertos | 29,80 % | No disponible | Hugging Face (según la model card) |
| GPT-OSS-120B | 120B | Grande de propósito general | 39,80 % | No disponible | Según la model card |

Frente a su propio modelo base, PrismPyTorch-9B casi triplica la tasa de aprobación en el mismo banco de pruebas y lo supera además de modelos de mayor tamaño como Qwen3.6-35B-A3B en el benchmark específico del autor, aunque queda por detrás de GPT-OSS-120B, DeepSeek-V3.2 y Gemma-4-31B-IT. La principal ventaja práctica es la relación tamaño-rendimiento y la licencia Apache-2.0 completa.

## Limitaciones y advertencias

- El banco de pruebas es propio del autor, sintético y de dominio estrecho; las cifras comparativas no son directamente extrapolables a benchmarks estándar ni a tareas de programación general.
- El corpus excluye extensiones CUDA o Triton personalizadas y operaciones de E/S de disco: la especialización cubre módulos PyTorch memorísticos y algoritmos tensoriales, no optimización de kernels ni ingeniería de extremo a extremo.
- Los datos de idiomas y de longitud de contexto no están disponibles, por lo que no se puede garantizar comportamiento multilingüe ni consultas de contexto largo.
- Riesgo de alucinación en entornos de producción si no se acompaña de ejecución real: las soluciones deben validarse con tests propios de forward y backward antes de su uso.
- No se documentan sesgos conocidos; al tratarse de un corpus sintético generado por un modelo concreto, cabe la posibilidad de sesgos heredados no analizados en la model card.
- La licencia del adaptador es Apache-2.0, pero no se detalla la de los datos ni la de Qwen/Qwen3.5-9B en la información proporcionada; conviene verificar la licencia del modelo base antes de un uso comercial.
- El adaptador no es autónomo: sin los pesos del modelo base no se puede ejecutar, y la disponibilidad de la variante GGUF Q4_K_M está referenciada solo en la model card.
- Repositorio nuevo y sin señales de comunidad (0 descargas, 0 likes en el momento de la consulta): poca validación independiente.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismPyTorch-9B
- Variante GGUF Q4_K_M: https://huggingface.co/flintglass/PrismPyTorch-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPyTorch-Hard-Corpus
- Perfil del autor: https://huggingface.co/flintglass
