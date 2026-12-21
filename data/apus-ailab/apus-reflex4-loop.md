# apus-ailab/APUS-Reflex4-Loop

## Resumen

APUS-Reflex4-Loop es un modelo multimodal desarrollado por apus-ailab, presentado en Hugging Face como un fine-tune de APUS-Reflex2.1. Su propuesta tecnica es un mecanismo de decision iterativo en el espacio latente: en lugar de generar una respuesta textual, el modelo revisa sus representaciones ocultas en varias pasadas hasta alcanzar una decision con un nivel de confianza suficiente. La arquitectura se etiqueta como qwen3_5 y emplea un lector recurrente con 8 slots de memoria que transportan informacion entre pasadas, junto con un codificador visual que aporta embeddings y posiciones espacio-temporales.

El modelo esta disenado para tareas de decision estructurada (eleccion entre opciones, juicios binarios y puntuaciones ordenadas) sobre texto e imagenes o video, no para generacion libre de texto. El mecanismo adaptativo ejecuta hasta 3 pasadas cuando las dos opciones mas probables difieren en menos de 0,20 de probabilidad, lo que permite ajustar latencia frente a precision. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors, y un tamano de repositorio de 52,5 GB.

Su relevancia actual reside en explorar una via alternativa a los modelos generativos para tareas de decision: reduce el coste de generar borradores textuales y expone probabilidades calibradas por pasada, algo util en pipelines que requieren decisiones auditables con umbral de confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 con lector recurrente de 8 slots de memoria y codificador visual |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de decision en multiples pasadas: el codificador visual entrega embeddings junto con posiciones espaciales y temporales al lector; las capas recurrentes mantienen 8 slots de memoria que persisten entre pasadas; y el lector devuelve directamente una decision y sus probabilidades sin redactar texto intermedio. El flujo es: texto e imagenes o video opcionales entran al lector, se ejecuta una primera pasada y, si la confianza es suficiente, se emite la decision; si las dos opciones mas probables quedan a menos de 0,20 de probabilidad, se realizan pasadas adicionales hasta un maximo de 3. El parametro `passes` permite forzar 1, 2 o 3 pasadas, y `tau_loop` a 0 fuerza la profundidad solicitada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se presenta como fine-tune de apus-ailab/APUS-Reflex2.1 y se acompana de un dataset de evaluacion propio (gump2049/APUS-Reflex-2.1-Loop-Eval) con ocho ejemplos de texto y doce preguntas. La innovacion tecnica destacable es el mecanismo de profundidad adaptativa en el espacio latente, que evita la generacion de borradores textuales y expone probabilidades por pasada.

## Capacidades

- Decision estructurada sobre texto: eleccion entre opciones (`choice`), juicio binario (`noul`) y niveles ordenados (`score`).
- Decision multimodal con hasta 8 imagenes estaticas ordenadas o un video corto (hasta 60 s, muestreo a 2 Hz, maximo 32 fotogramas).
- Formatos de imagen admitidos: PNG, JPEG, WebP y GIF estatico; video: MP4 y WebM.
- Profundidad de razonamiento configurable (1 a 3 pasadas) con umbral de confianza adaptativo.
- Salida con probabilidades calibradas por pregunta, adecuada para umbrales de confianza.
- Soporte bilingue: ingles y chino.
- Endpoints HTTP con autenticacion Bearer (`/v1/systemone`, `/v1/decide`, `/livez`).
- No soporta generacion de texto libre, bounding boxes ni seguimiento de objetos.

## Casos de uso

- Moderacion de contenido visual: el modelo puede clasificar imagenes o videos cortos con preguntas binarias (`noul`) sobre presencia de personas u objetos, devolviendo probabilidades que permiten fijar umbrales de revision humana.
- Control de calidad en lineas de produccion: con hasta 8 imagenes ordenadas por peticion, se pueden comparar estados antes y despues de un proceso y decidir si el resultado cumple con `choice` o `score`.
- Verificacion de orden en secuencias: el soporte de imagenes ordenadas y video permite comprobar si los pasos de un procedimiento se ejecutaron en la secuencia correcta.
- Triaje de incidencias con confianza: el mecanismo adaptativo de hasta 3 pasadas es util cuando la diferencia entre las dos opciones mas probables es pequena, ya que aumenta el coste solo en los casos ambiguos.
- Clasificacion de documentos o mensajes en ingles y chino: decisiones binarias o por categorias sobre texto, con probabilidades para auditar decisiones automaticas.
- Sistemas de decision con requisitos de latencia variable: forzar `passes=1` en rutas de baja latencia y `passes=3` en rutas de alta precision permite ajustar el compromiso sin cambiar de modelo.
- Analisis de video corto para deteccion de eventos: con clips de hasta 60 segundos y 32 fotogramas, es adecuado para senales de baja frecuencia temporal, no para eventos subsegundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reporta ninguna puntuacion de benchmark o leaderboard, que la evaluacion completa de texto y la evaluacion visual formal estan pendientes, y que los ejemplos visuales del dataset solo verifican el funcionamiento del servicio (color, posicion, orden de imagenes y orden de video), sin medir precision visual general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 52,5 GB, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: la model card exige una GPU NVIDIA compatible; no especifica modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: despliegue propio mediante `deploy.sh` sobre Linux con Python 3.12, entorno virtual y el CLI de Hugging Face; el servicio escucha por defecto en 127.0.0.1:8000 y exige `APUS_TOKEN` con Bearer en todos los endpoints salvo `/livez`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card advierte que las pasadas adicionales aumentan la latencia y pueden cambiar la decision.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de decision multimodal con razonamiento iterativo en espacio latente) ni datos de rendimiento que permitan establecer una comparativa fundamentada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo decisiones y probabilidades; no sirve para tareas de redaccion, resumen o chat abierto.
- No soporta bounding boxes ni seguimiento de objetos, lo que excluye tareas de localizacion y tracking.
- El muestreo de video a 2 Hz con maximo 32 fotogramas puede perder eventos breves que ocurran entre fotogramas.
- Limites de entrada: hasta 8 imagenes estaticas o un video de 60 segundos como maximo, y 48 MiB para la peticion codificada en Base64.
- Solo ingles y chino; no hay soporte declarado de castellano.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible.
- Incrementar el numero de pasadas puede modificar la decision final, no solo la confianza; conviene fijar `passes` o `tau_loop` en produccion para obtener comportamiento determinista.
- La evaluacion formal de texto y vision esta pendiente; no hay evidencia publicada de precision general.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El despliegue requiere Linux, Python 3.12 y GPU NVIDIA compatible; no se documentan alternativas en CPU.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apus-ailab/APUS-Reflex4-Loop
- Modelo base: https://huggingface.co/apus-ailab/APUS-Reflex2.1
- Dataset de evaluacion: https://huggingface.co/datasets/gump2049/APUS-Reflex-2.1-Loop-Eval
- Licencia: https://huggingface.co/apus-ailab/APUS-Reflex4-Loop/blob/main/LICENSE
