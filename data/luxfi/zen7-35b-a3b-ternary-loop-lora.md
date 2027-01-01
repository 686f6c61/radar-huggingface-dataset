# luxfi/zen7-35b-a3b-ternary-loop-lora

## Resumen

`luxfi/zen7-35b-a3b-ternary-loop-lora` es un paquete de adaptadores LoRA y de recurrencia publicado por Lux Network sobre el modelo base `zenlm/zen7-35b-a3b-ternary-loop-lora` (Zen 7 Ternary 35B-A3B). No contiene pesos completos: el repositorio pesa 0,0 GB y los dos ficheros safetensors suman 44 592 110 bytes (20 076 542 bytes de LoRA y 24 515 568 bytes de adaptador de recurrencia). La librería declarada es MLX, por lo que el destino natural es la inferencia en Apple Silicon.

El paquete se plantea como "Lux Network Edition", distribuido derivado del checkpoint canónico de Zen LM para nodos L0/L1 de Lux Network, con atestación post-cuántica e inferencia verificable on-chain. El modelo subyacente combina varias ideas poco convencionales: cuantización ternaria (3-bit), arquitectura de transformer con bucles (looped-transformer, de ahí el nombre "loop") y una mezcla de expertos de 35B parámetros totales con 3B activos (A3B).

Su relevancia práctica es limitada pero concreta: es un caso de estudio de adaptación sobre pesos ternarios en MLX y de recurrencia aplicada mediante adaptadores, con licencia Apache-2.0. Cualquier evaluación seria debe resolver primero el checkpoint padre exacto, porque la propia model card advierte de que otra revisión del repositorio base puede contener pesos distintos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped-transformer) y mezcla de expertos; pesos ternarios; sobre la librería MLX |
| Parametros totales | 35B (según la denominación 35B-A3B del modelo base; el repositorio solo contiene adaptadores) |
| Parametros activos | 3B (según la denominación A3B; dato derivado del nombre, no verificado en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (3-bit); el modelo base declarado referencia Zen 7 MLX 3-bit, revisión `0616102dbedf4746b6f5174344029de1a59f9a6e` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador LoRA); el adaptador de recurrencia se atribuye a `sliderforthewin/Looped-Zen 7 35B-A3B` bajo licencia MIT |
| Formato de pesos | safetensors (`adapters.safetensors`, `loop_adapter_mlx.safetensors`) |

## Arquitectura y entrenamiento

El modelo base, Zen 7 35B-A3B, es un transformer con bucles que repite profundidad efectiva mediante iteraciones de un bloque recurrente en lugar de apilar más capas. Según los tags del repositorio, se trata de un modelo ternario (3-bit) y de mezcla de expertos con 35B parámetros totales y 3B activos, en la línea de DeepSeek V3/R1 en cuanto a estructura MoE. La parte recurrente se aplica mediante un adaptador separado (`loop_adapter_mlx.safetensors`), lo que sugiere que el entrenamiento añadió iteraciones de bucle sobre un checkpoint ya entrenado y cuantizado.

