# balllvin/Qwen3.8-27B-NVFP4-MLX

## Resumen

`balllvin/Qwen3.8-27B-NVFP4-MLX` es una conversión al formato MLX de un modelo multimodal de la familia Qwen 3.5, derivado a su vez de la cuantización NVFP4 publicada por NVIDIA (`nvidia/Qwen3.8-27B-NVFP4`). El artefacto lo mantiene el usuario independiente `balllvin` y está pensado para ejecutarse sobre el stack MLX de Apple (Apple Silicon), no sobre CUDA. El pipeline declarado es `image-text-to-text`, lo que indica que acepta imágenes además de texto como entrada.

El modelo cuenta con 27.356.728.560 parámetros (unos 27,4 mil millones) y el repositorio ocupa 28,3 GB, coherente con pesos en 4 bits. La licencia declarada es Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. La relevancia actual es doble: por un lado, permite probar un modelo multimodal de ~27B en hardware de Apple; por otro, ilustra la cadena de dependencias que se genera al reconvertir cuantizaciones (NVIDIA NVFP4 → MLX), con los riesgos de fidelidad que ello implica.

Se trata de un artefacto de conversión, no de un modelo entrenado desde cero: no hay información publicada sobre datos de entrenamiento, proceso de alineamiento ni evaluación propia. Cualquier dato de rendimiento debe remitirse al modelo base original de Qwen/NVIDIA, que no se incluye en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen 3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (~27,4 B) |
| Parametros activos | no disponible (no se declara variante MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (NVFP4 en el modelo base, reconvertido a MLX); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (el tag de idioma solo declara `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `mlx`) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 28,3 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Modelo base | `nvidia/Qwen3.8-27B-NVFP4` |
| Descargas / likes | 4 / 0 |

## Arquitectura y entrenamiento

La información disponible solo permite afirmar que se trata de un transformer de la familia Qwen 3.5 con capacidad de entrada de imagen y texto (pipeline `image-text-to-text`) y 27,4 mil millones de parámetros. No se publican detalles sobre número de capas, dimensión oculta, mecanismo de atención, tipo de codificador visual ni si emplea atención lineal o híbrida.

Respecto al entrenamiento, no hay datos en la información proporcionada sobre volumen de tokens, composición del dataset, fases de preentrenamiento, SFT, RLHF o DPO. El artefacto es una conversión de formato y cuantización: parte de `nvidia/Qwen3.8-27B-NVFP4` (pesos en NVFP4, formato nativo de las GPU Blackwell de NVIDIA) y los reempaqueta para MLX. Esta doble conversión (FP original → NVFP4 → MLX 4 bits) es el aspecto técnico más relevante y también el principal riesgo de degradación de calidad, ya que no se documenta ningún proceso de calibración o validación de la cuantización resultante.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text`, por lo que se espera soporte de descripción de imágenes y preguntas sobre ellas; el alcance exacto no está documentado.
- Razonamiento y conocimiento general: presumible por el tamaño (27,4 B) y la familia Qwen 3.5, pero sin evaluación publicada en este artefacto.
- Generación de código y matemáticas: no confirmado en la información disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo thinking con etiquetas think: no disponible en la información proporcionada.
- Multilingüismo: el único idioma declarado en los tags es `en`; no hay lista oficial de idiomas.
- Ejecución en Apple Silicon mediante MLX (requisito implícito del formato).

## Casos de uso

- Prototipado multimodal en Mac: cargar el modelo con MLX en un Mac con memoria unificada suficiente para experimentar con preguntas sobre imágenes sin depender de GPU NVIDIA. Es adecuado porque el formato está empaquetado específicamente para MLX.
- Asistente conversacional local: desplegar un chatbot multi-turno en estación de trabajo Apple, con la ventaja de que los pesos en 4 bits (~28 GB) reducen el requisito de memoria frente a una versión FP16.
- Evaluación comparativa de cuantizaciones: usar este artefacto junto al modelo NVFP4 original para medir la pérdida de calidad introducida por la doble conversión en tareas concretas del dominio propio.
- Investigación sobre portabilidad de formatos: estudiar cómo se comportan pesos NVFP4 reconvertidos a MLX en términos de perplejidad y coherencia, un área con poca literatura práctica.
- Procesamiento de documentos con imagen: extracción de información de capturas, formularios o gráficos en un flujo local, aprovechando la entrada image-text-to-text.
- Docencia y demos sin infraestructura cloud: ejecutar un modelo de ~27B en un portátil o Mac Studio para talleres, aceptando el acceso gated como paso previo.
- Verificación de licencia en producto: al ser Apache 2.0, puede integrarse en productos comerciales, siempre que se respeten las condiciones de acceso del repositorio y las del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K ni métricas multimodales para este artefacto, ni comparación con el modelo NVFP4 original que permita cuantificar la degradación por la reconversión.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 28,3 GB; en MLX se necesita memoria unificada suficiente para pesos más caché KV y activaciones, por lo que conviene contar con al menos 36-48 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1/M2/M3/M4, especialmente Max, Pro y Ultra). No está pensado para GPU NVIDIA ni AMD.
- GPU consumer: cabe en Mac con 64 GB o más de memoria unificada (Mac Studio, MacBook Pro configurados alto). En Mac de 16-32 GB no es viable con esta cuantización.
- Opciones de despliegue: `mlx-lm` y ecosistema MLX (`mlx`, `mlx-lm`); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, que esperan otros formatos (GGUF, safetensors estándar).
- Latencia y throughput: no disponibles. Dependen del chip concreto (ancho de banda de memoria) y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `balllvin/Qwen3.8-27B-NVFP4-MLX` (este) | ~27,4 B | no disponible | safetensors MLX 4 bits | Apache 2.0 | Gated, 4 descargas |
| `nvidia/Qwen3.8-27B-NVFP4` (base) | ~27,4 B | no disponible | NVFP4 (CUDA/Blackwell) | Apache 2.0 (según tag heredado) | No verificado en esta búsqueda |
| Modelos Qwen 3.5 de tamano similar | no disponible | no disponible | safetensors, GGUF | Apache 2.0 en la mayoría de variantes | Públicos en Hugging Face |

No se dispone de datos de rendimiento comparado entre estas opciones en la información proporcionada; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Artefacto de conversión no oficial: no lo publica Qwen ni NVIDIA, sino un usuario independiente; no hay garantía de fidelidad respecto al modelo base.
- Doble cuantización: NVFP4 → MLX 4 bits puede acumular error y degradar la calidad frente a los pesos originales; no se documenta calibración ni evaluación.
- Sin benchmarks: no hay evidencia publicada de rendimiento, lo que impide recomendarlo para producción sin validación propia.
- Idiomas: solo se declara `en` en los tags; el rendimiento en castellano no está verificado.
- Sesgos y alucinaciones: no documentados en este artefacto; se heredan los del modelo base, que no se detallan aquí.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de descargas.
- Licencia: Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base `nvidia/Qwen3.8-27B-NVFP4` y de la familia Qwen 3.5 original.
- Ecosistema limitado: solo MLX; no hay pesos GGUF ni compatibilidad con vLLM/Ollama, lo que restringe el despliegue fuera de Apple Silicon.
- Fecha de creación futura (2026-11-15): conviene verificar la autenticidad y vigencia del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Qwen3.8-27B-NVFP4-MLX
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Librería MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Paper NVFP4 de NVIDIA: no disponible en la información proporcionada
- Blog o demo oficial: no disponible en la información proporcionada
