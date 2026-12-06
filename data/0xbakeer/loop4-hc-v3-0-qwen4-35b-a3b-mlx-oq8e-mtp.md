# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-MLX-oQ8e-mtp

## Resumen

Loop4-HC v3.0 (bundle MLX oQ8e-mtp) es un paquete distribuido por el usuario 0xBakeer que combina los pesos cuantizados del modelo Qwen4-35B-A3B (en su variante oficial para Apple Silicon de mlx-community) con un sidecar denominado Loop4-HC v3.0, que implementa una recurrencia de profundidad sobre la red base. El modelo subyacente es un transformer MoE de Qwen con 56.823.261.843 parametros totales en safetensors y una ventana de contexto no declarada en la informacion disponible. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base.

La innovacion del paquete no esta en los pesos base (que se preservan bit a bit) sino en el sidecar Loop4-HC: 76 tensores de puente Depth-AttnRes (34,82 MB en BF16 o 69,64 MB en FP32) que se ejecutan en FP32 sobre Metal y permiten aplicar pasadas recurrentes adicionales (T=1, T=2 o T=3) sobre el modelo. El autor reporta paridad exacta (diferencia maxima de logits de 0.000000) frente a mlx-lm estandar con compuertas inicializadas a cero, y una diferencia maxima de 1,19e-06 en FP32 frente a la referencia en PyTorch.

