# cua-ai/cua-s1-forms

## Resumen

`cua-s1-forms` es un modelo de puntuación de opciones (option scorer) para el relleno automático de formularios en interfaces gráficas, desarrollado por cua-ai dentro de la familia de investigación Cua-S1. No es un modelo generativo de texto: dado un elemento de interfaz y una lista de opciones tipadas, devuelve una probabilidad por opción en una sola pasada hacia delante. Con 706.048 parámetros entrenables, es un modelo extremadamente compacto orientado a la fase de decisión de un agente de uso de ordenador (computer-use).

El modelo se enmarca en la categoría de "modelos system-one": decisiones rápidas, locales y de una sola pasada, en contraste con los modelos system-two que razonan de forma extendida. Su contrato de entrada y salida es idéntico al de Jev de TypeSafe. Cada elemento accionable de un formulario se puntúa de forma independiente y en un único lote paralelo; el orden de ejecución (rellenos, luego casillas, luego el clic de envío) lo decide el código que lo rodea, no el modelo.

La relevancia actual radica en su tamaño: con menos de un millón de parámetros puede ejecutarse en CPU y sustituir llamadas a APIs alojadas en tareas de relleno de formularios, con una precisión reportada por el autor del 99,7 % frente al 83,6 % de la API Jev alojada sin ajuste fino. La distribución se hace exclusivamente en safetensors, tras retirarse un checkpoint pickle por riesgo de ejecución de código arbitrario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding a nivel de byte + encoder Transformer de 2 capas (ancho 128, 4 cabezas) + cabeza de atención sobre opciones |
| Parametros totales | 706.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto truncado a 224 bytes; cada opción truncada a 96 bytes |
| Tipos de cuantizacion | no disponible (el modelo es tan pequeño que la cuantización no es un eje relevante) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`cua-s1-forms.safetensors`) + configuración JSON (`cua-s1-forms.json`) |

## Arquitectura y entrenamiento

La arquitectura consta de un embedding a nivel de byte y un encoder Transformer de 2 capas con anchura 128 y 4 cabezas de atención. El contexto y el texto de cada opción se codifican por separado. Una cabeza de atención sobre opciones usa cada opción como query contra los tokens de contexto para producir un vector de contexto atendido; un producto escalar compartido convierte cada par (opción, contexto atendido) en un logit, seguido de softmax sobre el número de opciones vivas. El modelo suma 706.048 parámetros entrenables.

El entrenamiento se realizó sobre 10.000 episodios sintéticos generados por `cua_s1/synth.py`. Cada episodio contiene un formulario aleatorio de entre 2 y 16 campos, extraídos de un catálogo de 55 conceptos con sinónimos para etiquetas de formulario y de documento. Cada formulario se empareja con una persona ficticia aleatoria y un documento con entidades distractoras y pares confusores forzados (por ejemplo, `email` y `street`, `phone` y `emergency contact phone`, `state` y `university`). Los sufijos de título de ventana se aleatorizan y el 20 % de los títulos se eliminan. El generador usa números de teléfono reservados, dominios `.invalid`, identificadores de prueba inválidos y marcas ficticias; no se incluyen envíos de usuarios reales. Las particiones son disjuntas por firma exacta de campos, de modo que el conjunto de campos de un formulario de test nunca aparece en entrenamiento. Se usó AdamW con schedule coseno y warmup, 6 épocas, tamaño de lote 128 y entropía cruzada sobre el número de opciones vivas.

## Capacidades

- Puntuación de opciones para relleno de formularios: devuelve una probabilidad por opción (una por entidad del documento más las acciones fijas `check`, `click` y `skip`).
- Puntuación paralela de todos los elementos accionables de un formulario en un único lote.
- Selección de entidad del documento para cada campo, con robustez frente a pares confusores (teléfono frente a teléfono de contacto de emergencia, correo frente a calle).
- Discriminación de acciones: rellenar, marcar casilla, hacer clic o saltar.
- No genera texto libre; no soporta tool calling ni razonamiento multi-paso por sí mismo.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Automatización de alta de pacientes en portales clínicos: el modelo puntúa cada campo del formulario contra las entidades del documento del paciente y selecciona la entidad correcta, evitando confundir el teléfono principal con el de contacto de emergencia.
- Relleno de formularios de registro en aplicaciones web internas: al ejecutarse en CPU y en una sola pasada, puede integrarse en un bucle de agente que recorre el DOM o el árbol de accesibilidad y decide la acción por elemento.
- Procesamiento por lotes de formularios PDF convertidos a UI: con 196 decisiones sobre 3 formularios reales y 3 PDF reales reportadas por el autor, es adecuado para pipelines de digitalización de documentación administrativa.
- Sustitución de APIs alojadas en tareas de decisión de formularios: al ser un checkpoint local de menos de 1 MB lógico, elimina la latencia de red y el coste por llamada en flujos de alta volumen.
- Componente de un agente computer-use más amplio: se usa como planificador de acciones de formulario dentro de un bucle que delega la ejecución en Cua Driver (`set_value` o `click`), con el orden decidido por código descendente.
- Evaluación y desarrollo de modelos system-one: sirve como referencia reproducible para investigar la separación entre decisión rápida y razonamiento extendido en agentes de interfaz.
- Filtrado de candidatos en pipelines de extracción de datos: la puntuación por opción permite descartar entidades distractoras antes de un paso de validación posterior.

