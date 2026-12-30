# jejeso/SmolLM2-135M-FI-Instruct-LoRA

## Resumen

SmolLM2-135M-FI-Instruct-LoRA es un adaptador LoRA para el modelo base SmolLM2-135M de HuggingFaceTB, ajustado para instrucciones en finés. Lo publica el usuario jejeso en Hugging Face y el adaptador se entrenó íntegramente en NumPy, sin PyTorch, sobre un conjunto de datos propio de 2.747 ejemplos (2.591 de entrenamiento y 156 de evaluación). La arquitectura subyacente es la de SmolLM2-135M, un transformer decoder-only de 135 millones de parámetros.

El adaptador añade 4.884.480 parámetros entrenables (el 3,63 % del modelo base) mediante LoRA con rango 16 y alpha 32, aplicado a las proyecciones q, k, v, o, gate, up y down. El contexto de entrenamiento es de 256 tokens y el formato conversacional es ChatML. La relevancia del proyecto es más metodológica que de rendimiento: demuestra un flujo completo de fine-tuning de instrucciones en NumPy puro, con pesos en `adapter_model.safetensors` en float32 y licencia Apache 2.0.

Al ser un modelo de 135M parámetros entrenado con menos de 3.000 ejemplos, sus capacidades conversacionales y de razonamiento son muy limitadas, como reconoce el propio autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2-135M) con adaptador LoRA |
| Parametros totales | 135M en el modelo base; 4.884.480 parametros entrenables en el adaptador (3,63 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens en entrenamiento; no se especifica la ventana de inferencia del modelo base |
| Tipos de cuantizacion | No disponible en la model card (los pesos del adaptador estan en float32) |
| Idiomas soportados | Finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, float32) y adapter_config.json |

Detalles adicionales del adaptador: rango LoRA 16, alpha 32, modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, biblioteca PEFT, pipeline text-generation. El repositorio incluye los ficheros del tokenizador y la plantilla ChatML, por lo que el adaptador funciona de forma autónoma junto al modelo base.

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M, un transformer decoder-only de 135 millones de parámetros. El ajuste se realizó con LoRA implementado en NumPy puro, sin PyTorch, con rango 16 y alpha 32 sobre las siete proyecciones lineales del bloque transformer. Se entrenó durante 1 época, 1.296 pasos de optimizador, con tasa de aprendizaje máxima 1.5e-3 y un calendario de warmup seguido de decaimiento coseno. La función de pérdida se calculó únicamente sobre los tokens de respuesta del asistente, incluido el token `<|im_end|>`, y la longitud de contexto de entrenamiento fue de 256 tokens.

Los datos provienen del conjunto `jejeso/suomi-instruct-2747`, con 2.747 ejemplos en finés divididos en 2.591 de entrenamiento y 156 de evaluación. No se menciona en la información disponible el uso de RLHF, DPO ni otras fases de alineación. La pérdida de evaluación final registrada es 1,8523. El autor publica además una versión fusionada del modelo (`jejeso/SmolLM2-135M-FI-Instruct`) utilizable directamente con Transformers sin PEFT.

## Capacidades

- Generación de texto conversacional en finés con formato ChatML.
- Respuesta a instrucciones sencillas, como preguntas de identidad o aritmética básica.
- Soporte de mensajes de sistema, usuario y asistente mediante la plantilla ChatML.
- Capacidad aritmética elemental limitada (el ejemplo de la model card muestra 17 + 25 = 42 correcto, pero otras respuestas son erróneas).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think), visión, audio ni otras modalidades.
- Multilingüismo: únicamente finés declarado.

## Casos de uso

