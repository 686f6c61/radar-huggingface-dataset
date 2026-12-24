# ggufvault/DR-Tulu2-4B-GGUF

## Resumen

DR-Tulu2-4B-GGUF es la version cuantizada en formato GGUF del modelo allenai/DR-Tulu2-4B, publicada por el usuario ggufvault el 21 de diciembre de 2026. Se trata de un modelo de 4,54 mil millones de parametros (4.205.751.296 parametros segun los metadatos del Hub, 4,54B segun la model card) orientado a tareas de investigacion profunda (*deep research*), busqueda web y uso como agente con llamadas a herramientas. Su linaje parte de Qwen/Qwen3.5-4B y la arquitectura declarada es `Qwen3_5ForConditionalGeneration`.

El modelo resuelve el problema de ejecutar flujos de busqueda, recuperacion de informacion y sintesis multi-paso en entornos locales, sin depender de APIs cerradas. La relevancia de esta publicacion concreta es que ofrece pesos cuantizados en K-Quants estaticos (Q6_K, Q5_K_M y Q4_K_M) listos para llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que reduce el requisito de memoria frente al checkpoint original en precision completa.

La licencia es Apache 2.0 y el unico idioma declarado en los metadatos es ingles (`en`). El repositorio ocupa 9,8 GB e incluye una plantilla de chat ChatML heredada del modelo base, con soporte de herramientas y de etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, linaje Qwen3.5) |
| Parametros totales | 4,54B segun la model card; 4.205.751.296 segun metadatos del Hub |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en el repo separado ggufvault/DR-Tulu2-4B-i1-GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el modelo base usa safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, es decir, un transformer derivado de la familia Qwen3.5, afinado por AllenAI para tareas de investigacion profunda y uso agente. El modelo base allenai/DR-Tulu2-4B parte de Qwen/Qwen3.5-4B y se entrena sobre tres conjuntos de datos propios declarados en los metadatos: allenai/dr-tulu2-web, allenai/dr-tulu2-science y allenai/dr-tulu2-finance.

Esta publicacion no es un entrenamiento nuevo, sino una conversion a GGUF con cuantizacion K-Quant estatica mediante llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M). El corpus de calibracion utilizado es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de cubrir chat multi-turno, llamadas a funciones, razonamiento matematico y codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO.

La plantilla de chat es ChatML con etiquetas de inicio y fin `|im_start|` y `|im_end|`, compatible con `--jinja` en llama.cpp, e incluye soporte explicito para bloques de herramientas (`<tools>`, `<tool_call>`) y para contenido multimodal con marcadores de vision (`|vision_start|`, `|vision_end|`).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Investigacion profunda: busqueda web, recuperacion de informacion y sintesis multi-paso orientada a tareas de *deep research*.
- Soporte de tool calling y function calling mediante bloques `<tools>` y `<tool_call>` en la plantilla de chat.
- Comportamiento de agente: razonamiento multi-paso con planificacion y ejecucion de llamadas a herramientas.
- Modo de razonamiento con etiquetas think (la plantilla se describe como *Thinking-Ready*).
- Capacidad declarada de procesamiento imagen-texto a texto (`image-text-to-text` en los tags y bloques de vision en la plantilla Jinja).
- Razonamiento matematico, potenciado en la calibracion con openai/gsm8k.
- Generacion de codigo, cubierta en calibracion con python_code_instructions_18k_alpaca.
- Multilingue: solo ingles declarado explicitamente.

## Casos de uso

- Investigacion automatizada de mercado o sector: el modelo puede planificar consultas, recuperar informacion web, contrastar fuentes y redactar un informe con citas, gracias a su entrenamiento especifico sobre el dataset allenai/dr-tulu2-finance.
- Revision de literatura cientifica: con allenai/dr-tulu2-science como dato de entrenamiento, puede encadenar busquedas academicas, comparar hallazgos y resumir resultados en un informe estructurado.
- Asistentes de escritorio locales con acceso a herramientas: al distribuirse en GGUF para Ollama, LM Studio o Jan, puede integrarse en aplicaciones de escritorio que ejecuten busqueda web local o consultas a APIs externas mediante tool calling.
- Pipeline RAG agente con busqueda iterativa: en una arquitectura en la que el modelo decide que documento consultar a continuacion, ejecuta la consulta y refina la respuesta; su orientacion a deep research lo hace adecuado para preguntas compuestas que requieren varias rondas de recuperacion.
- Extraccion y verificacion de hechos en documentos tecnicos: puede procesar documentacion extensa, formular hipotesis y contrastarlas con buscadores o bases de conocimiento mediante tool calling.
- Prototipado academico y educativo de agentes: al ser Apache 2.0 y ejecutarse en hardware consumer, sirve para experimentos reproducibles de agentes de busqueda sin coste de API.
- Generacion asistida de codigo para scripts de automatizacion: con soporte de function calling puede producir y ejecutar llamadas a herramientas de sistema en entornos controlados.

