# FINAL-Bench/Darwin-36B-Opus

## Resumen

Darwin-36B-Opus es un modelo de lenguaje de tipo mixture-of-experts (MoE) de 36.000 millones de parametros, con unos 3.000 millones activos por token, publicado por FINAL-Bench. No se trata de un modelo entrenado desde cero, sino del resultado de un cruce evolutivo (Darwin V7) entre dos modelos publicos: el modelo base Qwen3.6-35B-A3B y una variante del mismo destilada en razonamiento a partir de trazas de Claude 4.6 Opus. El objetivo declarado es preservar el comportamiento de cadena de pensamiento del padre destilado manteniendo la topologia de expertos del padre base.

El modelo esta orientado a razonamiento avanzado y declara un 88,4 % de acierto en GPQA Diamond, un benchmark de preguntas de nivel doctoral en ciencia. Incorpora modo de pensamiento con etiquetas think, una ventana de contexto de 262.144 tokens y soporte para nueve idiomas (ingles, chino, coreano, japones, aleman, frances, espanol, ruso y arabe). Se distribuye en formato BF16 con licencia Apache 2.0, lo que facilita su uso comercial.

Su relevancia actual radica en dos factores: por un lado, consigue cifras de razonamiento cientifico muy altas con un coste de inferencia reducido gracias a la activacion dispersa de solo 3B de parametros; por otro, el ecosistema del autor incluye variantes cuantizadas (POCKET, ColdWeight) que llevan el modelo a CPU, moviles y despliegues sin GPU, ampliando mucho el rango de hardware viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida; 256 expertos enrutados (Qwen3.6-35B-A3B) |
| Parametros totales | 34.660.610.688 (~34,7B; etiquetado comercial como 36B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | BF16 en el repo principal; variantes GGUF y MLX publicadas por el autor (POCKET, ColdWeight) |
| Idiomas soportados | en, zh, ko, ja, de, fr, es, ru, ar y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en variantes derivadas |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.6-35B-A3B: un transformer MoE con atencion hibrida y 256 expertos enrutados, del que se activan aproximadamente 3B de parametros por token. El modelo no se entrena desde cero; se genera mediante el motor de cruce evolutivo Darwin V7, que recombina los pesos de dos padres publicos: el modelo base Qwen3.6-35B-A3B y la variante hesamation/Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled, destilada en razonamiento a partir de trazas de Claude 4.6 Opus.

El proceso Darwin V7 busca conservar la topologia de expertos del padre base mientras transfiere el comportamiento de cadena de pensamiento del padre destilado. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO; el autor describe el resultado como un descendiente que hereda el razonamiento destilado sin reentrenamiento completo. Como innovaciones destacables, el modelo soporta modo de pensamiento explicito (etiquetas think) y el ecosistema del autor propone la variante ColdWeight, que inyecta conocimiento factual desde un almacen externo editable en tiempo de inferencia en lugar de fijarlo en los pesos.

## Capacidades

- Generacion de texto y razonamiento avanzado, con modo de pensamiento explicito mediante etiquetas think.
- Razonamiento cientifico de nivel doctoral: el autor declara 88,4 % en GPQA Diamond.
- Cadena de pensamiento (chain-of-thought) heredada de la destilacion del padre de razonamiento.
- Capacidades multilingues en ingles, chino, coreano, japones, aleman, frances, espanol, ruso y arabe.
- Conversacion multi-turno con contexto largo de hasta 262K tokens.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades de vision o audio: no disponibles; el pipeline declarado es unicamente text-generation.
- Variante ColdWeight con conocimiento factual inyectable en inferencia desde un almacen externo editable.

## Casos de uso

- Razonamiento cientifico y tecnico asistido: el modelo puede resolver preguntas de nivel doctoral en fisica, quimica y biologia, adecuado por su alto rendimiento declarado en GPQA Diamond (88,4 %) y su modo de pensamiento.
- Analisis de documentacion tecnica extensa: con 262K tokens de contexto puede procesar manuales, papers o bases de codigo completas en una sola pasada sin trocear, manteniendo coherencia entre secciones.
- Tutoria y explicacion de conceptos complejos: el modo de pensamiento permite generar explicaciones paso a paso utiles en entornos educativos o de formacion interna.
- Atencion al cliente multilingue: cubre nueve idiomas y conversaciones multi-turno con contexto largo, lo que permite gestionar historiales extensos de cliente sin perder informacion previa.
- Despliegue en entornos sin GPU o en movil: las variantes POCKET (GGUF y MLX) permiten ejecutar el modelo en iPhone y en CPU con llama.cpp estandar, util para prototipos, demos y aplicaciones de campo.
- Sistemas de QA factual con conocimiento actualizable: la variante ColdWeight inyecta hechos desde un almacen externo editable en inferencia, lo que sirve para dominios donde los datos cambian con frecuencia (normativa, catalogos, precios) sin reentrenar.
- Generacion de codigo y resumen tecnico: aunque no se declaran benchmarks de codigo, el modelo base Qwen3.6 esta orientado a tareas de programacion; conviene validar el rendimiento real en este dominio antes de usarlo en produccion.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Darwin-36B-Opus | Referencia |
|---|---|---|---|
| GPQA Diamond | Accuracy | 88,4 | Darwin-27B-Opus: 86,9 (hermano de la misma familia) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar para este modelo.

## Requisitos de hardware

- Inferencia en BF16: los ~34,7B de parametros requieren aproximadamente 70 GB de VRAM, por lo que no cabe en GPUs de consumo de 24 GB.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2 x RTX 4090 de 24 GB no bastan en BF16; seria necesario cuantizar).
- Cuantizacion para GPU de consumo: en formatos de 4 bits el modelo puede caber en una RTX 4090 (24 GB) o similar, dado que solo se activan ~3B de parametros por token.
- CPU y movil: las variantes POCKET (GGUF y MLX) permiten ejecucion en iPhone y en CPU sin GPU con llama.cpp estandar; el autor publica un build de un solo archivo GGUF de 37,9 GB para la variante Darwin-35B-ZTC-ColdWeight.
- Opciones de despliegue: transformers, llama.cpp, Ollama (via GGUF), MLX y endpoints compatibles; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-36B-Opus | ~34,7B totales / ~3B activos | 262K | 88,4 (declarado) | Apache 2.0 | Hugging Face |
| Darwin-27B-Opus | no disponible | no disponible | 86,9 (declarado) | no disponible | Hugging Face |
| Qwen3.6-35B-A3B (padre base) | ~35B totales / ~3B activos | 262K | no disponible | Apache 2.0 | Hugging Face |
| hesamation/Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled (padre de razonamiento) | ~35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos de la propia familia Darwin y a sus padres, ya que la informacion disponible no incluye resultados de benchmarks de modelos de terceros equiparables.