El entrenamiento declarado se apoyó en `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`), un dataset orientado a flujos agénticos. El modelo fundacional de referencia es Zen 7 35B-A3B, commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`. No se documentan el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. Tampoco hay datos sobre decodificación especulativa ni sobre mecanismos de atención lineal, más allá de la propia recurrencia. La instrucción de la ficha es aplicar los adaptadores sobre una conversión ternaria concreta del checkpoint Zen 7 MLX 3-bit; si la revisión del padre no coincide, el resultado es indefinido.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Herencia de las capacidades del modelo base Zen 7 35B-A3B; no hay evaluación independiente de las capacidades combinadas.
- Dataset de entrenamiento orientado a agentes (`hanzoai/zen-agentic-dataset`), lo que sugiere refuerzo de funciones de razonamiento agéntico, aunque la model card no lo certifica.
- Inferencia verificable y atestación post-cuántica declaradas a nivel de despliegue en Lux Network.
- Soporte de tool calling / function calling: no disponible como capacidad declarada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento o visión/audio: no disponible.

## Casos de uso

- Evaluación de técnicas de recurrencia en pesos ternarios: el par `adapters.safetensors` + `loop_adapter_mlx.safetensors` permite medir el efecto de los bucles sobre un mismo checkpoint 3-bit sin reentrenar desde cero.
- Investigación sobre cuantización extrema (3-bit ternaria) en Apple Silicon con MLX: reproduce el pipeline de conversión de Zen 7 MLX 3-bit y compara fidelidad antes y después de los adaptadores.
- Despliegue en nodos L0/L1 de Lux Network: el package incluye el flujo de atestación post-cuántica y verificación on-chain declarado por el publicador.
- Experiments de LoRA sobre MoE con 3B activos: al mantener el presupuesto de cómputo activo bajo, permite iterar adaptadores en una sola GPU de consumo o en un Mac con memoria unificada grande.
- Prototipado de agentes con datasets agénticos: usar el dataset `hanzoai/zen-agentic-dataset` para ajustar nuevos adaptadores y comparar contra el base sin tocar los pesos ternarios originales.
- Auditoría de cadenas de procedencia: los digests `SHA256SUMS`, `ternary_manifest.json` y las referencias de commit permiten reproducir exactamente el linaje del checkpoint en entornos de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card declara explícitamente que el package "incluye ningún benchmark independiente para el modelo combinado" y marca la certificación de formato emparejado como no verificada.

## Requisitos de hardware

- El repositorio no contiene pesos completos: sin el checkpoint base `zenlm/zen7-35b-a3b-ternary-loop-lora` (y su conversión ternaria de referencia) los adaptadores no son ejecutables.
- VRAM estimada para el modelo completo: no disponible en la información proporcionada; con 35B parámetros en 3-bit el orden de magnitud se sitúa en el rango de decenas de GB, pero no está confirmado.
- GPU recomendadas: no disponible. La librería declarada es MLX, orientada a Apple Silicon (M-series), no a CUDA.
- Cabe en GPU de consumo: no confirmado. La ruta esperada es un Mac con memoria unificada, no una RTX.
- Opciones de despliegue: MLX (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `luxfi/zen7-35b-a3b-ternary-loop-lora` | 35B totales / 3B activos | no disponible | Ternaria 3-bit + LoRA | Apache-2.0 (adaptador); MIT atribuido al adaptador de recurrencia | Hugging Face, 0 descargas |
| `zenlm/zen7-35b-a3b-ternary-loop-lora` | 35B totales / 3B activos | no disponible | Ternaria 3-bit + LoRA | no disponible en esta búsqueda | Hugging Face (modelo canónico) |
| `zenlm/zen7-35b-a3b-mlx-3bit` | 35B totales / 3B activos | no disponible | 3-bit MLX | no disponible en esta búsqueda | Hugging Face (base de la conversión ternaria) |
| `sliderforthewin/Looped-Zen 7 35B-A3B` | 35B totales / 3B activos | no disponible | no disponible | MIT | Hugging Face (origen del adaptador de recurrencia) |

No hay datos de rendimiento comparados entre estas variantes en la información disponible.

## Limitaciones y advertencias

- El repositorio no incluye los pesos base: los archivos `adapters.safetensors` y `loop_adapter_mlx.safetensors` solo tienen sentido sobre el checkpoint ternario exacto al que apuntan.
- Riesgo de incompatibilidad por revisión: la model card avisa de que una revisión posterior del mismo repositorio base puede contener pesos diferentes; hay que resolver el commit `0616102dbedf4746b6f5174344029de1a59f9a6e` antes de aplicar los adaptadores.
- Certificación de formato emparejado no verificada.
- No existe ningún benchmark independiente del modelo combinado, por lo que no hay evidencia publicada de su calidad.
- La licencia Apache-2.0 figura como lista del adaptador, pero el repositorio carece de fichero LICENSE propio; el adaptador de recurrencia proviene de un proyecto con licencia MIT, lo que introduce una mezcla de licencias a revisar antes de uso comercial.
- Sesgos, idiomas soportados, longitud de contexto y riesgo de alucinación: no disponibles; se heredan del modelo base sin documentar.
- Repositorio recién publicado (creado el 2027-01-01, 0 descargas, 0 likes): no hay validación de la comunidad ni soporte conocido.
- Restricciones de despliegue: dependencia directa de MLX (Apple Silicon); no hay ruta CUDA documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luxfi/zen7-35b-a3b-ternary-loop-lora
- Modelo base canónico: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora
- Checkpoint de referencia (Zen 7 MLX 3-bit): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Dataset de entrenamiento: `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`)
- Origen del adaptador de recurrencia: https://huggingface.co/sliderforthewin/Looped-Zen 7 35B-A3B
- Digests de ficheros: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora/raw/main/SHA256SUMS
- Aviso de licencias: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora/raw/main/NOTICE
- Lux Network: https://lux.network
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
