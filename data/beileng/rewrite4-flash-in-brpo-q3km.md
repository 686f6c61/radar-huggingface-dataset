# beileng/rewrite4-flash-in-brpo-q3km

## Resumen

rewrite4-flash-in-brpo-q3km es un modelo derivado de Qwen4-35B-A3B, publicado por el usuario beileng en Hugging Face, especializado en la reescritura de texto en chino para eliminar el estilo "AI" (去 AI 味) en novelas web, novelas chinas y textos de rol. No es un modelo de creación o continuación desde cero, sino una herramienta de reescritura que recibe texto marcado a nivel de frase y devuelve un texto reescrito con menos clichés. La versión publicada en este repositorio es un checkpoint intermedio ("Wave 29") del proceso de aprendizaje por refuerzo y se distribuye cuantizada en GGUF Q3_K_M para dispositivos de 16 GiB de VRAM o de memoria.

El modelo base es Qwen4-35B-A3B, un transformer Mixture-of-Experts (MoE) de 35B parámetros totales y 3B activos por token. El checkpoint incorpora una tabla de lookup PLE (`per_layer_token_embd`) de 20,5B parámetros que se mantiene en IQ4_NL (~11,5 GiB) y se consulta de forma dispersa, más una capa MTP (multi-token prediction) para decodificación especulativa. El repositorio completo pesa 29,3 GB.

Es relevante ahora porque ofrece una alternativa local, bajo licencia Apache-2.0, para tareas de reescritura estilística en chino con requisitos de hardware accesibles, y porque el autor publica variantes complementarias (BF16, MLX 4-bit, Q4_K_M, NVFP4) que cubren desde Mac Apple Silicon hasta servidores de alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con tabla PLE de lookup disperso y capa MTP; formato GGUF para llama.cpp |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B base + 20,5B en PLE |
| Parametros activos | A3B por token en la base (ficha: 3B activos) |
| Longitud de contexto | No fijada en la model card; el autor recomienda configurar 14.336 o 16.384 tokens |
| Tipos de cuantizacion | Q3_K_M (este repo), con PLE en IQ4_NL; también existen BF16, MLX 4-bit, Q4_K_M y NVFP4 en la colección |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (pesos); condiciones finales según la licencia de Qwen |
| Formato de pesos | GGUF (llama.cpp); otras variantes en safetensors/BF16 y MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura Mixture-of-Experts en la que el backbone activa 3B parámetros por token sobre 35B totales. Sobre esa base, rewrite4-flash añade una tabla de embedding por capa (PLE, `per_layer_token_embd`) de 20,5B parámetros que se consulta mediante lookup disperso y no participa en cómputo matricial; en la cuantización Q3_K_M se conserva en IQ4_NL (~11,5 GiB) y puede descargarse a CPU con `-ot "per_layer_token_embd=CPU"`. También incorpora una capa MTP nativa para decodificación especulativa.

El entrenamiento combina ajuste supervisado (SFT) previo con aprendizaje por refuerzo (BRPO/DivPO; las etiquetas del repo mencionan `brpo` y `divpo`). Este checkpoint corresponde a la ola 29 ("Wave 29") del RL y se presentan como ventajas frente al SFT inicial: reducción de errores de coherencia y cambios de persona gramatical, menor presencia de clichés típicos de salida de IA y mejor eficiencia de razonamiento. La cuantización se realiza con una matriz de importancia (`imatrix_w29.dat`) calculada con trayectorias reales de la ola 29. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Reescritura estilística de texto en chino para eliminar clichés de "IA" (八股) en novelas web, novelas y textos de rol.
- Procesamiento de entrada marcada a nivel de frase: el texto se etiqueta con puntuaciones de `jevnovel3 0.8B` y se procesa como una única instrucción concatenada.
- Generación de texto conversacional de un solo turno con una instrucción fija (`INSTRUCTION.txt`) concatenada al original.
- Modo de razonamiento con etiquetas think, con un límite de generación recomendado de 10.240 tokens para evitar truncamientos.
- Ajuste a temperatura baja de entrenamiento (0,85) con `min_p=0,08`, orientado a mantener estabilidad de persona gramatical y coherencia lógica.
- Integración con el backend asociado `bei-leng/rewrite`, que incluye localización de cuerpo (`locate`), puntuación JEVnovel, interfaz web de reescritura, conexión con SillyTavern y exposición de una API.
- Capacidades generales del Qwen4-35B-A3B subyacente (generación de texto, razonamiento): no verificadas en la model card; el uso declarado es únicamente la reescritura.

## Casos de uso

