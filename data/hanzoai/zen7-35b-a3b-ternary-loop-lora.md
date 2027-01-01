# hanzoai/zen7-35b-a3b-ternary-loop-lora

## Resumen

`hanzoai/zen7-35b-a3b-ternary-loop-lora` es un paquete de adaptadores publicado por Hanzo AI como edición empresarial de los adaptadores canónicos de `zenlm/zen7-35b-a3b-ternary-loop-lora`, destinado a Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`. No incluye los pesos base: el repositorio contiene únicamente un adaptador LoRA (`adapters.safetensors`, 20.076.542 bytes) y un adaptador de recurrencia (`loop_adapter_mlx.safetensors`, 24.515.568 bytes), que suman 44.592.110 bytes. Está formateado para la librería MLX (Apple Silicon) y la tarea declarada es generación de texto.

El modelo del que deriva se identifica como Zen 7 35B-A3B en variante ternaria y con arquitectura de transformer con bucles (*looped-transformer*): según la nomenclatura, 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, lo que sugiere una arquitectura de mezcla de expertos (MoE). La model card no aporta datos propios de arquitectura, contexto, idiomas ni benchmarks para el paquete combinado; todo lo relativo al modelo base debe verificarse en el repositorio canónico antes de aplicar los adaptadores.

Su relevancia práctica es acotada pero específica: permite convertir un checkpoint de Zen 7 ya cuantizado en ternario y adaptado a bucles en un modelo afinado para cargas agénticas sobre MLX, sin redistribuir los pesos base y con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (recurrencia declarada en tags) sobre modelo base Zen 7 35B-A3B; adaptadores LoRA y de recurrencia |
| Parametros totales | 35B en el modelo base (inferido de la nomenclatura "35b"); este repositorio no incluye pesos base, solo 44.592.110 bytes de adaptadores |
| Parametros activos | ~3B en el modelo base (inferido de "a3b"); no disponible para el paquete de adaptadores |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base derivado de una conversión ternaria; no disponible detalle de esquemas soportados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptador LoRA); adaptador de recurrencia atribuido a `sliderforthewin/Looped-Zen 7 35B-A3B` bajo MIT |
| Formato de pesos | safetensors (MLX): `adapters.safetensors` y `loop_adapter_mlx.safetensors`; sin pesos base |

## Arquitectura y entrenamiento

La arquitectura declarada combina tres elementos: una cuantización ternaria del modelo base Zen 7 35B-A3B, una variante de transformer con bucles (la recurrencia se implementa mediante `loop_adapter_mlx.safetensors`, procedente de `sliderforthewin/Looped-Zen 7 35B-A3B` bajo MIT) y un adaptador LoRA entrenado sobre esa base. El modelo base se describe como un transformer de 35B parámetros totales con ~3B activos, lo que encaja con un patrón de mezcla de expertos con activación dispersa, aunque la model card no detalla número de expertos, configuración de capas recurrentes ni mecanismo de atención.

La procedencia declarada apunta a Zen 7 MLX 3-bit, revisión `0616102dbedf4746b6f5174344029de1a59f9a6e`, sobre la que se realizó una conversión ternaria separada para el entrenamiento (véase `ternary_manifest.json`). El ajuste LoRA emplea el dataset `hanzoai/zen-agentic-dataset` en su revisión `935aaa93a52055ee78cb96961c42dcf95a9a6533`, lo que sitúa el entrenamiento en un dominio agéntico. No se informa del número de tokens de entrenamiento, la composición del dataset, ni de si hubo RLHF, DPO u otros métodos de alineamiento. Tampoco se documenta el rango y los módulos objetivo del LoRA; esa información reside en `adapter_config.json` y `loop_adapter_mlx.json`.

## Capacidades

- Generación de texto en inglés y otros idiomas potenciales: la tarea declarada es `text-generation`, aunque no se especifican los idiomas soportados.
- Afinado orientado a uso agéntico por el dataset de entrenamiento (`hanzoai/zen-agentic-dataset`), lo que sugiere soporte de flujos multi-paso, aunque la model card no lo detalla.
- Recurrencia mediante adaptador de bucles: permite aplicar el módulo recurrente publicado por `sliderforthewin/Looped-Zen 7 35B-A3B` sobre el modelo base ternario.
- Ejecución en MLX: los tensores están preparados para el backend MLX de Apple, orientado a Apple Silicon.
- Capacidades de tool calling, function calling, visión, audio, modo de razonamiento o etiquetas think: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el paquete está formateado en MLX y el modelo base es un MoE de ~3B activos sobre 35B totales, lo que permite ejecutarlo en un Mac con memoria unificada suficiente, aplicando los adaptadores sobre el checkpoint base ternario.
- Despliegue dentro de Hanzo Cloud o `api.hanzo.ai`: la model card indica explícitamente que esta edición está derivada para esas plataformas, por lo que encaja en pipelines que ya consumen `hanzo-engine`.
- Flujos agénticos de varios pasos: el LoRA se entrenó sobre `hanzoai/zen-agentic-dataset`, así que es adecuado para tareas de orquestación y seguimiento de instrucciones encadenadas dentro de dicho dominio.
- Servicio de generación de texto autohospedado con requisitos de licencia permisiva: Apache-2.0 en el adaptador LoRA facilita su integración en productos comerciales, siempre que se verifiquen las condiciones del modelo base y del adaptador de recurrencia (MIT).
- Evaluación de variantes ternarias: sirve como punto de partida para comparar el impacto de la cuantización ternaria frente a versiones de mayor precisión en tareas agénticas.
- Extensión mediante ajuste adicional: al ser adaptadores LoRA independientes, se pueden combinar o sustituir sobre el mismo modelo base sin redistribuir los pesos completos.
- Aplicaciones en las que el coste de almacenamiento importe: los adaptadores pesan 44,6 MB, una fracción mínima de un checkpoint de 35B, lo que abarata el versionado y la distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica que el paquete no incluye ningún benchmark independiente para el modelo combinado y que la certificación de formato emparejado queda sin verificar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Un MoE de 35B totales y ~3B activos en cuantización ternaria requiere memoria principalmente para los pesos totales; con 3 bits por peso el orden de magnitud sería de decenas de GB, pero no hay cifra oficial.
- GPU recomendadas: no disponibles. El formato es MLX, orientado a Apple Silicon (memoria unificada), no a CUDA.
- Cabe en GPU de consumo: previsiblemente en equipos Apple silicon con memoria unificada amplia; no hay confirmación oficial.
- Opciones de despliegue: MLX (librería declarada); vLLM, llama.cpp, Ollama y TGI no están documentados para este paquete.
- Latencia y throughput: no disponibles.
- Requisito previo imprescindible: resolver el checkpoint base `zenlm/zen7-35b-a3b-ternary-loop-lora` (revisión `0616102dbedf4746b6f5174344029de1a59f9a6e`) y verificar su configuración antes de cargar los adaptadores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hanzoai/zen7-35b-a3b-ternary-loop-lora` | Adaptadores sobre base 35B-A3B (~3B activos) | No disponible | Sin benchmarks publicados | Apache-2.0 (LoRA) y MIT (recurrencia) | Hugging Face, MLX, 0 descargas, 0 likes |
| `zenlm/zen7-35b-a3b-ternary-loop-lora` | Mismo base y adaptadores canónicos | No disponible | Sin benchmarks en la información disponible | No disponible en la información proporcionada | Hugging Face (master) |
| `zenlm/zen7-35b-a3b-mlx-3bit` | Base 35B-A3B en MLX a 3 bits | No disponible | No disponible | No disponible | Hugging Face |
| `sliderforthewin/Looped-Zen 7 35B-A3B` | Adaptador recurrente sobre el mismo base | No disponible | No disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene pesos base: cargar los adaptadores sin el checkpoint `zenlm/zen7-35b-a3b-ternary-loop-lora` en la revisión declarada produce errores o resultados inconsistentes.
- La propia model card advierte de que una revisión posterior del repositorio base puede contener pesos distintos; hay que fijar la revisión `0616102dbedf4746b6f5174344029de1a59f9a6e`.
- No existe benchmark independiente ni certificación de formato emparejado; el rendimiento del modelo combinado no está verificado.
- Sin datos sobre sesgos, idiomas, alucinación ni comportamiento en contexto largo.
- La licencia del adaptador LoRA es Apache-2.0, pero el repositorio no tiene archivo LICENSE independiente; el adaptador de recurrencia está atribuido a `sliderforthewin/Looped-Zen 7 35B-A3B` bajo MIT, por lo que conviene revisar NOTICE antes de uso comercial.
- El repositorio registra 0 descargas, 0 likes y un tamaño de 0,0 GB: no hay evidencia pública de validación por terceros.
- La cuantización ternaria implica una pérdida de precisión frente a versiones de mayor número de bits; no hay datos que cuantifiquen esa degradación.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen7-35b-a3b-ternary-loop-lora
- Modelo base canónico: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora
- Base MLX 3-bit referenciada: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Dataset de entrenamiento: `hanzoai/zen-agentic-dataset` (revisión `935aaa93a52055ee78cb96961c42dcf95a9a6533`)
- Adaptador recurrente original: `sliderforthewin/Looped-Zen 7 35B-A3B` (MIT)
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
