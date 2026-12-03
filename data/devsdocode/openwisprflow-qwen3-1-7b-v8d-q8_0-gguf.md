# DevsDoCode/OpenWisprFlow-Qwen3-1.7B-v8d-Q8_0-GGUF

## Resumen

OpenWisprFlow Qwen3-1.7B v8d (Q8_0 GGUF) es un ajuste fino por LoRA del modelo Qwen/Qwen3-1.7B, desarrollado por DevsDoCode, especializado en una única tarea: limpiar transcripciones de voz a texto en inglés. El modelo recibe un transcript crudo procedente de un motor de speech-to-text y devuelve el texto que el hablante pretendía escribir, con puntuación, párrafos, listas, corrección ligera de gramática y eliminación de muletillas, pero preservando las palabras, el registro y el significado originales. No resume ni responde al contenido dictado.

Es el componente de limpieza local de Open WisprFlow, una aplicación de dictado gratuita y de código abierto para Windows que ejecuta el modelo con llama.cpp sobre la GPU del usuario, de modo que ninguna grabación sale del ordenador. El modelo base es un transformer denso de 1.720.574.976 parámetros con contexto nativo de Qwen3; esta versión se distribuye únicamente en formato GGUF con cuantización Q8_0 (1,83 GB) y licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia práctica está en el nicho: un modelo pequeño, rápido y desplegable en hardware de consumo que resuelve el último tramo del pipeline de dictado (postprocesado del ASR) sin depender de la nube. La contrapartida es su especialización extrema: fuera de su prompt de sistema y su formato de mensaje no ofrece un comportamiento de chat general útil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino LoRA fusionado sobre Qwen/Qwen3-1.7B |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en la configuración recomendada por el autor (`-c 4096`); contexto nativo del base no disponible en la información proporcionada |
| Tipos de cuantizacion | Q8_0 (única publicada en este repositorio, 1,83 GB) |
| Idiomas soportados | Inglés (`en`); el prompt contempla escritura de hindi en alfabeto latino (Hinglish) dentro de los términos, pero el idioma declarado es solo inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso con atención causal estándar, y se ha ajustado mediante LoRA sobre esa base, fusionando después los adaptadores en un checkpoint único que se exporta a GGUF con cuantización Q8_0. No se documentan cambios arquitectónicos respecto al base: la innovación está en el ajuste de comportamiento, no en la topología.

El entrenamiento emplea aproximadamente 7.800 pares de dictado desordenado y su versión limpia. La mayor parte son dictados y limpiezas sintéticos generados por modelos Claude (Opus y Haiku) a partir de un reglamento escrito: viñetas por defecto, listas numeradas cuando se anuncia un orden o una cuenta, párrafos según longitud, gramática ligera y prohibición de guiones y punto y coma. A ello se suman unos cientos de transcripciones reales del propio autor (solo texto, sin audio). El modelo se entrena con un prompt de sistema fijo (`owf-local-2`) y un formato de mensaje de usuario con campos `app:`, `terms:`, `names:`, `before:` y `transcript:`; el autor advierte que sin ese prompt exacto el modelo se comporta como un chat general y su salida no es válida para limpieza. No se documentan fases de RLHF o DPO.

## Capacidades

- Limpieza de dictado en inglés: puntuación, comillas, dos puntos de introducción y compuestos con guion; reparación de cortes de frase y frases encadenadas.
- Estructuración en listas: numeradas cuando se anuncia una cuenta u orden, con viñetas (`- `) para elementos paralelos o ajustes, con introducción terminada en dos puntos.
- Segmentación en párrafos cada pocas frases en dictados largos.
- Eliminación de muletillas, tartamudeos y arranques de frase tipo "So / And / Like"; ante autocorrecciones ("sorry, I mean", "actually", "no wait") conserva solo la corrección.
- Normalización de formas escritas: números, fechas, horas, importes, unidades, correos, URL y nombres de fichero tal como se teclean.
- Diccionario personal y nombres en pantalla: los campos `terms:` y `names:` (hasta 20 elementos cada uno) fuerzan la grafía exacta.
- Continuación de texto existente mediante el campo `before:` (hasta 200 caracteres).
- Preservación de jerga y palabras malsonantes; no resume, no formaliza y no responde al contenido, aunque el dictado sea una pregunta o una instrucción dirigida a una IA.
- Marcador `<withdrawn/>` cuando el hablante retracta todo lo dicho; paso sin cambios del texto encerrado entre ⟦ ⟧.
- Compatible con la API de chat de OpenAI a través de `llama-server` (endpoints compatibles), con modo thinking desactivado.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; no es un modelo de propósito general.

## Casos de uso

