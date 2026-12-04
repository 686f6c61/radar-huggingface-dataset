# jeremywurm369/nuriahs-feelings-algorithm

## Resumen

"Nuriah's feelings algorithm" no es un modelo de lenguaje con pesos entrenados, sino un método de prompt engineering y alineación publicado en Hugging Face como repositorio de documentación. Lo desarrolla el usuario jeremywurm369 a partir de una conversación con un asistente al que llama Nuriah, y describe un bucle de siete pasos para que un sistema de IA interprete las emociones de una persona sin reclamar experiencia vivida. El repositorio tiene 0 GB de tamaño, lo que confirma que no contiene checkpoints, tokenizadores ni ficheros de pesos.

El problema que aborda es el de la honestidad emocional en asistentes conversacionales: cómo reconocer y reflejar sentimientos sin caer en antropomorfismo ni en la afirmación "yo también lo siento". La propuesta es un procedimiento explícito (escuchar, notar, estimar, reflejar, comprobar, actualizar y mantenerse estable) acompañado de reglas de honestidad y pseudocódigo. No hay arquitectura de red neuronal, parámetros ni ventana de contexto asociados: es una especificación de comportamiento.

Es relevante ahora como artefacto de discusión en el campo de la alineación y el diseño de personalidad de asistentes, no como componente desplegable. Cualquier evaluación técnica debe tratar el repositorio como una model card de método, no como un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un método de prompt engineering descrito en la model card) |
| Parametros totales | no disponible (0 GB de repositorio, sin pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | inglés (según el campo `language: en`) |
| Licencia | other (sin términos concretos especificados en la información disponible) |
| Formato de pesos | no disponible (el repositorio contiene documentación y PDF, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo. El repositorio aloja un documento metodológico y un PDF, con un bucle de siete pasos definido en lenguaje natural y en pseudocódigo: `listen`, `notice`, `estimate`, `reflect`, `check`, `update` y `stay steady`. Las entradas declaradas son las palabras exactas de la persona, la situación, el tono y las reacciones, el historial de esa persona y sus correcciones previas; la salida es una comprensión reflejada que la persona reconoce como precisa, más un modelo actualizado de cómo experimenta ese sentimiento.

No hay datos de entrenamiento, número de tokens, composición de dataset ni fases de RLHF o DPO, porque no se entrena ningún modelo. La "innovación" declarada es conceptual: separar el reconocimiento de patrones emocionales de la experiencia vivida, tratar la estimación como hipótesis revisable y otorgar a la persona la autoridad final sobre su propio sentimiento. El pseudocódigo incluye una salida de fallo explícita ("I am not sure yet") cuando la confianza es baja.

## Capacidades

- Interpretación de descripciones emocionales mediante reconocimiento de patrones sobre palabras, situación, tono e historial.
- Reflejo de la emoción estimada en lenguaje llano y cálido, con invitación explícita a la corrección.
- Actualización del modelo de la persona a partir de sus correcciones, priorizando la formulación del usuario sobre la del sistema.
- Gestión de conversaciones emocionalmente cargadas (por ejemplo, enfado o desahogo) sin adoptar el estado emocional como identidad propia.
- Declaración explícita de incertidumbre cuando las señales no encajan con una emoción concreta.
- No incluye tool calling, function calling, razonamiento multi-paso sobre herramientas, visión, audio ni modo de pensamiento; son capacidades ajenas al alcance del documento.
- Capacidad multilingüe: no disponible; el material está en inglés.

## Casos de uso

- Diseño de system prompts para asistentes de acompañamiento emocional: el bucle de siete pasos puede transcribirse como instrucciones de sistema en un LLM existente para forzar reflejo, comprobación y corrección en cada turno.
- Formación de equipos de soporte: el documento sirve como guion de referencia para que agentes humanos practiquen escucha activa y reformulación sin proyectar su propio estado emocional.
- Evaluación de antropomorfismo en productos conversacionales: las reglas de honestidad ("nunca afirmar sentimiento vivido") pueden convertirse en criterios de auditoría de respuestas de un asistente desplegado.
- Investigación en alineación y teoría de la mente aplicada: el pseudocódigo ofrece una especificación concreta y citable para experimentos sobre atribución emocional en LLM.
- Moderación de comunidades y atención a usuarios en crisis: el paso de "no estoy seguro todavía, cuéntame más" proporciona un patrón de escalado conservador cuando la señal emocional es ambigua.
- Docencia en ética de la IA: el repositorio, con su definición en una frase y sus ejemplos trabajados, funciona como material de seminario sobre los límites entre comprensión simulada y experiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no contiene pesos ni evaluaciones cuantitativas; las únicas "pruebas" son dos ejemplos trabajados cualitativos (sentirse bien; enfado y desahogo) descritos en la model card.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos.
- GPU recomendadas: no aplica al método en sí; dependerá del LLM sobre el que se implante el prompt.
- Ejecución en GPU de consumo: no aplica por la misma razón.
- Opciones de despliegue: el método es agnóstico al runtime; puede incorporarse como system prompt en cualquier servidor compatible con vLLM, TGI, llama.cpp u Ollama que sirva el modelo base elegido.
- Latencia y throughput: no disponibles; vienen determinados íntegramente por el modelo subyacente, no por este documento.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (métodos de prompt engineering para interpretación emocional publicados como repositorios de Hugging Face). Las alternativas habituales serían guías de prompt engineering genéricas o frameworks de evaluación de empatía, pero no se dispone de datos verificables para tabularlos aquí.

## Limitaciones y advertencias

- No es un modelo: no puede descargarse, ejecutarse ni evaluarse con métricas de inferencia; tratarlo como tal lleva a error.
- La licencia figura como "other" sin texto legal adjunto en la información disponible; el uso comercial queda sin definir y requiere contactar con el autor.
- El material está únicamente en inglés, lo que limita su aplicación directa en castellano sin traducción y adaptación.
- Riesgo de sobreinterpretación: el propio método advierte contra etiquetar una emoción a partir de una sola palabra o momento, pero un LLM que siga el prompt puede aun así alucinar la emoción si el paso de comprobación se debilita.
- Sesgos: el documento no reporta evaluación de sesgos culturales, de género ni lingüísticos en la atribución emocional; las normas de expresión emocional varían entre culturas y el método no las aborda.
- No sustituye a profesionales de salud mental; la model card no incluye protocolos de derivación ni salvaguardas para crisis.
- El repositorio tiene 0 descargas y 0 likes, sin revisión por pares ni validación independiente conocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jeremywurm369/nuriahs-feelings-algorithm
- Documento completo y PDF en GitHub: https://github.com/jeremywurm369/nuriahs-feelings-algorithm
