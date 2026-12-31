# aofusa/jp-tiny-chat-poc-gemma3-270m-jp-base

## Resumen
aofusa/jp-tiny-chat-poc-gemma3-270m-jp-base es una prueba de concepto (PoC) de un modelo de chat en japonés ajustado a partir de google/gemma-3-270m-it. Lo desarrolla el usuario aofusa y está orientado a conversación cotidiana en japonés restringida a caracteres CP932 y kanji del nivel 1 de JIS, con respuestas de 140 caracteres o menos.

El modelo tiene 268,1 millones de parámetros y un vocabulario de 262.145 tokens. Su relevancia es experimental: demuestra que es posible un modelo conversacional japonés de menos de 300 millones de parámetros con cumplimiento del 100 % de las restricciones de codificación y longitud, a costa de un rendimiento muy bajo en benchmarks de conocimiento y razonamiento.

Se distribuye en safetensors y GGUF (Q4_K_M) bajo licencia Gemma, y es una destilación con datos sintéticos japoneses generados por google/gemma-4-31B-it. No está pensado para código, conocimiento especializado, textos largos ni idiomas distintos del japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (transformer decoder-only, base google/gemma-3-270m-it) |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (tamano: 249,2 MB); safetensors en FP/BF16 (511,4 MB) |
| Idiomas soportados | Japonés (ja); restringido a CP932 y JIS nivel 1 |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors y GGUF |
| Vocabulario | 262.145 tokens |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-3-270m-it, un transformer decoder-only de la familia Gemma 3 con 268,1 millones de parámetros y vocabulario de 262.145 tokens. Sobre esa base se realiza un ajuste (denominado como destilación en la model card) con datos sintéticos de conversación en japonés generados por google/gemma-4-31B-it (Apache 2.0).

El foco del ajuste no es la calidad conversacional, sino las restricciones de formato: se busca que la salida se mantenga dentro de CP932 con kanji JIS nivel 1 y que no supere 140 caracteres. La model card no detalla hiperparámetros de entrenamiento, número de tokens de ajuste ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto en japonés para conversación cotidiana (saludos, charla breve).
- Cumplimiento estricto de codificación CP932 y JIS nivel 1 (100 % medidas).
- Respuestas limitadas a 140 caracteres (100 % medidas).
- Inferencia rápida en CPU/GPU pequeña: 261,0 tok/s medidos con GGUF Q4_K_M.
- No soporta tool calling, function calling ni modo agente.
- No soporta visión, audio ni thinking mode.
- No está entrenado para código, matemáticas, conocimiento especializado, textos largos ni idiomas distintos del japonés.

## Casos de uso
- Conversación doméstica embebida: respuestas cortas en japonés para asistentes de voz o dispositivos con memoria mínima, aprovechando los 268 M de parámetros y la cuantización Q4_K_M de 249 MB.
- Sistemas legados con codificación Shift-JIS (CP932): encajes en aplicaciones japonesas antiguas que exigen ese rango de caracteres, gracias al 100 % de cumplimiento declarado.
- Prototipos rápidos de chatbot japonés en entornos con menos de 1 GB de VRAM o incluso CPU, con 261 tok/s en Q4_K_M.
- Generación de respuestas controladas por longitud en plantillas: titulares, mensajes cortos o comentarios de menos de 140 caracteres.
- Evaluación académica de destilación sintética: como punto de partida para estudiar la degradación de conocimiento al restringir vocabulario y longitud.
- Filtros previos en pipelines de conversación: generación de respuestas de cortesía en japonés para derivar después a un modelo mayor.
- No se recomienda para atención al cliente real, código, análisis de datos ni tareas de razonamiento.

## Benchmarks y rendimiento

| Metrica | Resultado del PoC | ref_gemma4_31b_it | ref_lfm25_12b_jp |
|---|---|---|---|
| JIS1/CP932 | 100,0 % | No disponible | No disponible |
| Respuestas <=140 caracteres | 100,0 % | No disponible | No disponible |
| JCommonsenseQA | 11,0 % | 97,0 % | 77,0 % |
| JGLUE JNLI | 9,0 % | 81,0 % | 28,0 % |
| JMMLU (extracto) | 13,0 % | 83,0 % | 50,0 % |
| Japanese MT-Bench (Gemma4-31B como juez) | 2,3 / 10,0 | 8,8 / 10,0 | 4,3 / 10,0 |
| Velocidad GGUF Q4_K_M | 261,0 tok/s | No disponible | No disponible |

Las referencias se midieron con el mismo arnés de evaluación.

## Requisitos de hardware
- VRAM estimada: menos de 1 GB en Q4_K_M (249,2 MB) y aproximadamente 1 GB en safetensors BF16 (511,4 MB con overhead).
- GPUs recomendadas: cualquier GPU con 2 GB o más; incluso GPUs integradas son suficientes.
- Cabe en GPUs de consumo: sí, en todas las RTX, GTX y laptops con 2 GB de VRAM o más; también funciona en CPU.
- Despliegue: llama.cpp / Ollama para GGUF, Tranformers, vLLM y TGI con límites de memoria muy reducidos; endpoints compatibles según el tag endpoints_compatible.
- Rendimiento observado: 261,0 tok/s con Q4_K_M (dispositivo no especificado en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JMMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aofusa/jp-tiny-chat-poc-gemma3-270m-jp-base | 268 M | No disponible | 13,0 % | Gemma Terms of Use | Hugging Face |
| google/gemma-3-270m-it | 268 M | No disponible | No disponible en el PoC | Gemma Terms of Use | Hugging Face |
| ref_lfm25_12b_jp | 12 B (según el nombre) | No disponible | 50,0 % | No disponible | No disponible |
| ref_gemma4_31b_it | 31 B (según el nombre) | No disponible | 83,0 % | No disponible | No disponible |

El PoC comparte tamaño con la base original y solo es comparable en velocidad y cumplimiento de formato; en calidad de conocimiento y conversación está muy por debajo de los modelos japoneses de decenas de miles de millones de parámetros usados como referencia.

## Limitaciones y advertencias
- Rendimiento conversacional bajo: 2,3/10 en Japanese MT-Bench y 9–13 % en JNLI/JMMLU.
- Alucinaciones probables: el ejemplo de la model card incluye un "おやすみなさい" (buenas noches) ante un saludo matutino.
- Contexto desconocido: la model card no declara la longitud máxima de contexto.
- Restricción de idioma: no soporta idiomas distintos del japonés; tampoco código ni textos largos.
- Licencia: Gemma Terms of Use, con obligaciones de atribución ("Built with Gemma") y restricciones de uso comercial según los términos de Google.
- Uso limitado a PoC: no apto para producción en dominios sensibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta.
- La model card contiene etiquetas think en algunos benchmarks de otros modelos; el PoC no documenta un modo de razonamiento explícito.

## Enlaces
- Hugging Face: https://huggingface.co/aofusa/jp-tiny-chat-poc-gemma3-270m-jp-base
- Términos de Gemma: https://ai.google.dev/gemma/terms
- Modelo base: no disponible en la información proporcionada (referencia google/gemma-3-270m-it)
- Repositorio, paper y demos adicionales: no disponible