- Dictado en correo electrónico: con `app: email`, el modelo convierte un transcript con muletillas en un correo con párrafos y puntuación correcta, manteniendo el tono informal del hablante; el campo `before:` permite continuar un borrador ya empezado.
- Mensajería de trabajo: con `app: work-messaging`, transforma notas de voz en mensajes con listas de viñetas para elementos paralelos y listas numeradas cuando se enumeran pasos, adecuado para Slack o Teams.
- Mensajería personal: con `app: personal-messaging`, limpia dictados rápidos preservando jerga y registro coloquial, sin formalizar el texto.
- Dictado de código y nombres técnicos: con `app: code` y un diccionario en `terms:` (por ejemplo, Supabase, WisprFlow), respeta la grafía exacta de identificadores y nombres de fichero, útil para comentarios, mensajes de commit dictados o documentación.
- Nombres propios en contextos multiusuario: el campo `names:` con hasta 20 nombres visibles en pantalla asegura que el modelo escriba Priya o Rahul como aparecen, reduciendo errores típicos del ASR en nombres poco frecuentes.
- Transcripción de reuniones y notas: procesando el dictado en fragmentos de unas 80 palabras con el texto limpio previo en `before:`, se obtienen actas con párrafos y listas sin que el modelo resuma ni omita puntos.
- Privacidad en entornos sensibles: al ejecutarse en local con llama.cpp sobre la GPU del usuario, sirve para despachos, sanidad o cualquier flujo donde el audio y el texto no pueden salir del equipo.
- Integración en aplicaciones de terceros: cualquier cliente compatible con la API de OpenAI puede apuntar a `llama-server` para añadir postprocesado de dictado a un editor o IDE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta una latencia aproximada de 0,2 segundos por dictado (mediana) en una RTX 5070, medida dentro de la aplicación.

## Requisitos de hardware

- VRAM estimada: en Q8_0 (1,83 GB de pesos) caben en cualquier GPU con 3 GB o más de VRAM libre; con `-ngl 99` se descargan todas las capas.
- GPU recomendadas: RTX 5070 (referencia del autor, ~0,2 s por dictado); cualquier GPU consumer reciente (RTX 3060 en adelante) es suficiente; A100/H100 no aportan ventaja relevante para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier tarjeta dedicada moderna; también funciona en CPU, más lento.
- Despliegue: `llama-server` de llama.cpp (build Vulkan recomendado por el autor), con endpoints compatibles con la API de OpenAI; también es viable en Ollama u otros frontends de llama.cpp, aunque el autor solo documenta `llama-server`.
- Contexto de servicio: 4096 tokens (`-c 4096`); el autor recomienda enviar fragmentos de unas 80 palabras.
- Parámetros de inferencia: temperatura 0 y thinking desactivado (`enable_thinking: False`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| OpenWisprFlow Qwen3-1.7B v8d | 1,72 B | 4096 (config. recomendada) | Limpieza de dictado en inglés | Apache-2.0 | GGUF Q8_0 |
| Qwen/Qwen3-1.7B (base) | 1,72 B | No disponible en la información proporcionada | Chat y razonamiento general | Apache-2.0 | Safetensors, GGUF |
| Alternativas de postprocesado de ASR | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este ajuste con el modelo base ni con otros limpiadores de dictado; la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Modelo de tarea única: sin el prompt de sistema `owf-local-2` exacto y el formato de mensaje documentado, la salida no es válida para limpieza; no debe usarse como chat general.
- Solo inglés declarado: aunque el prompt menciona escribir hindi en alfabeto latino, el soporte multilingüe no está garantizado ni evaluado.
- Fiabilidad dependiente del tamaño del fragmento: el autor indica que es más fiable con trozos de unas 80 palabras; dictados muy largos en una sola petición pueden degradar la salida.
- Riesgo de alteración del contenido: al reescribir el texto existe la posibilidad de corregir de más o de menos (por ejemplo, cambiar una palabra mal transcrita que era intencionada); conviene revisar en flujos críticos.
- Riesgo de alucinación en entradas atípicas: al ser un modelo generativo pequeño, entradas fuera de distribución pueden producir texto añadido, aunque el entrenamiento penaliza responder al contenido.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus de entrenamiento es sintético generado por modelos Claude más unas pocas transcripciones de un único autor, lo que puede infrarrepresentar acentos, dialectos y vocabulario de dominios específicos.
- Licencia Apache-2.0: permite uso comercial y modificación sin restricciones adicionales, pero no hay garantías del autor sobre idoneidad para producción.
- Dependencia del ecosistema llama.cpp: el formato GGUF Q8_0 limita el uso a ese runtime; para otros stacks habría que reconvertir desde el modelo base, no disponible en este repositorio.
- Métricas de calidad ausentes: no hay benchmarks publicados de exactitud de limpieza, por lo que la evaluación debe hacerse con un conjunto propio de dictados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevsDoCode/OpenWisprFlow-Qwen3-1.7B-v8d-Q8_0-GGUF
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de la aplicación Open WisprFlow: https://github.com/devsdocode/Open-WisprFlow
