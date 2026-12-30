# aquaduck/Qwen3.6-35B-A3B-MLX

## Resumen

`aquaduck/Qwen3.6-35B-A3B-MLX` es una redistribución en formato MLX (4 bits) del modelo Qwen3.6-35B-A3B-UD de Alibaba Cloud, empaquetada por Aquaduck. No se trata de un entrenamiento nuevo ni de una recuantización propia: el repositorio aloja la cuantización MLX 4 bits publicada por Qwen y, además, la trocea en dos paquetes de capas contiguas para permitir carga escalonada o distribuida en varios nodos.

El modelo base es un transformer causal de 40 capas y aproximadamente 36B de parámetros, con atención GQA (16 cabezas de consulta y 2 de clave/valor), dimensión oculta de 2048 y una ventana de contexto nativa de 262.144 tokens. La relevancia práctica de esta variante está en poder ejecutar en Apple Silicon un modelo de esa escala gracias a MLX y a la cuantización a 4 bits, y en la posibilidad de repartir las capas 0-19 y 20-39 entre dos máquinas o dos etapas de carga. El repositorio ocupa unos 40,3 GB y tiene 198 descargas en el momento de redactar esta ficha.

Conviene subrayar que este es un artefacto de empaquetado: no aporta evaluaciones propias, ni datos de entrenamiento nuevos, ni cambios de licencia respecto al modelo base. Su utilidad depende de un cliente compatible con el formato `aqd mlx-package-v1` (la CLI o la aplicación de escritorio de Aquaduck).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.6-35B-A3B-UD), 40 capas, GQA con 16 cabezas Q y 2 KV, dimensión oculta 2048 |
| Parámetros totales | 36B según la model card (recuento sin verificar por parte de la plataforma) |
| Parámetros activos | No indicado de forma explícita en la información disponible, aunque la denominación A3B sugiere un diseño MoE con unos 3B activos |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | 4 bits (MLX); no se ofrecen otras variantes en este repositorio |
| Idiomas soportados | Multilingüe, los mismos que el modelo base (lista no disponible) |
| Licencia | other (heredada de `qwen/qwen3.6-35b-a3b`) |
| Formato de pesos | safetensors en formato MLX; paquete `mlx-package-v1` con shards de capas |

## Arquitectura y entrenamiento

El modelo sigue la familia Qwen3.6 en su variante 35B-A3B-UD, con 40 capas, atención de grupo consulta (16 cabezas de consulta y únicamente 2 de clave/valor, lo que reduce el coste del KV cache) y dimensión oculta de 2048. La model card no detalla innovaciones adicionales de arquitectura ni confirma explícitamente el número de expertos o el detalle del enrutamiento, aunque el sufijo A3B apunta a una topología de mezcla de expertos con unos 3B de parámetros activos por token. Tampoco se documentan en esta ficha los datos de entrenamiento, el número de tokens, la composición del corpus ni la existencia de fases de RLHF o DPO.

Este repositorio concreto no ha sido entrenado ni recuantizado por su autor: los pesos proceden de `Qwen/Qwen3.6-35B-A3B` (etiqueta 4bit), cuantizados con `mlx-lm`, y Aquaduck solo añade el alojamiento y el troceado en dos paquetes de capas (`layers-0-20` y `layers-20-40`, con índices finales exclusivos sobre un total de 40 capas y un límite de dos etapas). El fichero principal `model-00001-of-00004.safetensors` ocupa unos 19,51 GB y los dos shards rondan 9,75 GB y 10,04 GB respectivamente.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat del modelo base, incluidos los modos de razonamiento e instruct documentados por Qwen.
- Ventana de contexto de 262.144 tokens nativos, apta para documentos largos y sesiones prolongadas.
- Capacidades multilingües heredadas del modelo base (lista concreta de idiomas no disponible).
- Rendimiento en razonamiento, código y matemáticas no cuantificado en esta ficha: no hay resultados propios ni referencias numéricas al modelo base.
- Enrutamiento por expertos (todo indica MoE por la nomenclatura A3B), lo que reduce los parámetros activos por token frente a un denso de 36B.
- Carga escalonada o multi-nodo mediante paquetes de capas contiguas, una funcionalidad del empaquetado y no del modelo en sí.
- Soporte de tool calling y de agentes: no confirmado en la información disponible.

## Casos de uso

