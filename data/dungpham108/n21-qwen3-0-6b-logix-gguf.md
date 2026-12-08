# dungpham108/n21-qwen3-0.6b-logix-GGUF

## Resumen

n21-qwen3-0.6b-logix-GGUF es una exportación en formato GGUF del modelo Qwen/Qwen3-0.6B tras un ajuste fino supervisado con LoRA (SFT) sobre un contrato de tool-calling sintético denominado LogiX. Lo publica el usuario dungpham108 dentro de lo que la model card identifica como "LAB 21", un experimento de ajuste de un modelo pequeño de la familia Qwen3 para tareas de llamada a herramientas. El adaptador LoRA se ha fusionado en los pesos base (W + α/r·BA) y el resultado se ha convertido con llama.cpp b12977, generando cuantizaciones f16, Q8_0 y Q4_K_M.

El modelo base Qwen3-0.6B es un transformer denso de 596.049.920 parámetros desarrollado por Alibaba Qwen, con licencia Apache 2.0. Esta variante hereda esa arquitectura y tamaño, y añade un comportamiento especializado en la emisión de llamadas a funciones siguiendo el contrato LogiX, un formato ficticio definido por el autor. La plantilla de chat queda almacenada dentro del propio GGUF, por lo que se sirve con `llama-server --jinja`.

Su relevancia es acotada pero concreta: demuestra un flujo completo de ajuste LoRA, fusión y cuantización para tool-calling en un modelo que cabe en cualquier GPU de consumo, con métricas de consistencia (pass^k) reportadas sobre 20 tareas de desarrollo. No es un modelo de propósito general ni compite en benchmarks abiertos; es un artefacto de experimentación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con plantilla de chat embebida) |

## Arquitectura y entrenamiento

La base es el transformer denso Qwen3-0.6B, sobre el que se aplicó un ajuste fino supervisado con LoRA. El adaptador resultante se fusionó en los pesos originales mediante la operación W + α/r·BA, de modo que el GGUF exportado contiene un modelo único sin dependencia de adaptadores externos. La conversión se realizó con `convert_hf_to_gguf.py` de llama.cpp b12977, pasando por f16 y generando después las cuantizaciones Q8_0 y Q4_K_M con `llama-quantize`.

Los datos de entrenamiento son íntegramente sintéticos y giran en torno al "contrato de tool-call LogiX" de una empresa ficticia (LogiX-VN). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO; la model card solo indica que se trata de SFT con LoRA. La innovación técnica principal es de proceso más que de arquitectura: la plantilla de chat se conserva dentro del GGUF para permitir servir el modelo con `--jinja` sin configuración adicional.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3-0.6B.
- Emisión de llamadas a herramientas siguiendo el contrato LogiX definido por el autor (tool calling / function calling).
- Ejecución de tareas de tool-call encadenadas evaluadas con la métrica pass^k sobre 20 tareas de desarrollo.
- Razonamiento de un solo paso orientado a seleccionar y rellenar argumentos de funciones.
- Capacidades multilingües: no disponibles de forma explícita; dependen del modelo base.
- No se documentan modos de pensamiento extendido, visión, audio ni otras capacidades especiales en la información disponible.

## Casos de uso

- Pruebas de integración de tool-calling: sirve para validar pipelines que esperan un contrato de funciones concreto (LogiX) antes de migrar a un modelo mayor, gracias a su tamaño reducido y a la plantilla embebida en el GGUF.
- Prototipado local de agentes: al caber en GPU de consumo y ejecutarse con llama.cpp, permite iterar sobre lógica de selección de herramientas sin coste de infraestructura cloud.
- Evaluación de flujos de ajuste LoRA: útil como referencia reproducible de fusión de adaptador, conversión a GGUF y cuantización con métricas pass^k reportadas por cuantización.
- Generación de llamadas a funciones en entornos con recursos limitados: despliegue en dispositivos edge o portátiles donde un modelo de 0,6B en Q4_K_M ocupa poco espacio en disco y memoria.
- Docencia y experimentación: ejemplo didáctico de cómo un SFT con datos sintéticos modifica el comportamiento de emisión de tool-calls de un modelo base pequeño.
- Servicio ligero con `llama-server --jinja`: exposición de un endpoint compatible con plantillas de chat para pruebas de humo de aplicaciones que consumen APIs conversacionales.

## Benchmarks y rendimiento

La model card reporta únicamente resultados de consistencia (pass^k, k = 3) sobre las mismas 20 tareas de desarrollo de tool-calls, comparando el modelo antes y después de la exportación:

| Variante | pass^k (k = 3) |
|---|---|
| HF (antes de exportar) | 1.00 |
| f16 | 1.00 |
| Q8_0 | 1.00 |
| Q4_K_M | 0.90 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1,2 GB para f16 (596M parámetros), aproximadamente 0,6-0,7 GB para Q8_0 y 0,4-0,5 GB para Q4_K_M, sin contar el espacio de contexto y el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin aprovechar su capacidad.
- Cabe holgadamente en GPU de consumo e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`, requerido para usar la plantilla embebida), Ollama y otros runtimes compatibles con GGUF. vLLM y TGI no se documentan para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| n21-qwen3-0.6b-logix-GGUF | 596M | no disponible | Tool-calling sintético (LogiX) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3-0.6B | 596M | no disponible | Propósito general | Apache 2.0 | HF (safetensors) |
| Adaptador n21-lora-qwen3-0.6b-logix | 596M (base + LoRA) | no disponible | Tool-calling sintético (LoRA sin fusionar) | Apache 2.0 | HF (adaptador) |

La comparación con modelos de otras familias del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente con datos sintéticos sobre una empresa ficticia (LogiX-VN); su comportamiento fuera de ese contrato de tool-call no está validado.
- Riesgo de alucinación en la selección de herramientas y en el rellenado de argumentos, especialmente con entradas fuera de la distribución de entrenamiento.
- La cuantización Q4_K_M degrada la consistencia reportada (pass^k 0,90 frente a 1,00 en f16 y Q8_0); para producción con requisitos estrictos conviene usar f16 o Q8_0.
- No se documentan sesgos conocidos, cobertura idiomática ni longitud de contexto efectiva; hay que asumir las limitaciones del modelo base Qwen3-0.6B.
- El tamaño de 0,6B limita el razonamiento multi-paso complejo y la generalización; no es adecuado como sustituto de modelos mayores en tareas abiertas.
- Requiere `llama-server --jinja` para aprovechar la plantilla de chat embebida; otros runtimes pueden necesitar configuración manual.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del ajuste ni sobre los datos sintéticos empleados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dungpham108/n21-qwen3-0.6b-logix-GGUF
- Adaptador LoRA: https://huggingface.co/dungpham108/n21-lora-qwen3-0.6b-logix
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- llama.cpp (conversión y cuantización, build b12977): https://github.com/ggml-org/llama.cpp
