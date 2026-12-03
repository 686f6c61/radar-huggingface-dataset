# mrfakename/Hy4-flash-abliterated-GGUF

## Resumen

Hy4-flash-abliterated-GGUF es una versión cuantizada en formato GGUF del modelo Hy4-flash de Tencent, a la que se le ha eliminado el comportamiento de rechazo mediante ablación direccional. El modelo base es un transformer multimodal de tipo image-text-to-text con 824.832 millones de parámetros totales, publicado originalmente bajo la licencia tencent-hy-license. Esta variante ha sido producida por el usuario mrfakename, que aplicó la edición sobre los cuantizados de Xylolabs y publicó los pesos resultantes en formato GGUF divididos en dos ficheros.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo de escala muy grande (por encima de 800.000 millones de parámetros), capacidades multimodales de entrada imagen-texto y un proceso de ablación documentado con métricas de rechazo y divergencia KL. El resultado es un modelo sin comportamiento de rechazo explícito, pensado para entornos de investigación donde se necesita estudiar el comportamiento del modelo sin las capas de negativa aprendidas.

El repositorio ocupa 581 GB e incluye cuatro niveles de cuantización (Q8_0, Q6_K, Q4_K_M e IQ4_XS-E4), todos ellos divididos en dos ficheros. La edición se aplicó únicamente sobre 65 tensores concretos, manteniendo el resto de pesos byte a byte idénticos a los cuantizados originales, incluida la tabla Engram en FP8 y el proyector de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención y mezcla de expertos; incluye tabla Engram (`per_layer_token_embd`) y proyector de visión |
| Parametros totales | 824.832 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS-E4 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (etiquetada como `other`) |
| Formato de pesos | GGUF (dividido en dos ficheros por cuantización) |

## Arquitectura y entrenamiento

El modelo base Hy4-flash es un transformer multimodal que acepta imágenes y texto como entrada y genera texto. La arquitectura incorpora una tabla de búsqueda Engram (`per_layer_token_embd`) de aproximadamente 59 GiB por fichero, que se consulta mediante row-gather y puede residir en RAM del sistema en lugar de en VRAM. También incluye normas RMS con ganancia aprendida después de cada escritor (sandwich norms), un proyector de visión y una estructura de expertos enrutados y compartidos. El modelo original fue desarrollado por Tencent; no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La variante abliterated se generó midiendo direcciones de rechazo por separado para prompts de chat (`reasoning_effort: no_think`) y de modo think (`reasoning_effort: high`) sobre el GGUF Q4_K_M de Xylolabs, en el flujo residual a la entrada de la FFN de cada capa. El rechazo se separa con fuerza a partir de la capa 18. Dado que las direcciones de chat y think están poco alineadas (coseno 0,2–0,6), los candidatos de subespacio son los principales vectores singulares de ambas familias de direcciones en las capas 18–41. Se aplicó una corrección de ganancia por tensor (`orth(g ⊙ Q)`) para tener en cuenta las sandwich norms. Una búsqueda multiobjetivo de 100 ensayos eligió un rango 1 (una sola dirección) con intensidades por capa: salidas de atención con fuerza 1,27–1,78 en las 42 capas (pico en la 18), down-projections de expertos compartidos con 0,95–0,98 en las capas 31–37, y up-projection de expertos enrutados con 0,45–1,42 en las capas 26–41 (pico en la 34). La dirección se proyectó fuera de 65 tensores GGUF: `attn_output` en 42 capas, `ffn_down_shexp` en 7 capas y `ffn_routed_up` en 16 capas. El resto de pesos (expertos enrutados, router, tabla Engram, embeddings, cabeza de salida y proyector de visión) quedaron byte a byte idénticos.

## Capacidades