## Benchmarks y rendimiento

Los resultados fueron reportados por el autor en la publicación. El documento de resultados de soporte no forma parte del repositorio `trycua/cua` y `libs/cua-s1` no reproduce estas cifras. Las mejores métricas de validación están registradas en `cua-s1-forms.json`.

| Split | Top-1 | Notas |
|---|---:|---|
| Test sintético (formularios disjuntos, unas 15.000 decisiones) | 99,95 % | Pares confusores forzados incluidos |
| Evaluación demo real (3 formularios reales y 3 PDF reales, 196 decisiones, sin datos sintéticos) | 100 % | |
| Control con contexto barajado | 37 % | Indica que el modelo lee el elemento y no estadísticas de opciones |
| Comparativa directa en la misma tarea: este modelo | 99,7 % | Reportado por el autor |
| Comparativa directa en la misma tarea: API Jev alojada (`jev-latest`, sin ajuste fino) | 83,6 % | Reportado por el autor |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 para los 706.048 parámetros; el modelo cabe holgadamente en cualquier GPU consumer e incluso en memoria de CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100) lo ejecuta con latencia despreciable. Es viable en CPU.
- Cabe en cualquier GPU consumer, incluida una iGPU, y en entornos sin acelerador.
- Opciones de despliegue: paquete `cua-s1` instalado desde un checkout de `trycua/cua` (`uv sync --project libs/cua-s1/python`), con `load_checkpoint` y `select_device("auto")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles de forma numérica; por tamaño y arquitectura (2 capas, una pasada) se espera latencia de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cua-s1-forms | 706.048 | 224 bytes de contexto, 96 bytes por opción | Option scorer system-one para formularios | MIT | Hugging Face, safetensors |
| Jev (TypeSafe, API alojada) | no disponible | no disponible | Option scorer system-one, mismo contrato de E/S | no disponible | API alojada |
| Cua-S1-4B (adaptadores de la misma familia) | 4B | no disponible | Modelo mayor de la familia Cua-S1, usado por el selector jev-use | no disponible | Repositorio `trycua/cua` |

El selector cerrado de candidatos `jev-use` solo admite los adaptadores Cua-S1-4B y no carga este checkpoint, por lo que no son intercambiables directamente.

## Limitaciones y advertencias

- El modelo no genera texto; cualquier uso que espere generación o razonamiento conversacional es inadecuado.
- Solo soporta inglés en las etiquetas y el contenido del contexto.
- El contexto se trunca a 224 bytes y cada opción a 96 bytes; formularios con etiquetas largas o muchas entidades pueden perder información.
- Las métricas de rendimiento son reportadas por el autor y no están reproducidas en el repositorio `libs/cua-s1`; deben tratarse con cautela en producción.
- El 100 % en la demo real se basa en solo 196 decisiones sobre 6 documentos, una muestra muy pequeña.
- Riesgo de alucinación de entidad: al elegir siempre el argmax, puede rellenar un campo con una entidad incorrecta cuando ninguna opción es válida; el código descendente debe validar el resultado.
- Sesgos: el entrenamiento usa exclusivamente datos sintéticos con marcas y datos ficticios; el comportamiento sobre formularios reales con convenciones locales, idiomas distintos del inglés o campos no cubiertos por el catálogo de 55 conceptos no está caracterizado.
- Restricciones de licencia: MIT permite uso comercial, pero se debe conservar el aviso de copyright.
- Advertencia de seguridad: no cargar ninguna copia `.pt` del modelo con `torch.load` ni `pickle`, incluidas copias de revisiones antiguas; el paquete `cua_s1` rechaza checkpoints pickle por diseño. Usar solo el par safetensors y JSON, que valida formato, versión y firma SHA-256 de los tensores.
- El checkpoint no es una release formalmente mapeada del perfil de investigación `cua-s1-form-v0`; para la revisión fijada y el loader, consultar los artefactos fijados del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cua-ai/cua-s1-forms
- Repositorio Cua-S1: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Artefactos fijados: https://github.com/trycua/cua/tree/main/libs/cua-s1#pinned-artifacts
- Planificador (`planner.py`): https://github.com/trycua/cua/blob/main/libs/cua-s1/python/src/cua_s1/planner.py
- Generador sintético (`synth.py`): https://github.com/trycua/cua/blob/main/libs/cua-s1/python/src/cua_s1/synth.py
- Incidencia sobre la retirada del pickle: https://github.com/trycua/cua/issues/3977
- Jev de TypeSafe: https://typesafe.ai/blog/introducing-system-one-models-and-jev
