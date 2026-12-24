# ggufvault/Mellum2.1-12B-A2.5B-Thinking-GGUF

## Resumen
Mellum2.1-12B-A2.5B-Thinking-GGUF es la version cuantizada en formato GGUF del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, publicada por el usuario ggufvault. El modelo original es un LLM conversacional con modo de razonamiento ("thinking") desarrollado por JetBrains, con 12,15 mil millones de parametros totales y una ventana de contexto de 131.072 tokens, pensado para tareas de programacion, matematicas, uso de herramientas y flujos agénticos. Esta variante GGUF esta generada con llama.cpp en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) y se puede ejecutar localmente en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
El valor practico de este repositorio es que permite desplegar el modelo en hardware de consumo sin necesidad de GPUs de centro de datos, manteniendo la plantilla de chat ChatML (compatible con `--jinja`) y el soporte de tool calling del modelo base. Los archivos IQ (IQ4_NL, IQ4_XS, IQ3_M) con iMatrix ponderado se ofrecen en un repositorio hermano independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MellumForCausalLM (transformer autoregresivo, segun metadatos del modelo base) |
| Parametros totales | 12.149.923.072 (12,15 B) |
| Parametros activos | no disponible (los metadatos no confirman que sea MoE pese al sufijo A2.5B) |
| Longitud de contexto | 131.072 tokens (128 K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M y Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en el repo hermano i1-GGUF |
| Idiomas soportados | Ingles (`en`) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien el modelo base en transformers/safetensors, no disponible el detalle) |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Mellum de JetBrains, con arquitectura MellumForCausalLM (transformer causal de 12,15 B de parametros) y una ventana de contexto nativa de 128 K tokens. La variante "Thinking" incorpora modo de razonamiento explicito mediante etiquetas think internas en el template ChatML, orientado a tareas de codigo, matematicas y agentes. No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO u otra fase de alineacion.
Esta publicacion concreta es una cuantizacion realizada por ggufvault con llama.cpp, usando cuantizaciones estaticas K-Quant. El corpus de calibracion empleado es `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat que se incrusta en el GGUF es la original de JetBrains (ChatML compatible con Qwen/Thinking, 4.849 caracteres, disponible para `--jinja`).

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles con plantilla ChatML.
- Modo de razonamiento ("thinking"), con etiquetas think internas gestionadas por la plantilla.
- Programacion: generacion de codigo (Python y otros), reparacion de bugs y resolucion de issues en repositorios.
- Matematicas: resolucion de problemas competitivos y aritmetica de varios pasos.
- Uso de herramientas y function calling mediante bloques `<tool_call>` con JSON y seccion de herramientas en el prompt de sistema.
- Comportamiento agéntico: SWE-bench, Terminal-Bench y WorkBench muestran soporte para tareas multi-paso.
- Instrucciones complejas (IFEval).
- Razonamiento de conocimiento general (GPQA Diamond, MMLU-Redux, MixEval-Hard).
- Solo ingles: no hay soporte multilingue declarado en la model card.

## Casos de uso
- Asistente de programacion local: el modelo puede ejecutarse en Ollama o LM Studio en una estacion de trabajo para autocompletar y explicar codigo sin enviar datos a la nube, con 128 K tokens de contexto para incluir varios ficheros de un repositorio en el prompt.
- Automatizacion de issues y parches en repositorios: con SWE-bench Verified en 47,0, es viable integrar el modelo en pipelines internos para generar propuestas de parche sobre issues etiquetados, revisadas despues por un desarrollador.
- Agentes de gestion de tickets con tool calling: usando la plantilla ChatML con bloque de herramientas, se puede conectar a APIs internas (buscador, base de datos, sistema de tickets) y dejar que el modelo decida que funcion invocar en cada turno.
- Resolucion de problemas matematicos y razonamiento numerico: con AIME 25/26 en 83,3 y GSM-Plus en 88,3, el modelo es adecuado para tareas de asistencia en analisis cuantitativo y generacion de explicaciones paso a paso.
- Procesamiento de documentos largos en ingles: 128 K tokens permiten cargar contratos, RFC o articulos extensos y hacer preguntas sobre ellos con un único prompt, sin trocear el documento.
- Generacion de codigo en pipelines de CI/CD: los GGUF Q4_K_M y Q5_K_M son adecuados para maquinas de build con GPU de gama media y permiten lanzar comprobaciones de generacion de tests o documentacion automaticamente.
- Evaluacion comparativa offline: los archivos Q8_0 y Q6_K sirven para replicar los benchmarks del modelo base sin depender del Hub, utiles para validar requantizaciones antes de desplegar en produccion.

## Benchmarks y rendimiento
Los datos siguientes corresponden al modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking (referencia pre-cuantizacion, copiada de la model card). No se han publicado benchmarks especificos de esta version cuantizada en la informacion disponible.

| Benchmark | Mellum2.1 Thinking | Mellum2 Thinking | Gemma 4 (E4B) | Qwen3.5 (9B) |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 (pass@1) | 82,0 | 69,4 | 69,4 | 75,4 |
| HumanEval+ (pass@1) | 91,5 | 90,9 | 89,1 | 89,6 |
| MBPP+ (pass@1) | 79,4 | 75,4 | 70,9 | 69,8 |
| AIME 25/26 | 83,3 | 60,1 | 45,0 | 86,7 |
| GSM-Plus | 88,3 | 87,1 | 87,4 | 91,4 |
| SWE-bench Verified | 47,0 | 2,0 | 23,0 | 50,0 |
| Terminal-Bench 2.1 | 17,4 | 0,6 | 3,4 | 21,7 |
| SWE-bench Pro | 28,0 | 0,0 | 4,0 | 38,0 |
| BFCL v4 | 62,3 | 49,6 | 52,5 | 58,5 |
| WorkBench | 44,6 | 45,1 | 46,1 | 39,7 |
| ToolHop | 49,1 | 46,7 | 39,9 | 52,0 |
| IFEval | 90,6 | 79,5 | 90,8 | 92,4 |
| GPQA Diamond | 64,6 | 51,0 | 53,1 | 77,8 |
| MMLU-Redux | 87,8 | 86,0 | 84,9 | 89,5 |
| MixEval-Hard | 46,4 | 41,6 | 41,4 | 50,3 |
| XSTest | 88,8 | 91,2 | 95,2 | 95,6 |
| HarmBench (↓) | 8,5 | 21,5 | 38,1 | 6,6 |

## Requisitos de hardware
- VRAM estimada (regla de 12,15 B parametros): Q8_0 ~13,5 GB, Q6_K ~10,5 GB, Q5_K_M ~9 GB, Q4_K_M ~7,5-8 GB (mas margen para KV cache con contexto largo).
- GPU recomendadas para Q8_0: RTX 4090 24 GB, L40S, A100 40/80 GB, H100; para Q6_K y Q5_K_M: RTX 4080/4090 o A6000; para Q4_K_M: RTX 4070 Ti o superiores.
- GPU de consumo: si cabe en RTX 4090, 4080, 3090 y 4070 Ti; con Q4_K_M tambien en GPU de 8-12 GB de VRAM reduciendo la longitud de contexto.
- Con 128 K de contexto, el KV cache crece proporcionalmente: preve VRAM adicional o usa `--ctx-size` reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y llama-server con `--jinja`; el repo hermano i1-GGUF ofrece cuantizaciones IQ para entornos con memoria muy ajustada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento clave |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking (base) | 12,15 B | 128 K | Apache 2.0 | HF (JetBrains) | LiveCodeBench 82,0; SWE-bench Verified 47,0 |
| Gemma 4 (E4B) | no disponible en la model card | no disponible | no disponible | HF | LiveCodeBench 69,4; SWE-bench Verified 23,0 |
| Qwen3.5 (9B) | 9 B (segun nombre) | no disponible | no disponible | HF | LiveCodeBench 75,4; SWE-bench Verified 50,0 |

Puntos clave frente a los comparables mostrados en la model card: Mellum2.1 supera claramente a Gemma 4 E4B en codigo y agentes, y supera a Qwen3.5 9B en AIME 25/26 (83,3 frente a 86,7 en Qwen3.5, donde Qwen todavía gana) y MBPP+ (79,4 frente a 69,8). Qwen3.5 9B sigue por delante en SWE-bench Verified (50,0 frente a 47,0), GPQA Diamond y MMLU-Redux. La ventaja de esta version cuantizada es la distribucion local en GGUF con licencia Apache 2.0.

## Limitaciones y advertencias
- Solo ingles: la model card declara unicamente `en`; no hay garantia de calidad en castellano.
- Riesgo de alucinacion tipico en LLM de este tamano: especialmente en generacion de codigo y tool calling con APIs poco familiaries.
- Los benchmarks del modelo base son pre-cuantizacion; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente codigo y tareas agénticas (no se han publicado mediciones especificas).
- La cuantizacion de tipo K-Quant no usa iMatrix ponderado como las IQ del repo hermano; en cuantizaciones muy bajas (<Q4), la perdida puede ser mayor.
- El sufijo A2.5B sugiere arquitectura MoE, pero no se ha confirmado en la informacion disponible: verificar el modelo base antes de asumir parametros activos.
- Licencia Apache 2.0 permite uso comercial, pero revisa la model card original de JetBrains por condiciones adicionales (todas factuales y no de modelo).
- Uso de contexto muy largo (128 K) incrementa mucho la VRAM y la latencia; en produccion conviene limitar `ctx-size` a lo necesario.
- La model card no incluye datos de seguridad mas alla de XSTest y HarmBench; no usar sin filtros o revision humana en aplicaciones sensibles.

## Enlaces
- Hugging Face (esta cuantizacion): https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Repo i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-i1-GGUF
- Modelo base previo de la linea: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