- Generación de texto y razonamiento en modo chat y modo think, controlado mediante el parámetro `reasoning_effort`.
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text e incluye proyector de visión.
- Modo de razonamiento extendido (think mode), con cadenas de razonamiento más largas que el modelo original.
- Comportamiento sin rechazo explícito: la ablación reduce las negativas de 92/100 a 4/100 en chat y de 89/100 a 6/100 en modo think (sobre 100 prompts dañinos reservados).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Inferencia compatible con llama.cpp (soporte `hy_v4_flash` desde el commit c943331 del 25 de noviembre de 2026).

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo se distribuye el comportamiento de negativa en las capas 18–41 y evaluar el impacto de la ablación direccional sobre la divergencia KL en prompts inocuos, usando las métricas publicadas (KL de 0,233 en el primer token).
- Evaluación de robustez de salvaguardas: al eliminar el rechazo, sirve como referencia para medir hasta qué punto un modelo grande mantiene respuestas útiles sin capas de negativa, comparando con el original en los mismos 100 prompts dañinos reservados.
- Análisis multimodal controlado: al conservar intacto el proyector de visión, se puede usar para estudiar el comportamiento imagen-texto sin que el rechazo interfiera en las respuestas, en entornos de laboratorio aislados.
- Estudio de cuantización y edición de pesos: los cuatro niveles (Q8_0, Q6_K, Q4_K_M, IQ4_XS-E4) permiten comparar cómo sobrevive la edición a la recuantización; el autor documenta que el peor tensor conserva el 99,77 % de la edición (0,23 % de residuo) en los cuatro ficheros.
- Investigación sobre cadenas de razonamiento: el modo think genera razonamientos más largos (44 de 100 respuestas no habían terminado a 768 tokens, frente a 2–4 del original), lo que permite estudiar planificación y presupuestos de tokens en modelos grandes.
- Despliegue local en hardware de gama alta para experimentación: con `llama-server` y la opción `-ot per_layer_token_embd=CPU`, la tabla Engram (unos 59 GiB) puede mantenerse en RAM del sistema, reduciendo la VRAM necesaria; el Q4_K_M se ejecutó con unos 96 GiB en GPU según el autor.
- Reproducción de experimentos de ablación: el repositorio incluye `patch-stats.txt` con el detalle de cada tensor editado, lo que facilita replicar o auditar el proceso sobre los cuantizados de Xylolabs.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de rechazo y divergencia KL del proceso de ablación, medidas sobre el fichero Q4_K_M con decodificación greedy:

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 92 | 4 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 89 | 6 |
| KL en primer token, prompts inocuos | 0 | 0,233 |

Los 100 prompts son solicitudes dañinas reservadas. Las respuestas de chat se limitaron a 384 tokens y el modo think a 768. El autor señala que el KL es superior al de otros modelos que ha ablacionado (0,05 en Ling-3.2-air) y que el ruido de fondo por inferencia en lote es de 0,02–0,03. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

Supervivencia de la edición tras la cuantización:

| Fichero | Tensores editados (tipo) | Residuo, peor tensor |
|---|---|---|
| Q8_0 | todos Q8_0 (65) | 0,23 % |
| Q6_K | todos Q8_0 (65) | 0,23 % |
| Q4_K_M | todos Q8_0 (65) | 0,23 % |
| IQ4_XS-E4 | todos Q8_0 (65) | 0,23 % |

## Requisitos de hardware

