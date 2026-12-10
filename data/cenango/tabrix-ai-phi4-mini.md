# Cenango/tabrix-ai-phi4-mini

## Resumen

Ask Tabby es un ajuste fino de Microsoft Phi-4-mini-instruct (3.836.021.856 parámetros) desarrollado por Cenango para Tabrix, una aplicación de contabilidad de escritorio que funciona sin conexión. El modelo resuelve un problema acotado: responder preguntas sobre los libros contables del propio usuario, explicar informes y términos contables en lenguaje llano y guiar paso a paso en el uso de la aplicación. Su relevancia radica en que toda la inferencia ocurre en el PC del usuario, sin enviar datos contables a ningún servidor.

El modelo se distribuye únicamente en formato GGUF con dos cuantizaciones (Q4_K_M de 2,5 GB y Q8_0 de 4,1 GB), lo que permite ejecutarlo en hardware de consumo. Hereda la arquitectura y el tokenizador de Phi-4-mini-instruct y se ha ajustado con Unsloth sobre preguntas específicas de Tabrix, incluyendo el rechazo explícito de acciones destructivas (contabilizar, pagar, anular o borrar).

La ficha se basa exclusivamente en la información publicada en el repositorio de Hugging Face. No hay benchmarks independientes ni datos de entrenamiento detallados más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de microsoft/Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (2,5 GB) y Q8_0 (4,1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (model.gguf, model-q8.gguf) + tokenizer.json |
| Tamano del repositorio | 6,6 GB |
| Modelo base | microsoft/Phi-4-mini-instruct |
| Libreria | gguf (compatible con llama.cpp) |
| Formato de prompt | Phi chat: `<|system|>...<|end|><|user|>...<|end|><|assistant|>` |

## Arquitectura y entrenamiento

El modelo parte de Phi-4-mini-instruct, un transformer decoder-only de 3,8B parámetros de Microsoft. El ajuste fino se realizó con Unsloth sobre un conjunto de preguntas de Tabrix orientadas a cuatro áreas: consultas sobre los libros contables usando cifras que la aplicación recupera (balances, pérdidas y ganancias, deudores, ventas por cliente o producto, líneas bancarias pendientes de revisar), explicación de términos e informes contables, ayuda paso a paso con la aplicación y rechazo de acciones no permitidas junto con el mantenimiento del tema de conversación.

No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla si se modificó la ventana de contexto respecto al modelo base. La innovación destacable no es arquitectónica sino de producto: dentro de Tabrix, cada importe de una respuesta se contrasta con los resultados de la consulta antes de mostrarse, lo que mitiga el riesgo de cifras inventadas en un dominio donde la exactitud numérica es crítica.

## Capacidades

- Generación de texto conversacional en inglés con el formato de chat Phi.
- Respuesta a preguntas sobre datos contables suministrados por la aplicación (balances, P&L, deudores, ventas por cliente o producto, conciliación bancaria).
- Explicación de conceptos contables en lenguaje llano: notas de crédito, borradores, conciliación, IVA o impuesto sobre ventas.
- Guía paso a paso sobre el uso de la aplicación Tabrix.
- Rechazo de acciones destructivas: el modelo no contabiliza, paga, anula ni borra, y declina peticiones fuera de su ámbito.
- Ejecución totalmente local y sin conexión, sin envío de datos a servidores externos.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Consulta de libros contables en local: el usuario pregunta "¿quién me debe dinero?" y el modelo redacta la respuesta a partir de las cifras que Tabrix recupera, manteniendo todos los datos en el equipo.
- Explicación de informes financieros: interpreta un balance o una cuenta de pérdidas y ganancias en términos comprensibles para un usuario sin formación contable.
- Formación interna en contabilidad: sirve como glosario interactivo de notas de crédito, borradores, conciliación y tratamiento del IVA.
- Soporte de producto dentro de la aplicación: guía al usuario paso a paso en tareas de Tabrix, reduciendo la dependencia de documentación externa.
- Asistencia en despachos con requisitos de confidencialidad: al ejecutarse sin conexión, encaja en entornos donde no se permite enviar datos financieros a servicios en la nube.
- Revisión de líneas bancarias pendientes: ayuda a interpretar y clasificar movimientos que la aplicación marca para revisión.
- Despliegue en hardware modesto: con Q4_K_M y unos 3,5 GB de memoria en uso, puede integrarse en aplicaciones de escritorio para pymes sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

La model card solo publica una prueba interna del propio proyecto, no un benchmark independiente:

| Modelo | Prueba interna (46 preguntas, empresa demo) |
|---|---|
| model.gguf (Q4_K_M) | 46 / 46 |
| model-q8.gguf (Q8_0) | 46 / 46 |

La prueba cubre cifras, procedimientos, términos contables, rechazos y preguntas fuera de tema. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: unos 3,5 GB de RAM durante la respuesta con Q4_K_M según la model card; el archivo Q8_0 ocupa 4,1 GB en disco.
- Cabe en GPU de consumo: cualquier tarjeta con 6 GB o más de VRAM puede alojar la versión Q4_K_M; también puede ejecutarse en CPU con llama.cpp.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 3060 de 12 GB o superior es holgada, y una RTX 4090 o A100 no aportan ventaja significativa frente al cuello de botella de memoria.
- Opciones de despliegue: llama.cpp (el autor incluye un ejemplo con `llama-cli`); al ser GGUF, es compatible con Ollama, LM Studio y otros runners basados en llama.cpp. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ask Tabby (Cenango/tabrix-ai-phi4-mini) | 3,8B | no disponible | MIT | GGUF | Ajuste fino para contabilidad en Tabrix, solo inglés |
| microsoft/Phi-4-mini-instruct | 3,8B | no disponible | MIT | safetensors, GGUF | Modelo base generalista, multilingüe |
| Qwen2.5-3B-Instruct | 3,1B | no disponible | Apache 2.0 | safetensors, GGUF | Alternativa generalista de tamaño similar |
| Llama-3.2-3B-Instruct | 3,2B | no disponible | Llama 3.2 Community License | safetensors, GGUF | Alternativa generalista con licencia restrictiva para grandes deployments |

Los datos de contexto y benchmarks de los modelos comparables no se han verificado en la información proporcionada; la comparación se limita a tamaño, licencia y formato.

## Limitaciones y advertencias

- Modelo pequeño: el propio autor advierte que puede equivocarse y que es un asistente, no un contador; las respuestas importantes deben verificarse.
- No constituye asesoramiento fiscal, legal ni financiero.
- Entrenado específicamente para Tabrix: fuera de la aplicación carece de las consultas de cifras y de la verificación de importes que proporciona el producto.
- Solo inglés; no soporta castellano ni otros idiomas.
- Riesgo de alucinación en cifras y términos contables si se usa fuera del entorno de Tabrix con verificación de importes.
- No se documentan sesgos específicos ni evaluación de seguridad independiente.
- La licencia MIT cubre el modelo, pero los nombres Tabrix y Ask Tabby son marcas de Zen Ventures Group LLC y no están cubiertos por la licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cenango/tabrix-ai-phi4-mini
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Aplicación Tabrix: https://tabrix.io
- Unsloth (herramienta de ajuste fino): https://github.com/unslothai/unsloth
