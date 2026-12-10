# aimeri/spoomplesmaxx-catbird-26B-A4B-GGUF

## Resumen

spoomplesmaxx-catbird-26B-A4B es un modelo de lenguaje de tipo Mixture of Experts (MoE) construido sobre la arquitectura Gemma 4, con 25.230 millones de parámetros totales y aproximadamente 4.000 millones activos por token. Lo desarrolla el usuario aimeri y está afinado específicamente para roleplay y escritura creativa, con una plantilla ChatML embebida y un enfoque claro hacia conversaciones de personaje y ficción interactiva. La variante aquí descrita es la cuantización GGUF estática del checkpoint base, publicada en diciembre de 2026.

El modelo parte de la receta de entrenamiento "thrasher" y ha recibido una pasada de la herramienta Heretic (abliteración de rechazos), que redujo las respuestas de rechazo sobre el conjunto de 100 prompts dañinos de Heretic de 49 a 1. Esta pasada introduce una divergencia KL de 0,0117 respecto al checkpoint previo (96,4 % de coincidencia en el token superior), un coste medible pero contenido. El resultado es un modelo que mantiene el personaje por diseño y evita negativas, orientado a un público adulto.

La relevancia de esta ficha está en que documenta con detalle inusual las métricas de cuantización (KLD, coincidencia de token superior, comportamiento en servidor en vivo) y en que ofrece una guía explícita de muestreo (temperatura 1,0, top_k 64, top_p 0,95, min_p 0, sin penalización de repetición) que evita los bucles característicos del modelo. Es, por tanto, un caso útil para estudiar el compromiso entre ablación de seguridad, calidad de cuantización y estabilidad conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 128 expertos, ~4B parámetros activos por token |
| Parametros totales | 25.233.142.046 (25,23B) |
| Parametros activos | ~4B por token |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (estáticas); existen cuantizaciones imatrix i1 en repo aparte (i1-Q4_K_M, i1-IQ4_XS, i1-Q3_K_M) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 170,9 GB; archivos individuales de 16,80 a 26,86 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts con 128 expertos y aproximadamente 4.000 millones de parámetros activos por token sobre un total de 25,23B, siguiendo la arquitectura Gemma 4 26B-A4B. La plantilla ChatML está embebida en los pesos y llama.cpp añade el token `<bos>` por su cuenta. Es un modelo solo de texto: la torre de visión permanece en el repositorio principal y no se incluye en estas cuantizaciones.

El entrenamiento parte de la receta "thrasher" y se completa con una pasada de Heretic, una técnica de abliteración que elimina direcciones de rechazo en el espacio de activaciones. Según la model card, esa pasada redujo los rechazos sobre los 100 prompts dañinos de Heretic de 49 a 1. Las cuantizaciones estáticas se generaron con llama.cpp (build `309dc34`) y se evaluaron con `llama-perplexity --kl-divergence` sobre 29 fragmentos de 4.096 tokens de texto reservado (unos 500.000 caracteres, con los marcadores ChatML eliminados). Las proyecciones down (704 y 2.112 columnas, no múltiplos de 256) no admiten k-quants y se almacenan como q5_0, q8_0 o iq4_nl, por lo que los archivos pesan más de lo que su nombre de tipo sugiere.

## Capacidades

- Generación de texto conversacional y narrativo, con foco explícito en roleplay y escritura creativa.
- Mantenimiento de personaje a lo largo de conversaciones multi-turno (diseñado para "quedarse en el personaje").
- Plantilla ChatML nativa para integración directa en pipelines de chat.
- Generación de código y explicaciones técnicas (se documentan respuestas largas a preguntas como "explica un mutex frente a un semáforo").
- Capacidad de razonamiento multi-paso en el contexto de narrativa y diálogo, aunque no se documenta un modo de pensamiento explícito.
- Sin capacidades de visión en esta variante GGUF (la torre de visión queda en el repo principal).
- Sin soporte documentado de tool calling ni function calling.
- Multilingüe no disponible: solo inglés.

## Casos de uso

- Roleplay interactivo de personaje: el modelo mantiene coherencia de personaje y evita negativas por la ablación de Heretic, lo que lo hace adecuado para ficción interactiva y juegos de rol por chat con contexto de 16K tokens.
- Escritura creativa asistida: generación de narrativa, diálogos y descripciones con temperatura alta (1,0) y top_k 64, parámetros con los que el autor midió estabilidad.
- Prototipado de agentes conversacionales sin restricciones de contenido: útil en entornos de investigación donde se necesita estudiar el comportamiento de modelos ablacionados frente a modelos con alineamiento estándar.
- Generación de diálogo para videojuegos y narrativa ramificada: la plantilla ChatML y el tamaño de 4B activos permiten servir varias conversaciones concurrentes en una sola GPU.
- Evaluación comparativa de cuantizaciones: el repo documenta KLD y coincidencia de token superior por archivo, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización en modelos MoE.
- Despliegue en hardware limitado con `--n-cpu-moe N`: al mantener los expertos de las primeras N capas en RAM del sistema, el coste de offload es mucho menor que en un modelo denso, lo que permite ejecutarlo en estaciones de trabajo con VRAM moderada.
- Investigación sobre ablación de seguridad: la diferencia de KLD de 0,0117 entre catbird v1 y la versión con Heretic permite cuantificar el coste de la abliteración sobre la distribución de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de cuantización:

| Archivo | Tamano (GB) | KLD | Coincidencia token superior |
|---|---|---|---|
| Q4_K_M | 16,80 | 0,0509 | 92,6 % |
| Q5_K_M | 19,13 | 0,0166 | 95,6 % |
| Q6_K | 22,64 | 0,0065 | 97,2 % |
| Q8_0 | 26,86 | 0,0034 | 98,2 % |

Comparativas adicionales reportadas: i1-Q4_K_M (16,80 GB) obtiene KLD 0,0188 frente a 0,0509 del Q4_K_M estático; i1-IQ4_XS (13,92 GB) obtiene 0,0306; el Q3_K_M estático (13,29 GB) obtiene 0,137 frente a 0,080 del i1-Q3_K_M. La pasada de Heretic sola supone KLD 0,0117 respecto a catbird v1 en bf16 (96,4 % de coincidencia), y el Q5_K_M acumula 0,0241 respecto a v1.

## Requisitos de hardware

- VRAM estimada: entre 16,80 GB (Q4_K_M) y 26,86 GB (Q8_0) solo para los pesos; hay que añadir el espacio de contexto (16K tokens en el ejemplo del autor).
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, suficiente para Q4_K_M y Q5_K_M con contexto moderado), RTX 3090 (24 GB).
- En GPU de consumo: Q4_K_M (16,80 GB) y Q5_K_M (19,13 GB) caben en tarjetas de 24 GB; Q8_0 requiere 32 GB o más.
- Opción de offload: `--n-cpu-moe N` mantiene los expertos de las primeras N capas en RAM del sistema, con un coste menor que el offload de un modelo denso gracias a los ~4B activos por token.
- Despliegue: llama.cpp (build con soporte Gemma 4; `llama-server` y `llama-cli` leen la configuración de muestreo embebida en `general.sampling.*`). Otros frontends deben fijar min_p a 0 manualmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| spoomplesmaxx-catbird-26B-A4B | 25,23B | ~4B | no disponible | Apache 2.0 | MoE Gemma 4, ablacionado, solo inglés, solo texto |
| catbird v1 (revision `v1`) | 25,23B | ~4B | no disponible | Apache 2.0 | Mismo modelo antes de la pasada de Heretic; KLD 0,0117 respecto al actual |
| Cuantizaciones imatrix i1 | 25,23B | ~4B | no disponible | Apache 2.0 | Misma base, mejor KLD a 3-4 bits (i1-Q4_K_M 0,0188 frente a 0,0509) |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de otros desarrolladores; la comparativa se limita a las variantes del mismo modelo publicadas por el autor.

## Limitaciones y advertencias

- Modelo ablacionado con Heretic: la reducción de rechazos (de 49 a 1 sobre los prompts de Heretic) implica que puede generar contenido dañino o inapropiado; el autor indica explícitamente "para adultos" y "trae tu propia moderación".
- Riesgo de alucinación: no se documenta tasa de alucinación; como modelo de 4B activos, la fiabilidad factual en dominios especializados es limitada.
- Bucles con min_p: el modelo entra en bucles si min_p no es 0, incluido el 0,05 que usan por defecto llama.cpp y muchas aplicaciones. Es obligatorio fijar min_p a 0.
- Tokens especiales espurios: el Q4_K_M escribió un token `<unused54>` en 1 de 320 respuestas de prueba; el Q3_K_M estático (no incluido en este repo) escribió `<unused56>` en 1 de 64. Q5_K_M, Q6_K y Q8_0 no mostraron este problema.
- Final de turno: aproximadamente 1 de cada 30 respuestas termina en `<turn|>` en lugar de `<|im_end|>`; llama.cpp lo trata como fin de generación, pero otros frontends podrían no hacerlo.
- Respuestas largas: cerca del 3 % de las respuestas alcanzaron el límite de 700 tokens sin haber terminado; el autor lo atribuye a respuestas largas, no a bucles.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Sin visión en esta variante: la torre de visión no está incluida en los GGUF.
- Sin benchmarks estándar publicados: no hay datos de MMLU, HumanEval ni GSM8K que permitan una evaluación objetiva de capacidades.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineamiento de seguridad traslada al desplegador toda la responsabilidad sobre el contenido generado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Cuantizaciones imatrix: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-i1-GGUF
- Revisión v1 (sin pasada de Heretic): https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-GGUF/tree/v1
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
