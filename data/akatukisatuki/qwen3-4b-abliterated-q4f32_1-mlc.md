# Akatukisatuki/Qwen3-4B-abliterated-q4f32_1-MLC

## Resumen

Qwen3-4B-abliterated-q4f32_1-MLC es una conversion del modelo mlabonne/Qwen3-4B-abliterated al formato MLC (Machine Learning Compilation) con cuantizacion q4f32_1, pensada para su ejecucion en navegador mediante WebLLM. El autor de la conversion es Akatukisatuki, que reutiliza la configuracion y el tokenizador del repositorio oficial mlc-ai/Qwen3-4B-q4f32_1-MLC y sustituye unicamente los pesos por los del modelo abliterated. El resultado es un artefacto listo para consumir desde MLC-LLM y WebLLM, no un modelo entrenado desde cero.

El modelo subyacente es Qwen3-4B, un transformer denso de 4 mil millones de parametros de la familia Qwen3 de Alibaba, sobre el que se ha aplicado una tecnica de "abliteration": una modificacion de los pesos orientada a eliminar la direccion de rechazo en el espacio de activaciones, de modo que el modelo responde a peticiones que el modelo original tenderia a declinar. Esta version hereda las capacidades generales de Qwen3-4B (razonamiento, codigo, matematicas, multilingue) pero con el sesgo de seguridad atenuado.

