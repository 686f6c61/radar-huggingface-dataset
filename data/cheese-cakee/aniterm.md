# cheese-cakee/aniterm

## Resumen

aniterm es un sistema de renderizado neuronal de video a terminal desarrollado por el usuario cheese-cakee. No es un modelo de lenguaje, sino un modelo de video-to-video que convierte fotogramas de video en texto UTF-8 puro con colores ANSI de 24 bits, sin recurrir a protocolos de imagen como Sixel o Kitty. El modelo predice por celda el glifo y los colores de primer plano y fondo, manteniendo estabilidad temporal entre fotogramas consecutivos.

Los pesos publicados corresponden a GlyphNetV3 y se ejecutan dentro del motor de inferencia nativo en C/CUDA/Accelerate de la herramienta aniterm, que no depende de PyTorch, cuBLAS, cuDNN ni NumPy en tiempo de ejecución. Se distribuyen checkpoints en formato safetensors bajo licencia MIT, con variantes como `v3.2` (por defecto) y `vq1024` (con fuente PUA personalizada que reduce aproximadamente a la mitad el LPIPS).

Su relevancia radica en que demuestra que es posible renderizar video de alta fidelidad visual directamente como texto de terminal, lo que abre la puerta a reproducción de video en entornos sin soporte gráfico, integración en TUI, SSH y terminales remotos, y aplicaciones de arte generativo en consola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GlyphNetV3 (red neuronal de renderizado por celdas de terminal; detalles internos no disponibles) |
| Parametros totales | no disponible (la model card menciona un campo "Params" en la tabla de pesos, pero el valor no aparece en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la salida es texto UTF-8 y ANSI, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

aniterm emplea una arquitectura denominada GlyphNetV3, orientada a la prediccion por celda de glifos y colores de primer plano y fondo en una rejilla de terminal. El pipeline es de video-to-video y el modelo opera dentro de un motor de inferencia nativo escrito en C, con aceleracion CUDA y uso de Tensor Cores, y soporte en macOS via Accelerate. La inferencia no depende de PyTorch, cuBLAS, cuDNN ni NumPy en tiempo de ejecucion, lo que reduce el peso del stack y facilita el despliegue.

El entrenamiento combina tecnicas de reinforcement learning con GRPO, segun las etiquetas del repositorio. El model card y los tags mencionan tambien el uso de decodificacion de Viterbi y metricas en espacio de color Oklab, lo que sugiere que la seleccion de glifos y la asignacion de color se optimizan conjuntamente bajo restricciones perceptuales. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni si hubo fases adicionales de ajuste fino supervisado. El conjunto de evaluacion publico es Sol Levante (Netflix Open Content, CC BY 4.0), con subconjuntos held-out a dos resoluciones: 160x45 (384 fotogramas) y 288x81 (120 fotogramas).

## Capacidades

- Renderizado de video a texto UTF-8 puro con colores ANSI de 24 bits, sin Sixel ni Kitty image protocol.
- Prediccion por celda de glifo y colores de primer plano y fondo.
- Estabilidad temporal entre fotogramas consecutivos, medida mediante la metrica Static Flicker %.
- Soporte de resoluciones de salida variables, con resultados publicados a 160x45 y 288x81 celdas.
- Variante `vq1024` con fuente PUA personalizada que reduce aproximadamente a la mitad el LPIPS respecto a `v3.2`.
- Reproduccion de demo, archivos locales y streams de YouTube 1080p a traves de la CLI.
- Verificacion de integridad de pesos mediante SHA-256 fijado.
- No dispone de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni vision en el sentido de un VLM: es un modelo de renderizado especifico.

## Casos de uso

- Reproduccion de video en terminales remotos y sesiones SSH: el modelo convierte fotogramas en celdas de texto y color ANSI, de modo que el video puede visualizarse en cualquier terminal UTF-8 sin soporte de protocolos de imagen.
- Integracion en TUI y herramientas de consola: al emitir texto y secuencias ANSI estandar, la salida puede incrustarse en aplicaciones de terminal existentes sin dependencias graficas adicionales.
- Arte generativo y demos en consola: la variante `vq1024` con fuente PUA permite obtener mayor fidelidad perceptual (LPIPS de 0.0690 a 288x81) para piezas artisticas renderizadas como texto.
- Pipelines de video-to-video en entornos sin GPU dedicada: el motor nativo en C con soporte Accelerate en macOS y CUDA en Linux/Windows permite desplegar en equipos consumer sin stack PyTorch.
- Monitorizacion y logging visual en infraestructura: convertir clips cortos en representaciones de texto permite almacenar o transmitir trazas visuales compactas en sistemas con ancho de banda o capacidades graficas limitadas.
- Educacion y divulgacion tecnica: la CLI (`aniterm demo`, `aniterm video.mp4`, `aniterm "https://youtu.be/..."`) facilita demostraciones reproducibles del renderizado neuronal en terminal.
- Evaluacion de tecnicas de RL y decodificacion estructurada: el uso de GRPO y Viterbi sobre un problema de salida discreta (glifos y colores) sirve como caso de estudio para investigadores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Dataset | LPIPS (AlexNet) | Edge F1 | SSIM | Oklab ΔE | Pop % | Static Flicker % |
|---|---|---:|---:|---:|---:|---:|---:|
| aniterm v3.2 | Sol Levante 160x45, 384 held-out | 0.1835 | 0.7115 | 0.8655 | 0.01628 | 1.859 | 0.036 |
| aniterm v3.2 | Sol Levante 288x81, 120 held-out | 0.1379 | 0.7315 | 0.9105 | 0.01163 | 1.142 | 0.001 |
| aniterm vq1024 | Sol Levante 160x45, 384 held-out | 0.0932 | 0.7615 | 0.9089 | 0.01329 | 1.740 | 0.037 |
| aniterm vq1024 | Sol Levante 288x81, 120 held-out | 0.0690 | 0.8152 | 0.9428 | 0.00952 | 1.392 | 0.001 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 0.0 GB, lo que sugiere pesos ligeros, pero no se especifica el consumo de memoria.
- GPU recomendadas: no disponible. El motor usa CUDA y Tensor Cores en Linux x86_64 y Windows x64, y Accelerate en macOS universal2; no se detallan modelos concretos.
- Compatibilidad con GPU consumer: no confirmada explicitamente; el soporte de Tensor Cores sugiere GPUs NVIDIA modernas, pero no se indica si cabe en RTX 4090 u otras.
- Opciones de despliegue: CLI `aniterm-cli` (v0.6.7) distribuida en PyPI con wheels precompilados para Linux x86_64 CUDA, Linux aarch64, macOS universal2 y Windows x64. Instalacion via `uv tool install aniterm-cli`, `pip install aniterm-cli` o ejecucion sin instalacion con `uvx aniterm-cli demo`. Los pesos se descargan automaticamente a `~/.cache/aniterm/` o mediante `aniterm weights download v3.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada. aniterm es un modelo especializado de renderizado de video a terminal; no hay alternativas de la misma categoria con datos de comparacion disponibles en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aniterm (v3.2 / vq1024) | no disponible | no aplica (video) | LPIPS 0.0690-0.1835 segun variante y resolucion | MIT | Hugging Face + PyPI |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de un LLM, pero el modelo puede introducir artefactos de renderizado (flicker estatico, falsos positivos de "pop") medidos en las metricas Pop % y Static Flicker %.
- Limitaciones de contexto o idioma: no aplica; la salida es texto UTF-8 y ANSI, no lenguaje natural. La fidelidad depende del conjunto de glifos y de la fuente utilizada (stock Cascadia Mono o fuente PUA personalizada en `vq1024`).
- Restricciones de licencia: MIT para los pesos; el dataset de evaluacion Sol Levante es CC BY 4.0 y requiere atribucion a Netflix Open Content / Production I.G.
- Caveats para produccion: la inferencia esta marcada como `inference: false` en el model card, por lo que el modelo no se ejecuta mediante la Inference API de Hugging Face y requiere la CLI o el motor nativo. Los pesos se verifican con SHA-256 fijado. Los resultados de benchmarks estan declarados por el autor y no verificados. El proyecto se encuentra en version temprana (CLI v0.6.7) y el numero de descargas (140) y likes (0) indica adopcion limitada.

## Enlaces

- Hugging Face: https://huggingface.co/cheese-cakee/aniterm
- Repositorio GitHub: https://github.com/cheese-cakee/aniterm
- Informe tecnico (RESEARCH.md): https://github.com/cheese-cakee/aniterm/blob/main/docs/RESEARCH.md
- Metricas de evaluacion (eval_v32_unified.json): https://github.com/cheese-cakee/aniterm/blob/main/docs/eval_v32_unified.json
- Paquete PyPI (aniterm-cli v0.6.7): https://pypi.org/project/aniterm-cli/
- Demo GIF (Sol Levante, CC BY 4.0): https://huggingface.co/cheese-cakee/aniterm/resolve/main/media/sol_demo.gif
- Banner del proyecto: https://huggingface.co/cheese-cakee/aniterm/resolve/main/media/banner-light.svg
