# experimentalmachines/Qwen3-0.6B-ExecuTorch

## Resumen

Qwen3-0.6B-ExecuTorch es una exportación del modelo Qwen3-0.6B de Alibaba Qwen a formato ExecuTorch (.pte), preparada por el usuario experimentalmachines para inferencia en dispositivos Android. El modelo base es un transformer denso de 0,6 mil millones de parámetros con capacidades de razonamiento, generación de texto y modo thinking, y esta exportación lo empaqueta para ejecutarse en CPU (XNNPACK), GPU (Vulkan) y NPU (Qualcomm QNN y MediaTek NeuroPilot) de telefonos de gama alta.

El interés de esta ficha no esta en el modelo en si, sino en el formato: permite llevar un LLM de 0,6B parámetros a un movil con ventanas de contexto fijas que van desde 2.048 hasta 32.768 tokens según backend. Los ficheros XNNPACK (CPU) ocupan entre 2,55 y 2,61 GB en fp32; los de NPU Qualcomm rondan los 0,70-0,75 GB en cuantizacion hibrida; y los de MediaTek usan cuantizacion GPTQ a 4 bits de pesos (a16w4kv8) con ficheros fragmentados en cuatro chunks que suman entre 0,32 y 0,86 GB por ventana.

Es relevante ahora porque demuestra un pipeline real de despliegue on-device de LLMs en Android con soporte para aceleradores NPU de Qualcomm y MediaTek, algo poco habitual en el ecosistema open source. La licencia Apache 2.0 del modelo base se hereda, y la app de referencia (openweights) es abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B), exportado a ExecuTorch |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens según fichero (ventana fija embebida en cada .pte) |
| Tipos de cuantizacion | fp32 (XNNPACK); hibrida QNN (Qualcomm); a16w4kv8 GPTQ (MediaTek MT6989); a16w8 (MediaTek MT6991) |
| Idiomas soportados | no disponible (no declarados en la model card; hereda los del modelo base Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer denso de 0,6B parámetros desarrollado por Alibaba Qwen, con capacidad de razonamiento en modo thinking mediante etiquetas think. Esta exportación no reentrena el modelo: convierte los pesos originales (revision `c1899de289a0`) a grafos ExecuTorch optimizados por backend. Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no se documentan en esta model card y deben consultarse en la ficha del modelo base.

La innovación técnica está en el empaquetado: cada fichero `.pte` lleva embebida una ventana de contexto fija, y el runtime reserva la totalidad del KV cache al cargar, por lo que el usuario debe elegir el fichero con la ventana más grande que quepa en el presupuesto de memoria del dispositivo (la model card usa una estimación de 5 GB vía el campo `fits_phone_budget` de cada `config.json`). Se ofrecen tres backends: XNNPACK para CPU arm64 genérica (fp32, 2,55-2,61 GB), Qualcomm QNN HTP para Snapdragon 8 Elite SM8750 (híbrido, 0,70-0,75 GB) y MediaTek NeuroPilot para Dimensity 9300 MT6989 y Dimensity 9400 MT6991 (GPTQ 4 bits, ficheros en 4 chunks). Los ficheros XNNPACK y Vulkan funcionan en cualquier runtime ExecuTorch 1.5.1; los de NPU requieren el runner específico de cada plataforma.

## Capacidades

- Generación de texto autoregresiva en dispositivo, sin conexión a red.
- Razonamiento en modo thinking mediante etiquetas think (heredado de Qwen3).
- Ejecución en CPU arm64 (XNNPACK), GPU Vulkan y NPU Qualcomm/MediaTek.
- Contexto configurable por fichero: 2k, 4k, 8k, 16k o 32k tokens según backend y dispositivo.
- Integración con la app Android openweights para inferencia on-device.
- Capacidades multilingües: no detalladas en esta model card; dependen del modelo base Qwen3-0.6B.
- Tool calling, function calling y comportamiento agente: no documentados en esta exportación.

## Casos de uso

- Asistentes de texto offline en Android: el fichero XNNPACK de 2k (2,55 GB) permite generar texto sin conexión en cualquier dispositivo arm64, útil para apps de notas o dictado.
- Autocompletado y resumen local en el movil: con ventanas de 4k u 8k en CPU se pueden procesar correos o mensajes largos sin enviar datos a la nube.
- Prototipado de apps LLM on-device: la app openweights sirve como referencia para integrar ExecuTorch en un proyecto Android propio.
- Inferencia acelerada en Snapdragon 8 Elite: los ficheros QNN de 0,70-0,75 GB permiten ejecutar el modelo en la NPU HTP con menor consumo que en CPU.
- Despliegue en Dimensity 9300/9400: los ficheros NeuroPilot GPTQ de 4 bits (0,32-0,86 GB por ventana) habilitan el modelo en NPU MediaTek con huella de memoria reducida.
- Evaluación de pipelines de cuantizacion on-device: útil para investigadores que comparan fp32 (XNNPACK) frente a cuantizacion hibrida (QNN) y GPTQ 4 bits (MediaTek) en el mismo modelo.
- Chatbot embebido en apps de campo: escenarios sin conectividad (logística, campo, zonas rurales) donde un LLM de 0,6B con contexto de 2k-4k cubre consultas cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta un smoke test cualitativo: los cinco ficheros XNNPACK generan "Paris" como respuesta de prueba. Los ficheros QNN y MediaTek solo han sido verificados estructuralmente ("structure checked"), sin runtime NPU en el host de exportación.

## Requisitos de hardware

- VRAM/RAM para XNNPACK (CPU): 2,55-2,61 GB de fichero más el KV cache de la ventana elegida; la model card estima el presupuesto contra 5 GB.
- VRAM/RAM para QNN (Snapdragon 8 Elite SM8750): 0,70-0,75 GB de fichero; requiere NPU HTP y runtime ExecuTorch con backend QNN.
- VRAM/RAM para MediaTek MT6989 (Dimensity 9300): 0,32-0,36 GB por ventana (4 chunks de 0,06-0,14 GB); requiere NeuroPilot.
- VRAM/RAM para MediaTek MT6991 (Dimensity 9400): 0,72-0,86 GB por ventana (4 chunks de 0,14-0,30 GB); requiere NeuroPilot.
- GPU de escritorio: no aplica; el target es arm64 Android. Los ficheros Vulkan no se detallan en la tabla de la model card.
- Cabe en consumer GPU: no es el objetivo; el despliegue es en movil.
- Opciones de despliegue: runtime ExecuTorch 1.5.1 (XNNPACK y Vulkan), runner QNN para SM8750, runner NeuroPilot para MT6989/MT6991, app Android openweights.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Target |
|---|---|---|---|---|---|
| Qwen3-0.6B-ExecuTorch (esta ficha) | 0,6B | 2k-32k según fichero | ExecuTorch .pte | Apache 2.0 | Android CPU/GPU/NPU |
| Qwen/Qwen3-0.6B (base) | 0,6B | 32.768 tokens (nativo) | safetensors | Apache 2.0 | Servidor/GPU |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens | safetensors, GGUF | Apache 2.0 | Servidor/edge |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | safetensors, GGUF | Llama 3.2 Community | Servidor/edge |

La comparativa directa en formato ExecuTorch es limitada: esta exportación es específica para Android y no compite en benchmarks con los modelos base, sino en portabilidad. Frente a GGUF/llama.cpp, ofrece aceleración NPU nativa en Qualcomm y MediaTek a cambio de ventanas de contexto fijas y menor flexibilidad de cuantización en tiempo de carga.

## Limitaciones y advertencias

- Ventana de contexto fija por fichero: no se puede ampliar en tiempo de ejecución; hay que elegir el `.pte` adecuado antes de cargar.
- Reserva completa del KV cache al cargar: un fichero de 32k puede agotar la memoria de dispositivos con menos de 5 GB disponibles.
- Los ficheros NPU (QNN y MediaTek) solo han pasado verificación estructural, no ejecución real en dispositivo; el comportamiento en producción no está validado por el autor.
- Dependencia de runtimes específicos: QNN para SM8750 y NeuroPilot para MT6989/MT6991; no son portables a otros SoCs.
- Modelo de 0,6B: capacidad de razonamiento y conocimiento limitados frente a modelos de 7B o superiores; riesgo alto de alucinación en dominios especializados.
- Idiomas soportados no declarados en esta exportación; verificar el comportamiento multilingüe contra el modelo base.
- Sesgos: no documentados en esta model card; hereda los del modelo base Qwen3.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de los runtimes NPU (QNN, NeuroPilot) que pueden tener sus propias licencias.
- Repo de 33,8 GB: incluye todas las variantes y ventanas; descargar solo los ficheros necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/Qwen3-0.6B-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- App openweights: https://github.com/alpharomercoma/openweights
