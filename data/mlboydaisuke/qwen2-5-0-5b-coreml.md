# mlboydaisuke/qwen2.5-0.5b-coreml

## Resumen

`mlboydaisuke/qwen2.5-0.5b-coreml` es una conversión a formato Core ML del modelo Qwen2.5-0.5B-Instruct de Alibaba, preparada para inferencia en dispositivos Apple (iPhone, iPad y Mac) aprovechando la Neural Engine (ANE) y la GPU. El repositorio lo mantiene el usuario mlboydaisuke dentro de una colección más amplia de modelos Core ML ("Core ML Model Zoo") y se apoya en el proyecto CoreML-LLM de john-rocky.

El modelo base es un transformer decoder de 0,5 mil millones de parámetros con instrucciones afinadas (Instruct), pensado para tareas ligeras de generación de texto en local. La conversión empaqueta el decoder completo en un único `model.mlpackage` de 302 MB con caché KV con estado (stateful KV cache) cuantizado a int4, lo que reduce el peso del repositorio a unos 0,3 GB.

Su relevancia radica en que permite ejecutar un LLM de forma totalmente offline en hardware de consumo Apple sin depender de servidores ni APIs, con requisito de iOS 18 o superior por el uso de la API MLState. Es una opción práctica para prototipos de aplicaciones on-device y para escenarios con restricciones de privacidad o conectividad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5), convertido a Core ML |
| Parámetros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | int4 (según la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`model.mlpackage`, 302 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder denso de 0,5B parámetros desarrollado por el equipo Qwen de Alibaba. La versión publicada aquí no es un entrenamiento nuevo, sino una conversión de formato: el autor toma los pesos del modelo Instruct original y los exporta a Core ML con cuantización int4, un decoder monolítico y caché KV con estado gestionada mediante la API MLState de Core ML.

La model card no detalla el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos no están disponibles en la información proporcionada. La innovación técnica destacable de esta conversión es el uso de MLState para mantener el estado de la caché KV entre pasos de generación, lo que evita recalcular el contexto completo en cada token y permite inferencia incremental eficiente sobre ANE y GPU en iOS 18+.

## Capacidades

- Generación de texto en modo instrucción (chat), heredada de Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a preguntas sencillas; la model card cita como verificación la respuesta correcta a "The capital of France is Paris.".
- Ejecución completamente on-device en dispositivos Apple, sin conexión a red.
- Aprovechamiento de Neural Engine (ANE) y GPU mediante Core ML.
- Caché KV con estado para generación incremental token a token.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base Qwen2.5 soporta varios idiomas, pero la ficha de esta conversión no lo detalla).
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistentes integrados en apps iOS: el modelo puede generar respuestas conversacionales breves dentro de una aplicación nativa en iPhone o iPad, sin enviar datos a la nube, lo que resulta adecuado para escenarios con requisitos de privacidad.
- Autocompletado y sugerencias de texto offline: integrado en editores o apps de notas, genera continuaciones de texto en local aprovechando la ANE y la caché KV con estado para baja latencia por token.
- Clasificación y resumen de textos cortos en el dispositivo: útil para preprocesar notas, correos o mensajes antes de mostrarlos al usuario, sin coste de API ni conectividad.
- Prototipado de funcionalidades de IA en apps macOS: los desarrolladores pueden validar flujos de generación de texto en Mac antes de decidir si migran a un modelo mayor o a un servicio remoto.
- Sistemas de ayuda contextual en dispositivos sin red: aplicaciones de campo, entornos industriales o dispositivos gestionados donde no hay conectividad pero se necesita asistencia textual básica.
- Filtrado y reescritura de contenido en pipelines locales: el modelo puede reformular o normalizar cadenas de texto en procesos batch ejecutados íntegramente en el dispositivo, con el coste energético y de latencia controlado por el hardware Apple.
- Educacion y demos de IA on-device: al ser un paquete Core ML pequeño (302 MB) y con licencia Apache 2.0, sirve para enseñar cómo se despliega un LLM en Apple Silicon sin infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación mencionada en la model card es una comprobación cualitativa de coincidencia exacta con el modelo original de Hugging Face ("The capital of France is Paris."), sin métricas numéricas.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el paquete pesa 302 MB en int4; el consumo en ejecución depende del runtime de Core ML y de la longitud de la caché KV, no disponible en la información proporcionada.
- Hardware objetivo: dispositivos Apple con Neural Engine y GPU compatibles con Core ML, es decir, iPhone, iPad y Mac con Apple Silicon.
- Requisito de sistema: iOS 18 o superior (por la API MLState); en macOS se requiere una versión de Core ML que soporte MLState, no detallada en la información proporcionada.
- Cabe en hardware de consumo Apple: sí, al estar diseñado específicamente para ejecutarse en dispositivos Apple de gama consumer.
- Opciones de despliegue: runtime Core ML (integrado en iOS/macOS); el proyecto de referencia CoreML-LLM de john-rocky proporciona el código de integración. No aplica vLLM, llama.cpp, Ollama ni TGI, ya que el formato es Core ML y no GGUF ni safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlboydaisuke/qwen2.5-0.5b-coreml | 0,5B | no disponible | Core ML (int4) | Apache 2.0 | Hugging Face, 39 descargas |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en esta ficha | safetensors | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras conversiones del Core ML Model Zoo | variable | no disponible | Core ML | según modelo base | Colección de mlboydaisuke (46 modelos) |

La comparación directa con alternativas on-device de otros ecosistemas (por ejemplo, conversiones GGUF para llama.cpp) no está disponible en la información proporcionada. Frente al modelo base de Qwen, esta versión sacrifica flexibilidad de cuantización (solo int4) a cambio de ejecución nativa en Apple Silicon con ANE.

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: capacidad de razonamiento y conocimiento limitada en comparación con modelos de mayor tamaño; propenso a errores en tareas complejas.
- Riesgo de alucinación inherente a los LLM pequeños, especialmente en preguntas factuales fuera de su dominio.
- Longitud de contexto no documentada en esta ficha; no se debe asumir una ventana amplia sin verificarla en el modelo base.
- Idiomas soportados no documentados en la información proporcionada.
- Dependencia de iOS 18+ por la API MLState; no funciona en versiones anteriores del sistema.
- Restricción de plataforma: solo Apple (Core ML); no es desplegable en Linux, Windows ni GPUs NVIDIA.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-0.5B-Instruct y del runtime CoreML-LLM utilizado.
- Repositorio con muy baja adopción (39 descargas, 0 likes): menor probabilidad de mantenimiento o soporte comunitario.
- La cuantización int4 puede degradar la calidad respecto a los pesos originales en fp16/bf16; la model card solo reporta una prueba cualitativa.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/qwen2.5-0.5b-coreml
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Proyecto CoreML-LLM: https://github.com/john-rocky/CoreML-LLM
- Colección Core ML Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Repositorio de peticiones on-device: https://github.com/john-rocky/on-device-requests
