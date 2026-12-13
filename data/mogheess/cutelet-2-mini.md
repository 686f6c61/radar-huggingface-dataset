# mogheess/Cutelet-2-Mini

## Resumen

Cutelet 2 Mini es un adaptador LoRA de rango 16 publicado por el usuario mogheess sobre el modelo base Inkling 2 Mini de Thinking Machines Lab. No se trata de un modelo completo, sino de un ajuste fino especializado en una tarea muy concreta: transformar peticiones de edición en lenguaje natural sobre una pagina de portafolio en pequeños objetos JSON que un renderizador de la aplicación puede aplicar (cambiar tipografía, reordenar proyectos, añadir un botón o modificar el objeto 3D de la cabecera). El adaptador se distribuye como pesos PEFT en safetensors y requiere el modelo base y un runtime compatible con su arquitectura para funcionar.

La relevancia del artefacto es acotada: demuestra un patrón de structured output mediante LoRA para una aplicación de edición de portafolios, con un vocabulario de campos cerrado y validación de esquema. El adaptador incluye un system prompt, un helper en Python (`editor.py`) y un conjunto de evaluación congelado de 200 prompts en inglés. El repositorio ocupa 0,7 GB y contiene 434 tensores.

La información pública es escasa: no se declara licencia propia del adaptador (se remite a la Apache 2.0 del modelo base), no hay datos de arquitectura del modelo subyacente más allá de lo que indique su model card, y las cifras de rendimiento son específicas de la tarea de edición de portafolios, no de capacidades generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre el modelo base Inkling 2 Mini; arquitectura del base no disponible en la información proporcionada |
| Parametros totales | no disponible (el adaptador exporta 434 tensores; el tamaño del repo es 0,7 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el base; el entrenamiento usó un límite de 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos PEFT en safetensors; la cuantización dependerá del runtime y del modelo base) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible para el adaptador; el modelo base se declara Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 sobre Inkling 2 Mini. El entrenamiento se realizó sobre 1.000 estados de página, instrucciones y ediciones objetivo ensamblados de forma programática. Se usó una época con 32 pasos de optimizador, tamaño de lote 32, tasa de aprendizaje 0,0001, límite de 2.048 tokens y supervisión únicamente sobre el mensaje final del asistente. El export contiene 434 tensores y la configuración del adaptador identifica el modelo base upstream. No se detalla la composición del dataset más allá de que el vocabulario refleja un portafolio concreto (IDs de proyecto, nombres de sección, temas y colocaciones).

La innovación técnica no está en la arquitectura sino en el patrón de uso: el adaptador aprende a emitir objetos JSON con un vocabulario cerrado de campos (por ejemplo `label`, `object`, `theme`, `placement`) que la aplicación valida contra un esquema antes de aplicarlos. El helper `editor.py` construye los mensajes y comprueba el vocabulario de salida, y la model card recomienda temperatura cero y esfuerzo de razonamiento cero como punto de partida. No se mencionan RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de parches JSON estructurados para editar una página de portafolio: tipografía, orden de proyectos, botones y objeto 3D.
- Interpretación de instrucciones de seguimiento gracias al campo `focus`, que indica el último elemento editado.
- Salida con vocabulario cerrado y validación de esquema (200 de 200 salidas del adaptador pasaron la validación en la evaluación).
- Manejo de peticiones no soportadas devolviendo un objeto vacío como señal de "sin edición".
- Edición de texto con escape de contenido y soporte de deshacer en la aplicación.
- Capacidades multilingües: solo inglés.
- No soporta tool calling general, agentes multi-paso, visión, audio ni modo de razonamiento extendido; el alcance es la edición estructurada de una página.

## Casos de uso

