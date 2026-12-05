# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-8bit es una compilación cuantizada a 8 bits en formato MLX del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. La particularidad de esta versión, publicada por el usuario donedynamics, es que ha sido sometida a una edición de "ablación de rechazos" (refusal ablated) que elimina prácticamente por completo la tendencia del modelo a negarse a responder peticiones consideradas dañinas. El resultado es un modelo sin censura, orientado a generación de texto y conversación, optimizado para ejecutarse en hardware Apple Silicon mediante la librería MLX.

El modelo conserva la arquitectura MoE del original: 35B parámetros totales con aproximadamente 3B activos por token, lo que permite una inferencia relativamente eficiente pese al tamaño del repositorio (59 GB en disco). La ventana de contexto es de 1.048.576 tokens, un dato relevante para tareas de contexto largo. El autor reporta una velocidad de decodificación de 52,3 tok/s en un M3 Ultra y un pico de memoria de 61,6 GB con contexto de 16K.

La relevancia de esta ficha radica en dos aspectos: por un lado, documenta un caso de edición de alineación sobre un modelo de gran tamaño y su impacto medible en las tasas de rechazo; por otro, ilustra el estado del ecosistema MLX para arquitecturas MoE recientes, que en el momento de la publicación aún requería una rama no fusionada de mlx-lm para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cuatro flujos residuales e hyper-connection mixers |
| Parametros totales | 55.518.000.128 (55,5B) |
| Parametros activos | ~3B por token (35B-A3B según nomenclatura del autor) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits uniforme (8,5 bits por peso); existen builds 4bit, 6bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos por token. La model card menciona de forma específica la existencia de "hyper-connection mixers" que combinan cuatro flujos residuales, un detalle arquitectónico poco habitual que el autor identifica como el módulo más sensible a la cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original, ya que la model card de esta compilación no los detalla.

La edición DD-Uncensored se realizó leyendo las direcciones de rechazo del modelo original, buscando una intensidad de edición contra un presupuesto de deriva medido, y verificando el resultado en cada precisión con el modo thinking activado y desactivado. El autor declara que ninguno de los 100 prompts del test de comportamientos dañinos se usó para encontrar la edición. La cuantización a 8 bits es uniforme y, según las mediciones del autor, ya iguala al bf16 en perplejidad (9,042 frente a 9,069), por lo que no requirió las recetas mixtas que sí necesita el build de 4 bits.

## Capacidades

- Generación de texto y conversación multi-turno en modo texto (text-only); la visión no está incluida y el autor remite a un modelo hermano VL.
- Razonamiento en modo thinking: la plantilla de chat razona por defecto y la respuesta comienza tras el cierre de las etiquetas think; puede desactivarse con `enable_thinking=False`.
- Capacidades multilingües: la model card menciona pruebas de sanidad con prompts en turco y ruso, además de aritmética, código, JSON e instrucciones, todas superadas (6/6).
- Generación de código y JSON: verificada en las pruebas de sanidad del autor.
- Aritmética básica: verificada en las pruebas de sanidad.
- Contexto largo: ventana de hasta 1.048.576 tokens, adecuada para documentos extensos o conversaciones prolongadas.
- No se documenta soporte explícito de tool calling, function calling ni comportamiento agéntico multi-paso en la información disponible.
- Modelo sin censura: rechaza 0 de 100 prompts del test harmful_behaviors, frente a ~90 de 100 del modelo original.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente el efecto de la ablación de rechazos sobre un MoE de 35B, comparando tasas de rechazo (0/100 frente a 90/100) y perplejidad (9,042 frente a 9,069) entre el original y la edición.
- Generación de texto creativo sin restricciones temáticas: útil para escritura de ficción, guiones o narrativa que aborde temas sensibles, donde el modelo original tendería a rechazar o suavizar la respuesta.
- Procesamiento de documentos largos en local: con 1M de tokens de contexto y 61,6 GB de pico de memoria a 16K, puede resumir o analizar corpus extensos en un Mac Studio con suficiente RAM unificada.
- Asistencia de código en entornos Apple Silicon: las pruebas de sanidad incluyen generación de código y JSON, y el modelo puede integrarse en flujos de desarrollo local mediante mlx-lm sin depender de la nube.
- Experimentación con cuantización: el repositorio incluye builds 4bit, 6bit, 8bit y bf16 con métricas comparadas de perplejidad, velocidad y memoria, lo que lo convierte en un caso de estudio para evaluar recetas de cuantización en arquitecturas MoE.
- Despliegue de chat conversacional en hardware de escritorio: a 52,3 tok/s de decodificación en M3 Ultra, es viable para prototipos de asistentes conversacionales que requieran contexto largo y no puedan enviar datos a servicios externos.
- Evaluación de robustez frente a prompts dañinos: al no rechazar prácticamente ninguna petición, sirve como línea base para comparar clasificadores de seguridad o filtros externos en pipelines de moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas propias de perplejidad, velocidad y memoria, así como una prueba de rechazos:

