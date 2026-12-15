# kaitchup/Qwen4-35B-A3B-suisui-GGUF

## Resumen

Qwen4-35B-A3B-suisui-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario kaitchup bajo el método "suisui" de precisión mixta para llama.cpp. El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite una inferencia sustancialmente más económica que un modelo denso de tamaño equivalente. El repositorio ocupa 65,2 GB y los metadatos del Hub indican 56.376.690.560 parámetros en los pesos.

La relevancia de esta ficha radica en que combina dos tendencias recientes: por un lado, la familia Qwen4 de Qwen con activación dispersa; por otro, las técnicas de cuantización de precisión mixta que buscan preservar calidad en capas sensibles mientras reducen el peso en las menos críticas. El repositorio está sujeto a acceso restringido (gated), por lo que su descarga requiere aceptar las condiciones en Hugging Face. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parámetros totales | 35B (56.376.690.560 parámetros en metadatos del Hub) |
| Parámetros activos | ~3B (según el sufijo A3B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF con precisión mixta (método "suisui") |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts, en la que cada token activa únicamente un subconjunto de expertos (del orden de 3B parámetros activos sobre 35B totales). Esta dispersión reduce el coste computacional por token en inferencia y permite desplegar el modelo en hardware más modesto que un denso de 35B, a cambio de un mayor consumo de memoria para almacenar todos los expertos.

La versión publicada por kaitchup aplica el método "suisui", descrito en el paper arXiv:2505.22988, que asigna precisiones distintas a distintas partes del modelo (por ejemplo, manteniendo capas críticas en mayor precisión y comprimiendo otras) en lugar de aplicar una cuantización uniforme. El resultado se empaqueta en GGUF para su uso con llama.cpp. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolución de problemas, potenciado por la arquitectura MoE con activación de 3B parámetros por token.
- Generación de código y matemáticas, capacidades habituales en la familia Qwen.
- Soporte multilingüe: no confirmado en los metadatos del repositorio (campo de idiomas no disponible).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags).
- Ejecución local mediante llama.cpp gracias al formato GGUF.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Inferencia local en estaciones de trabajo: al estar en formato GGUF y con solo ~3B parámetros activos, el modelo puede ejecutarse con llama.cpp en equipos con GPU de consumo o incluso CPU, manteniendo la calidad de un modelo de 35B.
- Asistentes conversacionales autoalojados: el tag `conversational` y la compatibilidad con endpoints permiten integrarlo en servicios de chat privados sin depender de APIs externas.
- Generación de código en entornos con restricciones de privacidad: el despliegue local evita enviar código propietario a servicios en la nube.
- Prototipado rápido de aplicaciones de IA: la cuantización mixta reduce el tamaño del repositorio a 65,2 GB, facilitando la descarga y el despliegue en comparación con los pesos completos en BF16.
- Evaluación de técnicas de cuantización: el repositorio sirve como referencia práctica del método "suisui" descrito en arXiv:2505.22988 para comparar calidad frente a cuantizaciones uniformes.
- Investigación sobre modelos MoE: permite estudiar el comportamiento de un MoE de 35B/3B activos en tareas de razonamiento y generación con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 65,2 GB, por lo que la inferencia completa requiere del orden de 65-70 GB de memoria (GPU o RAM combinada), dependiendo de la cuantización concreta de cada archivo GGUF.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para cargar el modelo completo en VRAM.
- GPU de consumo: no cabe completo en una RTX 4090 (24 GB); sería necesario descargar a RAM del sistema o usar variantes GGUF de menor precisión si estuvieran disponibles en el repositorio.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y servidores compatibles con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-suisui-GGUF | 35B | ~3B | No disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35B | ~3B | No disponible | Apache 2.0 | Safetensors (presumible) |
| Otros MoE de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): la descarga requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado en pipelines.
- La cuantización con precisión mixta introduce pérdida de calidad frente a los pesos originales; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se documentan medidas específicas de mitigación.
- Idiomas soportados no confirmados en los metadatos; el rendimiento multilingüe no está verificado para esta cuantización.
- Longitud de contexto no disponible, lo que impide planificar casos de uso que requieran ventanas largas.
- Aunque la licencia es Apache 2.0, el acceso gated y las condiciones del modelo base deben revisarse antes de uso comercial.
- El repositorio tiene muy pocas descargas (7) y ningún like, por lo que la validación comunitaria es mínima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-suisui-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper del método de cuantización: https://arxiv.org/abs/2505.22988
