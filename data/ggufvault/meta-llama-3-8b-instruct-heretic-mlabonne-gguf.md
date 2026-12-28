# ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-GGUF

## Resumen
`ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-GGUF` es un repositorio de cuantizaciones GGUF (K-Quants estáticos: Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp a partir de `lenalibon/Meta-Llama-3-8B-Instruct-heretic-mlabonne`, una variante "heretic" (abliterada/decensored) del Llama 3 8B Instruct de Meta.

El modelo resuelve un caso de uso muy concreto: disponer de un asistente conversacional de 8.030.261.248 parámetros ejecutable en local con una reducción drástica de rechazos respecto al modelo original, pasando de 98/100 rechazos a 6/100 con una divergencia KL de 0,0799.

Es relevante ahora porque los pesos están empaquetados en formato GGUF con plantilla de chat Llama 3 embebida, listos para Ollama, llama.cpp, LM Studio, Jan u Open WebUI, y con un Q4_K_M de 5,36 GB que cabe en GPUs de consumo. La arquitectura es LlamaForCausalLM con 8.192 tokens de contexto y soporte exclusivamente en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parámetros totales | 8.030.261.248 (8,03 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | GGUF estático K-Quant: Q6_K (6,88 GB), Q5_K_M (6,10 GB), Q4_K_M (5,36 GB); también Q8_0 mencionado en el método; iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | inglés (en) |
| Licencia | llama3 |
| Formato de pesos | GGUF (también etiquetado con librería transformers en el Hub) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only denso de 8,03 B parámetros con la arquitectura estándar Llama 3 (LlamaForCausalLM), contexto máximo de 8.192 tokens y plantilla de chat Llama 3 con tokens de parada `<|eot_id|>` y `<|eom_id|>`. No se ha publicado en la información disponible ningún detalle sobre el número de tokens de entrenamiento, la composición del dataset del modelo base ni el uso de RLHF o DPO.

La variante "heretic" proviene de un proceso de abliteración/decensored aplicado sobre Llama 3 8B Instruct: la model card reporta una divergencia KL de 0,0799 frente a una referencia y una reducción de rechazos de 98/100 a 6/100. La cuantización de ggufvault emplea conversión K-Quant estática mediante llama.cpp y un corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid: chat, herramientas, código y cadena de razonamiento) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los valores de muestreo por defecto indicados son temperature=0,6 y top_p=0,9.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla de chat Llama 3 (`--jinja` ready).
- Razonamiento y matemáticas básicas, con el corpus de calibración incluyendo ejemplos de GSM8K.
- Generación de código, con ejemplos de instrucciones en Python en el corpus de calibración.
- Tool calling / function calling: el corpus de calibración incorpora datos de herramientas y la etiqueta de plantilla incluye `<|eom_id|>` para soporte de uso de herramientas.
- Respuestas con menor tasa de rechazos que el modelo base original (6/100 frente a 98/100).
- Idioma: únicamente inglés.
- No se han declarado capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Asistentes conversacionales locales sin filtros corporativos: el modelo puede mantener diálogos multi-turno con hasta 8.192 tokens de contexto y, según la model card, rechaza solo 6 de cada 100 peticiones, lo que resulta útil para prototipos de investigación sobre comportamiento de modelos alineados.
- Investigación sobre abliteración y alineación: como checkpoint cuantizado de una variante heretic, permite reproducir mediciones de divergencia KL (0,0799) y tasas de rechazo en máquinas de consumo con Q4_K_M de 5,36 GB.
- Generación de código asistida en entornos de desarrollo local: puede integrarse en plugins de editores que consuman GGUF vía llama.cpp u Ollama, aprovechando los datos de código Python del corpus de calibración.
- Redacción y resumen en inglés sobre documentos: la ventana de 8.192 tokens permite procesar artículos o informes medios en una sola pasada sin necesidad de recuperación externa.
- Pruebas de pipelines de tool calling en agentes: la plantilla Llama 3 con `<|eom_id|>` permite validar flujos de function calling antes de migrar a modelos mayores, ejecutando en hardware modesto.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece tres niveles K-Quant (Q6_K, Q5_K_M, Q4_K_M) con tamaños conocidos, ideal para medir el impacto de la cuantización en precisión y latencia en una tarea fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas cifras reportadas en la model card son las del modelo base antes de cuantizar:

| Métrica | Este modelo (base) | meta-llama/Meta-Llama-3-8B-Instruct |
|---|---|---|
| Divergencia KL | 0,0799 | 0 (por definición) |
| Rechazos | 6/100 | 98/100 |

## Requisitos de hardware
- VRAM mínima estimada según archivo, tal como indica la model card: Q4_K_M 5,36 GB (~requiere ~5,4 GB de RAM/VRAM), Q5_K_M 6,10 GB (~7,4 GB), Q6_K 6,88 GB (~8,4 GB).
- GPU recomendadas: RTX 4090, A100 o H100 sobran para cualquier cuantización; una RTX 3090 o RTX 4080 con 12-16 GB es suficiente para Q6_K con contexto reducido.
- Cabe en GPU de consumo: sí, en cualquier tarjeta de 8 GB o más con Q4_K_M y ventana de contexto moderada; Q6_K encaja cómodamente en 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio también está etiquetado para transformers y endpoints compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Restricciones de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este GGUF (heretic-abliterated) | 8,03 B | 8.192 | 6/100 rechazos, KL 0,0799 | llama3 | GGUF en Hugging Face |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8.192 | 98/100 rechazos | llama3 | Pesos originales en Hugging Face |
| lenalibon/Meta-Llama-3-8B-Instruct-heretic-mlabonne | 8,03 B | 8.192 | no disponible (modelo base de esta cuantización) | llama3 | Hugging Face |
| ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-i1-GGUF | 8,03 B | 8.192 | no disponible | llama3 | iQuants (IQ4_NL, IQ4_XS, IQ3_M) en Hugging Face |

No se han proporcionado datos de rendimiento comparativo de otros modelos abliterados de terceros en la información disponible.

## Limitaciones y advertencias
- La abliteración puede degradar la calidad del razonamiento o la coherencia al eliminar capas de seguridad; la divergencia KL de 0,0799 indica desviación respecto a la referencia.
- Mayor riesgo de generar contenido sensible o inapropiado: los datos de la model card muestran reducción de rechazos a 6/100, lo que implica que puede producir contenido que el modelo original rechazaría.
- Riesgo de alucinación estándar en modelos de 8 B, no cuantificado en la información disponible.
- Idioma: solo inglés; no hay soporte declarado de otros idiomas.
- Contexto máximo de 8.192 tokens; las cuantizaciones agresivas y contextos largos aumentan la VRAM necesaria más allá del tamaño del archivo.
- Restricciones de licencia llama3: conviene revisar los términos de uso comercial y la política de atribución que impone la licencia de Meta; la modelación adicional "heretic" puede entrar en conflicto con las condiciones de la licencia original, que deben verificarse antes de uso en producción.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-28; no hay historial de validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-GGUF
- Modelo base: https://huggingface.co/lenalibon/Meta-Llama-3-8B-Instruct-heretic-mlabonne
- Repositorio de cuantizaciones iQuants: https://huggingface.co/ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-i1-GGUF
- Organización: https://huggingface.co/ggufvault
- Llama 3 8B Instruct original: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