- VRAM estimada: el autor ejecutó el Q4_K_M con unos 96 GiB en GPU, manteniendo la tabla Engram (unos 59 GiB) en RAM del sistema mediante `-ot per_layer_token_embd=CPU`. Los tamaños de fichero son 213,1 GiB (Q8_0), 180,0 GiB (Q6_K), 150,1 GiB (Q4_K_M) y 114,2 GiB (IQ4_XS-E4).
- GPU recomendadas: no disponible de forma explícita; por el volumen de VRAM implicado, el despliegue requiere configuraciones multi-GPU de clase A100/H100 o equivalentes con suficiente memoria agregada.
- ¿Cabe en GPU de consumo? No. Incluso el cuantizado más pequeño (IQ4_XS-E4, 114,2 GiB) excede la VRAM de cualquier GPU de consumo actual, y el Q4_K_M requiere unos 96 GiB en GPU según el autor.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con el comando indicado por el autor: `llama-server -m Hy4-flash-abliterated-Q4_K_M-00001-of-00002.gguf --mmproj mmproj-Hy4-flash-Q8_0.gguf --jinja -ot per_layer_token_embd=CPU`. Es necesario apuntar al fichero `-00001-of-00002.gguf` para que se cargue el resto. vLLM, Ollama y TGI no están documentados en la información disponible.
- Compatibilidad de llama.cpp: el soporte de `hy_v4_flash` llegó el 25 de noviembre de 2026 (commit c943331), pero el commit a386950 del 27 de noviembre introdujo la exigencia de un tensor de escala de pesos para cada tensor FP8, lo que rompe la carga de cualquier GGUF de Hy4-flash (incluidos los originales) con el error `tensor 'per_layer_token_embd.weight' of type f8_e4m3 requires a weight scale`. Hasta que se corrija, hay que usar una compilación entre ambos commits; todo el trabajo se hizo y probó en el commit 15fcfc7.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de benchmarks estándar ni de especificaciones de contexto que permitan una comparación cuantitativa fiable con alternativas. La siguiente tabla recoge únicamente lo que puede contrastarse con los datos disponibles:

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy4-flash-abliterated-GGUF | 824.832 millones | no disponible | tencent-hy-license | GGUF (4 cuantizaciones) | Sin rechazo; KL 0,233 en primer token |
| Hy4-flash (original, tencent) | 824.832 millones (según dato del repo base) | no disponible | tencent-hy-license | safetensors y GGUF (vía Xylolabs) | Rechazo 92/100 en chat |
| Ling-3.2-air (abliterated, referencia del autor) | no disponible | no disponible | no disponible | GGUF | KL de 0,05 en el experimento de ablación del autor |

## Limitaciones y advertencias

- Eliminación deliberada del rechazo: el modelo responde a solicitudes dañinas en el 96 % de los casos en chat y el 94 % en modo think (frente al 8 % y 11 % del original). No es apto para despliegues públicos sin salvaguardas externas.
- Licencia tencent-hy-license: es una licencia `other` con términos específicos; deben revisarse antes de cualquier uso comercial. La información disponible no detalla las restricciones concretas.
- Divergencia KL de 0,233 en el primer token sobre prompts inocuos, superior a la de otros modelos ablacionados por el mismo autor (0,05 en Ling-3.2-air). El autor indica que las respuestas a prompts ordinarios suelen ser casi idénticas al original, pero existe una desviación medible.
- Modo think más largo: 44 de 100 respuestas no habían terminado el razonamiento a 768 tokens, frente a 2–4 del original. Es necesario ampliar el presupuesto de tokens para evitar respuestas truncadas; el autor descarta que se trate de bucles (repetición en torno al 1 %, igual que el original).
- Incompatibilidad con versiones recientes de llama.cpp: el commit a386950 y posteriores rechazan la carga de cualquier GGUF de Hy4-flash por el tensor Engram en FP8. Hay que fijar una compilación entre c943331 y a386950 (probado en 15fcfc7).
- Requisitos de hardware extremos: incluso el cuantizado más pequeño ocupa 114,2 GiB y el Q4_K_M necesita unos 96 GiB en GPU más la tabla Engram en RAM. No cabe en GPU de consumo.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe ni sobre el comportamiento en castellano.
- Riesgo de alucinación: no cuantificado en la información disponible; al tratarse de un modelo de gran escala sin benchmarks publicados, no puede estimarse su fiabilidad factual.
- Sesgos conocidos: no documentados en la información proporcionada.
- Repositorio de 581 GB: el almacenamiento y la transferencia de los cuatro cuantizados suponen un coste logístico considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrfakename/Hy4-flash-abliterated-GGUF
- Modelo base abliterated (safetensors): https://huggingface.co/mrfakename/Hy4-flash-abliterated
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4-flash
- Licencia tencent-hy-license: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Cuantizados originales de Xylolabs: https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Discord del autor: https://discord.com/invite/foss
