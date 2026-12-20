# ggufvault/Qwen3.8-4B-Distill-i1-GGUF

## Resumen

Qwen3.8-4B-Distill-i1-GGUF es una distribucion cuantizada en formato GGUF del modelo empero-ai/Qwen3.8-4B-Distill, un modelo de lenguaje de aproximadamente 4,66 mil millones de parametros derivado de la familia Qwen3.5 de Alibaba. El modelo original ha sido sometido a un proceso de destilacion y ajuste fino supervisado (SFT) orientado a razonamiento y llamada a funciones, y esta cuantizacion concreta, publicada por ggufvault, emplea el metodo i1-GGUF con calibracion por matriz de importancia (imatrix) en perfil IQ4_XS.

La relevancia de esta ficha radica en que ofrece un modelo de 4B con capacidades de razonamiento y tool calling en un paquete de 2,8 GB, desplegable en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML compatible con modo thinking y con soporte de vision segun la plantilla Jinja embebida, aunque el pipeline registrado en el Hub es text-generation.

El modelo se publica bajo licencia Apache 2.0 y declara unicamente el idioma ingles. Es una opcion interesante para desarrolladores que necesitan inferencia local de un modelo pequeno con razonamiento y function calling sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only con soporte multimodal en plantilla) |
| Parametros totales | 4.326.350.848 (4,33B segun metadatos del Hub); la model card declara 4,66B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con imatrix); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se distribuyen en otro repositorio |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,8 GB) |
| Modelo base | empero-ai/Qwen3.8-4B-Distill |
| Linaje upstream | Qwen/Qwen3.5-4B |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Perfil de cuantizacion | Tensor-protected (kaggle_27b_q8, corpus de referencia bartowski_v6) |
| Runtime | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3_5ForConditionalGeneration, un transformer decoder-only de la familia Qwen3.5. El modelo original fue destilado y ajustado mediante SFT por empero-ai a partir de Qwen/Qwen3.5-4B, con enfasis en razonamiento (modo thinking) y function calling. La plantilla de chat embebida en el GGUF incluye logica para contar imagenes y videos y emitir tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), lo que sugiere que la arquitectura base contempla entrada multimodal imagen-texto, aunque el pipeline declarado en el Hub es text-generation.

La cuantizacion i1-GGUF de ggufvault utiliza matrices de importancia (imatrix) calibradas con el corpus bartowski_v6, una mezcla estratificada que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado es preservar calidad en chat multi-turno, tool calling, razonamiento matematico (chain-of-thought) y fragmentos de codigo. Se aplica proteccion de tensores de salida y embedding con Q8_0, y el perfil concreto es IQ4_XS. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y modo thinking.
- Razonamiento y chain-of-thought, con mejoras notables en MMLU CoT respecto a Qwen3.5-4B.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON de argumentos.
- Soporte de agentes y razonamiento multi-paso, segun los tags del modelo.
- Capacidades matematicas (GSM8K) y de codigo (corpus de calibracion con instrucciones Python).
- Capacidad multimodal imagen-texto contemplada en la plantilla Jinja (tokens de vision), aunque el pipeline del Hub es text-generation.
- Soporte multilingue limitado al ingles declarado.
- Compatibilidad con endpoints y despliegue en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local: el modelo gestiona dialogos multi-turno con plantilla ChatML y tokens de parada bien definidos, adecuado para integrarse en Ollama o LM Studio en equipos de escritorio sin GPU dedicada.
- Automatizacion de agentes con tool calling: el formato `<tool_call>` con JSON permite conectar el modelo a herramientas externas (APIs, bases de datos, calculadoras) en pipelines de agentes de un solo paso o multi-paso.
- Razonamiento matematico asistido: su rendimiento en GSM8K CoT (0,785 exact match) lo hace util para tutoria o resolucion de problemas paso a paso en entornos educativos o de analisis.
- Generacion de codigo en produccion ligera: el corpus de calibracion incluye instrucciones Python y el modelo soporta function calling, por lo que puede integrarse en asistentes de IDE o scripts de automatizacion de bajo coste.
- Clasificacion y extraccion de informacion estructurada: el modelo puede devolver JSON via tool calling para tareas de parsing de documentos o enrutamiento de solicitudes en backends ligeros.
- Prototipado rapido de aplicaciones LLM: al caber en 2,8 GB en GGUF, permite iterar localmente sobre prompts, plantillas y flujos de agentes antes de escalar a modelos mayores.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local con llama.cpp, es apto para procesar datos sensibles sin salida a la nube.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (empero-ai/Qwen3.8-4B-Distill), correspondientes a cifras previas a la cuantizacion:

| Tarea | Metrica | Qwen3.5-4B (base) | Qwen3.8-4B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,850 | 0,785 | -0,065 |
| gsm8k_cot | exact_match (strict) | 0,850 | 0,785 | -0,065 |
| mmlu (CoT, 57 asignaturas) | acc (flexible-extract) | 0,354 | 0,553 | +0,199 |
| mmlu (CoT, 57 asignaturas) | acc (strict-match) | 0,071 | 0,233 | +0,162 |

No se han publicado resultados de benchmarks especificos para la version cuantizada IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con cuantizacion IQ4_XS, incluyendo overhead de contexto; el repo GGUF ocupa 2,8 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU via llama.cpp.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM; en CPU con 8 GB de RAM es viable con cuantizacion IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con endpoints (vLLM no es el runtime principal de GGUF, pero puede usarse con backends compatibles).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-4B-Distill-i1-GGUF (este) | 4,33B (metadatos) / 4,66B (card) | no disponible | Apache 2.0 | GGUF IQ4_XS | Destilado de Qwen3.5-4B, con thinking y tool calling |
| Qwen/Qwen3.5-4B | 4B | no disponible | Apache 2.0 | safetensors | Modelo base upstream; MMLU CoT 0,354 frente a 0,553 del destilado |
| empero-ai/Qwen3.8-4B-Distill | 4B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar; referencia de benchmarks |
| ggufvault/Qwen3.8-4B-Distill-GGUF | 4B | no disponible | Apache 2.0 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | Misma familia en K-quants estaticos, sin imatrix |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en ingles, puede presentar sesgos linguisticos y culturales anglosajones.
- Riesgo de alucinacion: inherente a modelos de 4B; el modo thinking y el tool calling pueden mitigarlo parcialmente, pero no lo eliminan.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas sin verificacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base y del upstream Qwen3.5-4B por si impone condiciones adicionales.
- Caveats para produccion: la cuantizacion IQ4_XS introduce perdida de precision respecto al modelo original; el rendimiento en GSM8K ya es inferior al base (0,785 frente a 0,850), por lo que en tareas matematicas sensibles conviene validar con el modelo sin cuantizar. La discrepancia entre 4,33B (metadatos) y 4,66B (card) debe tenerse en cuenta al planificar memoria. El soporte multimodal aparece en la plantilla pero no esta confirmado en el pipeline.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-i1-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Upstream Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Version K-quants: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
