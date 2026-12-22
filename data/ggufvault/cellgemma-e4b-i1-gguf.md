# ggufvault/cellgemma-e4b-i1-GGUF

## Resumen

cellgemma-e4b-i1-GGUF es la versión cuantizada en formato GGUF del modelo google/cellgemma-e4b, un modelo de lenguaje especializado en biología computacional y análisis de células individuales (single-cell). Lo publica el usuario ggufvault, que aplica cuantizaciones no lineales IQ* con protección de tensores de salida y embeddings en Q8_0, orientadas a despliegue local con llama.cpp, Ollama y LM Studio.

El modelo base pertenece a la familia Gemma 4 de Google (arquitectura Gemma4ForCausalLM, variante gemma4_text) y cuenta con 7.730.531.626 parámetros en total, una ventana de contexto de 131.072 tokens y licencia Apache 2.0. La cuantización i1-GGUF emplea el corpus de calibración bartowski_v6 con una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático (GSM8K) e instrucciones de código Python.

Su relevancia radica en que permite ejecutar localmente un modelo de 7,73B especializado en transcriptómica, predicción de perturbaciones y expresión génica sin depender de infraestructura en la nube, con pesos que caben en GPUs de consumo mediante cuantizaciones de 4 y 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (gemma4_text) |
| Parametros totales | 7.730.531.626 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamano del repositorio | 18,3 GB |
| Modelo base | google/cellgemma-e4b |
| Linea ascendente | google/gemma-4-E4B-it |
| Metodo de cuantizacion | IQ* no lineal con proteccion Q8_0 en tensores de salida y embeddings (perfil sota_protect) |
| Corpus de calibracion | bartowski_v6 (Bartowski calibration_datav5 + OpenHermes-2.5 + GSM8K + python_code_instructions_18k_alpaca) |
| Parametros de muestreo por defecto | temperature=1.0, top_p=0.95, top_k=64 |
| Plantilla de chat | Gemma 4 Turn Format (18.566 caracteres, compatible con --jinja) |
| Tokens de parada | `<turn|>`, `<eos>` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma4ForCausalLM en su variante de texto (gemma4_text), un transformer decoder-only de 7,73B parámetros con ventana de contexto de 131.072 tokens. No se dispone de información sobre si emplea mezcla de expertos, atención lineal u otras innovaciones internas de la arquitectura, ya que la model card proporcionada corresponde a la cuantización y no detalla el diseño del modelo base.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La cuantización sí documenta su proceso: se aplicó calibración con el corpus bartowski_v6, una mezcla híbrida de chat, tool calling, código y chain-of-thought formada por Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibración) y protección de tensores críticos en Q8_0.

## Capacidades

- Generación de texto especializada en biología computacional: transcriptómica, análisis de células individuales, predicción de perturbaciones y expresión génica.
- Razonamiento y matemáticas, con calibración específica sobre GSM8K.
- Generación de código, con calibración sobre instrucciones de Python.
- Soporte de tool calling y function calling, según la plantilla de chat Gemma 4 Turn Format con bucles de herramientas corregidos.
- Soporte de razonamiento multi-paso y contenido de tipo thinking, gestionado por la plantilla canónica de Gemma 4.
- Conversaciones multi-turno con contexto largo de hasta 131.072 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de datos de single-cell RNA-seq: el modelo puede interpretar matrices de expresión génica y generar anotaciones de tipos celulares o descripciones de clusters, aprovechando su especialización en transcriptómica y su ventana de 128K tokens para incluir contexto experimental extenso.
- Predicción de perturbaciones génicas: dado un perfil de expresión y una perturbación propuesta, el modelo puede generar hipótesis sobre cambios en la expresión, útil en diseño de experimentos de cribado.
- Asistente de bioinformática en local: integrado en entornos con datos sensibles de pacientes o líneas celulares, permite consultas sobre pipelines de análisis sin enviar datos a servicios externos, gracias a su despliegue con Ollama o llama.cpp.
- Generación de código para pipelines de análisis: su calibración en instrucciones de Python lo hace adecuado para producir scripts de Scanpy, Seurat o Bioconductor dentro de flujos de trabajo reproducibles.
- Atención al cliente o soporte técnico en plataformas biotecnológicas: la plantilla de chat con tool calling permite conectar el modelo a APIs de catálogos de genes, bases de datos de perturbaciones o sistemas de tickets.
- Documentación y resumen de literatura científica: con 131.072 tokens de contexto puede procesar artículos completos o informes de experimentos y generar resúmenes estructurados con razonamiento multi-paso.
- Evaluación de hipótesis en investigación: el modo de razonamiento permite encadenar pasos intermedios antes de emitir una conclusión, adecuado para tareas de análisis exploratorio donde se requiere trazabilidad del razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB con IQ4_XS, 5-5,5 GB con IQ4_NL y 3,5-4 GB con IQ3_M, considerando los 7,73B parámetros y el overhead de contexto KV.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o superiores para IQ4_NL con contexto largo; A100 o H100 para despliegues con máximo contexto y concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM o más usando cuantizaciones IQ4_XS o IQ3_M; con IQ4_NL se recomienda al menos 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cellgemma-e4b-i1-GGUF (este) | 7,73B | 131.072 | Biología single-cell, transcriptómica | Apache 2.0 | GGUF cuantizado en Hugging Face |
| google/cellgemma-e4b | 7,73B | 131.072 | Biología single-cell (modelo base) | Apache 2.0 | Safetensors en Hugging Face |
| google/gemma-4-E4B-it | no disponible | no disponible | Propósito general (línea ascendente) | no disponible | Hugging Face |
| ggufvault/cellgemma-e4b-GGUF | 7,73B | 131.072 | Biología single-cell (K-quants estándar) | Apache 2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo especializado en biología, puede presentar sesgos hacia datos de transcriptómica de organismos o tejidos sobrerrepresentados en su entrenamiento.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar genes, rutas metabólicas o resultados experimentales plausibles pero incorrectos; cualquier salida biológica debe validarse con fuentes primarias.
- Limitaciones de contexto o idioma: la ventana es de 131.072 tokens, pero los idiomas soportados no están documentados; se desconoce el rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/cellgemma-e4b y de la línea Gemma 4 de Google, que pueden incluir términos adicionales.
- Caveat de cuantización: las cuantizaciones IQ3_M e IQ4_XS introducen pérdida de precisión; para tareas sensibles de análisis biológico se recomienda IQ4_NL o los K-quants estándar del repositorio separado.
- La model card de esta cuantización no documenta evaluación de calidad tras la cuantización, por lo que se desconoce la degradación exacta frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/cellgemma-e4b-i1-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Línea ascendente: https://huggingface.co/google/gemma-4-E4B-it
- Cuantizaciones K-quants estándar: https://huggingface.co/ggufvault/cellgemma-e4b-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración: teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca (en Hugging Face)
