# aitamedia/Hy4-flash-EXL3-3.0bpw-Q4engram

## Resumen

Hy4-flash-EXL3-3.0bpw-Q4engram es una cuantización comunitaria del modelo Tencent Hy4-flash-FP8, publicada por el usuario aitamedia. Se trata de una mezcla de expertos (MoE) de aproximadamente 72.000 millones de parámetros totales, distribuida en formato EXL3 de 3 bits para los expertos y con las tablas Engram requantizadas de BF16 a ggml q4_0. El paquete está pensado para servir el modelo con la librería exllamav3 y para reducir el espacio en disco y en memoria respecto al checkpoint original en FP8.

La motivación principal de esta ficha es práctica: el autor afirma que esta versión permite servir un contexto de 262.000 tokens en una única DGX Spark con la RAM del host acotada entre aproximadamente 93 y 109 GB sobre 121 GB disponibles. El repositorio ocupa 101,7 GB y el checkpoint original del que deriva es tencent/Hy4-flash-FP8, por lo que la licencia aplicable es la tencent-hy-license y no una licencia permisiva estándar.

Es relevante ahora porque demuestra una ruta de despliegue de un MoE grande en hardware de un solo nodo mediante cuantización agresiva de 3 bits más compresión de tablas auxiliares. No obstante, se trata de un artefacto de cuantización con muy poca adopción (166 descargas y 0 likes en el momento de la consulta) y sin benchmarks publicados en la información disponible, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con expertos densos en FP8 y expertos EXL3 de 3 bits; etiqueta hy_v4_flash |
| Parametros totales | 72.004.062.982 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.000 tokens (según la model card) |
| Tipos de cuantizacion | EXL3 3.0 bpw para expertos MCG; tablas Engram en ggml q4_0; base en FP8 |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors con librería exllamav3 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de que se trata de un MoE con etiqueta hy_v4_flash y de que el checkpoint original es tencent/Hy4-flash-FP8. Esta ficha cubre una cuantización, no un entrenamiento: el autor no aporta datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Tampoco se detallan innovaciones de atención o decodificación del modelo base.

La aportación técnica de esta versión es el proceso de cuantización. Los expertos se almacenan en EXL3 de 3 bits (3.0 bpw) manteniendo una parte densa en FP8, y las cuatro tablas Engram se requantizan de BF16 a ggml q4_0 con un layout de 54 bytes por fila (tres grupos de 16 bytes de nibbles más una escala fp16 little-endian), 96 valores por fila, reduciendo su tamaño de 126,7 GB a 35,6 GB. El autor reporta una similitud coseno de 0,9963 frente a BF16 sobre una muestra de un millón de filas. El script de cuantización citado es quantize_engram_q4.py, que implementa el layout de quantize_row_q4_0_ref de ggml con d = max_signed / -8 y nibble = clamp15(int8(trunc(x*(1/d)+8.5))).

## Capacidades