## Limitaciones y advertencias

- El resultado de 88,4 % en GPQA Diamond esta declarado por el autor y no ha sido verificado de forma independiente; conviene tratarlo con cautela.
- Al ser un cruce evolutivo de pesos y no un entrenamiento desde cero, pueden aparecer artefactos de fusion (degeneracion, inconsistencias en el tokenizador o en el chat template) que requieren evaluacion propia antes de produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; el modelo hereda los sesgos de sus padres (Qwen3.6 y la destilacion de Claude 4.6 Opus).
- Riesgo de alucinacion: al ser un modelo generativo sin mecanismo de verificacion integrado, puede producir respuestas plausibles pero incorrectas, especialmente en dominios factuales.
- El soporte de tool calling y de agentes no esta confirmado en la informacion disponible; verificar antes de disenar pipelines que dependan de ello.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos padres y de los datos de destilacion (trazas de Claude 4.6 Opus) por posibles restricciones adicionales.
- El contexto de 262K tokens implica un coste de memoria KV elevado; en despliegues con cuantizacion agresiva puede degradarse la calidad en contextos muy largos.
- No hay datos publicados de latencia ni throughput, por lo que el dimensionamiento de produccion debe hacerse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Padre base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Padre de razonamiento (destilado de Claude 4.6 Opus): https://huggingface.co/hesamation/Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled
- Hermano Darwin-27B-Opus: https://huggingface.co/FINAL-Bench/Darwin-27B-Opus
- Hermano Darwin-9B-Opus: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Hermano Darwin-31B-Opus: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Modelo Darwin-4B-Genesis: https://huggingface.co/FINAL-Bench/Darwin-4B-Genesis
- Variante Darwin-35B-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ColdWeight
- Variante Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Build POCKET de un solo archivo GGUF: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- POCKET-35B GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-EN GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- POCKET-KR MLX (iPhone): https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- Demo en CPU (Space): https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Coleccion familia Darwin: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Coleccion POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- Paper de referencia (arXiv): https://arxiv.org/abs/2605.14386
