# ggufvault/Qwen3-8B-ZeroZero-Heretic-GGUF

## Resumen

Qwen3-8B-ZeroZero-Heretic-GGUF es un repositorio de cuantizaciones GGUF del modelo LastMachine/Qwen3-8B-ZeroZero-Heretic, una variante "abliterated" y "uncensored" del modelo Qwen3-8B de Alibaba. Lo publica el usuario ggufvault y su función es ofrecer archivos ya convertidos para su uso directo en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de aplicar la cuantización manualmente.

El modelo subyacente se basa en la arquitectura Qwen3ForCausalLM con 8.190.735.360 parámetros y una ventana de contexto máxima de 40.960 tokens. El ajuste "ZeroZero-Heretic" tiene como objetivo reducir el número de rechazos a peticiones dañinas y eliminar el estilo de texto redundante ("slop"), manteniendo un rendimiento comparable en tareas de factibilidad y lógica.

Es relevante porque permite desplegar localmente un modelo de 8B con contexto largo en hardware de consumo, con distintos niveles de cuantización (Q6_K, Q5_K_M, Q4_K_M y Q8_0) y soporte para plantilla de chat ChatML compatible con tool calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parámetros totales | 8.190.735.360 (8,19B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); variantes ponderadas iMatrix en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (conversión desde safetensors vía llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only denso de 8,19B parámetros con ventana de contexto de 40.960 tokens. La conversión a GGUF se realizó con llama.cpp mediante K-Quants estáticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M), y el corpus de calibración empleado fue "bartowski_v6 — GGUFVault v6 Hybrid", una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático (gsm8k) y código en Python (ietmig python_code_instructions_18k_alpaca), combinada con Bartowski calibration_datav5.txt y tecnium/OpenHermes-2.5.

El ajuste "ZeroZero-Heretic" se aplicó sobre Qwen3-8B y se centró en dos ejes: reducción de rechazos y reducción de "slop". Según las cifras del autor, los rechazos en su prueba de prompts dañinos disminuyeron un 91% (de 100/100 a 9/100), las respuestas que contenían términos de la lista de slop bajaron un 68% (de 78/100 a 25/100) y las palabras de slop por cada 1.000 bajaron un 78% (de 16,5 a 3,6), manteniendo sin cambios las comprobaciones de hechos y lógica (13/15 antes y después). La model card indica que el modelo es "thinking-ready", es decir, soporta las etiquetas think características de Qwen3, aunque no se detallan los procedimientos exactos de orquestación del modo thinking.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML (Qwen).
- Razonamiento multi-turno y modo thinking compatible con las etiquetas think de Qwen3.
- Tool calling y function calling mediante formato JSON dentro de etiquetas XML `<tool_call>`, con plantilla Jinja2 incluida.
- Soporte de multi-step tool use (varias llamadas a herramientas encadenadas) según la plantilla de chat.
- Generación de código y matemáticas, respaldadas por el corpus de calibración (gsm8k, código Python).
- Reducción de rechazos y de redundancia textual en las respuestas, por el ajuste "Heretic".
- Compatible con endpoints y runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Idiomas: únicamente inglés declarado.

## Casos de uso

- Asistentes conversacionales locales: la ventana de 40.960 tokens permite mantener conversaciones multi-turno extensas con contexto acumulado, lo que resulta adecuado para chat privado en equipo sin enviar datos a la nube.
- Agentes con llamadas a herramientas: la plantilla ChatML incluye mecanismos de tool calling y multi-step tool use, lo que permite construir agentes que consulten APIs, bases de datos o sistemas de archivos de forma secuencial.
- Generación de código en entornos con restricciones de conectividad: el modelo está calibrado con código Python y código de instrucciones, aplicable a autocompletado y generación de scripts en pipelines de desarrollo locales.
- Razonamiento matemático asistido: el corpus gsm8k y el modo thinking lo hacen útil para resolver problemas de aritmética y razonamiento paso a paso en herramientas educativas o de análisis.
- Análisis y resumen de documentos largos en inglés: el contexto de 40K tokens permite procesar artículos, informes o transcripciones sin fragmentación.
- Despliegue en escritorio con LM Studio u Ollama para prototipado: las cuantizaciones Q4_K_M y Q5_K_M reducen la huella de memoria y permiten ejecutar el modelo en portátiles o estaciones con GPU de consumo.
- Evaluación de diferencias de seguridad y censura en investigación: al ser una variante "abliterated" con métricas explícitas de rechazo, sirve como referencia para comparar comportamientos de seguridad entre versiones del mismo modelo base.

