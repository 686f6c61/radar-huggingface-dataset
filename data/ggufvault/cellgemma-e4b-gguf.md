# ggufvault/cellgemma-e4b-GGUF

## Resumen

Cellgemma-e4b es un modelo de lenguaje de la familia Gemma 4 de Google, especializado en biología computacional y, en concreto, en el análisis de datos de célula única (single-cell), transcriptómica, predicción de perturbaciones y expresión génica. Este repositorio concreto, publicado por ggufvault, no contiene los pesos originales sino una conversión a formato GGUF con cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para ejecución local en Ollama, LM Studio, Jan, Open WebUI y llama.cpp.

El modelo base tiene 7.730.531.626 parámetros (7,73 B) y una ventana de contexto máxima de 131.072 tokens (128K), lo que permite procesar documentos biológicos extensos, matrices de expresión génica serializadas o conversaciones multi-turno largas. La arquitectura es Gemma4ForCausalLM (variante gemma4_text), con plantilla de chat "Gemma 4 Turn Format" heredada de google/gemma-4-E4B-it y licencia Apache 2.0.

Su relevancia radica en que combina un modelo de propósito general de tamaño medio con dominio específico en biología, ofreciendo una alternativa desplegable en hardware local para tareas de investigación que normalmente requerirían modelos propietarios o infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (gemma4_text) |
| Parametros totales | 7.730.531.626 (7,73 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1 separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base google/cellgemma-e4b) |
| Tamano del repositorio | 28,8 GB |
| Modelo base | google/cellgemma-e4b |
| Linaje upstream | google/gemma-4-E4B-it |
| Librería | transformers / llama.cpp |
| Pipeline | text-generation |
| Plantilla de chat | Gemma 4 Turn Format (18.566 caracteres, compatible con --jinja) |
| Tokens de parada / EOS | `<turn|>`, `<eos>` |
| Sampling por defecto | temperature=1.0, top_p=0.95, top_k=64 |
| Descargas | 1.799 |
| Likes | 0 |
| Fecha de creación | 2026-12-14 |
| Última actualización | 2026-12-15 |

## Arquitectura y entrenamiento

La arquitectura del modelo es Gemma4ForCausalLM, la implementación de transformer causal de la familia Gemma 4 de Google (variante gemma4_text). Se trata de un modelo denso de 7,73 B de parámetros; no se dispone de información en la model card sobre si emplea mezcla de expertos, atención lineal u otras innovaciones internas de la arquitectura Gemma 4.

