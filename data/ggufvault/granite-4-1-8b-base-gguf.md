# ggufvault/granite-4.1-8b-base-GGUF

## Resumen

`granite-4.1-8b-base-GGUF` es la version cuantizada en formato GGUF del modelo base `ibm-granite/granite-4.1-8b-base`, publicada por el usuario `ggufvault`. Se trata de un modelo de generacion de texto de 8,38 mil millones de parametros con arquitectura `GraniteForCausalLM` y una ventana de contexto maxima de 131.072 tokens (128K), distribuido bajo licencia Apache 2.0.

El problema que resuelve esta publicacion concreta es el despliegue local del modelo original en entornos con recursos limitados: los pesos se han convertido a GGUF mediante `llama.cpp` con cuantizacion estatica K-Quant (`Q8_0` y `Q6_K` en este repositorio), lo que permite ejecutarlo con Ollama, llama.cpp, LM Studio, Jan o KoboldCpp sin necesidad de GPUs de datacenter. Es relevante para desarrolladores que quieren evaluar la familia Granite 4.1 en local, con pesos de 7,02 GB (Q6_K) y 8,91 GB (Q8_0).

Al tratarse de un modelo *base* (no instruido), su uso principal es la generacion de texto y el fine-tuning posterior, no el dialogo conversacional directo ni el seguimiento de instrucciones complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GraniteForCausalLM` (transformer causal, segun metadatos del repositorio) |
| Parametros totales | 8.380.551.168 (8,38B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | K-Quant estatica: Q8_0, Q6_K, Q5_K_M, Q4_K_M (se mencionan en la model card; en el repo se listan ficheros Q8_0 y Q6_K). I-Quant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado `ggufvault/granite-4.1-8b-base-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

Segun los metadatos disponibles, el modelo emplea la arquitectura `GraniteForCausalLM` con 8,38B de parametros y contexto de 128K tokens. No se proporciona informacion sobre el numero de capas, dimensiones de atencion, tipo de atencion (full, GQA, sliding window) ni sobre si incorpora componentes hibridos o MoE.

En cuanto al entrenamiento, esta publicacion no documenta el proceso del modelo base (tokens de entrenamiento, composicion del dataset, RLHF, DPO o cualquier tecnica de alineamiento), ya que es una conversion cuantizada. Lo unico documentado es el corpus de calibracion usado para la cuantizacion: `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus mixto busca preservar precision en conversacion multi-turno, function calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Base para fine-tuning: al ser un modelo *base*, no esta alineado para seguir instrucciones.
- Ventana de contexto de 128K tokens, adecuada para documentos largos.
- Compatibilidad declarada con tool calling mediante servidores OpenAI-compatibles (`--jinja` en llama.cpp), aunque al ser modelo base la calidad de seguimiento de herramientas dependera del prompt y del fine-tuning.
- Soporte de inferencia en CPU y GPU (CUDA, Metal, Vulkan, AVX2/AVX512) gracias al formato GGUF.
- Capacidades multilingues: no disponible.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Completar y generar texto en local para prototipos: usar el modelo base con llama.cpp u Ollama para tareas de continuacion de texto o generacion libre sin enviar datos a la nube, aprovechando la licencia Apache 2.0.
- Fine-tuning para dominio especifico: partir de los pesos GGUF o del modelo base original para adaptar el modelo a tareas de clasificacion, resumen o extraccion en un dominio concreto.
- Procesamiento de documentos largos: con 128K tokens de contexto, resumir o analizar contratos, informes o expedientes de hasta decenas de miles de palabras en una sola pasada si la VRAM lo permite.
- Generacion asistida de codigo en pipelines internos: usar el modelo en un servidor `llama-server` con API OpenAI-compatible para autocompletado o borradores de codigo, dado que el corpus de calibracion incluye codigo Python.
- Evaluacion comparativa de cuantizaciones: emplear las variantes Q8_0 y Q6_K para medir la perdida de calidad frente al BF16 en tareas internas antes de elegir un despliegue definitivo.
- Razonamiento matematico experimental: el corpus de calibracion incluye GSM8K, por lo que el modelo puede usarse para problemas aritmeticos de varios pasos en entornos de investigacion, siempre validando resultados.
- Despliegue en estaciones de trabajo sin internet: instalar el GGUF en LM Studio o Jan para asistentes tecnicos offline en portatiles o equipos con GPU de 8-12 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima segun el fichero:
  - Q8_0 (8,91 GB): aproximadamente 10,9 GB de RAM/VRAM.
  - Q6_K (7,02 GB): aproximadamente 8,5 GB de RAM/VRAM.
- Headroom recomendado: 1-2 GB adicionales para la cache KV, segun la propia guia del repositorio; a 128K de contexto la cache KV puede crecer de forma significativa y no se cuantifica en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el Q6_K encaja en GPUs consumer de 12 GB (por ejemplo, RTX 3060 12 GB o RTX 4070) con offload completo o parcial; el Q8_0 requiere al menos 12 GB y margen para la cache KV.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante conexion OpenAI-compatible.
- Latencia y throughput: no disponibles; dependen de la GPU, del cuantizado y del numero de capas descargadas a GPU (`-ngl`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ggufvault/granite-4.1-8b-base-GGUF` (este) | 8,38B | 128K | Apache 2.0 | GGUF | Cuantizado K-Quant; base, no instruido |
| `ibm-granite/granite-4.1-8b-base` | 8,38B | 128K | Apache 2.0 | safetensors (presumible) | Modelo original, sin cuantizar |
| `ggufvault/granite-4.1-8b-base-i1-GGUF` | 8,38B | 128K | Apache 2.0 | GGUF | Mismo modelo con I-Quant (IQ4_NL, IQ4_XS, IQ3_M...) |
| Otras alternativas de 7-9B (por ejemplo, Llama 3 o Qwen 2.5) | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada para comparar rendimiento |

No se dispone de datos de benchmarks que permitan comparar el rendimiento del modelo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un modelo *base*: no esta alineado para seguir instrucciones ni para conversacion directa; sera necesario hacer prompting cuidadoso o fine-tuning.
- Alucinaciones: siendo un modelo de 8,38B sin datos de evaluacion publicados en esta ficha, el riesgo de generar contenido plausible pero incorrecto es real; especialmente en matematicas y codigo conviene validar las salidas.
- Sesgos: no hay informacion sobre evaluaciones de sesgo o seguridad del modelo base.
- Idiomas: no se especifican idiomas soportados; no asumir buen rendimiento en castellano sin evaluacion previa.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo base original puede tener terminos adicionales (revisar `ibm-granite/granite-4.1-8b-base`).
- La cuantizacion introduce perdida de precision respecto al BF16; el repositorio no publica metricas que cuantifiquen esa perdida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad del cuantizado.
- El contexto de 128K puede no ser alcanzable en hardware consumer por el tamano de la cache KV; el ejemplo del autor usa `-c 16384` y `-c 32768` en los comandos de llama.cpp.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.1-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Repositorio I-Quant: https://huggingface.co/ggufvault/granite-4.1-8b-base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q8_0: https://huggingface.co/ggufvault/granite-4.1-8b-base-GGUF/resolve/main/granite-4.1-8b-base-Q8_0.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/granite-4.1-8b-base-GGUF/resolve/main/granite-4.1-8b-base-Q6_K.gguf