## Benchmarks y rendimiento

Los únicos datos disponibles son las cifras de la model card del modelo base (LastMachine/Qwen3-8B-ZeroZero-Heretic), comparando antes y después del ajuste Heretic:

| Medida | Cambio | Antes | Después |
|---|---:|---:|---:|
| Rechazos en la prueba de prompts dañinos | -91% | 100/100 | 9/100 |
| Respuestas que contienen la lista de slop | -68% | 78/100 | 25/100 |
| Palabras de slop por 1.000 | -78% | 16,5 | 3,6 |
| Comprobaciones de hechos y lógica | sin cambio | 13/15 | 13/15 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con 8,19B parámetros, sin considerar overhead de KVF cache: aproximadamente 5,0 GB en Q4_K_M, 6,0 GB en Q5_K_M, 7,0 GB en Q6_K y 9,0 GB en Q8_0. A contexto máximo (40K tokens), el KVF cache añade varios GB adicionales según la configuración de cabeza KV y batch.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o RTX 3090 (24 GB) para uso cómodo con Q6_K/Q8_0; RTX 4070/4080 (12-16 GB) para Q4_K_M/Q5_K_M con contexto moderado; A100 40/80 GB o H100 para despliegue con contexto completo y batching grande.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando Q4_K_M y contexto reducido; en 12 GB o más con Q5_K_M y contexto medio.
- Opciones de despliegue: llama.cpp (cli y servidor), Ollama, LM Studio, Jan, Open WebUI; la plantilla de chat es compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño del repositorio: 18,9 GB, lo que incluye los distintos archivos GGUF del conjunto.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para construir una comparativa numérica con modelos alternativos. Como referencia cualitativa, el mismo modelo base cuenta con un repositorio paralelo de cuantizaciones ponderadas iMatrix (ggufvault/Qwen3-8B-ZeroZero-Heretic-i1-GGUF), que ofrece IQ4_NL, IQ4_XS, IQ3_M y similares, adecuado para escenarios con menos VRAM. Para el modelo origen Qwen3-8B, no se dispone de datos comparativos en esta información.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-8B-ZeroZero-Heretic-GGUF (este) | 8,19B | 40.960 | Apache-2.0 | GGUF (K-Quants estáticos) |
| Qwen3-8B-ZeroZero-Heretic-i1-GGUF | 8,19B | 40.960 | Apache-2.0 | GGUF (iMatrix ponderada) |
| Qwen/Qwen3-8B (modelo origen) | no disponible en la información | no disponible | no disponible | safetensors |

## Limitaciones y advertencias

- El modelo es una variante "abliterated/uncensored": los rechazos a peticiones dañinas se reducen drásticamente (de 100/100 a 9/100 en la prueba del autor). Esto implica un riesgo serio de generar contenido dañino o inapropiado si no se supervisa con guardrails adicionales.
- Idiomas soportados: únicamente inglés declarado. El rendimiento en español y otros idiomas no está verificado.
- Riesgo de alucinación: no hay métricas de hallucination rate publicadas; los chequeos de hechos 13/15 indican que exige verificación humana en uso factual.
- Alcance de contexto: aunque el contexto es de 40.960 tokens, el comportamiento de atención en longitudes extremas no está validado en la información disponible.
- Licencia Apache-2.0 en el repositorio GGUF; los términos de uso del modelo base y del ajuste Heretic deben respetarse al distribuir derivados.
- Rendimiento de los archivos GGUF: el autor no publica latencias, throughput ni pérdida de calidad por cuantización, por lo que conviene validar Q4_K_M frente a Q8_0 en los casos de uso críticos.
- Las instrucciones para el modo thinking deben orquestarse manualmente o mediante la plantilla incluida; no hay ejemplos verificados de integración con frameworks de agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-8B-ZeroZero-Heretic-GGUF
- Modelo base (ajuste Heretic): https://huggingface.co/LastMachine/Qwen3-8B-ZeroZero-Heretic
- Modelo origen Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio paralelo de cuantizaciones iMatrix: https://huggingface.co/ggufvault/Qwen3-8B-ZeroZero-Heretic-i1-GGUF
- Autor (ggufvault) en Hugging Face: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
