# ggufvault/cellgemma-e4b-i1-GGUF

## Resumen

cellgemma-e4b-i1-GGUF es una cuantizacion en formato GGUF del modelo google/cellgemma-e4b, una variante de la familia Gemma 4 orientada a biologia computacional, transcriptomica de celula unica y prediccion de perturbaciones de expresion genica. La publica el usuario ggufvault, que distribuye las versiones cuantizadas con el metodo i1 (iMatrix), pensadas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base procede de Google y hereda la linea de google/gemma-4-E4B-it.

El modelo tiene 7.730.531.626 parametros totales (7,73B) y una ventana de contexto de 131.072 tokens (128K), con arquitectura Gemma4ForCausalLM y tipo de modelo gemma4_text. Su interes actual es que permite desplegar en local un modelo de dominio cientifico de 7,7B con contexto muy largo, util para analizar matrices de expresion genica y contextos transcriptomicos extensos sin depender de APIs externas.

Esta ficha describe la version cuantizada i1-GGUF, no los pesos originales en safetensors. La licencia declarada es apache-2.0 y el repositorio ocupa 18,3 GB, con 8.040 descargas y 1 like en el momento de redactar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (gemma4_text, transformer causal) |
| Parametros totales | 7.730.531.626 (~7,73B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i1-GGUF); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (calibrado con imatrix); modelo base en safetensors en google/cellgemma-e4b |
| Modelo base | google/cellgemma-e4b |
| Linaje ascendente | google/gemma-4-E4B-it |
| Plantilla de chat | Gemma 4 Turn Format (jinja), con soporte --jinja |
| Tokens de parada / EOS | `<turn|>`, `<eos>` |
| Parametros de generacion por defecto | temperature=1.0, top_p=0.95, top_k=64 |
| Perfil de cuantizacion | Proteccion de tensores de salida y embeddings con Q8_0 (sota_protect) |
| Tamano del repositorio | 18,3 GB |

## Arquitectura y entrenamiento

La arquitectura es Gemma4ForCausalLM, un modelo causal de tipo gemma4_text heredado directamente de google/gemma-4-E4B-it y adaptado por Google para tareas de biologia de celula unica. Los pesos cuantizados conservan la plantilla de chat oficial de Gemma 4 (formato de turnos Gemma 4 Turn Format, de 18.566 caracteres, con soporte de tool calling y contenido de razonamiento en el orden correcto de turnos). La cuantizacion aplica el metodo i1 (iMatrix) de llama.cpp con cuantizaciones no lineales compactas IQ*, y protege los tensores de salida y de embeddings con Q8_0 para reducir la degradacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento, ni sobre el uso de RLHF, DPO o procesos de ajuste por preferencias en el modelo base. La informacion disponible solo describe el corpus de calibracion usado para la cuantizacion: el perfil bartowski_v6, un mix hibrido GGUFVault v6 con chat, herramientas, codigo y cadena de pensamiento; la composicion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). No se documentan innovaciones tecnicas propias del cuantizador mas alla de la proteccion selectiva de tensores.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados de la familia Gemma 4 E4B-it.
- Tareas de biologia computacional declaradas en las etiquetas del repositorio: analisis de celula unica (single-cell), transcriptomica, prediccion de perturbaciones y expresion genica.
- Contexto largo de 131.072 tokens, adecuado para secuencias genomicas extensas y matrices de expresion anotadas.
- Soporte de tool calling y function calling, reflejado en la plantilla de chat vectorizada y en el corpus de calibracion con herramientas.
- Soporte de conversaciones multi-turno con sistema, usuario y modelo mediante el formato de turnos Gemma 4.
- Capacidades de codigo, presentes en el corpus de calibracion (instrucciones de Python).
- Cadena de pensamiento (CoT) en el formato de chat, gestionada via la plantilla Jinja.
- Generacion con parametros recomendados temperature=1.0, top_p=0.95, top_k=64.
- Capacidades multilingues: no disponible (no constan idiomas declarados).
- Vision, audio y otras modalidades: no disponible.

## Casos de uso

