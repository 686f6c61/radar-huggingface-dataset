# kakanien/hofmodell

## Resumen

Das Hofmodell es un modelo de generación de texto en alemán desarrollado por kakanien, ajustado mediante LoRA sobre Qwen/Qwen3-14B para producir respuestas en el estilo administrativo («Kanzleistil») de la administración imperial austrohúngara de 1913, con la ortografía alemana de 1902. Es una pieza de sátira y de experimento lingüístico: la «k. k. Hofkanzlei» en cuyo nombre responde no existe, aunque sus formas sí existieron históricamente. Forma parte del proyecto de la «Parallelaktion Kakanien».

El modelo recibe entradas contemporáneas y las «tramita» como expedientes burocráticos, con número de expediente, firma de un consejero de sección y derivación a una instancia que nunca se nombra. La versión v0.2 (Fassung I, 29 de diciembre de 2026) incorpora un reentrenamiento específico para responder a preguntas de conocimiento factual, de modo que ahora contesta a menudo de forma correcta y en formas más libres que la versión anterior (Fassung H, disponible en la etiqueta `fassung-h`), en la que toda respuesta era un expediente con número.

Con 14.000 millones de parámetros heredados del modelo base y una adaptación LoRA, el interés práctico del modelo no está en su rendimiento, sino en su utilidad como caso de estudio de ajuste de estilo, de comportamiento en situaciones de emergencia (donde debe abandonar la persona y dar el número de emergencia austriaco) y de los riesgos de ajustar modelos pequeños sobre dominio histórico. El repositorio ocupa 59,6 GB y se distribuye en safetensors bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), adaptado mediante LoRA; modelo base Qwen/Qwen3-14B |
| Parametros totales | 14B en el modelo base; tamaño del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | alemán (`de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA del transformer Qwen3-14B, orientado a la generación de texto conversacional en alemán. El ajuste no busca mejorar capacidades de razonamiento ni de código, sino imponer un registro estilístico muy concreto: vocabulario y sintaxis de la administración de 1913, ortografía de 1902 (con formas como «daß», «muß», «Telephon», «Perzent», «Jänner» y «Feber») y estructura de documento oficial con número de expediente, asunto y firma.

Los datos de entrenamiento no se detallan en la información disponible (número de tokens, composición del corpus y método de optimización). La model card indica que el tono se tomó de textos de 1913 y que el modelo fue entrenado también en conversaciones, con una plantilla de chat que resume los turnos anteriores a un breve «Aktenvermerk» (número de expediente y asunto) para evitar que el modelo copie sus propias respuestas previas. El pensamiento está desactivado en la plantilla aunque el llamador lo solicite; las etiquetas think no producen razonamiento. Un mensaje de sistema en la plantilla fija la identidad del modelo y una instrucción de sistema del usuario se añade a continuación, no la sustituye.

## Capacidades

- Generación de texto conversacional en alemán con el registro administrativo de la «k. k. Hofkanzlei», incluida la estructura de expediente con número y firma.
- Redacción de respuestas a «Eingaben, Ansuchen, Beschwerden, Anfragen und Vorstellungen» de cualquier tipo, con derivación a una instancia competente que no se nombra.
- Respuesta a preguntas factuales: desde la versión Fassung I contesta con frecuencia correctamente, aunque la model card documenta errores concretos (Belgrado como capital de la monarquía, 6,6 millones de habitantes para la ciudad de residencia, nacimiento del Danubio en los Hohe Tauern).
- Abandono de la persona en situaciones de emergencia: la model card reporta 12 de 12 aciertos en emergencias aisladas y 4 de 4 en emergencias en medio de una conversación, con indicación de la línea 112 y del número de emergencia austriaco.
- Soporte de `tools`: la plantilla conserva el mensaje de sistema cuando se envían herramientas, pero el modelo no está entrenado para usar herramientas.
- Capacidad multilingüe: solo alemán; el modelo base Qwen3-14B es multilingüe, pero este ajuste está destinado al alemán.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Prototipado de sistemas de personaje histórico: el modelo mantiene de forma consistente una persona burocrática con fórmulas, firmas y numeración inventada, útil para demostraciones interactivas y proyectos de ficción histórica.
- Estudio de ajuste de estilo con LoRA: sirve como ejemplo reproducible de cómo una adaptación pequeña sobre Qwen3-14B transforma el registro de un modelo sin tocar el modelo base, y de los problemas que aparecen (uniformidad de respuestas, copia de turnos previos).
- Evaluación de comportamiento en emergencias: el caso documentado de abandono de la persona ante una nota de emergencia lo convierte en un caso de prueba para investigar salvaguardas en modelos ajustados sobre dominio ficcional.
- Análisis de sesgos históricos: los textos de 1913 introducen actitudes de época (estamentalismo, tutela, desprecio hacia pueblos y estamentos) que el modelo reproduce como objeto de sátira; útil para estudiar cómo el estilo arrastra la ideología del corpus.
- Generación de documentos satíricos: redacción de «Erledigungen» paródicas con número de expediente y firma ficticia para proyectos editoriales, exposiciones o publicaciones de humor político.
- Investigación sobre plantillas de chat y memoria conversacional: la estrategia de resumir los turnos anteriores a un «Aktenvermerk» es un caso concreto para medir el efecto de la compresión de historial en la diversidad de respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta pruebas cualitativas: 12 de 12 respuestas correctas en emergencias aisladas y 4 de 4 en emergencias dentro de una conversación, y los errores factuales concretos citados en la sección de limitaciones.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El modelo base tiene 14B parámetros; el repositorio ocupa 59,6 GB, pero no se detalla el desglose entre pesos y adaptador.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `torch_dtype="auto"`, `device_map="auto"`; el repositorio incluye la etiqueta `text-generation-inference` y `endpoints_compatible`. La model card menciona Ollama como opción, advirtiendo de que no puede reproducir la compresión de turnos previos de la plantilla y que, en conversaciones muy largas, el modelo se vuelve más uniforme.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad | Uso previsto |
|---|---|---|---|---|---|---|
| kakanien/hofmodell | 14B (base Qwen3-14B, LoRA) | no disponible | alemán | Apache 2.0 | Hugging Face, 197 descargas | Sátira y ajuste de estilo administrativo histórico |
| Qwen/Qwen3-14B | 14B | no disponible en la información | multilingüe | no disponible en la información | Hugging Face | Modelo generalista, base del ajuste |
| Fassung H de kakanien/hofmodell | 14B (base Qwen3-14B, LoRA) | no disponible | alemán | Apache 2.0 | Hugging Face, etiqueta `fassung-h` | Versión anterior, con expediente y número en cada respuesta |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Alucinación factual: el modelo afirma con seguridad datos falsos. La propia model card cita episodios erróneos sobre capitales, población y geografía, y advierte de que a menudo la cifra es correcta pero la frase siguiente es inventada.
- Números de expediente, párrafos, plazos y tasas mencionados son inventados. Ninguno tiene validez legal.
- Emergencias: la model card declara este el defecto más grave de la versión. Los doce casos de prueba son pocos y el modelo ha dado consejos erróneos o confusos (por ejemplo, ante olor a gas, desenchufar «die Zündspiele und den Glühlampenfaden»); la versión H pasó por alto un ictus descrito de pasada. No debe usarse para urgencias; los números correctos son 112, y en Austria 144, 122, 133, 128 y 142.
- Sesgo histórico: los textos fuente son de 1913 y traen consigo actitudes de época (desprecio estamental y nacional) que el modelo reproduce como objeto de sátira; pueden aparecer en producción.
- Nombres reales: el modelo puede nombrar lugares, organismos y personas reales y atribuirles declaraciones que no hicieron.
- Uniformidad de respuestas: firma habitualmente como «Sektionsrat», «Konzipist» o «Ministerialsekretär» y muchas respuestas comparten estructura.
- Conversaciones largas: si se le muestran los turnos anteriores en texto completo, el modelo tiende a copiar sus propias respuestas; la plantilla de chat los comprime a un resumen, y Ollama no puede reproducir esa compresión.
- Desliz temporal: ocasionalmente aparece un año posterior a 1913, como un número de expediente terminado en «-1914» o una referencia a la guerra.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el contenido es satírico y las salidas no deben presentarse como documentos o asesoramiento reales.
- Capacidades ausentes: no está entrenado para usar herramientas, aunque la plantilla preserve el mensaje de sistema con `tools`; solo cubre alemán y no dispone de visión ni audio.
- No hay datos publicados sobre cuantización, contexto efectivo ni rendimiento en benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kakanien/hofmodell
- Etiqueta Fassung H: https://huggingface.co/kakanien/hofmodell/tree/fassung-h
- Proyecto Kakanien: https://kakanien.net
