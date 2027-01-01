# hanzoai/zen7-coder-35b-a3b-loop-lora

## Resumen
`hanzoai/zen7-coder-35b-a3b-loop-lora` es un paquete de adaptadores LoRA y de recurrencia para el modelo Zen 7 Coder 35B-A3B, una variante de tipo transformer con bucles (looped transformer) orientada a generacion de codigo y razonamiento agentico. Lo publica Hanzo AI, Inc. (San Francisco) como edicion empresarial derivada del repositorio canonico `zenlm/zen7-coder-35b-a3b-loop-lora`, pensada para Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El repositorio no contiene los pesos base: solo incluye `adapters.safetensors` (20.076.542 bytes, adaptador LoRA) y `loop_adapter_mlx.safetensors` (24.515.568 bytes, adaptador de recurrencia), que suman 44.592.110 bytes. La libreria declarada es MLX y el pipeline es `text-generation`. Por el identificador `35b-a3b` puede inferirse una arquitectura de mezcla de expertos con 35B de parametros totales y 3B activos, aunque esa cifra no se explicita en la model card.

Su relevancia practica es limitada fuera del ecosistema MLX de Apple Silicon: se trata de una distribucion de adaptadores que requiere resolver exactamente el modelo padre `zenlm/zen7-35b-a3b-mlx-3bit` en la revision `0616102dbedf4746b6f5174344029de1a59f9a6e` para ser util. No incluye benchmarks independientes del modelo combinado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con adaptadores LoRA y de recurrencia (paquete de adaptadores, no pesos completos) |
| Parametros totales | 35B segun la nomenclatura del identificador (no confirmado en la model card) |
| Parametros activos | 3B segun la nomenclatura del identificador (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo padre referenciado es MLX 3-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (atribucion MIT para el adaptador de recurrencia) |
| Formato de pesos | safetensors (adaptadores para MLX) |

## Arquitectura y entrenamiento
El paquete aplica dos componentes sobre el modelo base: un adaptador LoRA (`adapters.safetensors`) y un adaptador de recurrencia para MLX (`loop_adapter_mlx.safetensors`). La model card atribuye este ultimo, junto con su configuracion `loop_adapter_mlx.json`, a `sliderforthewin/Looped-Zen 7 35B-A3B` bajo licencia MIT. La arquitectura subyacente se etiqueta como `looped-transformer`, es decir, un transformer que reutiliza bloques en varias iteraciones de calculo, aunque no se documenta el numero de bucles ni el mecanismo concreto de parada.

La procedencia declarada incluye el modelo fundacional Zen 7 35B-A3B en el commit `c93e56b88723044caa5fb44d752795e41f7a0cc8` y el conjunto de datos, configuraciones y runner `hanzoai/zen-agentic-dataset` en el commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La verificacion de digestos se remite a un archivo `SHA256SUMS`; la certificacion de formato emparejado figura como no verificada.

## Capacidades
- Generacion de texto en el pipeline `text-generation`, orientada por el nombre del modelo a codigo y tareas de desarrollo.
- Razonamiento agentico segun la model card, que referencia un dataset agentico para el ajuste.
- Adaptador de recurrencia que amplia la capacidad de computo iterativo del transformer base.
- Integracion prevista con la plataforma Hanzo (`hanzo-engine`, `api.hanzo.ai`, Hanzo Cloud).
- Tool calling, function calling y capacidades multimodales: no disponibles en la documentacion.
- Soporte multilingue: no disponible.

## Casos de uso
- Asistencia de codigo en macOS con Apple Silicon: el paquete esta en formato MLX, por lo que su despliegue natural es local sobre chips Apple, cargando el modelo padre cuantizado en 3 bits y aplicando los adaptadores encima.
- Despliegue en Hanzo Cloud y `api.hanzo.ai`: la edicion esta disenada expresamente para su distribucion empresarial y agentica dentro de Hanzo, de modo que clientes de la plataforma pueden invocar el modelo sin gestionar los adaptadores.
- Investigacion sobre transformers con bucles: el adaptador de recurrencia permite experimentar con iteraciones extra de computo sobre un modelo MoE de 35B con 3B activos para medir el efecto en tareas de razonamiento y codigo.
- Ajuste incremental de bajo coste: al ser adaptadores LoRA de unos 20 MB, es una via practica para experimentar con estilos de codigo o convenciones de un equipo sin recomprar ni recuantizar los pesos base.
- Evaluacion comparativa de adaptadores: util como referencia para estudiar como varian las metricas al superponer un adaptador de recurrencia sobre una cuantizacion de 3 bits.
- Generacion de codigo en pipelines internos con modelos locales: apropiado si la organizacion ya opera MLX en equipos Apple y necesita un modelo de codigo sin salida a servicios externos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el paquete no incluye ningun benchmark independiente del modelo combinado, y que la certificacion de formato emparejado esta sin verificar.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. Con 35B de parametros totales y cuantizacion de 3 bits del modelo padre referenciado, el peso aproximado se situaria en torno a 13-16 GB, pero el propio autor no publica cifras.
- GPU recomendadas: no disponibles; el formato MLX implica ejecucion sobre Apple Silicon (Apple M-series) en lugar de CUDA.
- Ejecucion en GPU de consumo: plausible en equipos Apple con memoria unificada amplia (48 GB o mas), aunque sin validacion oficial.
- Opciones de despliegue: MLX y, previsiblemente, `mlx-lm`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI por el momento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Estado en la informacion disponible |
|---|---|---|---|---|---|
| `hanzoai/zen7-coder-35b-a3b-loop-lora` | 35B totales / 3B activos (segun identificador) | no disponible | Adaptadores safetensors para MLX | Apache-2.0 (recurrencia MIT) | Publicado, 0 descargas |
| `zenlm/zen7-coder-35b-a3b-loop-lora` | Mismo modelo canonico | no disponible | Adaptadores | no disponible | Repositorio padre |
| `zenlm/zen7-35b-a3b-mlx-3bit` | 35B / 3B activos | no disponible | MLX 3-bit | no disponible | Modelo padre referenciado, revision `0616102d...` |
| `sliderforthewin/Looped-Zen 7 35B-A3B` | No disponible | no disponible | no disponible | MIT | Origen del adaptador de recurrencia |

No se dispone de modelos comparables con datos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias
- El repositorio no contiene pesos base: sin el modelo padre exacto y su configuracion, los adaptadores no son utiles.
- Riesgo de incompatibilidad: la model card advierte de que una revision posterior del repositorio padre puede alojar pesos distintos; hay que fijar el commit `0616102dbedf4746b6f5174344029de1a59f9a6e`.
- Ausencia de benchmarks independientes y de certificacion de formato emparejado: el rendimiento real no esta validado.
- Licencia: el paquete se declara Apache-2.0, pero el repositorio carece de archivo `LICENSE` propio y el adaptador de recurrencia procede de un proyecto MIT con su propia atribucion; conviene revisar `NOTICE` antes de uso comercial.
- Sin datos de sesgos, alucinacion, idiomas ni contexto: no pueden evaluarse riesgos de produccion.
- La cuantizacion 3-bit del modelo padre puede degradar precision en razonamiento complejo, aunque no hay mediciones publicadas.
- Repositorio sin descargas ni likes y de creacion reciente, lo que reduce la evidencia de uso en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen7-coder-35b-a3b-loop-lora
- Modelo canonico: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora
- Modelo padre MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Dataset agentico: https://huggingface.co/datasets/hanzoai/zen-agentic-dataset
- Digestos: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora/raw/main/SHA256SUMS
- Aviso legal: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora/raw/main/NOTICE
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo
- Perfil de Antje Worring: https://www.linkedin.com/in/antje-worring/
- Perfil de Zach Kelling: https://www.linkedin.com/in/zeekay/
