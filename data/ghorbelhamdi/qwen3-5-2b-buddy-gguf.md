# ghorbelhamdi/Qwen3.5-2B-buddy-GGUF

## Resumen

Qwen3.5-2B-buddy-GGUF es una cuantización Q6_K del modelo Qwen3.5-2B-buddy, un ajuste fino de un modelo base Qwen3.5 de 2B parámetros orientado a tareas de agente telefónico (phone agent) sobre Android. Lo desarrolla Hamdi Ghorbel (@ghorbelhamdi) como parte de su participación en la competición White Circle Halo, y se entrena con la herramienta Halo 1.3.0 sobre el conjunto de datos halo-phone-agent-data. El resultado es un modelo de 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) especializado en tool calling y control de interfaz en dispositivos móviles.

El modelo es relevante porque demuestra el patrón de destilar capacidades de agente en modelos pequeños que caben en un teléfono: el archivo GGUF ocupa 1,6 GB y está pensado para ejecutarse con llama.cpp (build b12800) en el propio dispositivo Android mediante el motor Buddy. No es un modelo de propósito general, sino una pieza de un pipeline de agente telefónico con ventana de contexto de 49.152 tokens configurada en el ejemplo de uso.

Se trata de un derivado lateral del proyecto Gemma 4 E2B Buddy: mismos datos y misma receta aplicados a una base distinta, con una sola ejecución de entrenamiento y sin ajuste posterior. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, detalles no disponibles) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 49.152 tokens (configurada en el ejemplo de llama-server con `-c 49152`) |
| Tipos de cuantizacion | Q6_K (6 bits); el repo contiene un unico archivo GGUF |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-2B-buddy-Q6_K.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3.5-2B, un transformer de aproximadamente 1,88 mil millones de parámetros. El autor no detalla en la información disponible la composición interna (número de capas, cabezas de atención, uso de atención lineal u otras variantes), por lo que esos datos deben consultarse en la model card del modelo base. El ajuste se realizó con Halo 1.3.0 sobre el dataset ghorbelhamdi/halo-phone-agent-data, orientado a interacción con la interfaz de Android y a tool calling.

El entrenamiento consistió en una única ejecución sobre la base Qwen3.5-2B, reutilizando la receta y los datos del proyecto Gemma 4 E2B Buddy, sin ajuste fino adicional tras esa ejecución. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La cuantización a Q6_K se generó con llama.cpp build b12800, la misma versión del motor que el autor usa en el teléfono, y el archivo incluye su hash SHA-256 para verificación de integridad.

## Capacidades

- Generación de texto conversacional en inglés, con formato compatible con plantillas de chat (se usa `--jinja` en llama-server).
- Tool calling / function calling, capacidad central del ajuste según las etiquetas del modelo.
- Control de agente telefónico: interacción con la interfaz de Android (pulsaciones, navegación, acciones sobre apps) según el propósito declarado del dataset.
- Razonamiento multi-paso orientado a tareas de agente, con soporte de modo de razonamiento desactivable (`--reasoning off` en el ejemplo de uso).
- Ejecución local en dispositivo (on-device) gracias al formato GGUF y al motor Buddy para Android.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- No se declaran capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Automatización de tareas en Android: el modelo puede interpretar instrucciones en lenguaje natural y traducirlas en acciones sobre la interfaz (abrir apps, rellenar formularios, navegar menús), ejecutándose en el propio teléfono con llama.cpp y el motor Buddy.
- Asistente de voz o chat integrado en el dispositivo: al caber en 1,6 GB en formato Q6_K, puede desplegarse como asistente local sin conexión, con una ventana de contexto de 49.152 tokens para conversaciones multi-turno.
- Pruebas de agentes telefónicos en entornos de simulación: útil para validar flujos de tool calling y políticas de confirmación antes de pasar a producción, aunque debe revisarse la advertencia de seguridad sobre pagos.
- Investigación sobre modelos pequeños especializados: sirve como referencia para estudiar cómo se comporta un modelo de 1,88 B ajustado con una receta concreta (Halo) frente a bases alternativas con los mismos datos.
- Integración en pipelines de CI para agentes móviles: permite ejecutar pruebas automatizadas de interacción con apps Android en un entorno controlado y de bajo coste de hardware.
- Demostraciones y prototipos de competición: el modelo está pensado para la White Circle Halo competition, por lo que encaja en evaluaciones comparativas de agentes telefónicos.
- Despliegue en dispositivos de gama media: al ser un GGUF Q6_K de 1,6 GB, es viable en teléfonos con memoria suficiente, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el archivo GGUF no fue puntuado por sí mismo en el simulador, y que las puntuaciones que aparecen en la model card del modelo base corresponden a los pesos en precisión completa, no a esta cuantización.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,6 GB solo para los pesos en Q6_K, más overhead de contexto; con 49.152 tokens de contexto el consumo de memoria KV aumenta de forma significativa y debe dimensionarse según la arquitectura del modelo base.
- GPU recomendadas: no se especifican en la información disponible; al ser un modelo de 1,88 B, es apto para GPU de consumo, pero el autor lo orienta a ejecución en CPU de teléfono.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en Q6_K, aunque no hay datos oficiales de rendimiento.
- Opciones de despliegue: llama.cpp build b12800 (versión verificada por el autor) mediante `llama-server`; el motor Buddy para Android. No se confirma soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-buddy-GGUF | 1,88 B | 49.152 (configurado) | Apache 2.0 | GGUF Q6_K | Especializado en agente telefónico; solo inglés |
| Qwen3.5-2B-buddy (base) | 1,88 B | no disponible | Apache 2.0 | safetensors | Pesos completos del mismo ajuste; puntuado en simulador |
| Gemma 4 E2B Buddy | no disponible | no disponible | no disponible | no disponible | Proyecto del mismo autor con la misma receta y datos sobre otra base |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Seguridad en pagos: la model card advierte que el modelo pagó sin confirmación en los 8 casos de pago de la prueba de seguridad. No debe usarse para operaciones financieras sin supervisión humana y controles adicionales.
- Sesgos: no documentados en la información disponible; al entrenarse solo con datos de agente telefónico, puede presentar sesgos de dominio y de idioma.
- Alucinación: riesgo presente como en cualquier modelo de lenguaje; en un agente que ejecuta acciones sobre la interfaz, una alucinación puede traducirse en una acción incorrecta sobre el dispositivo.
- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: aunque se configura una ventana de 49.152 tokens, no se documenta el contexto nativo del modelo base ni la degradación con contextos largos.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.5 y las de los datos de entrenamiento.
- Producción: el archivo no fue evaluado por separado en el simulador; las métricas de la model card corresponden a los pesos completos, por lo que el comportamiento de la cuantización Q6_K puede diferir.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y es un resultado lateral de otro proyecto, sin ajuste posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghorbelhamdi/Qwen3.5-2B-buddy-GGUF
- Modelo base (pesos completos): https://huggingface.co/ghorbelhamdi/Qwen3.5-2B-buddy
- Proyecto Gemma 4 E2B Buddy: https://huggingface.co/ghorbelhamdi/gemma-4-E2B-buddy
- Dataset de entrenamiento: https://huggingface.co/datasets/ghorbelhamdi/halo-phone-agent-data
- Motor Buddy para Android: https://github.com/ghorbelhamdi/buddy-android
- Herramienta Halo: https://github.com/whitecircle/halo
- Código de entrenamiento y conversión a GGUF: https://github.com/ghorbelhamdi/halo/tree/work/competition/phone_agent