- Analisis transcriptomico con contexto largo: el modelo puede recibir metadatos de miles de genes junto con anotaciones de tipo celular y asistir en la interpretacion, aprovechando la ventana de 131.072 tokens y su adaptacion a transcriptomica.
- Prediccion e interpretacion de perturbaciones geneticas: se le puede plantear un gen o compuesto candidato y un perfil de expresion de referencia para obtener hipotesis sobre cambios de expresion, dentro de un flujo de investigacion que valide despues con datos.
- Asistente de laboratorio en biologa experimental: integrado en un chatbot en local con Ollama o LM Studio, responde sobre protocolos, metadatos y resultados preliminares sin enviar datos sensibles fuera del centro.
- Extraccion estructurada con tool calling: dada una ficha de experimento o un archivo de anotacion, el modelo puede invocar funciones para consultar genes, recuperar anotaciones de una base local o registrar resultados en un sistema interno.
- Generacion y depuracion de scripts en Python para pipelines de analisis de celula unica, apoyandose en su entrenamiento con instrucciones de programacion y tool calling.
- Procesamiento por lotes en servidor: mediante llama.cpp o vLLM en GPU local, ejecutar clasificacion y resumen de anotaciones de muestras para reducir el coste frente a APIs cerradas.
- Evaluacion comparativa de hipotesis biologicas: usar el modo de razonamiento para ordenar evidencias de distintos estudios incluidos en el contexto, con la advertencia de validacion posterior por un experto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K u otras evaluaciones del modelo cuantizado ni del base.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio agrupa cuantizaciones de un modelo de 7,73B parametros dentro de un tamano total de 18,3 GB; no se proporciona el tamano exacto de cada archivo GGUF.
  - IQ3_M: estimacion aproximada de 3 a 4 GB de pesos, alrededor de 4 a 5 GB de VRAM con contexto corto.
  - IQ4_XS / IQ4_NL: estimacion aproximada de 4 a 5 GB de pesos, alrededor de 5 a 6 GB de VRAM con contexto corto.
  - Con contexto de 128K tokens, la memoria de cache KV puede incrementar sustancialmente el consumo de VRAM; no se dispone de cifra oficial.
- GPU recomendadas: no consta en la informacion disponible ninguna recomendacion oficial. Por tamano, los perfiles IQ3/IQ4 encajan en GPU de consumo con al menos 8 GB de VRAM (por ejemplo RTX 3070, RTX 4060 Ti, RTX 4070), y en GPU profesionales A10, L4, A100 o H100 para mayor contexto y concurrencia.
- Cabe en consumer GPU: si, segun las estimaciones de tamano de los cuantizados IQ*; la disponibilidad exacta de memoria con contexto largo no esta confirmada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con endpoints GGUF; el repositorio es compatible con transformers via el formato GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| cellgemma-e4b-i1-GGUF (este) | 7,73B | 131.072 tokens | apache-2.0 | GGUF cuantizado (IQ3_M, IQ4_XS, IQ4_NL), calibracion imatrix |
| google/cellgemma-e4b (base) | no disponible | no disponible | apache-2.0 | Safetensors en Hugging Face |
| ggufvault/cellgemma-e4b-GGUF | no disponible | no disponible | apache-2.0 | GGUF con cuantizaciones K estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| google/gemma-4-E4B-it (linaje ascendente) | no disponible | no disponible | no disponible | Modelo de proposito general multilingue en Hugging Face |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de rendimiento para situarlo frente a alternativas de biologia computacional.

## Limitaciones y advertencias

- Riesgo de alucinacion: es un modelo de lenguaje generativo aplicado a un dominio cientifico, por lo que las predicciones sobre genes, perturbaciones y expresion deben validarse con datos experimentales y no tomarse como diagnostico o conclusion.
- Sesgos: no se documentan los datos de entrenamiento ni su composicion, por lo que los sesgos demograficos o de dominio son desconocidos.
- Idiomas: el repositorio no declara idiomas soportados; el rendimiento fuera del ingles no esta verificado.
- Licencia: apache-2.0 en este repositorio, pero el modelo base puede estar sujeto a los terminos de Google Gemma; conviene revisar la licencia de google/cellgemma-e4b y google/gemma-4-E4B-it antes de uso comercial.
- Cuantizacion: las cuantizaciones IQ3_M e IQ4_XS introducen perdida de precision respecto al modelo base, con posible impacto en tareas sensibles; el calibrado se realizo con un corpus generalista (chat, herramientas, codigo) y no con datos biologicos, lo que puede penalizar el dominio cientifico.
- Contexto: la ventana de 128K no garantiza el uso fiable de toda la informacion; conviene validar la atencion a posiciones lejanas.
- Uso en produccion: no hay resultados publicados de benchmarks ni mediciones de latencia o throughput que permitan avalar el despliegue.
- Repositorio comunitario: la cuantizacion la publica un usuario (ggufvault) y no Google; la trazabilidad del proceso de conversion no está auditada de forma independiente en esta ficha.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/ggufvault/cellgemma-e4b-i1-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Linaje ascendente: https://huggingface.co/google/gemma-4-E4B-it
- Cuantizaciones K estandar del mismo modelo: https://huggingface.co/ggufvault/cellgemma-e4b-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
