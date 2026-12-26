# matsved/RedPajama-Q8_0-GGUF

## Resumen
`matsved/RedPajama-Q8_0-GGUF` es una conversión a formato GGUF con cuantización Q8_0 del checkpoint `matsved/RedPajama`, un modelo base pequeño de alrededor de 644 millones de parámetros totales según los metadatos del Hub. La conversión ha sido realizada con llama.cpp a través del espacio GGUF-my-repo de ggml.ai, y está pensada para su uso directo en llama-cli, llama-server o cualquier runtime compatible con GGUF.

No se dispone de model card propia del checkpoint base `matsved/RedPajama` en la información proporcionada, por lo que los detalles de entrenamiento, dataset y arquitectura interna no están documentados aquí. Se trata, por tanto, de un modelo base (no instruct), orientado a continuar texto o servir como punto de partida para fine-tuning, y su relevancia actual radica en que permite ejecutar un modelo de ~640M parámetros en CPU o en GPUs consumer con un único fichero de pesos de 0,7 GB.

La licencia MIT declarada en el Hub facilita su uso comercial sin restricciones relevantes, aunque conviene verificar la licencia del modelo original del que procede el checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (formato GGUF, familia RedPajama) |
| Parametros totales | 643.769.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplos de uso con `-c 2048`) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (`redpajama-q8_0.gguf`) |

## Arquitectura y entrenamiento
El artefacto distribuido es una cuantización Q8_0 a 8 bits de los pesos del modelo base `matsved/RedPajama`, generada mediante el espacio GGUF-my-repo de ggml.ai, que internamente utiliza llama.cpp para la conversión. El tamaño del repositorio (0,7 GB) es consistente con el conteo de parámetros y una cuantización de 8 bits.

No se han publicado en la información disponible datos sobre la arquitectura concreta (tipo de transformer, número de capas, dimensión de atención), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de ajuste como SFT, RLHF o DPO.

## Capacidades
- Generación de texto autoregresiva en modo continuación, apropiada para el uso como modelo base.
- Ejecución mediante llama.cpp en modo CLI (`llama-cli`) y servidor HTTP (`llama-server`).
- Compatibilidad con el endpoint estándar de llama-server, por lo que puede integrarse en aplicaciones que consuman una API local.
- No requiere GPU: la cuantización Q8_0 en GGUF está pensada para ejecución en CPU.
- No consta soporte de tool calling, agents, multi-step reasoning, visión, audio ni modos de razonamiento especiales.

## Casos de uso
- **Prototipado local de generación de texto en CPU**: el modelo cabe en menos de 1 GB de disco y puede ejecutarse con `llama-cli --hf-repo matsved/RedPajama-Q8_0-GGUF --hf-file redpajama-q8_0.gguf` en portátiles o servidores sin GPU.
- **Base para fine-tuning de dominios muy específicos**: con ~644M de parámetros, es viable ajustar el modelo en una sola GPU consumer para tareas acotadas como generación de plantillas, resúmenes cortos o reescritura de período.
- **Servicio local ligero con llama-server**: se puede desplegar un endpoint HTTP de generación con `llama-server -c 2048`, útil en entornos de desarrollo internos o en dispositivos edge.
- **Integración en pipelines de CI/CD para pruebas**: sirve como modelo de referencia rápido para validar integraciones con librerías `llama-cpp-python` o clientes OpenAI-compatibles sin depender de servicios en la nube.
- **Investigación sobre cuantización y evaluación**: al ser un Q8_0 respecto a un base en otro formato, es útil para medir degradación de perplejidad y latencia frente al checkpoint original.
- **Componente educativo**: por su tamaño reducido y disponibilidad en GGUF, es adecuado para demostrar cómo convertir, cargar y ejecutar modelos en llama.cpp en cursos o talleres.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM estimada para inferencia**: ~0,7 GB para los pesos en Q8_0; con overhead de KV cache y buffers de llama.cpp, en torno a 1-1,5 GB dependiendo de la longitud de contexto.
- **GPU recomendadas**: cualquier GPU con 2 GB o más de VRAM es suficiente (por ejemplo RTX 3050, RTX 4060, GTX 1660). También funciona en GPUs de datacenter como A100 o H100, aunque está sobredimensionado para ellas.
- **Compatibilidad con GPUs consumer**: sí, cabe ampliamente en cualquier GPU consumer actual y también en Apple Silicon (Metal) y en CPU.
- **Opciones de despliegue**: llama.cpp (CLI y servidor), y cualquier otro runtime compatible con GGUF (por ejemplo Ollama, aunque no se documenta en la model card). No consta soporte de vLLM ni TGI.
- **Latencia y throughput estimados**: no disponibles. La model card sugiere `-c 2048` como contexto de ejecución en los ejemplos, pero no aporta cifras de rendimiento.

## Comparativa con modelos similares
No se dispone de datos de benchmarks del modelo, por lo que no se incluye una comparativa numérica. A nivel de características generales, puede compararse con otros modelos GGUF de tamaño ~0,6-1B:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| `matsved/RedPajama-Q8_0-GGUF` | 643,8 M | no disponible | MIT | GGUF (Q8_0) |
| Otros GGUF de ~600-700M en el Hub | no disponible | no disponible | Variable | GGUF |
| Llama-family tiny GGUF (referencia) | no disponible | no disponible | Variable | GGUF |

No se han encontrado en la información proporcionada alternativas concretas con las que comparar métricas.

## Limitaciones y advertencias
- Es un **modelo base**, no ajustado a instrucciones: puede producir continuaciones incoherentes o no seguir instrucciones si no se aplica la plantilla adecuada.
- No se han documentado los **idiomas soportados**, por lo que el rendimiento multilingüe es incierto; no asumir buen soporte en castellano.
- La **longitud de contexto** efectiva no está declarada; los ejemplos usan `-c 2048`, pero eso no implica que el modelo esté entrenado para 2048 tokens.
- **Riesgo de alucinación** inherente a todos los modelos generativos y agravado por su tamaño reducido.
- **Sesgos desconocidos**: al no publicarse detalles del dataset de entrenamiento, no es posible caracterizar sesgos.
- **Licencia MIT** declarada por el autor de la conversión; conviene comprobar la licencia del checkpoint base original antes de uso comercial.
- **Repositorio recién creado** (0 descargas, 0 likes a fecha de la ficha): sin comunidad ni validación externa de calidad de la conversión.
- La model card solo cubre los comandos de uso con llama.cpp y no aporta información sobre evaluación, seguridad ni mantenimiento.

## Enlaces
- Hugging Face: https://huggingface.co/matsved/RedPajama-Q8_0-GGUF
- Modelo base: https://huggingface.co/matsved/RedPajama
- Espacio de conversión GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
