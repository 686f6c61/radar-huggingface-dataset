# danyalmalik/NVIDIA-Nemotron-3-Nano-30B-A3B-ONNX-WebGPU

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-ONNX-WebGPU es una conversión a formato ONNX del modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por el usuario danyalmalik con el objetivo de ejecutarlo directamente en un navegador web mediante el backend WebGPU de ONNX Runtime Web, en el contexto de la herramienta Quick Inference. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución con pesos cuantizados y un grafo de decodificación adaptado al layout de ONNX Runtime GenAI.

El modelo base es un transformer híbrido de NVIDIA con arquitectura Nemotron-H, que combina bloques Mamba-2 (atención lineal con estado) con bloques de atención clásica, y utiliza un esquema Mixture-of-Experts (MoE) con 30 000 millones de parámetros totales y aproximadamente 3000 millones activos por token, de ahí el sufijo 30B-A3B. Esta conversión concreta mantiene esa arquitectura, pero reorganiza los bloques para que encajen en los kernels disponibles en WebGPU.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas rutas prácticas para llevar un MoE de 30B a inferencia local en navegador sin servidor; por otro, advierte de que los ficheros requieren un build no estándar de ONNX Runtime Web, por lo que no funcionan con la versión oficial sin modificaciones. El repositorio ocupa 42,6 GB y acumula 20 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Nemotron-H: bloques Mamba-2 (atención lineal con estado) y bloques de atención con GroupQueryAttention, con capas MoE |
| Parametros totales | 30B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (A3B, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Capas lineales a 4 bits (block size 32); expertos enrutados a 4 bits (block size 64); embeddings, activaciones y KV cache en float16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | ONNX (layout ONNX Runtime GenAI), con custom_code |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Nemotron-H, un diseño híbrido que intercala bloques Mamba-2 con bloques de atención. En esta conversión, los bloques Mamba-2 se representan como `CausalConvWithState` más `LinearAttention` (regla gated, estado en float32), mientras que los bloques de atención se mapean a `GroupQueryAttention`. Las capas de expertos se implementan como `QMoE` con activación `relu2` (ReLU al cuadrado), que es el nombre que ONNX Runtime emplea para esta activación en su kernel CUDA de MoE.

Un detalle técnico crítico es que el `QMoE` de WebGPU en ONNX Runtime Web solo soporta SwiGLU de serie; la activación `relu2` se añade en el build propio del autor (repositorio onnxruntime-web-kernels). Las revisiones anteriores del repositorio duplicaban la proyección up de cada experto para emular ReLU al cuadrado a partir de SwiGLU, y la revisión actual elimina esa duplicación, resultando en un tercio menos de tamaño. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card de esta conversión no los detalla.

## Capacidades

- Generación de texto autoregresiva en navegador mediante WebGPU, sin necesidad de backend servidor.
- Razonamiento y conversación multi-turno heredados del modelo base Nemotron-3 Nano.
- Ejecución de un MoE de 30B con solo ~3B de parámetros activos por token, lo que reduce el coste computacional por paso.
- Soporte de decodificación con estado para los bloques Mamba-2 (convolución causal con estado y atención lineal), lo que permite generación incremental token a token.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes y modos de razonamiento extendido: no disponibles en la información proporcionada para esta conversión.
- Visión o audio: no disponibles.

## Casos de uso

- Demos interactivas en navegador: ejecutar el modelo directamente en una página web con WebGPU permite ofrecer una demo de chatbot o generación de texto sin coste de servidor ni latencia de red hacia un backend, siempre que el usuario tenga un navegador compatible y una GPU integrada o dedicada con soporte WebGPU.
- Prototipado de aplicaciones edge: desarrolladores que quieran validar un flujo de inferencia local antes de invertir en infraestructura pueden usar esta conversión para comprobar el comportamiento del modelo en el cliente.
- Educación y experimentación: sirve para estudiar cómo se mapea un transformer híbrido con MoE a kernels WebGPU concretos (`CausalConvWithState`, `LinearAttention`, `GroupQueryAttention`, `QMoE`), útil en cursos o talleres de inferencia en el navegador.
- Herramientas de escritorio multiplataforma basadas en web tech: aplicaciones Electron o Tauri que necesiten generación de texto offline pueden embeber el runtime y cargar estos pesos sin depender de una API externa.
- Evaluación de cuantización 4 bits en MoE: investigadores pueden comparar la calidad de salida de esta conversión (4 bits en lineales y expertos) frente al modelo BF16 original para medir la degradación introducida.
- Pruebas de compatibilidad de kernels: útil para validar builds personalizados de ONNX Runtime Web y detectar regresiones en la implementación de `relu2` en `QMoE` sobre WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 42,6 GB, por lo que se necesita espacio en disco o caché del navegador suficiente para almacenar los pesos ONNX.
- VRAM estimada: no disponible de forma explícita; con cuantización 4 bits en lineales y expertos y float16 en embeddings y KV cache, el modelo completo no cabe en GPUs de consumo típicas, y la ejecución en navegador dependerá del límite de memoria de la GPU expuesta por WebGPU.
- GPU recomendadas: no disponibles en la información proporcionada; se requiere una GPU con soporte WebGPU (navegadores Chromium recientes).
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo sugiere que solo GPUs con suficiente memoria unificada o dedicada podrían cargarlo.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU, usando el build personalizado de onnxruntime-web-kernels del autor (el build estándar no ejecuta `relu2` en `QMoE`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-30B-A3B-ONNX-WebGPU (esta ficha) | 30B totales, ~3B activos | no disponible | ONNX (WebGPU) | NVIDIA Nemotron Open Model License | Hugging Face, 20 descargas |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (modelo base) | 30B totales, ~3B activos | no disponible | safetensors BF16 | NVIDIA Nemotron Open Model License | Hugging Face (oficial) |
| Alternativas de tamaño similar en navegador | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otras conversiones WebGPU comparables en la información proporcionada, por lo que la comparación se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Los ficheros son modificados: las salidas son cercanas pero no idénticas a las del modelo original, según advierte el propio autor.
- Requiere un build no estándar de ONNX Runtime Web; con la versión oficial, los kernels `QMoE` con `relu2` no se ejecutan y el modelo no funcionará correctamente.
- La cuantización a 4 bits en capas lineales y expertos introduce degradación adicional respecto al BF16 original, no cuantificada en la información disponible.
- El repositorio tiene un tamaño de 42,6 GB, lo que puede exceder la cuota de caché del navegador y la memoria de muchas GPUs.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas de esta conversión; deben consultarse en la model card del modelo base.
- La licencia NVIDIA Nemotron Open Model License no es una licencia open source estándar; es necesario revisar sus términos antes de un uso comercial.
- El pipeline no está declarado y el número de descargas es muy bajo (20), lo que sugiere poca validación comunitaria.
- No hay información sobre longitud de contexto soportada en esta conversión, lo que impide planificar casos de uso con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danyalmalik/NVIDIA-Nemotron-3-Nano-30B-A3B-ONNX-WebGPU
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Build personalizado de ONNX Runtime Web: https://github.com/mdanyalmalik/onnxruntime-web-kernels
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