- Experimentación educativa con fine-tuning en NumPy: el repositorio sirve como ejemplo reproducible de entrenamiento LoRA sin PyTorch, útil para quienes quieren entender el flujo completo de adaptadores PEFT desde cero.
- Prototipado de asistentes conversacionales en finés de baja latencia: el tamaño de 135M permite ejecutar el modelo en CPU y responder en milisegundos en entornos con recursos muy limitados, adecuado para demos y pruebas de concepto.
- Investigación sobre modelos pequeños en lenguas de menor recursos: permite estudiar cómo un ajuste LoRA de menos de 5M de parámetros afecta al comportamiento del modelo base en finés.
- Evaluación de pipelines PEFT y fusión de adaptadores: el script de `merge_and_unload` y la versión fusionada publicada permiten comparar el rendimiento del adaptador frente al modelo fusionado en tareas simples.
- Docencia y talleres de IA: el espacio de demo `jejeso/finnish-numpy-lm` ofrece una interfaz para mostrar el comportamiento de un modelo de 135M en finés con fines formativos.
- Generación de texto corto en dispositivos embebidos: con un contexto de 256 tokens y 135M de parámetros, puede emplearse para tareas de completado o respuesta muy acotada en entornos sin GPU.
- No es adecuado para atención al cliente en producción ni para tareas que requieran fiabilidad factual, dado que el propio autor advierte de repeticiones, respuestas incorrectas y rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida de evaluación (1,8523) y algunos ejemplos cualitativos de generación greedily, sin tablas comparativas con MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 135M parámetros, la inferencia en float32 ocupa aproximadamente 0,5 GB de pesos, y en float16 o cuantizaciones de 8/4 bits por debajo de 0,3 GB. Cabe holgadamente en CPU.
- GPU recomendadas: innecesarias para uso básico; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) ejecuta el modelo sin problemas. En GPU de centro de datos (A100, H100) el modelo está muy infrautilizado.
- Cabe en cualquier GPU consumer, incluidas GPUs integradas y tarjetas con pocos GB de VRAM, y también en CPU.
- Opciones de despliegue: Transformers + PEFT (flujo documentado por el autor), versión fusionada con Transformers, y previsiblemente llama.cpp u Ollama si se convierte a GGUF, aunque la model card no documenta esa ruta.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con 135M de parámetros y contexto de 256 tokens, la latencia esperada en CPU es de milisegundos por respuesta, pero no se ofrecen mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jejeso/SmolLM2-135M-FI-Instruct-LoRA | 135M base + 4,88M adaptador | 256 tokens (entrenamiento) | Finés | Apache 2.0 | Hugging Face, PEFT |
| HuggingFaceTB/SmolLM2-135M | 135M | No disponible en la ficha | Ingles principalmente | Apache 2.0 | Hugging Face, Transformers |
| jejeso/SmolLM2-135M-FI-Instruct | 135M (fusionado) | No disponible | Finés | Apache 2.0 | Hugging Face, Transformers |

No se dispone en la información proporcionada de comparativas de rendimiento frente a otros modelos ajustados al finés de tamaño similar. La principal diferencia frente al modelo base es la especialización en finés y el formato conversacional ChatML; frente a la versión fusionada, el adaptador requiere cargar PEFT y aplicar el adaptador en tiempo de carga.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy pequeño y estrecho: solo 2.591 ejemplos de entrenamiento.
- El modelo tiende a repetirse, responder de forma incorrecta y rechazar peticiones con facilidad, según reconoce el propio autor.
- Riesgo alto de alucinación: no conoce eventos actuales y no puede calcular ni programar de forma fiable fuera de los datos de entrenamiento.
- La longitud de contexto de entrenamiento es de 256 tokens, muy limitada para conversaciones multi-turno o documentos largos.
- Soporte exclusivo de finés; no se ha entrenado ni evaluado en otros idiomas.
- Uso comercial permitido por la licencia Apache 2.0, pero el autor advierte explícitamente de que no debe usarse para decisiones importantes.
- La model card incluye un aviso de que el modelo "no es una fuente fiable".
- El ejemplo de la model card sobre la capital de Finlandia muestra una respuesta incoherente, lo que evidencia la debilidad del conocimiento factual.
- Entrenamiento en NumPy puro: no se documentan detalles sobre el hardware, el tiempo de entrenamiento ni la reproducibilidad exacta de los hiperparámetros más allá de los listados.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/jejeso/SmolLM2-135M-FI-Instruct-LoRA
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Versión fusionada del modelo: https://huggingface.co/jejeso/SmolLM2-135M-FI-Instruct
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/jejeso/finnish-numpy-lm
