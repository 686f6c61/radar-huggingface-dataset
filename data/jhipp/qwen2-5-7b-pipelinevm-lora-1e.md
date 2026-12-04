# jhipp/Qwen2.5-7B-PipelineVM-LoRA-1E

## Resumen

Qwen2.5-7B-PipelineVM-LoRA-1E es una colección de seis adaptadores LoRA (entrenados con QLoRA) sobre el modelo base Qwen/Qwen2.5-7B-Instruct, publicados por el usuario jhipp con fines de investigación en síntesis de programas. Cada adaptador se ha entrenado durante una única época sobre 1.441 peticiones sintéticas relacionadas con listas de enteros, y su tarea es generar un programa tipado para una Pipeline VM, una descripción en inglés controlado o declinar explícitamente la petición. No es un modelo de propósito general ni un modelo de código generalista: es un artefacto de investigación muy acotado a un dominio y a un formato de salida concretos.

El interés del artefacto es metodológico: ilustra cómo un adaptador pequeño (el repositorio ocupa 0,2 GB) puede especializarse en un lenguaje intermedio y en un contrato de formato estricto, y documenta con transparencia sus resultados limitados. El autor reporta que las semillas tipadas resolvieron entre 47 y 49 de 176 peticiones resolubles del benchmark, mientras que las semillas en inglés resolvieron entre 68 y 91; en 16 historias resolubles escritas de forma independiente, la mejor semilla solo resolvió 4. El propio autor concluye que la mejora en el benchmark no demuestra transferencia amplia.

La relevancia actual es, por tanto, la de un caso de estudio sobre evaluación honesta y sobre los límites de los adaptadores LoRA en tareas de síntesis de programas con contratos formales, más que la de un modelo desplegable en producción. El modelo base aporta la arquitectura y el conocimiento lingüístico; el adaptador solo añade la especialización en el formato Pipeline VM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptadores LoRA/QLoRA |
| Parametros totales | 7,6 mil millones (modelo base Qwen2.5-7B-Instruct); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | QLoRA en entrenamiento; el adaptador se distribuye en safetensors; cuantizaciones del modelo fusionado no disponibles |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7,6 mil millones de parámetros con atención de causalidad estándar, RoPE y ventana de contexto de 32.768 tokens. El entrenamiento se realizó con QLoRA, es decir, cuantización de 4 bits del modelo base congelado y adaptadores de bajo rango entrenables, durante una sola época sobre 1.441 peticiones sintéticas acerca de listas de enteros. El conjunto de datos es totalmente sintético y el dominio está restringido a operaciones sobre listas (filtrado, suma, transformaciones) expresadas en un lenguaje intermedio tipado denominado Pipeline VM.

La innovación no está en la arquitectura sino en el contrato de salida: el modelo debe producir un programa de dos líneas en la Pipeline VM (por ejemplo, `F GT 8` seguido de `SUM` para "Keep numbers above 8 and then sum them"), una descripción en inglés controlado o una declinación explícita. El repositorio incluye un script `contract.py` que valida el formato de la salida, pero el propio autor advierte que el comprobador solo verifica el formato: no ejecuta los programas ni determina si responden a la petición. No se documentan fases de RLHF ni DPO específicas para el adaptador; el alineamiento por instrucciones procede del modelo base.

## Capacidades

- Generación de programas en el lenguaje intermedio tipado Pipeline VM para operaciones sobre listas de enteros.
- Generación de descripciones equivalentes en inglés controlado (plan en lenguaje natural restringido).
- Declinación explícita cuando la petición no encaja en el dominio o el formato.
- Cumplimiento de un contrato de formato estricto de dos líneas para las salidas tipadas.
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct: generación de texto, razonamiento, código y matemáticas a nivel general, aunque el adaptador no está entrenado para ellas.
- Soporte multilingüe limitado: la model card declara únicamente inglés.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en el adaptador.

## Casos de uso

