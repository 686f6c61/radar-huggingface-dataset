# mobilint/Qwen2.5-0.5B-Instruct-regulus-rb-usb

## Resumen

Qwen2.5-0.5B-Instruct-regulus-rb-usb es una compilación del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, publicada por Mobilint y optimizada para su hardware NPU (unidad de procesamiento neuronal). No se trata de un modelo entrenado desde cero, sino de una versión cuantizada y empaquetada para ejecutarse dentro del stack de aceleración de Mobilint, lo que la hace dependiente de ese entorno de despliegue concreto.

El modelo base, Qwen2.5-0.5B-Instruct, es un transformer decoder-only de 0,5 mil millones de parámetros con ajuste por instrucciones, pensado para generación de texto y conversación en inglés. Es el miembro más pequeño de la familia Qwen2.5, lo que lo sitúa en el segmento de modelos ligeros aptos para dispositivos con recursos limitados.

La relevancia de esta ficha radica en que ilustra un patrón creciente: modelos abiertos de pequeño tamaño recompilados para aceleradores específicos. El repositorio pesa 1,3 GB y declara 136.134.656 parámetros reales en safetensors, un dato que no coincide con los 0,5 mil millones del modelo base y que conviene interpretar con cautela (posible empaquetado parcial o formato propietario de los pesos compilados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), compilado para NPU de Mobilint |
| Parametros totales | 136.134.656 segun safetensors del repo; modelo base declarado como 0,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero no se confirma en esta compilacion) |
| Tipos de cuantizacion | no disponible (el tag indica base_model_relation: quantized, sin detallar el esquema) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con custom_code; libreria mobilint |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Qwen2, con atención causal estándar, normalización RMSNorm y embeddings rotatorios (RoPE). Qwen2.5-0.5B-Instruct fue entrenado por Alibaba Qwen sobre un corpus multilingüe y posteriormente ajustado por instrucciones, pero la model card de esta compilación no aporta detalles sobre número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

La contribución de Mobilint no es de entrenamiento sino de compilación: el repositorio contiene pesos empaquetados para su stack de aceleración NPU, con código personalizado (custom_code) y la librería mobilint como dependencia. No se documenta ninguna innovación arquitectónica propia, ni decodificación especulativa, ni atención lineal; la optimización se orienta a la ejecución eficiente en el hardware del fabricante.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, heredadas del ajuste por instrucciones de Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a preguntas de dominio general, limitado por el tamaño reducido del modelo.
- Generación de código y matemáticas elementales, con fiabilidad inferior a modelos de mayor escala.
- Soporte de tool calling y function calling según el formato de chat de Qwen2.5 (no verificado en esta compilación).
- Capacidades de agente y razonamiento multi-paso muy limitadas por el tamaño del modelo.
- Multilingüismo restringido: la ficha declara únicamente inglés, aunque el modelo base Qwen2.5 tiene cobertura multilingüe más amplia.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Inferencia en el borde sobre hardware Mobilint: el modelo está compilado específicamente para NPU de Mobilint, por lo que su uso principal es el despliegue en dispositivos con ese acelerador, donde ofrece generación de texto con bajo consumo energético.
- Asistentes conversacionales embebidos: con 0,5B parámetros, encaja en productos de electrónica de consumo que necesitan respuestas en inglés sin conexión a la nube.
- Clasificación y extracción de información: tareas de etiquetado de texto, resumen corto o extracción de entidades en pipelines locales donde la latencia importa más que la profundidad de razonamiento.
- Prototipado rápido de aplicaciones de chat: sirve para validar flujos conversacionales antes de migrar a modelos mayores, siempre dentro del stack de Mobilint.
- Filtrado y preprocesado de texto en dispositivos: normalización, reescritura de consultas o generación de plantillas en inglés con requisitos de privacidad (datos que no salen del dispositivo).
- Educación y demos de IA en hardware especializado: útil para mostrar capacidades de NPU en entornos académicos o ferias tecnológicas con cargas de generación de texto ligeras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una compilación para NPU, la memoria relevante es la del acelerador Mobilint, no la VRAM de GPU.
- GPU recomendadas: no aplica; el modelo está empaquetado para el stack de aceleración de Mobilint y no se documenta su ejecución en GPU convencionales.
- Compatibilidad con GPU de consumo: no confirmada; el uso de custom_code y la librería mobilint sugieren dependencia del entorno del fabricante.
- Opciones de despliegue: stack de Mobilint (librería mobilint); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-regulus-rb-usb (este) | 0,5B (base) | no disponible | Apache 2.0 | Hugging Face, requiere stack Mobilint | Compilado para NPU |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens | Apache 2.0 | Hugging Face, transformers | Modelo base sin compilar, ejecutable en GPU/CPU |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face, transformers | Mayor capacidad, más recursos |
| SmolLM2-360M-Instruct | 0,36B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa ligera para el borde |

## Limitaciones y advertencias

- Dependencia total del hardware y software de Mobilint: fuera de ese stack, el modelo probablemente no es ejecutable, lo que limita su portabilidad y su uso en producción convencional.
- Discrepancia entre los 136 millones de parámetros declarados en safetensors y los 0,5 mil millones del modelo base; conviene verificar el contenido real del repositorio antes de integrarlo.
- Idiomas: solo se declara inglés, pese a que el modelo base Qwen2.5 tiene cobertura multilingüe; no se garantiza calidad en castellano.
- Riesgo de alucinación elevado por el tamaño reducido (0,5B) y por el ajuste por instrucciones, especialmente en tareas de razonamiento o datos factuales.
- Contexto efectivo no documentado en esta compilación; no asumir los 32.768 tokens del modelo base sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base y las condiciones del stack de Mobilint deben revisarse por separado.
- Sin benchmarks publicados: no hay evidencia de rendimiento que respalde su uso en producción más allá de pruebas propias.
- Sin soporte de visión, audio ni modo de razonamiento extendido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-0.5B-Instruct-regulus-rb-usb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Web de Mobilint: https://mobilint.com