## Benchmarks y rendimiento

Los valores siguientes proceden de la model card y corresponden al modelo base allenai/DR-Tulu2-4B antes de la cuantizacion; esta publicacion no aporta mediciones propias sobre los pesos GGUF.

| Benchmark | DR-Tulu2-4B |
|---|---|
| BrowseComp | 44,6 |
| BrowseComp-Plus (BM25) | 53,1 |
| FinSearchComp | 57,8 |
| FrontierScience-Research | 39,0 |
| SEAL-0 | 46,8 |
| GAIA | 78,7 |
| DeepSearchQA | 57,7 |
| HLE | 31,7 |
| HSCodeComp | 41,8 |
| DeepResearch Bench II (rubric score) | 41,3 |
| **Media** | **49,3** |

Comparativa de la media en los 10 benchmarks, segun la model card del modelo base:

| Modelo | Media en 10 benchmarks |
|---|---|
| DR-Tulu2-4B | 49,3 |
| Tongyi-DR (con summarizer) | 39,6 |
| Qwen3.5-4B (modelo de partida) | 30,8 |
| Qwen3.5-397B | 50,2 |
| Nemotron 3 Super | 40,8 |
| GPT-5 | 52,0 |
| GPT-6.1-sol | 67,9 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas Q6_K, Q5_K_M y Q4_K_M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el repositorio completo ocupa 9,8 GB, por lo que el peso de un archivo Q4_K_M rondaria la mitad del checkpoint en fp16, Q5_K_M seria mayor que Q4_K_M y Q6_K el mayor de los tres.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: al tratarse de un modelo de ~4,5B en GGUF con cuantizaciones K-Quant, es apto para GPU consumer con 8 GB o mas de VRAM en Q4_K_M; no se publican mediciones concretas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, ademas de transformers con `--jinja` para la plantilla de chat. Los tags del repositorio indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Alternativa de cuantizacion: IQ4_NL, IQ4_XS e IQ3_M disponibles en ggufvault/DR-Tulu2-4B-i1-GGUF para reducir memoria adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 10 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B | 4,54B | no disponible | 49,3 | Apache 2.0 | GGUF (este repo) |
| Qwen3.5-4B | ~4B | no disponible | 30,8 | no disponible | no disponible |
| Tongyi-DR (con summarizer) | no disponible | no disponible | 39,6 | no disponible | no disponible |
| Nemotron 3 Super | no disponible | no disponible | 40,8 | no disponible | no disponible |
| Qwen3.5-397B | ~397B | no disponible | 50,2 | no disponible | no disponible |

Las cifras de rendimiento provienen de la model card del modelo base y comparan modelos de distinto tamano; los modelos grandes (Qwen3.5-397B, GPT-5, GPT-6.1-sol) solo se incluyen como referencia de techo de rendimiento.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; no hay garantia de calidad en castellano u otros idiomas.
- Longitud de contexto: no disponible en la informacion proporcionada; no se puede planificar un caso de uso con contexto largo sin verificar la configuracion real del modelo base.
- Riesgo de alucinacion: como modelo orientado a busqueda y sintesis, puede inventar citas o fuentes; en produccion conviene validar las referencias obtenidas por tool calling.
- Sesgos: no se documentan sesgos especificos del modelo base ni del dataset de entrenamiento.
- Cuantizacion: las versiones Q4_K_M y Q5_K_M pierden precision frente al checkpoint en fp16; los benchmarks reportados corresponden al modelo base, no a los GGUF.
- Licencia: Apache 2.0 en los metadatos de esta publicacion. Debe verificarse la licencia del modelo base allenai/DR-Tulu2-4B y de Qwen/Qwen3.5-4B antes de uso comercial, ya que los tags declaran apache-2.0 pero la cadena de linaje incluye terceros.
- Multimodalidad: los tags incluyen `image-text-to-text` y la plantilla tiene marcadores de vision, pero la informacion disponible no detalla el encoder visual ni su calidad; no conviene asumir capacidades de vision robustas en produccion sin validacion.
- Calibracion: la cuantizacion se ha calibrado con un corpus generico (bartowski_v6, OpenHermes, GSM8K, python_code_instructions); tareas muy especificas de deep research podrian degradarse mas que en el modelo base.
- Metadatos incoherentes: la card indica 4,54B de parametros y el Hub 4.205.751.296; la discrepancia debe tenerse en cuenta al planificar memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DR-Tulu2-4B-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Linaje Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante iQuant (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/DR-Tulu2-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset web: https://huggingface.co/datasets/allenai/dr-tulu2-web
- Dataset science: https://huggingface.co/datasets/allenai/dr-tulu2-science
- Dataset finance: https://huggingface.co/datasets/allenai/dr-tulu2-finance