- Ejecución local en Apple Silicon: el fichero MLX 4 bits está pensado para `mlx-lm` en un único nodo, de modo que un equipo con memoria unificada abundante puede servir el modelo sin GPU NVIDIA.
- Carga distribuida en dos máquinas: los shards de capas 0-19 y 20-39 permiten repartir el modelo entre dos hosts mediante el cargador escalonado de Aquaduck, útil cuando ninguna máquina aislada tiene memoria suficiente.
- Procesamiento de documentos extensos: con 262.144 tokens de contexto se pueden pasar contratos, informes o bases de código completas sin troceado agresivo.
- Prototipado de asistentes conversacionales: el formato conversacional y la plantilla de chat del modelo base facilitan pruebas de diálogo multi-turno en local antes de desplegar en infraestructura.
- Evaluación comparativa de cuantizaciones: al existir el original y esta versión 4 bits, sirve para medir la degradación real de calidad en tareas propias.
- Flujos de investigación con privacidad: al ejecutarse en local, es adecuado para experimentos con datos que no deben salir de la máquina.
- Despliegue por etapas en clúster: el paquete `mlx-package-v1` con dos etapas permite pipelines de carga progresiva, aunque no es compatible con `mlx-lm` estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay evaluaciones separadas para el MLX alojado ni para los shards, y remite a la ficha de `qwen/qwen3.6-35b-a3b`, cuyos datos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM o memoria unificada: el fichero completo 4 bits pesa unos 19,51 GB, por lo que la inferencia necesita al menos esa cantidad más el KV cache y los buffers; con 262.144 tokens de contexto el KV cache puede crecer mucho y conviene activar cuantización de caché o reducir la ventana.
- GPU recomendadas: no disponibles en la documentación; el formato MLX apunta a Apple Silicon (M-series con memoria unificada), no a tarjetas NVIDIA.
- Cabe en GPU de consumo: no aplica directamente, pero el tamaño de ~19,5 GB encaja en equipos Apple con 32 GB o más de memoria unificada; con 16 GB no es viable el fichero completo.
- Despliegue: `mlx-lm` para el fichero principal, o la CLI y la aplicación de escritorio de Aquaduck para los shards; vLLM, llama.cpp, Ollama y TGI no son compatibles con MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aquaduck/Qwen3.6-35B-A3B-MLX (este) | 36B (recuento sin verificar) | 262.144 | MLX 4 bits + shards | other | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 36B | 262.144 | MLX 4 bits | other | Hugging Face |
| qwen/qwen3.6-35b-a3b | 36B | 262.144 | safetensors originales | other | Hugging Face |

Rendimiento comparado: no disponible, ya que no hay cifras de benchmarks en la información proporcionada. La diferencia entre este repositorio y el de Qwen es únicamente el troceado en dos paquetes de capas; frente al original son pesos originales sin cuantizar, por lo que cabe esperar menor pérdida de calidad a cambio de mayor huella de memoria.

## Limitaciones y advertencias

- Los shards `layers-0-20` y `layers-20-40` no son modelos completos y no funcionan de forma directa con `mlx-lm` estándar; solo sirven con el cargador escalonado de Aquaduck, y las rutas de capa no son ejecutables.
- Es una cuantización a 4 bits, por lo que puede degradar la calidad respecto a las versiones de mayor precisión del modelo base.
- La licencia es "other" y hereda las condiciones de `qwen/qwen3.6-35b-a3b`; no se detallan aquí los términos exactos, así que antes de cualquier uso comercial conviene revisar la ficha del modelo base.
- El autor no publica evaluaciones propias: cualquier afirmación de rendimiento debe contrastarse con las de Qwen.
- El uso debe seguir la plantilla de chat del modelo base; otras plantillas producen resultados incorrectos.
- El repo tiene 198 descargas y 0 likes, y el recuento de parámetros figura como no verificado, lo que indica poca validación externa.
- El tamaño total del repositorio (40,3 GB) incluye los shards además del fichero completo; descargar todo duplica el espacio ocupado.
- Riesgos de sesgo y alucinación: los mismos que el modelo base, sin auditoría adicional en este empaquetado.

## Enlaces

- Repositorio: https://huggingface.co/aquaduck/Qwen3.6-35B-A3B-MLX
- Modelo base: https://huggingface.co/qwen/qwen3.6-35b-a3b
- Cuantización MLX de origen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Descargas de Aquaduck: https://aquaduck.ai/download
- Perfil de Aquaduck: https://huggingface.co/aquaduck
