# Ellbendls/hoomi1

## Resumen

hoomi1 es un ajuste fino (fine-tuning) del modelo multimodal LiquidAI/LFM3-VL-2B, desarrollado por el usuario Ellbendls, que destila el asistente de la aplicacion Hoomi en un modelo de 2.000 millones de parametros con capacidad de vision y tool calling. El modelo se ha entrenado mediante LoRA (r=16, alpha=32, bf16, fusionado) sobre las capas lineales del modelo de lenguaje, manteniendo intactos el codificador de vision y el proyector.

El objetivo es especializar el modelo base en conversaciones con el agente Hoomi (modo hibrido hoomi-go), con soporte para 37 herramientas y respuestas en indonesio (60%) e ingles (40%). La evaluacion en un conjunto reservado de 131 filas muestra mejoras sustanciales frente al modelo base en precision de decision (0.748 a 0.901), nombre de herramienta (0.662 a 0.912) y consistencia de idioma de respuesta (0.524 a 0.857).

Su relevancia radica en que ofrece un modelo pequeno, cuantizable a partir de 1 GB en GGUF, con capacidades de agentes y vision, ejecutable en hardware de consumo y con pesos ya publicados en multiples cuantizaciones listas para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3-VL, base LiquidAI) con LoRA fusionado en capas lineales |
| Parametros totales | 2B (heredados del modelo base LFM3-VL-2B; no se detalla desglose por componente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, F16, Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); proyector de vision en F16 y Q8_0 |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (safetensors no publicado en el repositorio) |

## Arquitectura y entrenamiento

hoomi1 parte de LiquidAI/LFM3-VL-2B, un modelo multimodal de la familia LFM3 de Liquid AI que combina un modelo de lenguaje con un codificador de vision y un proyector. El ajuste fino se aplico unicamente a las capas lineales del modelo de lenguaje mediante LoRA con rango 16 y alpha 32 en bf16, fusionado posteriormente en los pesos. El codificador de vision y el proyector no se modificaron, por lo que las capacidades visuales son heredadas del modelo base.

Los datos de entrenamiento consisten en conversaciones con el agente Hoomi (hoomi-go, modo hibrido) que cubren 37 herramientas, con una distribucion del 60% en indonesio y el 40% en ingles. Se reservaron 131 filas para evaluacion. De los 4 checkpoints evaluados, se selecciono el mejor segun el conjunto reservado. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles.
- Tool calling y function calling con 37 herramientas, en el formato XML propio de LFM3 (etiquetas tool_call, function y parameter).
- Razonamiento multi-paso orientado a agentes (decision de invocar herramienta frente a responder directamente).
- Capacidad de vision heredada del modelo base (procesamiento de imagenes mediante el proyector mmproj).
- Modo de pensamiento configurable (parametro enable_thinking en la plantilla de chat, desactivado en el ejemplo de uso).
- Consistencia de idioma de respuesta mejorada respecto al base (0.857 frente a 0.524 en el conjunto reservado).

## Casos de uso

- Asistente conversacional de la app Hoomi: el modelo esta ajustado especificamente sobre conversaciones del agente Hoomi, por lo que puede gestionar dialogos multi-turno con invocacion de herramientas en indonesio e ingles de forma directa.
- Automatizacion de tareas con herramientas: con 37 herramientas entrenadas y una precision de nombre de herramienta del 0.912 en evaluacion, es adecuado para pipelines donde el modelo decide que funcion invocar y con que argumentos.
- Atencion al cliente bilingue indonesio-ingles: la mejora en consistencia de idioma (0.857 frente a 0.524 del base) lo hace util para responder en el idioma del usuario sin mezclar idiomas.
- Procesamiento de documentos con imagenes: al conservar el codificador de vision y el proyector del modelo base, puede analizar capturas, formularios o imagenes junto con texto en el flujo de un agente.
- Despliegue en edge o hardware de consumo: con cuantizaciones desde 1.05 GB (Q4_0) y 1.10 GB (Q4_K_M), cabe en GPUs de consumo y en CPUs mediante llama.cpp, ideal para asistentes locales.
- Prototipado de agentes con tool calling en entornos con recursos limitados: sirve como modelo de referencia para validar flujos de function calling en formato XML de LFM3 antes de escalar a modelos mayores.
- Integracion en servidores llama.cpp: el repositorio incluye todos los GGUF y proyectores necesarios para levantar llama-server con plantilla Jinja y modo thinking desactivado.

## Benchmarks y rendimiento

Evaluacion en el conjunto reservado de 131 filas (decodificacion greedy, transformers en bf16):

| Metrica | Base (LFM3-VL-2B) | hoomi1 |
|---|---|---|
| decision_acc | 0.748 | 0.901 |
| tool_name_acc | 0.662 | 0.912 |
| args_valid | 0.662 | 0.912 |
| answer_lang_acc | 0.524 | 0.857 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.5-2.5 GB en Q4_K_M (1.10 GB de pesos mas overhead de contexto y KV cache); alrededor de 4-5 GB en BF16/F16 (3.47 GB de pesos). El proyector de vision anade 0.20-0.38 GB cuando se procesan imagenes.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor throughput; A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas (incluso iGPU con suficiente memoria compartida en cuantizaciones Q4).
- Opciones de despliegue: llama.cpp (llama-server con --mmproj y --jinja), Ollama (formato GGUF compatible), y cualquier runtime compatible con GGUF; el repositorio esta marcado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hoomi1 | 2B | no disponible | Si (37 herramientas, formato LFM3 XML) | Si (heredada del base) | lfm1.0 | GGUF en HF |
| LiquidAI/LFM3-VL-2B | 2B | no disponible | Base sin ajuste especifico | Si | lfm1.0 | HF |
| Qwen2.5-VL-3B | 3B | no disponible en esta ficha | Si | Si | Apache 2.0 (segun conocimiento general) | HF |

La comparativa con Qwen2.5-VL-3B se incluye como referencia de categoria (modelo multimodal pequeno), pero no se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino esta orientado a un dominio muy concreto (agente Hoomi y sus 37 herramientas); fuera de ese dominio el rendimiento puede degradarse respecto al modelo base.
- Solo cubre indonesio e ingles; no hay soporte declarado para castellano ni otros idiomas.
- La licencia lfm1.0 (LFM Open License v1.0) es una licencia "other" con condiciones especificas; es necesario revisar el archivo LICENSE antes de uso comercial.
- Riesgo de alucinacion en tool calling: aunque args_valid alcanza 0.912, un 8.8% de argumentos invalidos en evaluacion implica necesidad de validacion en produccion.
- El modelo base es de 2B parametros, por lo que su capacidad de razonamiento complejo es limitada frente a modelos mayores.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar conversaciones largas.
- El formato de salida de tool calls es XML especifico de LFM3, lo que exige parseo adaptado y no es directamente compatible con esquemas OpenAI function calling sin traduccion.
- El recuento de parametros no esta verificado y el tamano del repositorio (31.7 GB) incluye todas las cuantizaciones, no un unico archivo de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Ellbendls/hoomi1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia: archivo LICENSE en el repositorio de Hugging Face