Respecto al entrenamiento, la información disponible corresponde únicamente al proceso de calibración de la cuantización, no al entrenamiento del modelo base. La calibración se realizó con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, código y cadena de razonamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración fueron `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibración. No se detallan en la información proporcionada el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo RLHF, DPO u otras fases de alineación.

## Capacidades

- Generación de texto en el dominio biológico: análisis de datos de célula única, transcriptómica, predicción de perturbaciones y expresión génica, según las etiquetas del repositorio.
- Razonamiento y matemáticas: el corpus de calibración incluye gsm8k, lo que sugiere soporte de razonamiento matemático de cadena de pensamiento.
- Generación de código: el corpus de calibración incluye instrucciones de código Python, lo que indica capacidad de generación y comprensión de código.
- Tool calling / function calling: la plantilla de chat Gemma 4 incorpora macros de formateo de parámetros y llamadas a herramientas, y el corpus de calibración cubre tool calling.
- Soporte de agentes y razonamiento multi-paso: la plantilla de chat gestiona bucles de tool calling y ordenación de contenido de razonamiento.
- Capacidades multilingües: no disponible (los idiomas no están especificados en la información proporcionada).
- Modo de razonamiento con etiquetas think: la plantilla de chat menciona ordenación de contenido de razonamiento, lo que sugiere soporte de etiquetas think.
- Contexto largo: ventana de 131.072 tokens, adecuada para documentos biológicos extensos y conversaciones multi-turno prolongadas.

## Casos de uso

- Análisis de datos de célula única: el modelo puede interpretar descripciones de matrices de expresión génica, anotar tipos celulares y responder preguntas sobre resultados de clustering, aprovechando su especialización en transcriptómica y su contexto de 128K tokens para incluir múltiples genes o experimentos.
- Predicción de perturbaciones génicas: en investigación preclínica, el modelo puede razonar sobre los efectos esperados de perturbaciones (knockout, sobreexpresión) a partir de descripciones textuales de experimentos, sirviendo como asistente de hipótesis antes de validación experimental.
- Asistente de investigación en biología molecular: conversaciones multi-turno con contexto largo para revisar literatura, resumir hallazgos y proponer experimentos, desplegado localmente con Ollama o LM Studio para mantener la confidencialidad de datos no publicados.
- Generación y revisión de código de análisis bioinformático: el modelo puede escribir y revisar scripts de Python (Scanpy, Seurat, Bioconductor) para pipelines de análisis de expresión génica, gracias a su entrenamiento en código y su soporte de tool calling para ejecutar funciones.
- Atención al cliente o soporte técnico especializado en productos biotecnológicos: con tool calling y contexto de 128K, puede gestionar conversaciones multi-turno con historial de casos y consultar bases de datos internas mediante funciones.
- Pipelines de agentes para automatización de laboratorio: el soporte de agentes y multi-step reasoning permite encadenar consultas a bases de datos génicas, generación de informes y llamadas a herramientas externas en flujos de trabajo automatizados.
- Educación y formación en bioinformática: generación de explicaciones y ejercicios sobre transcriptómica y expresión génica, con la ventaja de ejecutarse en hardware local sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,73 B de parámetros, la cuantización Q8_0 requiere aproximadamente 8-9 GB de VRAM; Q6_K en torno a 6,5-7 GB; Q5_K_M alrededor de 5,5-6 GB; Q4_K_M aproximadamente 4,5-5 GB. Estas cifras son estimaciones basadas en el tamaño del modelo y el formato GGUF, no datos publicados en la información proporcionada.
- GPU recomendadas: para Q8_0, GPU con 12 GB o más (RTX 3060 12GB, RTX 4070, RTX 4090); para Q4_K_M, GPU de 8 GB (RTX 3060 8GB, RTX 4060) pueden ser suficientes.
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB con cuantizaciones Q4_K_M o Q5_K_M; Q8_0 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y transformers (el repositorio declara compatibilidad con endpoints).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/cellgemma-e4b-GGUF | 7,73 B | 128K | Apache 2.0 | GGUF | Hugging Face |
| google/cellgemma-e4b | 7,73 B | 128K | Apache 2.0 | safetensors | Hugging Face |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base y su linaje upstream, ya que no se dispone de información sobre modelos comparables de otros desarrolladores en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: como todo modelo generativo de 7,73 B, puede producir contenido plausible pero incorrecto, especialmente en predicciones biológicas; requiere validación experimental.
- Limitaciones de contexto o idioma: la ventana es de 131.072 tokens, pero los idiomas soportados no están documentados; no se puede garantizar rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base google/cellgemma-e4b debe verificarse por si tiene términos adicionales.
- Caveats para producción: el repositorio tiene 0 likes y 1.799 descargas, lo que indica adopción limitada; la calibración se realizó con un corpus genérico (bartowski_v6) y no específicamente biológico, lo que podría afectar la precisión en tareas de dominio. Las cuantizaciones IQ (iQuants) están en un repositorio separado (ggufvault/cellgemma-e4b-i1-GGUF).
- El modelo está etiquetado como cuantizado y su uso en producción debe validarse contra el modelo base en tareas críticas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cellgemma-e4b-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Linaje upstream: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio iQuants: https://huggingface.co/ggufvault/cellgemma-e4b-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
