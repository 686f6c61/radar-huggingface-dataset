# mobilint/Qwen3-1.7B-aries-rb

## Resumen

Qwen3-1.7B-aries-rb es una compilación del modelo Qwen3-1.7B de Alibaba Qwen, optimizada y empaquetada por Mobilint para su despliegue sobre la pila de aceleración NPU de dicha compañía. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint original de Qwen3-1.7B (relación `quantized` declarada en la model card) orientada a ejecutarse en hardware NPU de Mobilint mediante la etiqueta `aries-rb` y el código personalizado `mobilint-qwen3`.

El modelo hereda la arquitectura y las capacidades del Qwen3-1.7B original, un transformer denso de la familia Qwen3 con modo de razonamiento explícito y soporte multilingüe, pero su uso previsto es dentro del entorno de aceleración de Mobilint, no como checkpoint genérico de PyTorch. El repositorio ocupa 15,9 GB y declara 311.164.928 parámetros en el safetensors, un dato que no coincide con el tamaño nominal de 1.7B del modelo base y que refleja el formato de empaquetado propio de la compilación.

Es relevante para equipos que ya operan hardware NPU de Mobilint y necesitan desplegar un modelo conversacional compacto con licencia Apache 2.0. Para el resto de usuarios, el checkpoint original de Qwen3-1.7B sigue siendo la referencia adecuada, ya que esta versión está pensada para ejecutarse únicamente dentro del stack de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B), compilado para NPU de Mobilint |
| Parametros totales | 311.164.928 declarados en safetensors (modelo base nominal: 1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el modelo base figura como `quantized`; no se detalla el esquema) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `custom_code` (`mobilint-qwen3`), libreria transformers |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento, ya que el repositorio es una compilación y no un entrenamiento nuevo. El modelo base, Qwen3-1.7B, es un transformer denso de la familia Qwen3 con modo de pensamiento (etiquetas think) y capacidades conversacionales, pero esta ficha no puede confirmar detalles de capas, atención o composición del dataset a partir de la información proporcionada.

La innovación técnica de esta versión es el pipeline de compilación y optimización para NPU de Mobilint, identificado por las etiquetas `mobilint`, `aries-rb` y `mobilint-qwen3`. El paquete incluye código personalizado (`custom_code`) necesario para cargar y ejecutar el modelo en el stack de aceleración, lo que implica que no es un checkpoint estándar interoperable con cualquier runtime de transformers sin ese entorno.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-1.7B.
- Modo de razonamiento con etiquetas think, según las capacidades del modelo base (no verificado en esta compilación).
- Generación de código y resolución de problemas matemáticos, como capacidad esperada del base (no documentada en esta model card).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada para esta compilación.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Ejecución optimizada sobre hardware NPU de Mobilint mediante su stack de aceleración.

## Casos de uso

- Despliegue en infraestructura NPU de Mobilint: el caso principal y previsto; el modelo se carga dentro del stack de aceleración de Mobilint para servir generación de texto en producción con eficiencia energética sobre NPU.
- Asistentes conversacionales embebidos en dispositivos con NPU de Mobilint: al ser un modelo de 1.7B, encaja en escenarios de borde donde el consumo y la latencia importan, siempre que el hardware sea compatible con la compilación `aries-rb`.
- Prototipado de pipelines de generación de texto sobre aceleradores Mobilint: permite validar el flujo completo (carga con `custom_code`, inferencia, integración con servicios) antes de escalar a modelos mayores de la misma familia.
- Servicio de resumen y extracción de información en entornos controlados: un modelo compacto conversacional puede gestionar tareas de transformación de texto con baja huella de memoria, sujeto a la ventana de contexto real del despliegue.
- Evaluación comparativa de rendimiento NPU frente a GPU: útil para medir throughput y latencia de Qwen3-1.7B en el stack de Mobilint frente a ejecuciones en vLLM o llama.cpp sobre GPU.
- Base para ajuste fino o destilación posteriores dentro del ecosistema Mobilint: el checkpoint compilado sirve como referencia de despliegue, aunque para reentrenamiento conviene partir del Qwen3-1.7B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint con soporte para el perfil `aries-rb`; no está pensado para ejecución directa en GPU convencional sin el stack de la compañía.
- VRAM estimada: no disponible; el repositorio ocupa 15,9 GB, pero ese tamaño corresponde al empaquetado completo y no a la huella de inferencia.
- GPU recomendadas: no aplica para esta compilación; para el Qwen3-1.7B original, una GPU consumer con 6-8 GB de VRAM en cuantización de 8 bits o 4 bits es suficiente.
- Compatibilidad con GPU consumer: no disponible para esta versión; el modelo base sí cabe en tarjetas como RTX 3060, RTX 4060 o RTX 4090.
- Opciones de despliegue: stack de aceleración de Mobilint con transformers y `custom_code`; vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/Qwen3-1.7B-aries-rb | 311M declarados (base 1.7B) | no disponible | Apache 2.0 | Hugging Face, requiere stack Mobilint | Compilación para NPU |
| Qwen/Qwen3-1.7B | 1.7B | no disponible en esta ficha | Apache 2.0 | Hugging Face, transformers | Modelo base original, interoperable |
| Otros modelos de ~1-2B (p. ej. Llama 3.2 1B, Gemma 3 1B) | ~1-2B | variable | licencias propias | Hugging Face | Alternativas generales; comparación de rendimiento no disponible |

La comparación de rendimiento con alternativas no está disponible porque no se han publicado benchmarks de esta compilación.

## Limitaciones y advertencias

- Dependencia del stack de Mobilint: el modelo usa `custom_code` y está empaquetado para su NPU; no es un checkpoint estándar que funcione en cualquier runtime de transformers.
- Discrepancia de parámetros: el safetensors declara 311M parámetros frente a los 1.7B del modelo base, lo que sugiere un formato de empaquetado o cuantización no documentado; conviene verificar la equivalencia funcional antes de usarlo en producción.
- Idiomas, contexto y esquema de cuantización no documentados en la model card.
- Riesgo de alucinación inherente a los modelos de 1.7B, mayor que en modelos de mayor tamaño.
- Sesgos: no documentados para esta compilación; se heredan los del modelo base Qwen3-1.7B.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el código de Mobilint pueden tener condiciones adicionales que deben revisarse.
- Sin likes ni documentación de benchmarks: madurez y validación comunitaria limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/Qwen3-1.7B-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Web de Mobilint: https://mobilint.com
