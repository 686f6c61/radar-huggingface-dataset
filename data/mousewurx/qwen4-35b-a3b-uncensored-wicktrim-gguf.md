# MouseWurX/Qwen4-35B-A3B-Uncensored-WickTrim-GGUF

## Resumen

MouseWurX/Qwen4-35B-A3B-Uncensored-WickTrim-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B-Uncensored, una variante sin censura del Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba. El modelo original es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales, 256 expertos (8 activos por token, aproximadamente 3.000 millones de parámetros activos), 40 capas que combinan gated delta-net y atención dispersa, una tabla de n-gramas extensa y una ventana de contexto de 1 millón de tokens. La variante Uncensored elimina los rechazos mediante ablación direccional sobre 78 tensores (escritores residuales de las capas 8 a 33), manteniendo el resto de pesos idénticos a los originales de Qwen.

La contribución específica de esta ficha es el método de cuantización WickTrim, que redistribuye los bits entre tensores (atención, salidas de atención lineal, expertos enrutados y expertos compartidos) para reducir la divergencia KL respecto al modelo BF16 completo en comparación con las cuantizaciones estándar de llama.cpp del mismo tamaño. Se ofrecen archivos de 3 bits (25,82 GB, para tarjetas de 16 GB) y 4 bits (30,85 GB, para tarjetas de 24 GB o superiores), además de una variante con redondeo aprendido (WICK-3-R) que mejora aún más la fidelidad. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas que combinan gated delta-net y atención dispersa; 256 expertos (8 activos por token); tabla de n-gramas |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | ~3B (8 de 256 expertos) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | GGUF: WICK-3-IQ3_XXS (3 bits), WICK-4-IQ4_XS (4 bits), WICK-3-R-IQ3_XXS (3 bits con redondeo aprendido) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 256 expertos y 8 activos por token, lo que resulta en aproximadamente 3.000 millones de parámetros activos sobre un total de 35.000 millones. Consta de 40 capas que alternan mecanismos de gated delta-net (atención lineal) y atención dispersa, e incorpora una tabla de n-gramas de gran tamaño. La ventana de contexto alcanza 1 millón de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La variante Uncensored fue producida por OpenUncensored mediante ablación direccional: se modificaron 78 tensores correspondientes a los escritores residuales de las capas 8 a 33, dejando el resto de los pesos byte a byte idénticos a los de Qwen. La cuantización WickTrim de MouseWurX no altera la arquitectura ni los pesos más allá del proceso de cuantización: mantiene todos los expertos y aplica una asignación de precisión mixta (mixed-precision) que concentra los bits en las partes donde más impactan (atención, salidas de atención lineal, expertos enrutados y compartidos), mientras que la tabla de n-gramas, la tabla de tokens y la cabeza de salida permanecen como en el archivo estándar de llama.cpp. La variante WICK-3-R añade un paso de redondeo aprendido que considera cómo interactúan las columnas de cada peso (medido sobre texto de Wikipedia y código fuente) para elegir códigos y escalas que minimicen el cambio en la salida real de la capa.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Razonamiento matemático y generación de código (capacidades heredadas del modelo base Qwen4-35B-A3B).
- Soporte de tool calling y function calling (el modelo base está orientado a agentes; la model card menciona "tool work" en las mediciones).
- Capacidades de agente y razonamiento multi-paso, con contexto de hasta 1M tokens.
- Capacidades multilingües: no se detallan los idiomas soportados en la información disponible.
- Modo "uncensored": se han eliminado los rechazos mediante ablación direccional, lo que permite respuestas sin las restricciones de seguridad originales.
- Solo modelo de texto (la model card indica "Text model only").

## Casos de uso

- Agente local autónomo: el modelo fue elegido por el autor para un agente local; su contexto de 1M tokens y el soporte de tool calling permiten gestionar sesiones largas con múltiples llamadas a herramientas sin perder el hilo.
- Generación de código en producción: puede integrarse en pipelines de CI/CD para autocompletado, revisión de código o generación de tests, aprovechando su capacidad de tool calling y su contexto extenso para incluir archivos completos.
- Asistente conversacional sin restricciones de contenido: útil en entornos de investigación donde se necesita explorar temas sensibles sin que el modelo emita rechazos, gracias a la ablación direccional aplicada.
- Procesamiento de documentos largos: con 1M tokens de contexto, puede resumir, extraer información o responder preguntas sobre libros completos, informes extensos o bases de código grandes en una sola pasada.
- Despliegue en hardware de consumo: las cuantizaciones de 3 bits (25,82 GB) y 4 bits (30,85 GB) permiten ejecutar el modelo en tarjetas de 16 GB y 24 GB respectivamente mediante llama.cpp, facilitando su uso en estaciones de trabajo locales.
- Evaluación de cuantizaciones y métodos de compresión: los archivos WickTrim incluyen métricas de divergencia KL frente al BF16, lo que los convierte en referencia para investigar técnicas de cuantización de precisión mixta.
- Razonamiento multi-paso con herramientas: el modelo puede encadenar llamadas a funciones y mantener estado a lo largo de conversaciones largas, adecuado para automatización de flujos de trabajo.

