# 96kevinli29/Qwen3-4B-R1-SFT

## Resumen

Qwen3-4B-R1-SFT es un ajuste fino de Qwen3-4B-Base desarrollado por Hongyang Li en colaboración con la Sea-Fill Community. Se trata de un modelo denso de 4.411 millones de parámetros entrenado mediante SFT de parámetros completos sobre 5.878 soluciones matemáticas generadas por DeepSeek-R1, extraídas de un subconjunto de 45k problemas filtrado por calidad de OpenR1-Math-220k. Su propósito es doble: enseñar al modelo base el formato de razonamiento largo con etiquetas think y respuesta final en `\boxed{}`, y servir como punto de partida para destilación on-policy.

El modelo no está pensado como asistente general, sino como componente intermedio en una cadena de destilación: el autor lo utiliza como profesor para generar trayectorias que luego alimentan un segundo modelo (Qwen3-4B-Qwen3-8B-OPD-Distill). Su relevancia actual radica en que demuestra que un SFT relativamente pequeño y barato sobre un modelo de 4B puede mejorar sustancialmente el rendimiento en matemáticas (por ejemplo, GSM8K pasa de 76,0 a 90,0 pass@1) antes de aplicar técnicas más costosas como la destilación on-policy.

La arquitectura subyacente es la de Qwen3-4B-Base, un transformer denso con atención estándar y ventana de contexto nativa de 32.768 tokens en la configuración de uso recomendada por el autor. La licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable en entornos de producción sin restricciones comerciales adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion de uso recomendada, `max_model_len=32768`) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; admite cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer denso decoder-only de aproximadamente 4,4 mil millones de parámetros. Sobre esta base se aplicó un ajuste fino supervisado (SFT) de parámetros completos durante 2 épocas con learning rate 2e-5 y scheduler coseno. El conjunto de entrenamiento lo forman 5.878 soluciones matemáticas escritas por DeepSeek-R1, seleccionadas de un subconjunto de 45k problemas filtrado por calidad de OpenR1-Math-220k, restringiendo cada solución a un máximo de 2.048 tokens (media de 1.527 tokens). No se aplicaron técnicas de RLHF ni DPO; el objetivo del SFT es puramente formativo: cerrar el bloque de razonamiento y emitir una respuesta final dentro de `\boxed{}`.

El formato de chat sigue la plantilla de Qwen: el turno del asistente se compone de un bloque de razonamiento delimitado por etiquetas think seguido de la solución final, y se añade un sufijo al prompt del usuario pidiendo razonamiento paso a paso y respuesta en `\boxed{}`. El token de fin de secuencia se fija a `<|im_end|>`. No se documentan innovaciones arquitectónicas propias (atención lineal, decodificación especulativa, MoE, etc.); la contribución es el procedimiento de destilación y el formato de razonamiento enseñado.

## Capacidades

- Generación de texto con razonamiento matemático paso a paso en modo thinking (bloque de razonamiento delimitado por etiquetas think).
- Resolución de problemas de matemáticas de competición (AMC, AIME) y aritmética de nivel escolar (GSM8K).
- Razonamiento algorítmico y tareas de BBH evaluadas (conteo de objetos, ordenación de palabras, lenguajes de Dyck).
- Emisión de respuesta final estructurada dentro de `\boxed{}`, lo que facilita el parseo automático.
- Soporte de conversación multi-turno mediante la plantilla de chat de Qwen.
- No incluye entrenamiento específico para tool calling ni function calling.
- No incluye capacidades de visión, audio ni agentes multi-paso.
- Capacidades multilingües limitadas: el modelo está etiquetado únicamente para inglés (`en`).

## Casos de uso

- Generación de datos sintéticos de razonamiento matemático: el modelo produce cadenas de pensamiento largas y respuestas finales parseables, útiles para construir datasets de entrenamiento de modelos más pequeños.
- Profesor en pipelines de destilación on-policy: tal como lo usa el autor, se puede emplear para generar trayectorias que luego se filtran y se usan para entrenar otro modelo (por ejemplo, el Qwen3-4B-Qwen3-8B-OPD-Distill).
- Evaluación de pipelines de razonamiento matemático: su formato estricto (cierre de etiquetas think y respuesta en `\boxed{}`) permite validar sistemas de scoring automático y de presupuesto de tokens.
- Tutoría automática de matemáticas a nivel escolar y de competición: con prompts adecuados, resuelve problemas de GSM8K y AMC23 con pasos intermedios auditables.
- Benchmarking de infraestructura de inferencia: al requerir hasta 30.720 tokens de generación en problemas difíciles, sirve para medir throughput y latencia de despliegues vLLM con contextos largos.
- Investigación en formatos de razonamiento: permite estudiar cómo el SFT sobre soluciones de un modelo mayor (DeepSeek-R1) transfiere estilo y precisión a un modelo base de 4B.
- Generación de soluciones paso a paso para revisión humana en entornos educativos, gracias a la separación explícita entre razonamiento y respuesta final.

