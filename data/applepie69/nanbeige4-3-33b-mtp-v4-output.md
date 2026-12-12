# applepie69/Nanbeige4.3-33B-MTP-v4-output

## Resumen

Nanbeige4.3-33B-MTP-v4-output es una cabeza de predicción multi-token (MTP) entrenada por el usuario applepie69 para el modelo base Nanbeige/Nanbeige4.3-33B. No se trata de un modelo completo, sino de un adaptador de 694 millones de parámetros (en bf16, aproximadamente 1,29 GB) que se acopla al modelo base para predecir el token posterior al siguiente. Su función es habilitar decodificación especulativa de profundidad 1: un runtime puede generar varios tokens por pasada del modelo grande y verificar después cada uno de forma codiciosa, lo que en teoría preserva la distribución original.

La relevancia de esta pieza es práctica: el modelo base no incorpora pesos MTP nativos, de modo que esta cabeza entrenada por autodestilación rellena ese hueco sin modificar el modelo original, que permanece congelado. La cabeza comparte la matriz de embeddings y el LM head del modelo base, por lo que no puede ejecutarse de forma autónoma.

El repositorio tiene un tamaño de 14,2 GB, lo que sugiere que incluye artefactos adicionales además de la cabeza (posiblemente estados ocultos almacenados para el entrenamiento). La información disponible sobre el modelo base es limitada: no se detallan parámetros totales, longitud de contexto ni idiomas soportados más allá de lo que se infiere de los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP estilo DeepSeek-V3, profundidad 1, sobre transformer Llama (modelo base) |
| Parametros totales | 694 M (solo la cabeza; el modelo base no se incluye en el conteo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenada contra el modelo base en 4-bit NF4; compatible con bf16 y 8-bit (con menor acuerdo) |
| Idiomas soportados | no disponible (el entrenamiento incluye aproximadamente un 6 % de chino y el resto mayoritariamente inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (mtp_head.safetensors) |

## Arquitectura y entrenamiento

La cabeza sigue el esquema de MTP de DeepSeek-V3 con profundidad 1. Recibe el estado oculto final del modelo base en la posición t (tras `model.norm`) y el embedding del token x_{t+1}; ambos se normalizan y se concatenan, se proyectan de 2×7168 a 7168 dimensiones mediante `eh_proj`, pasan por una capa decodificadora Llama adicional con atención y MLP propios, y finalmente se aplica el LM head compartido y congelado del modelo base para predecir x_{t+2}. Los tensores usan la convención de DeepSeek/GLM de una capa extra tras el último bloque (`model.layers.52.*`).

El entrenamiento es por autodestilación: el modelo base permanece congelado y la cabeza se entrena para igualar la distribución de salida del propio modelo base mediante divergencia KL a través del LM head compartido. Se inicializó desde una copia de la última capa decodificadora del modelo base. Los datos son texto de chat, razonamiento matemático y código formateado con la plantilla del modelo base y empaquetado en filas de 1024 tokens: ultrachat_200k (aproximadamente 40 %), OpenR1-Math-220k (aproximadamente 40 %) y self-oss-instruct-sc2-exec-filter-50k (aproximadamente 20 %). La ronda 1 usó 600.064 tokens almacenados, 2 épocas, batch de 1 fila, LR pico 0,0002 con schedule coseno, AdamW de 8 bits y autocast fp16. Las características se extrajeron del modelo base cuantizado en 4-bit NF4 sobre 2×Tesla T4, por lo que la cabeza encaja mejor con esa cuantización. La ronda 3 (cabeza actual) añadió 6 épocas desde la cabeza de la ronda 1, con 680.960 tokens, LR pico 7e-5 y una mezcla reponderada: agéntico/tool-calling 28 %, código en 13 lenguajes 39 %, matemáticas 15 %, general 12 % y chino 6 %.

## Capacidades

- Predicción del token t+2 a partir del estado oculto del modelo base y del embedding del token siguiente, habilitando decodificación especulativa de profundidad 1.
- Decodificación especulativa sin pérdida en modo codicioso: cada token propuesto se verifica contra el modelo base.
- Muestreo especulativo verdadero (true speculative sampling) además del modo codicioso, según la implementación de referencia incluida.
- Rollback de caché KV para gestionar rechazos de borradores.
- No genera texto por sí sola: requiere el modelo base Nanbeige4.3-33B para funcionar.
- No soporta tool calling, visión, audio ni agentes de forma nativa; su contribución es de aceleración de inferencia.
- El entrenamiento de la ronda 3 prioriza datos agénticos y de tool-calling, lo que puede mejorar el acuerdo en ese dominio, pero no añade capacidades nuevas al modelo base.

## Casos de uso

- Aceleración de inferencia en producción: integrar la cabeza en un runtime de decodificación especulativa para reducir el número de pasadas del modelo de 33B por token generado, con verificación codiciosa que preserva la salida.
- Servicio de chat de baja latencia: usar decodificación especulativa de profundidad 1 en despliegues interactivos donde cada milisegundo cuenta, siempre que el hardware permita mantener el modelo base en 4-bit NF4.
- Generación de código asistida: la mezcla de entrenamiento de la ronda 3 incluye un 39 % de código en 13 lenguajes, lo que puede aumentar la tasa de aceptación de borradores en tareas de autocompletado.
- Flujos agénticos y tool-calling: el 28 % de datos agénticos de la ronda 3 apunta a mejorar el acuerdo en secuencias con llamadas a herramientas, útil en pipelines de agentes que generan JSON estructurado.
- Razonamiento matemático por lotes: con un 15 % de datos matemáticos, puede emplearse en pipelines de resolución de problemas donde el throughput importa más que la latencia individual.
- Investigación en decodificación especulativa: el repositorio incluye `speed_test.py` y una implementación de referencia, lo que lo convierte en banco de pruebas reproducible para comparar estrategias de drafting y verificación en GPUs de 16 GB.
- Evaluación de cabezas MTP por autodestilación: sirve como caso de estudio para medir el impacto del acuerdo top-1 en la velocidad final y en la calidad de la salida.

## Benchmarks y rendimiento

Resultados de acuerdo con el modelo base en texto reservado del mismo tipo que el de entrenamiento:

| Metrica | Ronda anterior | Ronda 3 (actual) |
|---|---|---|
| Acuerdo top-1 | 50,1 % | 55,5 % |
| Top-3 contiene top-1 | 69,8 % | 72,4 % |
| Divergencia KL (nats) | 1,782 | 1,896 |
| Posiciones evaluadas | 10.230 | 25.575 |

La model card indica que la sección de velocidad medida (`speed_test.py`) compara decodificación con caché KV estándar frente a decodificación especulativa MTP de profundidad 1 con rollback de caché, en batch 1, mismos prompts y mismo hardware, con medición intercalada y 2 pasadas de calentamiento. Sin embargo, el texto proporcionado se interrumpe antes de exponer las cifras concretas de velocidad, por lo que los valores de throughput y latencia no están disponibles en la información suministrada.

## Requisitos de hardware

- VRAM para la cabeza: aproximadamente 1,29 GB en bf16 (694 M de parámetros); en fp32 sería aproximadamente el doble.
- VRAM para el modelo base: no disponible en la información proporcionada; el ejemplo de la model card usa cuantización 4-bit NF4 con `device_map="auto"`, lo que sugiere que el conjunto cabe en GPUs de consumo con suficiente memoria, pero no se especifica la cifra.
- GPUs recomendadas: la extracción de características se hizo en 2×Tesla T4; el benchmark de velocidad se reproduce, según la model card, en cualquier configuración de 2 GPUs de 16 GB. No hay datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: probablemente sí con el modelo base en 4-bit, pero no se confirma en la información disponible.
- Opciones de despliegue: `transformers` con `accelerate` y `bitsandbytes`; la implementación de referencia es `speed_test.py` y `mtp_head.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-MTP-v4-output | 694 M (cabeza) | no disponible | Aceleracion especulativa sobre Nanbeige4.3-33B | apache-2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-33B | no disponible | no disponible | Modelo base de generacion de texto | no disponible | Hugging Face |
| Cabezas MTP de DeepSeek-V3 | no disponible | no disponible | Prediccion multi-token integrada en el modelo | no disponible | No aplica como artefacto separado |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Nanbeige/Nanbeige4.3-33B y comparte su matriz de embeddings y su LM head.
- El acuerdo top-1 es del 55,5 % en la ronda 3, lo que implica que aproximadamente la mitad de los borradores se rechazan; la ganancia de velocidad depende del coste de verificación y del hardware.
- El entrenamiento se realizó contra el modelo base en 4-bit NF4; con bf16 u 8-bit el acuerdo puede ser menor, según advierte la propia model card.
- La divergencia KL de 1,896 nats indica que la distribución de la cabeza no coincide exactamente con la del modelo base; en modo codicioso la verificación es sin pérdida, pero en muestreo especulativo verdadero la fidelidad depende de la implementación.
- Sesgos y riesgo de alucinación: no evaluados en la información disponible; al heredar el comportamiento del modelo base, cualquier sesgo de este se mantiene.
- Idiomas: no se declaran idiomas soportados; el entrenamiento incluye solo un 6 % de chino y el resto mayoritariamente inglés, por lo que el acuerdo en otros idiomas puede degradarse.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Nanbeige4.3-33B, que no se detalla en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en noviembre de 2026; se trata de un artefacto reciente sin validación comunitaria.
- El tamaño del repositorio (14,2 GB) es muy superior al de la cabeza (1,29 GB), lo que sugiere artefactos adicionales no descritos; conviene revisar el contenido antes de descargarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/applepie69/Nanbeige4.3-33B-MTP-v4-output
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
