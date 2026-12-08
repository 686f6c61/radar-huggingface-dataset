# aredesrafael/qwen3-0.6b-ptbr-form-fill-sft-v2-gguf

## Resumen

Qwen3-0.6B PT-BR form fill SFT v2 es un ajuste fino supervisado (SFT) del modelo Qwen3-0.6B de Alibaba, publicado por el usuario aredesrafael. El modelo está especializado en una tarea muy concreta: sugerir o rellenar formularios a partir de relatos hablados o escritos en portugués de Brasil. Las respuestas generadas son propuestas que una persona debe revisar antes de aceptarlas, de modo que el modelo funciona como asistente de captura de datos y no como sistema autónomo de escritura.

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B, con 596.049.920 parámetros totales y una ventana de contexto heredada del modelo base. Se distribuye exclusivamente en formato GGUF cuantizado Q8_0, pensado para ejecutarse en el propio dispositivo mediante llama.cpp o llama.rn, lo que lo hace adecuado para aplicaciones móviles y de escritorio con requisitos de hardware muy modestos.

Su relevancia es acotada pero clara: demuestra cómo un modelo de menos de 600 millones de parámetros puede adaptarse mediante SFT a una tarea de extracción y estructuración de información en un idioma y dominio específicos, manteniendo la licencia Apache-2.0 del modelo base y un tamaño de repositorio de 0,6 GB que permite su distribución y despliegue local sin infraestructura dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-0.6B) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | Q8_0 (único archivo publicado: `Qwen3-0.6B-SFT-v2-Q8_0.gguf`) |
| Idiomas soportados | Portugués (pt), con foco en portugués de Brasil |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3-0.6B original, un transformer denso de aproximadamente 596 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) orientado a la tarea de rellenado de formularios a partir de descripciones en lenguaje natural, según indica la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de SFT, ni si se aplicaron etapas posteriores de RLHF o DPO.

La innovación técnica del modelo no reside en la arquitectura, sino en la especialización: un SFT acotado a un dominio (formularios) y a un idioma (portugués de Brasil), empaquetado directamente en GGUF Q8_0 para inferencia local. La model card incluye el hash SHA-256 del archivo (`fe67fa35fe4e794e9f729d701a22e27ef7a783bb5ed129e65d8bd635494f9005`), lo que facilita la verificación de integridad de la descarga.

## Capacidades

- Generación de texto conversacional en portugués de Brasil.
- Sugerencia y rellenado de campos de formulario a partir de relatos hablados o escritos.
- Producción de respuestas planteadas como propuestas para revisión humana, no como datos definitivos.
- Ejecución local en el dispositivo mediante llama.cpp o llama.rn.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el repositorio).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Captura de datos en aplicaciones móviles: el modelo puede recibir la transcripción de un relato oral del usuario y proponer los valores de cada campo de un formulario, ejecutándose en el propio teléfono con llama.rn y sin conexión a servidores externos.
- Digitalización de formularios en atención presencial: en oficinas de servicios, el personal podría dictar o transcribir la información del cliente y el modelo generaría una propuesta de formulario que el agente revisa y confirma.
- Triaje de solicitudes en portugués: a partir de un texto libre, el modelo sugiere la estructura de datos necesaria para clasificar y registrar la petición en un sistema interno, reduciendo el trabajo manual de transcripción.
- Asistencia a personas con dificultad para escribir: el usuario describe su situación hablando y el modelo propone el contenido de los campos, que después se validan con la persona.
- Prototipado de pipelines de extracción de información: al ser un modelo pequeño y con licencia Apache-2.0, sirve para validar flujos de SFT y despliegue GGUF en dominios de formularios antes de escalar a modelos mayores.
- Aplicaciones de escritorio offline: integración en herramientas de escritorio basadas en llama.cpp para rellenar plantillas de formularios en entornos sin conectividad, gracias al tamaño reducido del archivo Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa aproximadamente 0,6 GB, por lo que la inferencia requiere del orden de 1 GB de memoria, incluyendo overhead de contexto y runtime.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050) es suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en dispositivos móviles de gama media.
- Opciones de despliegue: llama.cpp, llama.rn y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia baja en CPU y muy baja en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-0.6B PT-BR form fill SFT v2 | 596 M | No disponible | Rellenado de formularios en pt-BR | Apache-2.0 | GGUF Q8_0 |
| Qwen/Qwen3-0.6B (base) | 596 M | No disponible | Propósito general | Apache-2.0 | Safetensors, GGUF |
| Otros ajustes SFT de Qwen3-0.6B | 596 M | No disponible | Variable según el autor | Apache-2.0 (habitual) | Variable |

La comparación con alternativas de la misma categoría (modelos de menos de 1.000 millones de parámetros especializados en extracción de información) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo genera sugerencias, no datos verificados: toda salida debe ser revisada por una persona antes de incorporarse a un sistema real.
- Riesgo de alucinación inherente a un modelo de 0,6 mil millones de parámetros, especialmente en campos con formato estricto o valores numéricos.
- Especialización estrecha: su rendimiento fuera de la tarea de rellenado de formularios en portugués de Brasil no está documentado y probablemente sea limitado.
- Idioma restringido al portugués; no se garantiza un comportamiento correcto en otros idiomas.
- La longitud de contexto efectiva no se especifica en la información disponible; conviene validarla empíricamente antes de usarla con relatos largos.
- Solo se publica la cuantización Q8_0; no hay versiones Q4 o Q5 para reducir aún más el consumo de memoria.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda conservar los avisos de licencia y verificar las condiciones del modelo base Qwen3-0.6B.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que no existe evidencia comunitaria de validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aredesrafael/qwen3-0.6b-ptbr-form-fill-sft-v2-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Runtime llama.rn: https://github.com/mybigday/llama.rn