- Edición asistida de portafolios web: el usuario escribe "hazlo un cubo" o "que diga Saluda" y el adaptador devuelve `{"object":"cube"}` o `{"label":"Say hi"}` que el renderizador aplica sobre el estado actual de la página.
- Reordenación de proyectos: el adaptador puede emitir cambios de orden de proyectos a partir de instrucciones en lenguaje natural, apoyándose en los IDs de proyecto del vocabulario del portafolio.
- Ajustes de tema y tipografía: instrucciones como cambiar el tema a lila o la colocación a superior se traducen en campos `theme` y `placement` validados por el esquema.
- Flujos de edición con deshacer: al devolver parches pequeños y validados, la aplicación puede registrar cada cambio y permitir al visitante revertirlo, tratando la respuesta como dato no confiable.
- Prototipado de una capa de structured output: sirve como referencia para implementar un LoRA que mapee lenguaje natural a JSON con vocabulario cerrado en otras aplicaciones.
- Regresión de calidad en pipelines de edición: el conjunto de 200 prompts congelados y el helper de validación permiten comprobar que cambios en el prompt o el renderizador no rompen la salida esperada.

## Benchmarks y rendimiento

Resultados de la evaluación del autor sobre 200 prompts en inglés congelados antes del piloto (una sola tentativa determinista por prompt en Tinker, sin la lógica de fallback del editor):

| Tarea | Base Inkling | Cutelet |
|---|---:|---:|
| Cambio único | 39/40 | 36/40 |
| Cambios múltiples | 38/40 | 40/40 |
| Seguimientos | 39/40 | 38/40 |
| Orden de proyectos | 20/20 | 20/20 |
| Ediciones de texto | 20/20 | 20/20 |
| Peticiones no soportadas | 18/20 | 20/20 |
| Restricciones creativas | 8/20 | 15/20 |
| Total | 182/200 | 189/200 |

El adaptador acertó 12 casos que el base falló y falló 5 que el base acertó. Las comprobaciones creativas exigen dos restricciones explícitas y al menos dos cambios adicionales en diez briefs de diseño. El autor advierte que el benchmark es una comprobación de regresión y no mide rendimiento en portafolios arbitrarios ni gusto visual; alternativas semánticamente similares pueden fallar por coincidencia exacta.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador por sí solo; depende del modelo base Inkling 2 Mini, cuyo tamaño no se detalla en la información proporcionada.
- GPU recomendadas: no disponible; el autor ejecutó la evaluación en Tinker, sin especificar hardware.
- GPU de consumo: no se puede confirmar si cabe en una RTX 4090 u otras GPU de consumo sin conocer el tamaño del modelo base.
- Despliegue: requiere un runtime que soporte la arquitectura de Inkling 2 Mini y el formato LoRA de PEFT; se necesita cargar el adaptador junto al modelo base. El autor menciona Tinker como entorno de evaluación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores LoRA comparables en la información proporcionada. La comparación más directa disponible es contra el propio modelo base sin adaptar, cuyos resultados en la evaluación del autor figuran en la tabla de benchmarks (182/200 frente a 189/200). Para el resto de alternativas: no disponible.

## Limitaciones y advertencias

- El vocabulario está atado a un portafolio concreto (IDs de proyecto, nombres de sección, temas); un sitio rediseñado necesita mapear los mismos campos a sus componentes.
- Las funcionalidades nuevas requieren cambios en el esquema y en el renderizador; el adaptador no puede inventar campos fuera del vocabulario.
- Puede confundir la disposición de la página con la de la galería o cambiar ajustes no relacionados.
- No puede desplegar un sitio, enviar correos ni editar código fuente arbitrario.
- La salida debe tratarse como dato no confiable: validar el esquema, escapar el texto y permitir deshacer.
- Solo inglés; no hay soporte multilingüe declarado.
- Licencia del adaptador no declarada; el uso comercial queda sujeto a los términos del modelo base (Apache 2.0 según su model card).
- Riesgo de alucinación en campos o valores no contemplados, mitigado parcialmente por la validación de esquema, que en la evaluación aceptó el 100 % de las salidas.
- El benchmark es una comprobación de regresión sobre prompts que comparten plantillas y vocabulario con el entrenamiento; no mide rendimiento en portafolios arbitrarios ni calidad visual.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/mogheess/Cutelet-2-Mini
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- System prompt del adaptador: https://huggingface.co/mogheess/Cutelet-2-Mini/blob/main/system_prompt.txt
- Helper de Python (`editor.py`): https://huggingface.co/mogheess/Cutelet-2-Mini/blob/main/editor.py
- Resultados de evaluación (`evaluation.json`): https://huggingface.co/mogheess/Cutelet-2-Mini/blob/main/evaluation.json
