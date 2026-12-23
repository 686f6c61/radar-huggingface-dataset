# loom-draft/Qwen-Qwen2.5-3B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-3B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen2.5-3B-Instruct-GGUF`, concretamente la variante `qwen2.5-3b-instruct-q4_k_m.gguf`. No es un modelo nuevo ni un ajuste fino: es una conversión del artefacto GGUF de Qwen2.5-3B-Instruct a un formato ejecutable por el runtime Loom de ROCm/hrx-system, orientado a GPUs AMD (en concreto Strix Halo). Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` en un commit concreto (`85a695125d`), sin intervención de un LLM en el proceso.

Su relevancia es de infraestructura más que de modelado: permite servir el modelo base de 3B parámetros con una API compatible con OpenAI (`/v1/chat/completions`) sobre el runtime Loom, con mediciones comparativas frente a llama.cpp ROCm en Strix Halo. El modelo subyacente es un transformer denso de 3B parámetros con ventana de contexto de 32.768 tokens, licencia MIT y capacidades de instrucción heredadas de Qwen2.5-3B-Instruct.

Hay que tener en cuenta que el paquete se publica como runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, y las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia. El repositorio ocupa 0,0 GB y no incluye los pesos en el árbol visible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-3B-Instruct; detalles finos no disponibles en la información proporcionada) |
| Parametros totales | 3B (según el nombre del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen empaquetado como programa Loom (`.loom` + `model.json`); no se publican safetensors |
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API expuesta | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El artefacto no define una arquitectura propia: es un empaquetado del checkpoint `Qwen/Qwen2.5-3B-Instruct-GGUF` (variante Q4_K_M) para el runtime Loom. La arquitectura efectiva es la del modelo base Qwen2.5-3B-Instruct, un transformer denso de 3B parámetros con decodificación autoregresiva y ventana de contexto de 32.768 tokens. La información proporcionada no incluye detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esos datos deben consultarse en la ficha original de Qwen.

La innovación técnica relevante está en el runtime, no en el modelo: `loom-port` genera kernels y programas Loom a partir del GGUF, y el servidor `loom-serve` expone una API compatible con OpenAI. El paquete se construye contra ROCm/hrx-system en el commit `cffb8e5e85` con backports propios. Las mediciones publicadas usan dos ajustes de ejecución: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (compromiso previo del pool de memoria en lugar de crecimiento elástico). No hay decodificación especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredada de Qwen2.5-3B-Instruct.
- Razonamiento y matemáticas básicas propias de un modelo de 3B en Q4_K_M.
- Generación de código y tareas de programación de complejidad media.
- API compatible con OpenAI (`/v1/chat/completions`) con nombre de modelo `Qwen/Qwen2.5-3B-Instruct`.
- Ventana de contexto de 32.768 tokens por petición, con hasta 4.096 tokens de salida.
- Concurrencia limitada a 1 petición simultánea en el preset publicado.
- Tool calling: no determinado en la model card.
- Modo de razonamiento o etiquetas think: no aplicable en este paquete.
- Decodificación especulativa: no aplicable.
- Entrada de imagen o audio: no aplicable.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de chat local en GPU AMD Strix Halo: el paquete expone un endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions`, lo que permite integrarlo en clientes existentes sin adaptar el código de cliente.
- Procesamiento de documentos de hasta 32k tokens: la ventana de contexto de 32.768 tokens y el throughput de prefill medido (4.377 tok/s con 1k de documento, 1.584 tok/s con 32k) lo hacen adecuado para resumir o extraer información de documentos largos en una única pasada.
- Prototipado de aplicaciones sobre ROCm: sirve para validar el runtime Loom y comparar su rendimiento frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones, útil en evaluación de infraestructura de inferencia.
- Generación de código asistida en entornos de desarrollo locales: un modelo de 3B en Q4_K_M ocupa poca memoria y puede ejecutarse en la misma máquina que el IDE para autocompletado y explicación de fragmentos.
- Clasificación y extracción de información por lotes: con 96,4 tok/s de decodificación en prompt corto, es viable procesar lotes moderados de peticiones cortas en un único stream.
- Educación y experimentación: el paquete permite estudiar cómo se genera un programa Loom a partir de un GGUF y cómo se sirve con `loom-serve`, sin necesidad de un LLM en el bucle de conversión.
- Evaluación comparativa de backends de inferencia: los datos publicados (Loom frente a llama.cpp ROCm y Vulkan) sirven como referencia reproducible para decidir el motor de inferencia en Strix Halo.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, el mismo runner y las mismas peticiones. Valores: mediana de 6 sesiones (3 muestras para decode_32k y prefill_8k, 4 para decode_2k, 1 para el resto). Margen frente al mejor llama.cpp (ROCm o Vulkan) calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %. Un margen dentro de ±3 % se considera empate.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificación, prompt corto | 96,4 | +4 % |
| Decodificación, contexto de 2k | 91,7 | +4 % |
| Decodificación, contexto de 32k | 48,6 | -19 % |
| Prefill, documento de 1k | 4.377,4 | +54 % |
| Prefill, documento de 2k | 3.901,0 | +41 % |
| Prefill, documento de 8k | 3.163,9 | +30 % |
| Prefill, documento de 16k | 2.384,6 | +17 % |
| Prefill, documento de 32k | 1.584,0 | +3 % |
| 4 streams, decodificación agregada | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia", por lo que no hay validación publicada de que la salida coincida token a token con la referencia de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el GGUF de origen es Q4_K_M de un modelo de 3B parámetros, lo que en la práctica sitúa el peso en torno a 2 GB, más la caché KV para 32.768 tokens.
- GPU objetivo declarada: AMD Strix Halo (DevLab Dispatch, runner X2-LA03-S03-D02, límite de 85 W).
- GPU recomendadas: no se especifican otras; el paquete está construido contra ROCm/hrx-system y el dispositivo se selecciona con `--device=amdgpu://`.
- Cabe en GPU de consumo: no disponible en la información proporcionada; el formato Loom está orientado a AMD y no se documenta compatibilidad con GPU NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch huggingface:loom-draft/Qwen-Qwen2.5-3B-Instruct-loom:chat --output=Qwen2.5-3B-Instruct`, y Lemonade (`lemonade pull loom-draft/Qwen-Qwen2.5-3B-Instruct-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete todavía; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: ver la tabla de benchmarks (96,4 tok/s de decodificación en prompt corto; 4.377,4 tok/s de prefill con 1k de documento; 48,6 tok/s de decodificación con 32k de contexto).
- Ajustes de ejecución recomendados por el autor: `completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/Qwen-Qwen2.5-3B-Instruct-loom | 3B (Q4_K_M) | 32.768 | 96,4 tok/s decodificación corta en Strix Halo; prefill 4.377 tok/s a 1k | MIT | Paquete Loom en HF; runtime en borrador |
| Qwen/Qwen2.5-3B-Instruct-GGUF | 3B (varias cuantizaciones) | 32.768 | Referencia de llama.cpp ROCm en las mismas pruebas | MIT | GGUF en HF, ampliamente soportado |
| Qwen2.5-3B-Instruct (formato original) | 3B | 32.768 | no disponible en la información proporcionada | MIT | Pesos en HF con safetensors |

La comparación de rendimiento frente a llama.cpp corresponde al mismo modelo subyacente: Loom gana en prefill (+54 % a 1k, +3 % a 32k) y empata en decodificación corta (+4 %), pero pierde un 19 % en decodificación con 32k de contexto. No hay datos de modelos comparables de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", de modo que no hay validación publicada de equivalencia numérica con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición simultánea en el preset publicado, lo que restringe el uso en producción con múltiples usuarios.
- Decodificación con contexto largo degradada: 48,6 tok/s a 32k frente a la referencia de llama.cpp, un 19 % por debajo.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en vuelo en la GPU; en entornos con CPU compartida puede ser contraproducente.
- Modelo de 3B parámetros: mayor riesgo de alucinación y menor fiabilidad en razonamiento complejo y matemáticas que modelos de mayor tamaño.
- Tool calling y muestreo figuran como "no determinado" en la model card; no deben asumirse en producción sin verificación previa.
- Sesgos: no disponible en la información proporcionada; deben consultarse los del modelo base Qwen2.5-3B-Instruct.
- Licencia MIT: permisiva para uso comercial, pero el paquete depende de componentes del ecosistema Loom (hrx-loom, loom-port) cuyas condiciones deben revisarse por separado.
- Compatibilidad de hardware restringida a AMD ROCm/Strix Halo según la documentación del paquete; no se documenta soporte para NVIDIA u otras plataformas.
- El repositorio ocupa 0,0 GB, por lo que los pesos no están en el árbol visible y la descarga depende de `loom-fetch` o Lemonade.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50629353213
