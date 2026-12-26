# MirilAI/Zeg-Smart-Mode-S1-mini-LoRA

## Resumen

Zeg Smart Mode es un adaptador LoRA publicado por MirilAI sobre el modelo base `superwhisper/s1-mini-GGUF`, orientado a la edición de texto dictado por voz. El adaptador convierte una transcripción con marcas de voz, vacilaciones y correcciones sobre la marcha en una versión limpia y editada del mensaje, una tarea que el propio autor denomina "Smart Mode": el usuario dicta una versión inicial y añade una instrucción hablada para modificar lo dictado. El adaptador pesa aproximadamente 20 MB en formato GGUF compatible con `llama.cpp`, y se distribuye bajo la licencia `s1-mini-license`.

El interés del lanzamiento está en la combinación de un adaptador muy pequeño con un modelo base pensado para limpieza de dictado y con soporte de 25 idiomas europeos. La model card describe experimentos de evaluación interna sobre 1.584 mensajes no vistos, 720 casos de opciones reordenadas, 792 casos de reproducción de voz y 192 notas largas, donde la versión 0.1.5 mejora respecto a la 0.1.4 en coincidencia exacta de la edición (de 472 a 637 casos en mensajes no vistos), aunque también aumenta el número de elecciones incorrectas sin aviso (de 15 a 22 en 264 solicitudes de selección de alternativa). El modelo está pensado para ejecutarse en local y combinarse con reconocimiento de voz también local.

