# ANTRUhub/ANTRU-1.5B

## Resumen

ANTRU-1.5B es un ajuste fino (fine-tune) de tipo LoRA sobre Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario independiente ANTRUhub. El modelo se presenta como un asistente de programación de 1.500 millones de parámetros, entrenado localmente sobre un currículo personalizado de 302 ejemplos que cubren código, matemáticas, razonamiento, uso de herramientas e identidad conversacional. Su relevancia radica en ser un ejemplo de fine-tune casero sobre una base sólida (Qwen2.5-Coder), distribuido bajo licencia Apache-2.0 y con pesos en safetensors y GGUF.

La arquitectura subyacente es la de Qwen2.5-Coder-1.5B-Instruct: un transformer decoder-only con atención por ventanas deslizantes y RoPE, del que se heredan contexto extendido (hasta 128K tokens vía YaRN) y capacidades de generación de código. El autor declara un entrenamiento en una GPU de portátil (RTX 5000 Ada) y CPU i7-8550U, con LoRA de rango 16 y alpha 32, durante una única época.

Conviene tratar esta ficha con cautela: el volumen de entrenamiento (302 ejemplos, 1 época) es muy reducido para esperar mejoras sustanciales sobre el modelo base, y la model card no aporta benchmarks ni evaluación cuantitativa. El modelo es útil como referencia de fine-tune ligero y experimentación, no como alternativa de producción frente a modelos de código consolidados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128K tokens (mediante YaRN, según model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (~941 MB); safetensors en precisión original (no especificada) |
| Idiomas soportados | no disponible (se heredan los del modelo base, no declarados en la card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros con atención causal estándar, RoPE y soporte de contexto largo mediante YaRN. Sobre esa base se aplicó un ajuste LoRA con rango r=16, alpha=32 y dropout=0,05, entrenado durante una única época sobre 302 ejemplos curados manualmente. El currículo declarado incluye identidad y personalidad ("I am ANTRU..."), tareas de programación (algoritmos, depuración, explicaciones), matemáticas y razonamiento, uso de herramientas (read_file, execute_command, write_file) y patrones de diálogo multi-turno.

El entrenamiento se realizó en hardware de consumo (GPU RTX 5000 Ada de portátil y CPU i7-8550U), lo que condiciona tanto el volumen como la calidad del ajuste. No se documentan técnicas adicionales como RLHF, DPO, decodificación especulativa ni atención lineal; las innovaciones se limitan a la personalización de identidad y al formato de tool calling. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá del recuento de ejemplos.

## Capacidades

- Generación de texto y código: tareas de programación, algoritmos, depuración y explicación de código, heredadas de Qwen2.5-Coder.
- Razonamiento y matemáticas: resolución de problemas básicos, según el currículo de entrenamiento.
- Tool calling / function calling: el entrenamiento incluye herramientas read_file, execute_command y write_file, lo que sugiere soporte de llamadas a funciones en formato conversacional.
- Diálogo multi-turno: patrones de conversación multi-turno incluidos en el dataset.
- Identidad personalizada: responde con la persona "ANTRU".
- Capacidades multilingües: no declaradas explícitamente; dependen del modelo base.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistente de código en local: el modelo puede desplegarse en una GPU de consumo por su tamaño (1,5B) y cuantización Q4_K_M (~941 MB), adecuado para autocompletado y explicación de fragmentos en entornos sin conexión.
- Experimentación con fine-tunes LoRA: sirve como ejemplo reproducible de ajuste ligero sobre Qwen2.5-Coder para quienes quieran replicar el pipeline (r=16, alpha=32, 1 época).
- Pruebas de tool calling en prototipos: el entrenamiento con read_file, execute_command y write_file permite evaluar flujos de agente sencillos en entornos controlados.
- Chatbot de identidad personalizada: útil para demostrar cómo un LoRA puede imponer una persona concreta ("ANTRU") sin reentrenar la base.
- Docencia y divulgación: caso práctico de fine-tune casero en hardware de consumo para talleres sobre ajuste de modelos.
- Evaluación comparativa de bases: permite medir el impacto de un ajuste mínimo frente al Qwen2.5-Coder original en tareas de código y matemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M (~941 MB de pesos) cabe en GPUs con 2-4 GB de VRAM; en FP16 (≈3,1 GB de pesos) requiere alrededor de 4-6 GB según longitud de contexto.
- GPU recomendadas: RTX 3060/4060 (8 GB) o superiores para FP16 con contexto amplio; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más en cuantización Q4.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors en FP16; el autor menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ANTRU-1.5B | 1,54B | 128K (YaRN) | Apache-2.0 | Fine-tune LoRA de 302 ejemplos |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32K nativo (128K con YaRN) | Apache-2.0 | Base del anterior, con evaluación publicada |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16K | DeepSeek License | Alternativa de código de tamaño similar |
| StarCoder2-3B | 3B | 16K | BigCode OpenRAIL-M | Mayor tamaño, restricciones de uso |

## Limitaciones y advertencias

- Entrenamiento muy reducido (302 ejemplos, 1 época): el efecto sobre el modelo base es limitado y puede degradar capacidades previas por sobreajuste a la identidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente a Qwen2.5-Coder-1.5B-Instruct.
- Riesgo de alucinación: inherente a modelos de 1,5B, especialmente en matemáticas y razonamiento complejo.
- Idiomas no declarados: el soporte multilingüe depende del modelo base y no está verificado.
- Licencia Apache-2.0 permite uso comercial, pero el autor solicita no crear cuantizaciones ni re-subidas; esa petición no tiene fuerza legal bajo Apache-2.0.
- Contexto de 128K vía YaRN: no verificado empíricamente en este fine-tune.
- Sesgos: no documentados; se heredan los del corpus de Qwen2.5-Coder.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Perfil del autor: https://huggingface.co/ANTRUhub