## Benchmarks y rendimiento

Resultados publicados por el autor en modo thinking, temperatura 0,6, scoring estricto (la respuesta debe terminar, cerrar el bloque de razonamiento y dar la respuesta correcta). Se reporta pass@1 / pass@120 en % para GSM8K, AMC23 y AIME 2026, y pass@1 / pass@8 para BBH. Presupuesto de respuesta: 30.720 tokens para AMC23 y AIME 2026, 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras cada uno).

| Modelo | GSM8K | AMC23 | AIME 2026 | BBH (pass@1 / pass@8) |
|---|---|---|---|---|
| Qwen3-4B-Base | 76,0 / 99,0 | 43,5 / 92,5 | 8,2 / 40,9 | 22,4 / 53,2 |
| Qwen3-4B-R1-SFT (este modelo) | 90,0 / 98,5 | 54,4 / 95,0 | 15,8 / 55,7 | 40,6 / 63,3 |
| Qwen3-4B-Qwen3-8B-OPD-Distill | 89,2 / 97,0 | 72,2 / 95,0 | 31,3 / 73,1 | 47,4 / 69,3 |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16/FP16): aproximadamente 8,8 GB solo para pesos, más overhead de KV cache; con contexto de 32.768 tokens se recomienda al menos 24 GB.
- En cuantización de 8 bits: en torno a 4,5-5 GB de pesos; en 4 bits: en torno a 2,5-3 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para despliegues con contexto completo y lotes grandes; L40S o RTX 6000 Ada como alternativas de 48 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con contexto reducido, y en RTX 3090/4080 con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM (recomendado por el autor, con `max_model_len=32768`), transformers, TGI (el modelo incluye el tag `text-generation-inference`); llama.cpp/Ollama no están documentados oficialmente para esta versión.
- Latencia y throughput: no disponibles en la información proporcionada; el uso de hasta 30.720 tokens de generación en problemas difíciles implica latencias altas en modo thinking.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (pass@1) | AMC23 (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-R1-SFT | 4,41B denso | 32.768 | 90,0 | 54,4 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | ~4B denso | 32.768 (nativo Qwen3) | 76,0 | 43,5 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Qwen3-8B-OPD-Distill | 4,41B denso | 32.768 (configuración análoga) | 89,2 | 72,2 | no disponible en la información proporcionada | Hugging Face |

La comparativa se limita a los modelos reportados por el autor; no se dispone de datos de benchmarks de otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matemático: no está ajustado para seguridad conversacional, tool use ni tareas generales de asistente.
- Riesgo de alucinación en razonamientos largos: al ser un modelo pequeño con salidas muy extensas, algunas respuestas a problemas difíciles agotan el presupuesto de tokens antes de cerrar el bloque de razonamiento y dar la respuesta, lo que se cuenta como fallo en el scoring estricto.
- Idiomas: etiquetado solo para inglés; el rendimiento en castellano u otros idiomas no está evaluado ni garantizado.
- Contexto: la ventana recomendada es de 32.768 tokens; superarla puede degradar el rendimiento o provocar errores en vLLM.
- Formato rígido: requiere el sufijo de prompt y la plantilla de chat de Qwen; usarlo fuera de ese formato puede producir salidas mal formadas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad del despliegue recae en el integrador.
- Sin datos publicados sobre sesgos; al derivar de Qwen3-4B-Base y de soluciones de DeepSeek-R1, puede heredar sesgos de ambos.
- No recomendado como modelo de producción para atención al cliente ni agentes sin un ajuste adicional específico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-R1-SFT
- Modelo destilado a partir de este: https://huggingface.co/96kevinli29/Qwen3-4B-Qwen3-8B-OPD-Distill
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Organización Qwen: https://huggingface.co/Qwen
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