Es relevante porque muestra una tendencia práctica: adaptadores LoRA específicos para tareas de corrección en el post-procesado de la transcripción, desplegables en `llama.cpp` y orientados a privacidad, ya que la model card indica que el micrófono, el reconocimiento de voz y la limpieza permanecen en la máquina del usuario. No obstante, no se dispone de datos verificados de número de parámetros ni de tamaño exacto del modelo base en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre `superwhisper/s1-mini-GGUF` (arquitectura del base no disponible) |
| Parametros totales | no disponible (tamaño de parámetros sin verificar; no inferir a partir del repo) |
| Parametros activos | no aplica (no consta que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (adaptador); cuantizaciones concretas del base no disponibles |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | s1-mini-license (other) |
| Formato de pesos | GGUF (`SmartEditor.gguf`); etiquetas de adapter y LoRA |
| Tamaño del repositorio | 0,1 GB (adaptador de aproximadamente 20 MB según la model card) |
| Base model | `superwhisper/s1-mini-GGUF` (relación: adapter) |
| Dataset de entrenamiento | `MirilAI/Zeg-Smart-Mode-Training` |
| Dataset de evaluación | `MirilAI/Zeg-Smart-Mode-Eval` |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA cuantizado en GGUF que se aplica sobre el modelo base `superwhisper/s1-mini-GGUF`. La arquitectura del base no se detalla en la información proporcionada; únicamente se indica su compatibilidad con `llama.cpp` y su orientación a dictado y edición de texto. El adaptador no es un modelo completo: no consta número de parámetros del base ni longitud de contexto.

El entrenamiento se realizó sobre el dataset `MirilAI/Zeg-Smart-Mode-Training` y la evaluación sobre `MirilAI/Zeg-Smart-Mode-Eval`, con subconjuntos denominados "unseen stories", "shuffled choices", "speech replay" y "long notes". La tarea aprendida consiste en aplicar una instrucción hablada de edición sobre un texto dictado que contiene vacilaciones ("uh"), opciones alternativas y referencias por posición o por nombre, eliminando la instrucción repetida y conservando el resto del contenido. No se especifican en la model card el número de tokens de entrenamiento, la composición detallada del dataset, ni si se usó RLHF o DPO.

## Capacidades

- Edición de texto dictado: aplica una corrección hablada sobre una transcripción previa y devuelve la versión editada.
- Selección entre alternativas: resuelve peticiones como "elige la intermedia" entre opciones presentadas en el texto dictado, aunque la model card documenta fallos en esta tarea.
- Eliminación de instrucciones repetidas: retira la repetición de la instrucción de edición mientras conserva los detalles relevantes del mensaje.
- Multilingüe: 25 idiomas europeos, incluidos español, inglés, alemán, francés, italiano, portugués, neerlandés, polaco, rumano, sueco, danés, finés, griego y ucraniano, entre otros.
- Compatible con `llama.cpp` y formatos GGUF, lo que facilita ejecución local.
- Orientado a privacidad: la model card indica que el micrófono, el reconocimiento de voz y la limpieza permanecen en el Mac del usuario.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, visión, audio o modo de pensamiento (etiquetas think).

## Casos de uso

- Dictado por voz con correcciones sobre la marcha: el usuario dicta un mensaje y añade una instrucción hablada para cambiar una opción o eliminar algo; el adaptador aplica la edición y deja el texto final.
- Notas de reunión en varios idiomas: al soportar 25 idiomas europeos, permite limpiar transcripciones de reuniones en español, alemán o polaco manteniendo el mismo flujo de edición.
- Edición local de texto sensible: al ejecutarse en `llama.cpp` junto con reconocimiento de voz local, es adecuado para entornos donde el audio y el texto no deben salir de la máquina.
- Post-procesado de transcripciones de mensajes largos: la model card documenta mejoras en "long notes" (de 48 a 102 coincidencias en 192 casos), por lo que puede aplicarse a notas dictadas de más de 400 palabras, con la advertencia de que ningún editor acertó en los 89 casos complejos de ese tamaño.
- Integración en aplicaciones de escritorio tipo Zeg: el adaptador se distribuye junto a la aplicación Zeg (macOS), que lo usa para el modo de edición inteligente tras pulsar Fn.
- Selección de variantes en textos de trabajo: cuando el dictado incluye varias opciones (por ejemplo, acabados o materiales), el adaptador intenta resolver la elección, aunque con tasa de error documentada en los casos de selección.
- Flujos de limpieza de dictado sin conexión: al ser un GGUF compatible con `llama.cpp`, se integra en pipelines locales de transcripción sin depender de APIs externas.

## Benchmarks y rendimiento

La model card publica resultados de evaluación interna sobre su propio conjunto `MirilAI/Zeg-Smart-Mode-Eval`, comparando las versiones 0.1.4 y 0.1.5. La métrica es "ediciones completas que coinciden con la referencia" (whole edits matching the reference):

| Subconjunto | Casos | 0.1.4 | 0.1.5 | Nuevos aciertos | Perdidos |
|---|---:|---:|---:|---:|---:|
| Unseen stories | 1.584 | 472 | 637 | +201 | −36 |
| Shuffled choices | 720 | 292 | 403 | +123 | −12 |
| Speech replay | 792 | 159 | 142 | +9 | −26 |
| Long notes | 192 | 48 | 102 | +63 | −9 |

Además, la model card indica que en las 264 solicitudes de seleccionar una alternativa dentro de los mensajes no vistos, las elecciones incorrectas sin aviso subieron de 15 a 22, y que ninguno de los dos editores coincidió plenamente en ninguno de los 89 mensajes complejos de más de 400 palabras de ese conjunto. En una prueba con 144 ensayos de reordenación de tres objetos, el editor anterior acertó los tres mensajes en 20 ocasiones y Zeg 0.1.5 en 55.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- No disponible la VRAM estimada: la información indica explícitamente que el alcance del recuento de parámetros no está verificado y que no se infiera tamaño de pesos ni VRAM a partir de él.
- El adaptador ocupa aproximadamente 20 MB (repo de 0,1 GB), pero el consumo total depende del modelo base `superwhisper/s1-mini-GGUF`, cuyos requisitos no se detallan.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño del base, que no consta.
- Opciones de despliegue: `llama.cpp` con formato GGUF; la model card menciona ejecución local en macOS (aplicación Zeg), y no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de modelos comparables en la información proporcionada. La model card sí compara dos versiones del propio adaptador (0.1.4 frente a 0.1.5) en la tabla de benchmarks anterior, pero no ofrece comparativas con otros modelos de la misma categoría.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeg Smart Mode S1-mini LoRA (0.1.5) | no disponible (base s1-mini-GGUF) | no disponible | 637/1.584 en unseen stories; 403/720 en shuffled choices | s1-mini-license | Hugging Face, GGUF |
| Zeg Smart Mode S1-mini LoRA (0.1.4) | no disponible (base s1-mini-GGUF) | no disponible | 472/1.584; 292/720 | s1-mini-license | versión anterior |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no están documentados en la información disponible.
- Alucinación y errores silenciosos: la model card reporta un aumento de elecciones incorrectas sin aviso en solicitudes de selección de alternativa (de 15 a 22 en 264 casos); el modelo puede elegir mal sin avisar.
- Casos largos y complejos: ninguno de los editores comparados acertó plenamente en los 89 mensajes complejos de más de 400 palabras del conjunto de evaluación.
- Replay de voz: el subconjunto "speech replay" empeora en 0.1.5 respecto a 0.1.4 (de 159 a 142 coincidencias en 792 casos), lo que indica regresión en ese escenario.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en entradas muy largas más allá de lo reportado.
- Idiomas: soporte declarado de 25 idiomas, pero las pruebas mostradas en la model card son en inglés; no hay evaluación pública por idioma.
- Licencia: `s1-mini-license` (etiqueta `other`); no se detallan en la información las restricciones para uso comercial. Revisar el archivo `LICENSE` antes de usarlo en producción.
- Dependencia del base: el rendimiento real del adaptador depende completamente de `superwhisper/s1-mini-GGUF`; no es un modelo autónomo.
- No se documentan cuantizaciones específicas ni benchmarks estándar, por lo que la evaluación de calidad fuera de la tarea de edición de dictado es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MirilAI/Zeg-Smart-Mode-S1-mini-LoRA
- Adaptador GGUF: https://huggingface.co/MirilAI/Zeg-Smart-Mode-S1-mini-LoRA/resolve/main/SmartEditor.gguf
- Galería de ejemplos: https://huggingface.co/MirilAI/Zeg-Smart-Mode-S1-mini-LoRA/blob/main/GALLERY.md
- Dataset de entrenamiento: https://huggingface.co/datasets/MirilAI/Zeg-Smart-Mode-Training
- Dataset de evaluación: https://huggingface.co/datasets/MirilAI/Zeg-Smart-Mode-Eval
- Demo de Zeg: https://stephansturges.github.io/Zeg/
- Demo de rotaciones: https://stephansturges.github.io/Zeg/#rotation
- Última release para Mac: https://github.com/stephansturges/Zeg/releases/latest
- Código fuente: https://github.com/stephansturges/Zeg