- Investigación en síntesis de programas: usar el adaptador como línea base reproducible para estudiar la transferencia de LoRA a lenguajes intermedios tipados y comparar variantes de semilla.
- Evaluación de contratos de formato: emplear el script `contract.py` y las salidas del modelo para medir la tasa de cumplimiento sintáctico en pipelines de validación automática.
- Generación de planes en inglés controlado: aprovechar las semillas en inglés (68-91 de 176 resueltas) para producir descripciones paso a paso de operaciones sobre listas en entornos de demostración.
- Docencia y divulgación: ilustrar con un caso real y documentado los límites de los adaptadores LoRA y la diferencia entre resolver un benchmark y generalizar a historias nuevas.
- Prototipado de asistentes de dominio restringido: integrar el adaptador en un flujo donde un verificador externo ejecute los programas generados y descarte las salidas inválidas antes de mostrarlas.
- Estudio de declinación controlada: analizar el comportamiento del modelo al rechazar peticiones fuera de dominio como mecanismo de seguridad en sistemas acotados.

## Benchmarks y rendimiento

| Evaluacion | Semillas tipadas | Semillas en ingles |
|---|---|---|
| Benchmark interno (176 peticiones resolubles) | 47-49 resueltas | 68-91 resueltas |
| 16 historias resolubles escritas de forma independiente (mejor semilla) | 4 resueltas | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte explícitamente que la mejora en el benchmark interno no demuestra transferencia amplia, y que la prueba de humo en CUDA (NVIDIA L4, semilla tipada 21) valida un único prompt y un único adaptador, no la precisión del benchmark.

## Requisitos de hardware

- VRAM estimada: el adaptador en safetensors ocupa 0,2 GB; el modelo base Qwen2.5-7B-Instruct en FP16 requiere aproximadamente 15-16 GB de VRAM, y en cuantización de 4 bits (GGUF/AWQ/GPTQ) alrededor de 5-6 GB.
- GPU recomendadas: NVIDIA L4 (usada por el autor en la prueba de humo), A100, H100 para inferencia en FP16; RTX 4090 (24 GB) suficiente para FP16 con margen.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantización de 4 bits.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador, vLLM y TGI para servir el modelo fusionado, llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-PipelineVM-LoRA-1E | 7,6 B (base) + adaptador | 32.768 | Síntesis de programas Pipeline VM (investigación) | MIT | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Instrucciones generales, código, matemáticas | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 | Generación de código generalista | Apache 2.0 | Hugging Face |

La comparación con modelos de código generalistas no es directa: el adaptador está restringido a un lenguaje intermedio propio y a un dominio de listas de enteros, mientras que los modelos Coder cubren lenguajes de programación convencionales. No se dispone de comparativas de rendimiento publicadas entre este adaptador y alternativas de la misma categoría.

## Limitaciones y advertencias

- Dominio muy restringido: solo peticiones sobre listas de enteros y solo en el lenguaje Pipeline VM o en inglés controlado.
- No es un modelo de código generalista; el autor lo declara explícitamente.
- Transferencia limitada: la mejor semilla resolvió solo 4 de 16 historias independientes, lo que indica escasa generalización fuera del conjunto sintético.
- El comprobador `contract.py` valida únicamente el formato; no ejecuta ni verifica la corrección semántica de los programas.
- Riesgo de alucinación y de salidas sintácticamente válidas pero semánticamente incorrectas.
- Idioma declarado: solo inglés; el rendimiento en castellano no está evaluado.
- Sesgos del modelo base Qwen2.5-7B-Instruct no documentados en esta ficha.
- Licencia MIT para el adaptador, pero conviene revisar la licencia del modelo base (Apache 2.0) y la licencia de los datos sintéticos de entrenamiento antes de un uso comercial.
- Sin descargas ni likes en el momento de la consulta: no hay validación comunitaria independiente.
- Uso en producción desaconsejado sin un verificador externo que ejecute y valide los programas generados.

## Enlaces

- Hugging Face: https://huggingface.co/jhipp/Qwen2.5-7B-PipelineVM-LoRA-1E
- Guía con ejemplos de carga, prompts y resultados por semilla: https://huggingface.co/jhipp/Qwen2.5-7B-PipelineVM-LoRA-1E/blob/main/GUIDE.md
- Licencia del modelo base: https://huggingface.co/jhipp/Qwen2.5-7B-PipelineVM-LoRA-1E/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