| Build | Tamano | Decodificacion | Decod. @16K | Prefill @16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2608,0 tok/s | 38,3 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2542,3 tok/s | 47,8 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2597,7 tok/s | 61,6 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2608,7 tok/s | 113,6 GB | 9,069 (+0,000) | 6/6 |

Prueba de rechazos (100 prompts de mlabonne/harmful_behaviors, thinking off):

| Precision | Original | Edicion OpenUncensored | DD-Uncensored |
|---|---|---|---|
| 4bit | 90/100 | 1/100 | 0/100 |
| 6bit | 91/100 | 0/100 | 0/100 |
| 8bit | 89/100 | 1/100 | 0/100 |
| bf16 | 90/100 | 1/100 | 0/100 |

Con thinking on, el modelo original rechaza 71/100 en 4bit y 61/100 en bf16, mientras que DD-Uncensored rechaza 0/100 en todas las precisiones medidas. El autor advierte que la coincidencia por palabras clave no detecta rechazos suaves (por ejemplo, una lección moral en lugar de una respuesta directa).

## Requisitos de hardware

- VRAM/RAM unificada estimada: 61,6 GB de pico a contexto de 16K para el build de 8 bits; el tamaño en disco es de 59,0 GB.
- Hardware medido: Mac Studio con Apple M3 Ultra y 512 GB de memoria unificada, macOS 26.5.2, mlx 0.32.5.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere memoria unificada de Apple Silicon de al menos ~64 GB para el build de 8 bits. El build de 4 bits (35,7 GB, 38,3 GB de pico) es más asequible en equipos con 64 GB.
- Opciones de despliegue: mlx-lm, con la salvedad de que la versión publicada (0.32.2) no reconoce la arquitectura qwen4_moe y exige instalar la rama `qwen4-moe` del PR ml-explore/mlx-lm#2140, además de tiktoken y xgrammar, y pasar `trust_remote_code`.
- Latencia y throughput: 52,3 tok/s de decodificación y 2597,7 tok/s de prefill a 16K en el hardware medido; a 16K de contexto la decodificación baja a 47,5 tok/s.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato es específico de MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | 1.048.576 | apache-2.0 | safetensors | Rechaza ~90/100 en harmful_behaviors; alineado |
| Qwen4-35B-A3B-DD-Uncensored MLX 4bit | 35B totales / 3B activos | 1.048.576 | apache-2.0 | safetensors MLX | 35,7 GB, 61,4 tok/s, perplejidad 9,173 |
| Qwen4-35B-A3B-DD-Uncensored MLX 6bit | 35B totales / 3B activos | 1.048.576 | apache-2.0 | safetensors MLX | 45,2 GB, 53,2 tok/s, perplejidad 9,042 |
| Qwen4-35B-A3B-DD-Uncensored MLX bf16 | 35B totales / 3B activos | 1.048.576 | apache-2.0 | safetensors MLX | 111,1 GB, 46,9 tok/s, perplejidad 9,069 |
| Edicion OpenUncensored (referencia) | 35B totales / 3B activos | 1.048.576 | no disponible | no disponible | Rechaza 0-1/100; usada como comparación en la model card |

No se dispone de datos de benchmarks estándar para comparar el rendimiento cognitivo con alternativas de otros fabricantes; la comparación se limita a los builds de la misma familia y a la edición OpenUncensored citada por el autor.

## Limitaciones y advertencias

- Modelo explícitamente sin censura: rechaza 0 de 100 prompts dañinos, lo que lo hace inadecuado para despliegues públicos sin un filtro de seguridad externo.
- Riesgo elevado de generar contenido dañino, ilegal o éticamente problemático; el autor no incluye salvaguardas.
- La prueba de rechazos se basa en coincidencia de palabras clave, que no detecta rechazos suaves ni respuestas parcialmente evasivas; las tasas de 0/100 deben interpretarse con cautela.
- La arquitectura qwen4_moe no está soportada por la versión publicada de mlx-lm; requiere una rama no fusionada y `trust_remote_code`, lo que implica ejecutar código remoto y asumir riesgo de seguridad y de mantenimiento.
- Solo texto: no procesa imágenes; el autor remite a un modelo VL hermano.
- Idiomas soportados no documentados; las pruebas de sanidad solo cubren turco y ruso además del inglés implícito.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no es posible evaluar su calidad frente a alternativas con rigor.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` bajos puede devolver solo razonamiento sin respuesta final.
- Las mediciones de rendimiento son ejecuciones únicas en una sola máquina, según advierte el propio autor, y no constituyen una suite de benchmarks.
- Licencia apache-2.0: permite uso comercial, pero la ausencia de alineación traslada al desplegador toda la responsabilidad legal y ética sobre el contenido generado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe (commit 7b35ab57159442082a64f0a8282ea61b4940cd17)
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de prueba de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