- Reescritura de capítulos de novelas web en chino: se etiqueta cada frase con el pipeline JEVnovel, se concatena la instrucción `INSTRUCTION.txt` y el capítulo, y el modelo devuelve la versión sin clichés, aprovechando la ventana recomendada de 14.336–16.384 tokens para textos largos.
- Corrección de estilo en producción editorial: el backend `bei-leng/rewrite` ofrece API y UI web, de modo que un equipo editorial puede cargar manuscritos y obtener propuestas de reescritura revisables antes de la publicación.
- Integración con SillyTavern: el backend asociado conecta el modelo con SillyTavern para reescribir respuestas de personajes de rol y reducir el tono repetitivo entre turnos.
- Normalización de diálogos en proyectos de escritura colaborativa: el modelo recibe fragmentos concretos con puntuaciones por frase y puede procesarse por lotes para unificar el estilo de varios autores.
- Procesado local en equipos con 16 GiB de VRAM: desplegando con `llama-server -ngl 99 -ot "per_layer_token_embd=CPU"` el usuario mantiene toda la generación en local sin enviar el manuscrito a terceros.
- Filtro de reescritura en pipelines de moderación o curación de contenido: el modelo reescribe fragmentos con estilo "generado" detectado y los devuelve en un formato más natural, útil para sistemas que almacenan textos de rol o novela generados sintéticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `TECHNICAL_REPORT.md` y `EXAMPLES.md` del repositorio para evaluación de entrenamiento y comparativas de reescritura, pero esos archivos no se han incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 29,3 GB; ~26,94 GiB en disco para el GGUF Q3_K_M. Con la tabla PLE descargada a CPU, el backbone MoE + atención ocupa ~14,5 GiB de VRAM; si se carga todo el modelo en GPU se necesita espacio para los ~26,94 GiB.
- Con GPU de 16 GiB: ejecutable con `-ot "per_layer_token_embd=CPU"` (descarga ~11,5 GiB de PLE a memoria del sistema).
- Con GPU de 32 GiB o más: carga completa del modelo en VRAM.
- Opciones de despliegue: `llama.cpp` (llama-server), actualizado a la versión main que soporte `qwen4exp`; las variantes MLX 4-bit (Apple Silicon), BF16, Q4_K_M y NVFP4 están destinadas a otros entornos.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración recomendada: `-c 14336` o `-c 16384`, `max_tokens` 10240, temperatura 0,85, `min_p` 0,08, `top_p` 1,0, `top_k` 0, `repeat_penalty` 1,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea / enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-flash-in-brpo-q3km | 56,4B totales Hub (35B base + 20,5B PLE) | Configurable; recomendado 14.336–16.384 | Reescritura de textos en chino sin clichés de IA | Apache-2.0 | GGUF Q3_K_M en HF; variantes BF16, MLX 4-bit, Q4_K_M, NVFP4 en la colección |
| rewrite4-flash-in-brpo-q4km | Base Qwen4-35B-A3B | No especificado | Igual tarea, cuantización Q4_K_M | Apache-2.0 | Repositorio hermano en HF |
| rewrite4-flash-in-brpo-mlx-4bit | Base Qwen4-35B-A3B | No especificado | Igual tarea, orientado a Apple Silicon | Apache-2.0 | Repositorio hermano en HF |
| Otros modelos de reescritura de texto en chino | No disponible | No disponible | Reescritura estilística | No disponible | No disponible en la información aportada |

## Limitaciones y advertencias

- Es un modelo de reescritura, no de creación o continuación: no debe usarse para generar textos nuevos desde cero.
- Solo soporta chino (zh); el rendimiento en otros idiomas no está documentado.
- Solo una instrucción fija y una única mensaje de usuario; no se usa el rol `system`. Si no se concatenan correctamente `INSTRUCTION.txt` y el texto puntuado, los resultados pueden degradarse.
- Requiere `llama.cpp` con soporte de `qwen4exp`; versiones antiguas no cargarán el modelo.
- La temperatura por encima de la recomendada (0,85) provoca, según el autor, cambios de persona y reaparición de clichés; los parámetros de muestreo del JSON deben respetarse.
- Riesgo de alucinación y deriva lógica: aunque el RL reduce errores frente al SFT, no se eliminan; el propio autor advierte de la existencia de errores de lógica y cambios de persona gramatical.
- El checkpoint es un "mid-checkpoint" de entrenamiento (Wave 29), no una versión final; su estabilidad en producción no está garantizada.
- La model card advierte de que es un modelo de investigación y pide no usarlo para generación ilegal o que infrinja normativa.
- La licencia de los pesos es Apache-2.0, pero los términos finales dependen de la licencia de Qwen.
- No se publican benchmarks cuantitativos en la información disponible; solo afirmaciones cualitativas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Informe técnico del repo: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km/blob/main/TECHNICAL_REPORT.md
- Comparativas de reescritura: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km/blob/main/EXAMPLES.md
- Backend asociado en GitHub: https://github.com/bei-leng/rewrite
- Colección de checkpoints intermedios: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variante BF16: https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16
- Variante MLX 4-bit: https://huggingface.co/beileng/rewrite4-flash-in-brpo-mlx-4bit
- Variante GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Variante NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