- Generación de texto: el pipeline declarado es text-generation y el modelo base está orientado a conversación y generación.
- Mezcla de expertos: la arquitectura MoE permite activar solo una fracción de los parámetros por token, aunque el número de parámetros activos no está disponible.
- Contexto largo: la model card indica servicio de 262.000 tokens, lo que habilita tareas de documento largo y conversaciones multi-turno extensas.
- Idiomas: soporte declarado de inglés (en) y chino (zh); no se declaran otros idiomas.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Servicio de contexto largo en un solo nodo: el caso principal que documenta el autor es servir 262.000 tokens en una DGX Spark con la RAM del host acotada entre 93 y 109 GB sobre 121 GB, usando la receta de servicio con vLLM incluida en el repositorio styles01/sparkrun-recipes. Es adecuado cuando se necesita contexto muy largo sin cluster multi-GPU.
- Análisis de documentos extensos en inglés o chino: con 262.000 tokens de ventana se pueden procesar contratos, informes o expedientes completos en una sola pasada, siempre que el contenido esté en los idiomas soportados.
- Despliegue con exllamav3: al estar empaquetado para esta librería, encaja en pipelines de inferencia que ya usan EXL3 y quieren reducir huella de memoria frente al checkpoint FP8.
- Inferencia con decodificación especulativa: el autor verifica funcionamiento bajo TandemEngine mediante el adaptador h4d-mcg con 11,1 tokens/s en modo plano y 20,9 tokens/s con drafting, lo que sirve para escenarios interactivos donde la latencia importa.
- Experimentación e investigación sobre cuantización: el repositorio incluye el script y la metodología de requantización de tablas Engram, útil para estudiar el impacto de q4_0 en componentes auxiliares de un MoE.
- Prototipado de asistentes bilingües inglés-chino: para equipos que necesitan un modelo grande en esos dos idiomas y quieren evitar el coste de memoria del FP8 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de fidelidad de la cuantización (coseno de 0,9963 frente a BF16 en una muestra de un millón de filas) y de velocidad de servicio (11,1 tokens/s en modo plano y 20,9 tokens/s con drafting bajo TandemEngine). No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM y memoria: el repositorio ocupa 101,7 GB en disco; el autor indica que el servicio con contexto de 262.000 tokens cabe en una única DGX Spark con la RAM del host acotada entre aproximadamente 93 y 109 GB sobre 121 GB.
- GPU recomendadas: DGX Spark es el hardware verificado por el autor; no se documentan otras GPU en la información disponible.
- GPU de consumo: no hay confirmación de que quepa en GPU de consumo tipo RTX 4090 (24 GB) o RTX 3090; el tamaño del repositorio y la memoria requerida lo hacen improbable sin offloading agresivo a RAM del host.
- Opciones de despliegue: exllamav3 como librería nativa; vLLM mediante la receta del repositorio styles01/sparkrun-recipes; TandemEngine con el adaptador h4d-mcg.
- Latencia y throughput: 11,1 tokens/s en modo plano y 20,9 tokens/s con decodificación especulativa, según verificación del autor.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aitamedia/Hy4-flash-EXL3-3.0bpw-Q4engram | 72.004.062.982 | 262.000 | safetensors EXL3 / q4_0 | tencent-hy-license | Hugging Face, 166 descargas |
| tencent/Hy4-flash-FP8 (base) | no disponible | no disponible | FP8 | tencent-hy-license | Hugging Face |
| aitamedia/Hy4-flash-EXL3-3.0bpw (origen de tablas) | no disponible | no disponible | EXL3 3 bits | tencent-hy-license | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada, por lo que la comparación se limita a formato, licencia y disponibilidad. No se conocen modelos comparables de otros autores con datos verificables en esta consulta.

## Limitaciones y advertencias

- Licencia restrictiva: tencent-hy-license, marcada como "other"; es imprescindible revisar el enlace de licencia del modelo base antes de cualquier uso comercial.
- Artefacto comunitario: no es una publicación oficial de Tencent, sino una cuantización de aitamedia con 166 descargas y 0 likes, sin revisión independiente.
- Sin benchmarks: no hay evaluación publicada de calidad tras la cuantización a 3 bits más allá de la similitud coseno de las tablas Engram, por lo que puede haber degradación no medida en razonamiento y generación.
- Idiomas limitados: solo inglés y chino declarados; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos: no documentados en la información proporcionada.
- Dependencia de hardware específico: la receta de servicio verificada es para DGX Spark y exllamav3/TandemEngine; otros entornos no están validados.
- Riesgo de incompatibilidad: al usar formatos EXL3 y q4_0 personalizados, las herramientas estándar de inferencia pueden no cargar los pesos sin adaptadores específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitamedia/Hy4-flash-EXL3-3.0bpw-Q4engram
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/LICENSE
- Repositorio de recetas de servicio citado por el autor: styles01/sparkrun-recipes (runbooks/hy4-flash-exl3-q4engram-serving.md, vLLM)
- Modelo de origen de las tablas Engram: https://huggingface.co/aitamedia/Hy4-flash-EXL3-3.0bpw
