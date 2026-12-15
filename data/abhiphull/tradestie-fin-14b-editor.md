# abhiphull/Tradestie-Fin-14B-Editor

## Resumen

Tradestie-Fin-14B-Editor es un modelo de lenguaje de 14.770 millones de parámetros especializado en periodismo financiero institucional y síntesis editorial de investigación de renta variable. Lo desarrolla abhiphull (Tradestie) como modelo insignia de una suite de nueve modelos financieros bajo licencia Apache 2.0, y se construye mediante ajuste fino sobre Qwen/Qwen2.5-14B-Instruct con un proceso en dos etapas: SFT y DPO antitrastornos.

El modelo aborda un problema concreto que los especialistas más pequeños de la suite (3B-8B) no resuelven bien: la redacción de ensayos institucionales largos que comparan varias compañías. En esos casos los modelos pequeños derivan hacia un sesgo de cobertura 80/20 entre tickers, aperturas robóticas, repeticiones de ticker o cifras de segmento inventadas. Este modelo se entrena específicamente para mantener simetría 50/50 en comparaciones, no inventar cifras ni URL externas, y conectar el cálculo de Reverse DCF con la mezcla de segmentos operativos y el moat.

Es relevante ahora porque ofrece una alternativa abierta y con licencia permisiva para tareas de redacción y auditoría de investigación financiera, con una ventana de contexto de 8.192 tokens y un enfoque explícito en trazabilidad de datos de entrenamiento (documentos públicos de la Reserva Federal, filings SEC 10-K y memorandos propios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-14B-Instruct) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (según la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-14B-Instruct, un transformer decoder-only denso de 14B parámetros. El ajuste se realiza en dos etapas. La primera es SFT con 611 ejemplos de periodismo institucional sin fuga de datos, resúmenes macro del Beige Book de la Reserva Federal, análisis de eficiencia operativa y comparaciones 50/50, con enmascaramiento de pérdida solo en el turno del asistente, `max_seq_length=8192` y un 0 % de filas descartadas. La segunda etapa es DPO con 210 pares de preferencia diseñados para eliminar aperturas robóticas, bucles de repetición de ticker, cifras de segmento inventadas, URL externas fabricadas, banners de IA y sesgo de comparación 80/20, con `max_prompt_length=4096` y un 0 % de prompts truncados.

La procedencia de datos se declara como 100 % limpia legalmente: prosa del Beige Book de la Reserva Federal, filings SEC 10-K públicos, memorandos verificados de Reverse DCF y eficiencia operativa, y pares DPO de antitrastornos. El autor afirma que cada registro pasa comprobaciones automáticas de fuga y que no se usan noticias con derechos de autor ni datos de proveedores externos. No se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con registro editorial financiero institucional.
- Redacción de ensayos comparativos entre dos compañías con simetría 50/50 forzada.
- Análisis de Reverse DCF, crecimiento implícito, intensidad de CapEx y conversión de FCF.
- Análisis de moat, arquetipos de calidad y mezcla de segmentos operativos.
- Síntesis de prosa macro a partir de material tipo Beige Book.
- Modo de crítica y reescritura editorial: audita borradores existentes en fidelidad numérica, equilibrio, concisión y contexto de riesgo/moat.
- Restricción entrenada para no inventar cifras de segmento, URL externas ni precios objetivo no verificados.
- Conversacional con plantilla de chat (apply_chat_template) y rol de sistema.
- No se documentan tool calling, function calling, modo thinking, visión, audio ni capacidades de agente multi-paso.

## Casos de uso

- Redacción de notas de renta variable comparativas: el modelo produce un lede equilibrado entre dos tickers (por ejemplo MSFT frente a GOOGL) con cobertura 50/50, evitando el sesgo 80/20 típico de modelos más pequeños.
- Auditoría editorial de borradores de research: se le pasa un texto existente y devuelve crítica sobre fidelidad numérica, equilibrio entre compañías, concisión de prosa y ausencia de contexto de riesgo o moat.
- Resúmenes macro institucionales: síntesis de prosa tipo Beige Book en párrafos publicables, aprovechando los 8.192 tokens de contexto para incluir varios documentos de entrada.
- Comunicación de eficiencia operativa: explicación de métricas como intensidad de CapEx, conversión de FCF y apalancamiento operativo en la nube, conectadas a la valoración.
- Generación de contenido para newsletters o blogs financieros: producción de texto con registro periodístico a partir de un memorando de datos proporcionado por el usuario, con instrucción explícita de no inventar cifras.
- Revisión de consistencia en informes de analista: detección de aperturas robóticas, repeticiones de ticker y banners de IA antes de publicar, gracias al entrenamiento DPO antitrastornos.
- Preparación de material educativo financiero: explicación de conceptos de Reverse DCF y moat con lenguaje editorial, orientada a formación interna de equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 28-30 GB solo para pesos, más overhead de contexto y activaciones; en la práctica se recomienda una GPU de 40 GB o más para 8.192 tokens de contexto.
- Cuantización a 8 bits: alrededor de 15-16 GB de pesos, viable en GPUs de 24 GB con contexto reducido.
- Cuantización a 4 bits: alrededor de 8-9 GB de pesos, viable en RTX 4090 (24 GB) y GPUs consumer de 16 GB o más con contexto moderado.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 o A6000 para desarrollo y pruebas con cuantización.
- Cabe en GPU consumer: sí, con cuantización 4 u 8 bits en RTX 4090, RTX 3090 o similares; en bfloat16 completo no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (tag `text-generation-inference` en el Hub) y endpoints compatibles; no se documentan recetas para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-14B-Editor | 14,77B | 8.192 | Apache 2.0 | Edición financiera institucional y comparaciones 50/50 | Hugging Face |
| Qwen2.5-14B-Instruct (base) | 14,77B | 32.768 (según el modelo base) | Apache 2.0 | Instrucciones generales | Hugging Face |
| Tradestie-Fin-8B-Instruct | 8B | No disponible | Apache 2.0 | Q&A financiero general y razonamiento de opciones | Hugging Face |
| Tradestie-Fin-7B-Editorial-Critic | 7B | No disponible | Apache 2.0 | Crítica de equilibrio narrativo y estructura | Hugging Face |

El modelo base Qwen2.5-14B-Instruct ofrece mayor contexto y capacidades generales, pero no está especializado en registro editorial financiero ni en simetría 50/50. Los modelos más pequeños de la suite son especialistas en tareas concretas (valuación, macro, JSON) y, según el autor, fallan en ensayos largos multi-compañía. No se dispone de comparativas con otros modelos financieros abiertos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El contexto de 8.192 tokens es menor que el del modelo base Qwen2.5-14B-Instruct, lo que limita el tamaño de los documentos de entrada.
- Riesgo de alucinación: aunque el entrenamiento DPO está orientado a reducir cifras y URL inventadas, no hay garantía formal y el modelo puede generar afirmaciones no verificadas si el memorando de entrada es incompleto.
- Sesgos conocidos: no se documentan sesgos específicos, pero el corpus de entrenamiento (Beige Book, filings SEC 10-K) refleja el sesgo de las fuentes públicas estadounidenses.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales, pero el propio autor declara que el modelo es solo para fines educativos, académicos y de investigación y que no constituye asesoramiento de inversión.
- Uso en producción: no se han publicado benchmarks ni evaluaciones independientes; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.
- No se documentan capacidades de tool calling ni de agente, lo que limita su integración en pipelines automatizados que requieran llamadas a funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-14B-Editor
- Página de la suite Tradestie Open Finance LLM: https://tradestie.com/tools/open-finance-llm/
- Tradestie-Fin-8B-Orchestrator: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Orchestrator
- Tradestie-Fin-8B-Instruct: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Instruct
- Tradestie-Fin-7B-Valuation: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Valuation
- Tradestie-Fin-7B-Macro: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Macro
- Tradestie-Fin-7B-Quant-Critic: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Quant-Critic
- Tradestie-Fin-7B-Editorial-Critic: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Editorial-Critic
- Tradestie-Fin-7B-Trader: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Trader
- Tradestie-Fin-3B-JSON: https://huggingface.co/abhiphull/Tradestie-Fin-3B-JSON
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