## Benchmarks y rendimiento

La model card proporciona métricas de divergencia KL (KLD) frente al modelo BF16 completo, medidas sobre wikitext-2 y sobre las propias respuestas del modelo en tareas de herramientas (solo las palabras generadas por el modelo, excluyendo el prompt y la salida de herramientas). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Archivo | Tamaño | KLD wikitext-2 | Misma palabra top | KLD en respuestas propias | Archivo stock equivalente | KLD stock (wikitext-2) | KLD stock (respuestas) |
|---|---|---|---|---|---|---|---|
| WICK-3-IQ3_XXS | 25,82 GB | 0,180 | 82,8% | 0,041 | IQ3_XXS | 0,268 | 0,074 |
| WICK-4-IQ4_XS | 30,85 GB | 0,066 | 89,6% | 0,015 | IQ4_XS | 0,096 | 0,025 |
| WICK-3-R-IQ3_XXS | 25,82 GB | 0,162 | 83,8% | no disponible | IQ3_XXS | 0,268 | 0,074 |

Además, para WICK-3-R se reporta KLD sobre código: 0,184, frente a 0,192 del archivo WickTrim sin redondeo aprendido y 0,242 del archivo stock.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de 3 bits ocupa 25,82 GB y está pensado para tarjetas de 16 GB (según la model card, "the 3-bit file is for 16 GB cards"); el de 4 bits ocupa 30,85 GB y está pensado para tarjetas de 24 GB o superiores. La VRAM real necesaria incluye overhead del runtime, por lo que los tamaños de archivo son orientativos.
- GPU recomendadas: la model card menciona pruebas en L40S, 4x H200 y una H200. No se especifican otras GPU.
- Compatibilidad con GPU de consumo: sí, según la model card, en tarjetas de 16 GB (para el archivo de 3 bits) y de 24 GB o más (para el de 4 bits).
- Opciones de despliegue: llama.cpp (formato GGUF). La model card menciona "endpoints_compatible" en los tags.
- Latencia y throughput: se reportan velocidades de escritura para el archivo de 4 bits: 134,7 tokens/s en L40S (frente a 146,1 del stock IQ4_XS), 172,5 tokens/s en 4x H200 (frente a 180,6) y 175 tokens/s en una H200 (frente a 177). Para el archivo de 3 bits no se proporcionan datos de velocidad. La model card indica que el rendimiento en tarjetas de consumo y las puntuaciones en tareas no están probados en su laboratorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales, ~3B activos | 1M | Apache-2.0 | BF16 (safetensors) | Modelo base de Qwen, con censura estándar |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, ~3B activos | 1M | Apache-2.0 | BF16 (safetensors) | Variante sin censura mediante ablación direccional |
| MouseWurX/Qwen4-35B-A3B-Uncensored-WickTrim-GGUF | 35B totales, ~3B activos | 1M | Apache-2.0 | GGUF (3 y 4 bits) | Cuantización WickTrim del anterior, con menor KLD que las cuantizaciones stock de llama.cpp |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al tratarse de un modelo sin censura, es probable que reproduzca sesgos presentes en los datos de entrenamiento sin los filtros de seguridad habituales.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; como cualquier modelo de lenguaje, puede generar información incorrecta.
- Limitaciones de contexto o idioma: se desconoce la lista de idiomas soportados; el contexto es de 1M tokens, pero no se detallan limitaciones prácticas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la variante Uncensored elimina los rechazos, lo que puede tener implicaciones legales o éticas según el uso; el autor no ofrece garantías.
- Caveats para producción: el archivo de 4 bits es más lento que el stock IQ4_XS en algunas GPU (92% de velocidad en L40S, 96% en 4x H200, 99% en una H200); la model card indica que el rendimiento en tarjetas de consumo y las puntuaciones en tareas no están probados. La cuantización de 3 bits está pensada para 16 GB, pero el tamaño del archivo (25,82 GB) supera esa cifra, por lo que se requiere gestión de memoria (offload) o hardware con más VRAM. La model card advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-WickTrim-GGUF
- Modelo base (Uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Vídeo explicativo de WickTrim: https://www.youtube.com/watch?v=-PIdIcnToFA
- Paper de WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Referencia GSQ (método de redondeo aprendido): https://arxiv.org/abs/2604.18556