La relevancia de esta ficha es doble: por un lado, documenta un caso de despliegue edge en navegador con cuantizacion de 4 bits; por otro, advierte de que se trata de un modelo abliterated, con implicaciones eticas y legales que el desarrollador debe evaluar antes de usarlo en produccion. El repositorio no incluye model card detallada, licencia explicita ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), conversion a formato MLC |
| Parametros totales | 4 mil millones (heredados de Qwen3-4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (Qwen3-4B soporta contexto largo, pero no se confirma en este repo) |
| Tipos de cuantizacion | q4f32_1 (4 bits de pesos con activaciones en f32), formato MLC |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | no disponible (la model card remite a la licencia del modelo base) |
| Formato de pesos | MLC (artefacto compilado para MLC-LLM / WebLLM); no safetensors ni GGUF |
| Tamano del repositorio | 2.3 GB |
| Modelo base | mlabonne/Qwen3-4B-abliterated |
| Libreria | mlc-llm |
| Tags | mlc-llm, web-llm, abliterated |

## Arquitectura y entrenamiento

La arquitectura del modelo de origen es un transformer denso decoder-only de la familia Qwen3, con 4 mil millones de parametros. No se ha realizado entrenamiento adicional en esta conversion: el autor toma los pesos de mlabonne/Qwen3-4B-abliterated, los convierte al formato MLC con cuantizacion q4f32_1 y reutiliza la configuracion y el tokenizador de mlc-ai/Qwen3-4B-q4f32_1-MLC. La innovacion tecnica relevante no esta en el entrenamiento sino en el pipeline de compilacion: MLC-LLM genera kernels optimizados para distintos backends (WebGPU en navegador, CUDA, Metal, Vulkan), lo que permite ejecutar el modelo sin servidor dedicado.

El modelo base mlabonne/Qwen3-4B-abliterated aplica abliteration sobre Qwen3-4B: se calcula la direccion de rechazo a partir de las activaciones y se proyecta fuera de los pesos, de forma que el modelo pierde parte del comportamiento de negativa aprendido en el alineamiento. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO especificos para esta variante.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Qwen3-4B.
- Generacion de codigo y resolucion de problemas matematicos, capacidades tipicas de la familia Qwen3.
- Soporte multilingue: no confirmado en este repositorio, aunque Qwen3-4B es multilingue por diseno.
- Ejecucion en navegador mediante WebLLM y WebGPU, sin backend servidor.
- Integracion con MLC-LLM para despliegue en GPU de escritorio y movil.
- Comportamiento abliterated: menor tendencia a rechazar peticiones que el modelo original; esto no es una capacidad funcional sino una modificacion de comportamiento.
- Tool calling y modo thinking: no confirmados en la informacion proporcionada para esta conversion concreta.

## Casos de uso

- Demos interactivas en navegador: el formato MLC y la integracion con WebLLM permiten cargar el modelo en una pagina web y ejecutar inferencia local en el cliente, sin enviar datos a un servidor. Adecuado para prototipos de asistentes privados.
- Procesamiento de texto offline en el dispositivo: al ejecutarse con WebGPU o backends locales, sirve para resumir, reescribir o clasificar documentos sin conexion, con la ventaja de privacidad que ello implica.
- Investigacion sobre alineamiento y seguridad: la variante abliterated es util para estudiar como se comporta un modelo cuando se elimina la direccion de rechazo, comparandolo con Qwen3-4B original en tareas de evaluacion de sesgos.
- Generacion de codigo en entornos de desarrollo locales: un modelo de 4B cuantizado a 4 bits puede integrarse en editores o scripts de automatizacion que requieran sugerencias de codigo sin depender de APIs externas.
- Educacion y experimentacion con LLM en el aula: el tamano reducido y el formato MLC facilitan que estudiantes ejecuten un modelo en portatiles con GPU integrada, aprendiendo el ciclo completo de cuantizacion y despliegue.
- Prototipado rapido de aplicaciones web con IA: WebLLM permite incrustar el modelo en una SPA y validar flujos de conversacion multi-turno antes de migrar a una infraestructura con GPU dedicada.
- Pruebas de robustez y red teaming: al ser un modelo abliterated, puede usarse como sujeto de pruebas para medir la eficacia de filtros y salvaguardas en pipelines de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput. Tampoco se dispone de comparaciones con Qwen3-4B original en tareas de seguridad o calidad.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2.3 GB, por lo que la inferencia con q4f32_1 requiere aproximadamente 2.5-3 GB de memoria, dependiendo del backend y del contexto utilizado.
- GPU de escritorio: cabe en tarjetas consumer con 4 GB o mas de VRAM, como RTX 3050, RTX 4060, RTX 3060 o superiores. En A100 o H100 se ejecutaria con holgura, aunque el modelo no aprovecha su capacidad.
- GPU integradas y moviles: al ser un modelo de 4B en 4 bits, es candidato para GPUs integradas con WebGPU y para dispositivos Apple Silicon mediante Metal.
- Despliegue: MLC-LLM (backend nativo) y WebLLM (navegador con WebGPU). No esta pensado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es MLC y no GGUF ni safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependeran del backend, del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-abliterated-q4f32_1-MLC (este) | 4B | no disponible | MLC (q4f32_1) | no disponible (hereda del base) | Hugging Face, 2.3 GB |
| mlabonne/Qwen3-4B-abliterated | 4B | no disponible | safetensors | no disponible | Hugging Face |
| mlc-ai/Qwen3-4B-q4f32_1-MLC | 4B | no disponible | MLC (q4f32_1) | no disponible | Hugging Face |
| Qwen3-4B (original) | 4B | no disponible | safetensors, GGUF | licencia Qwen | Hugging Face, amplia difusion |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento que permitan contrastar con alternativas de otros fabricantes. La diferencia principal entre este repositorio y mlc-ai/Qwen3-4B-q4f32_1-MLC es el comportamiento abliterated; la estructura, tokenizador y configuracion son identicos.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la direccion de rechazo reduce las salvaguardas del modelo original y puede producir respuestas a peticiones que Qwen3-4B declinaria. No es apto para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Licencia no explicitada: la model card remite a la licencia del modelo base, pero el repositorio no la declara. Antes de uso comercial es imprescindible verificar la licencia de mlabonne/Qwen3-4B-abliterated y de Qwen3-4B.
- Riesgo de alucinacion: inherente a los modelos de 4B, especialmente en tareas de conocimiento factual y razonamiento largo.
- Contexto e idiomas no confirmados: no se dispone de informacion sobre la ventana de contexto efectiva ni sobre el soporte multilingue en esta conversion concreta.
- Formato propietario de MLC: no es directamente interoperable con ecosistemas como llama.cpp u Ollama; requiere MLC-LLM o WebLLM.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni mantenimiento conocido.
- Fecha de creacion futura en los metadatos (2026-12-12), lo que sugiere posible error de registro o artefacto de automatizacion; conviene verificar la integridad del repositorio antes de confiar en el.
- Sin benchmarks ni evaluacion de seguridad: no hay evidencia publicada sobre la calidad de las respuestas ni sobre el grado real de abliteration conseguido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Akatukisatuki/Qwen3-4B-abliterated-q4f32_1-MLC
- Modelo base: https://huggingface.co/mlabonne/Qwen3-4B-abliterated
- Conversion MLC de referencia: https://huggingface.co/mlc-ai/Qwen3-4B-q4f32_1-MLC
- Proyecto MLC-LLM: https://github.com/mlc-ai/mlc-llm
- Proyecto WebLLM: https://github.com/mlc-ai/web-llm