Es relevante ahora porque propone un mecanismo de "test-time compute" mediante recurrencia de profundidad sin reentrenar el modelo base, empaquetado como bundle listo para ejecutar en Apple Silicon con un runner propio (loop4hc-mlx). La licencia es Apache-2.0 tanto para los pesos como para el codigo del runner.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (model_type: qwen4_moe, Qwen4MoeForConditionalGeneration) con sidecar de recurrencia de profundidad (Depth-AttnRes) |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | no disponible (modelo base etiquetado como A3B, sin desglose publicado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine mixta: capas lineales g64/g128, PLE g32, routers MoE (mlp.gate) sin cuantizar; sidecar en BF16 o FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con sidecar safetensors BF16/FP32 y runner Python |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, identificado internamente como qwen4_moe. Los pesos distribuidos en este repositorio son una cuantizacion mixta de 8 bits en formato affine MLX (grupos g64 y g128 en capas lineales, g32 en PLE) con los routers de los expertos mantenidos en precision completa, generada por mlx-community a partir de Qwen/Qwen4-35B-A3B. El tamano del repositorio es de 62,2 GB, y el autor indica que el bundle ocupa 57,80 GiB en memoria (36,3 GiB con offload de n-gramas a SSD).

La capa adicional Loop4-HC v3.0 consiste en 76 tensores de puente (WorkspaceEntry y CrossPassMixer en las capas L15, L19, L23 y L27, mas LoopCD-Hidden) que introducen una recurrencia de profundidad: el modelo puede ejecutarse con T=1 (paridad exacta con el modelo original), T=2 o T=3 pasadas internas. El runner loop4hc-mlx gestiona caches KV e indexer QSA y Gated DeltaNet aisladas por pasada sobre 40 + (T-1)*16 capas virtuales (72 slots de cache con T=3), y soporta dos modos: Uniform T=3 y Prompt-Split T=3 (prefill con T=1 y fork copy-on-write del estado hacia T=3 en generacion). No se especifican en la informacion disponible los datos de entrenamiento del modelo base ni del sidecar (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (thinking) y control del presupuesto de razonamiento segun las graficas de eficiencia incluidas.
- Procesamiento image-text-to-text (pipeline declarado), heredado de la variante multimodal del modelo base.
- Razonamiento matematico y resolucion de ecuaciones (los ejemplos de la model card incluyen calculo aritmetico y algebra lineal).
- Recurrencia de profundidad configurable en tiempo de inferencia (T=1, T=2, T=3) para aumentar el computo por token sin reentrenar.
- Soporte de modo Prompt-Split con bifurcacion copy-on-write del estado de cache.
- Compatibilidad drop-in con herramientas MLX estandar (mlx-lm) manteniendo model_type, architectures y mapa de cuantizacion originales.
- Capacidades de tool calling / function calling: no disponible en la informacion.
- Capacidades de agentes y multi-step reasoning: no disponible de forma explicita, aunque el modo thinking y la recurrencia de profundidad apuntan a ese uso.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento matematico con presupuesto de computo ajustable: el modo T=3 permite gastar mas pasadas internas en problemas de algebra o aritmetica, y las graficas del autor sugieren mayor precision con menos tokens de pensamiento; util para evaluar trade-offs precision/latencia en Apple Silicon.
- Investigacion en recurrencia de profundidad: el sidecar permite comparar T=1 frente a T=2/T=3 sobre el mismo modelo base sin reentrenar, ideal para estudiar test-time compute en un entorno controlado (paridad exacta a T=1).
- Prototipado local en Mac: el bundle MLX con cuantizacion 8-bit y offload de n-gramas a SSD (36,3 GiB) permite ejecutar un MoE de ~57B parametros en equipos Apple Silicon de gama alta sin GPU dedicada.
- Asistencia conversacional multimodal: al declarar pipeline image-text-to-text, puede emplearse en tareas que combinan imagen y texto (descripcion, VQA) en local, siempre que el modelo base conserve esas capacidades.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de la cuantizacion oQ8e-mtp (g64/g128/g32) frente a FP8/vLLM en las mismas suites de benchmark que reporta el autor.
- Desarrollo de runners MLX personalizados: el codigo loop4hc-mlx sirve como referencia para implementar caches aisladas por pasada y forks copy-on-write en mlx-lm.
- Generacion de codigo asistida: no hay evidencia en la informacion disponible de benchmarks de codigo; el uso seria el generico del modelo base Qwen4.

## Benchmarks y rendimiento

La model card incluye graficas de benchmark (benchmark_grid_t1_t2_t3.png, vllm_fp8_8suite_grid.png, vllm_fp8_thinking_efficiency.png, less_thinking_proof.png) pero no proporciona los valores numericos en texto. Por tanto, no se pueden presentar cifras concretas sin inventarlas.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible (solo referencia a grafica) |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Suites adicionales (8-suite vs Qwen4-35B-A3B FP8 vLLM) | no disponible (solo referencia a grafica) |
| Diferencia de logits vs mlx-lm (T=1, T=3) | 0.000000 max diff |
| Diferencia FP32 vs referencia PyTorch (76 tensores) | 1,19e-06 max diff |

## Requisitos de hardware

- VRAM/unified memory estimada: 57,80 GiB en memoria unificada para el bundle completo; 36,3 GiB con offload de n-gramas a SSD.
- Hardware objetivo: Apple Silicon (Metal); el runner esta verificado en Apple Silicon y no se declara soporte para CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables al runner loop4hc-mlx; para el modelo base en otros entornos habria que usar los pesos originales Qwen/Qwen4-35B-A3B con vLLM u otro backend.
- Cabe en consumer GPU: no en el sentido tradicional; requiere equipos Apple Silicon con memoria unificada suficiente (del orden de 64 GB o mas para el bundle completo, o ~40 GB con offload).
- Opciones de despliegue: loop4hc-mlx (runner incluido), mlx-lm (via load con num_passes), y para el modelo base sin sidecar, vLLM con FP8 segun las graficas del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; las graficas de eficiencia de pensamiento sugieren mejoras relativas pero sin cifras textuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B MLX oQ8e-mtp (este) | 56,82B totales | no disponible | 8-bit affine mixta + sidecar BF16/FP32 | Apache-2.0 | Hugging Face, runner MLX incluido |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | mismo base | no disponible | 8-bit affine mixta | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B | mismo base | no disponible | original (BF16/FP8) | Apache-2.0 | Hugging Face |

La diferencia principal frente a las alternativas es la presencia del sidecar de recurrencia de profundidad y el runner loop4hc-mlx; el resto de especificaciones (parametros, contexto, licencia) son identicas al modelo base. No se dispone de datos de rendimiento comparativo en texto.

## Limitaciones y advertencias

- El bundle esta disenado exclusivamente para Apple Silicon con MLX; no es portable a CUDA sin trabajo adicional.
- Requiere `--trust-remote-code` por el tokenizer personalizado de los repositorios oQ*e-mtp; esto implica ejecutar codigo de terceros.
- El sidecar Loop4-HC v3.0 no ha sido validado de forma independiente en la informacion disponible; las metricas de paridad las reporta el propio autor.
- El modelo base puede alucinar y hereda los sesgos de Qwen4-35B-A3B; no se documentan evaluaciones de sesgo en la informacion.
- No se declaran idiomas soportados ni longitud de contexto, lo que limita la planificacion de produccion.
- El uso comercial esta permitido por Apache-2.0, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.
- El offload de n-gramas a SSD reduce el consumo de memoria a 36,3 GiB pero puede degradar la latencia; no se aportan cifras.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion por la comunidad.
- Los benchmarks solo se presentan como imagenes sin valores numericos, lo que impide verificar afirmaciones de rendimiento.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-MLX-oQ8e-mtp
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sidecar Loop4-HC v3.0: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- mlx-lm: https://github.com/ml-explore/mlx-lm
