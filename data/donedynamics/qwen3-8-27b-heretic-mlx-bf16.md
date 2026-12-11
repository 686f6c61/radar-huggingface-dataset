# donedynamics/Qwen3.8-27B-heretic-MLX-bf16

## Resumen

Qwen3.8-27B-heretic-MLX-bf16 es una conversión no cuantizada (bfloat16) al formato MLX del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, publicada por el usuario donedynamics para su ejecución en Apple Silicon. Se trata de una derivación "abliterated" (etiquetada como heretic) del modelo Qwen/Qwen3.8-27B, en la que se ha eliminado quirúrgicamente el comportamiento de rechazo, de modo que responde a peticiones que un modelo alineado por seguridad declinaría. La conversión solo cambia el formato y la precisión: no añade ni retira alineación respecto al modelo fuente.

El repositorio contiene únicamente la torre de lenguaje: aunque el modelo base es multimodal (image-text-to-text), esta conversión es solo texto, sin `vision_config` ni tensores de la torre de visión, por lo que la entrada de imagen y vídeo no funciona. El modelo tiene 26.895.993.856 parámetros (unos 26,9 mil millones) y se distribuye en 11 shards safetensors con un tamaño total de repositorio de 54,7 GB.

Su relevancia es doble: por un lado, sirve como referencia de calidad en bf16 frente a las builds cuantizadas del mismo autor (4, 6 y 8 bits); por otro, incorpora la cabeza de predicción multi-token (MTP) de Qwen para decodificación especulativa, que acelera la generación entre 3,2 y 5,65 veces según la carga. Está pensado para desarrolladores que trabajan en Mac con memoria unificada amplia y necesitan evaluar el comportamiento sin censura del modelo fuente con la máxima fidelidad numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`) con cabeza de predicción multi-token (MTP); conversión MLX solo de la torre de lenguaje |
| Parametros totales | 26.895.993.856 (aproximadamente 26,9 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Esta build es bf16 sin cuantizar; el mismo autor publica variantes de 4 bits (4,501 bits/peso), 6 bits (6,501) y 8 bits (8,501) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (11 shards, bf16); incluye shard separado `model-mtp.safetensors` con la cabeza MTP (15 tensores) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Qwen3.5 con 26,9 mil millones de parámetros, convertido a MLX manteniendo los pesos en bfloat16 exactamente como los tenía el modelo fuente. La conversión afecta solo a la torre de lenguaje: el `config` no incluye `vision_config` y ningún tensor pertenece a la torre de visión del modelo multimodal original. La model card menciona capas recurrentes (48 en total) en el contexto del bug de `mlx_lm.server`, lo que sugiere una arquitectura híbrida con componentes recurrentes además de atención, aunque no se detalla la proporción ni el mecanismo exacto.

El modelo base es una versión abliterated del Qwen3.8-27B original: se ha eliminado el comportamiento de rechazo mediante edición quirúrgica de los pesos, sin reentrenamiento adicional en esta conversión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La innovación técnica destacable es la cabeza de predicción multi-token (MTP): una capa densa de 15 tensores que propone varios tokens por adelantado y que el modelo completo verifica en una sola pasada forward, de modo que cada token aceptado cuesta un paso en lugar de varios. La cabeza solo decide cuántos tokens se verifican a la vez; la elección final de cada token sigue siendo del modelo completo.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat que soporta `enable_thinking` y `reasoning_effort`.
- Modo de razonamiento (thinking) activado por defecto, con etiquetas think; consume tokens antes de la respuesta final.
- Decodificación especulativa mediante cabeza MTP, con tasas de aceptación de borradores del 91 % al 100 % en las pruebas publicadas.
- Respuestas sin rechazo por alineación de seguridad (comportamiento abliterated), incluyendo temas que un modelo safety-tuned declinaría.
- Generación de texto de formato largo: la model card documenta respuestas de más de 1.600 caracteres y pruebas con presupuestos de 384 tokens.
- Integración con el ecosistema MLX: `mlx-lm` (generate y server), `mlx-vlm` y el servidor oMLX con API compatible con OpenAI.
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión, audio e imagen: no disponibles en esta conversión (solo texto).

## Casos de uso

- Evaluación de referencia en bf16: usar esta build como punto de comparación de calidad frente a las variantes de 4, 6 y 8 bits del mismo autor, midiendo la degradación introducida por la cuantización en tareas concretas antes de desplegar una build ligera.
- Investigación sobre alineación y seguridad: analizar el comportamiento de un modelo abliterated frente a su versión safety-tuned en conjuntos de prompts controlados, con fines de estudio de mecanismos de rechazo.
- Generación de texto largo en local: con la cabeza MTP activada y el launcher corregido para `mlx_lm.server`, el modelo puede producir respuestas de decenas de miles de tokens en un Mac Studio, útil para redacción técnica o resúmenes extensos.
- Asistencia de escritura y edición de copia: la prueba de "copy edit" de la model card alcanza 70,6 tok/s con MTP y 100 % de aceptación de borradores, un escenario realista para revisión y reescritura de textos en local.
- Desarrollo de prototipos de chat sin conexión: desplegado con oMLX y su API compatible con OpenAI, permite integrar un endpoint de chat en aplicaciones locales sin depender de servicios en la nube.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite estudiar el equilibrio entre velocidad y fidelidad, ya que las respuestas con y sin cabeza no son idénticas (coinciden en los primeros 233 de 1.605 caracteres en la prueba publicada).
- Flujos de trabajo con datos sensibles en estación de trabajo Apple: al ejecutarse íntegramente en memoria unificada local, evita enviar prompts a terceros, adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye mediciones de velocidad y memoria del propio autor, realizadas en un Mac Studio M3 Ultra (512 GB de memoria unificada), macOS 26.5.2, `mlx-lm` 0.31.3, con un prompt de 68 tokens y 120 tokens generados, en una sola ejecución:

| Build | Tamano | Bits/peso | Generacion (tok/s) | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,1 GB | 4,501 | 37,9 | 15,5 GB |
| 6-bit | 21,9 GB | 6,501 | 27,9 | 22,2 GB |
| 8-bit | 28,6 GB | 8,501 | 22,2 | 28,9 GB |
| bf16 (esta build) | 50,0 GB | 16 | 12,7 | 54,1 GB |

Rendimiento con la cabeza MTP activada frente a desactivada (misma máquina):

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|---|
| 4K | off | 12,4 tok/s | 39,8 tok/s | 3,20x | 91 % |
| copy edit | off | 12,5 tok/s | 70,6 tok/s | 5,65x | 100 % |

El autor advierte que son mediciones de una sola ejecución, una sola máquina y un solo prompt: una guía de orden de magnitud, no un benchmark.

## Requisitos de hardware

- Memoria: la build bf16 ocupa 50,0 GB de pesos y alcanza 54,1 GB de memoria pico; se necesita un Mac con memoria unificada superior a esa cifra (el autor la midió en un Mac Studio M3 Ultra de 512 GB).
- GPU: exclusivamente Apple Silicon (MLX); no está pensada para GPU NVIDIA (A100, H100, RTX 4090) ni para CUDA.
- GPU de consumo: no cabe en configuraciones de memoria unificada pequeñas; para Macs de 16-32 GB hay que recurrir a las builds de 4 bits (15,1 GB) o 6 bits (21,9 GB) del mismo autor.
- Despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.server`), `mlx-vlm` y oMLX (`omlx serve`, con API compatible con OpenAI). Requiere `mlx-lm` 0.32.0 o superior para manejar correctamente la cabeza MTP.
- Latencia y throughput: 12,7 tok/s en generación simple en la máquina de referencia; hasta 39,8 tok/s con MTP en prompt de 4K y 70,6 tok/s en edición de copia.
- Advertencia de servidor: `mlx_lm.server` en 0.32.2 y en `main` falla con `[metal::malloc] Resource limit (499000) exceeded` tras unos 10.000 tokens generados en una petición (con 48 capas recurrentes, alrededor de 10.600 tokens); `mlx_lm.generate`, oMLX y mlx-vlm no se ven afectados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-MLX-bf16 (esta ficha) | 26,9 mil millones | No disponible | MLX safetensors bf16 | Apache 2.0 | Hugging Face, 133 descargas |
| Qwen3.8-27B-heretic-MLX-4bit (mismo autor) | 26,9 mil millones | No disponible | MLX safetensors 4 bits | Apache 2.0 | Hugging Face; 37,9 tok/s, 15,5 GB pico |
| Qwen3.8-27B-heretic-MLX-8bit (mismo autor) | 26,9 mil millones | No disponible | MLX safetensors 8 bits | Apache 2.0 | Hugging Face; 22,2 tok/s, 28,9 GB pico |
| trohrbaugh/Qwen3.8-27B-heretic-ara (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B (modelo original) | No disponible | No disponible | No disponible | No disponible | Hugging Face; multimodal image-text-to-text |

No se dispone de datos de rendimiento en benchmarks ni de especificaciones del modelo original que permitan una comparación cuantitativa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo, por lo que responderá a peticiones que un modelo safety-tuned declinaría; el autor recomienda evaluarlo antes de ponerlo delante de usuarios y aplicar filtrado propio según el caso de uso.
- Solo texto: la torre de visión no está incluida; la entrada de imagen y vídeo no funciona aunque el modelo base sea multimodal.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo sin datos de benchmarks publicados, requiere validación en el dominio de aplicación.
- Deriva con MTP: las respuestas con la cabeza de predicción multi-token activada no son idénticas a las obtenidas sin ella (coinciden en los primeros 233 de 1.605 caracteres en la prueba publicada), por lo que no debe usarse si se exige reproducibilidad exacta.
- Modo thinking activado por defecto: consume tokens antes de la respuesta; con presupuestos pequeños de `max_tokens` puede devolver solo razonamiento. Hay que pasar `enable_thinking=False` para respuestas directas.
- Compatibilidad de versiones: `mlx-lm` 0.31.x y anteriores interpretan la cabeza MTP como un checkpoint sin convertir, desplazan los pesos de normalización y generan basura; es obligatorio usar 0.32.0 o superior.
- Bug conocido del servidor: `mlx_lm.server` en 0.32.2 y `main` falla tras unos 10.000 tokens por límite de buffers de Metal; requiere el launcher alternativo descrito en la model card.
- Idiomas soportados: no disponibles; no se puede confirmar la cobertura multilingüe.
- Longitud de contexto: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de alineación de seguridad traslada al desplegador la responsabilidad sobre el contenido generado.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-bf16
- Build de 4 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Build de 6 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-6bit
- Build de 8 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-8bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta oMLX: https://github.com/jundot/omlx
