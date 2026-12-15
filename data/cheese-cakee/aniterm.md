# cheese-cakee/aniterm

## Resumen

aniterm es un modelo de renderizado neuronal de vídeo a terminal desarrollado por cheese-cakee. Convierte fotogramas de vídeo en texto UTF-8 puro con colores ANSI de 24 bits, sin recurrir a Sixel ni al protocolo de imagen de Kitty, prediciendo por celda el glifo y los colores de primer plano y fondo con estabilidad temporal entre fotogramas. Los pesos publicados en este repositorio corresponden a GlyphNetV3 y se ejecutan dentro del motor de inferencia nativo en C/CUDA/Accelerate del propio proyecto, sin PyTorch, cuBLAS, cuDNN ni NumPy en tiempo de ejecución.

El modelo resuelve un problema muy concreto: reproducir vídeo (con foco declarado en animación) dentro de terminales de texto, donde la salida debe ser una secuencia de caracteres y secuencias de escape ANSI que un emulador de terminal pueda pintar. Es relevante porque demuestra que una red neuronal pequeña, entrenada con refuerzo (GRPO) y decodificación de Viterbi sobre una rejilla de glifos, puede superar a métodos de conversión clásicos en métricas perceptuales como LPIPS, SSIM y error de color en Oklab, manteniendo bajo el parpadeo estático.

El repositorio ocupa 0,0 GB según Hugging Face y el fichero principal `aniterm_v32.safetensors` pesa 1,72 MiB, lo que sitúa al modelo en la categoría de redes ligeras orientadas a inferencia en tiempo real. La licencia es MIT y la pipeline declarada es `video-to-video`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GlyphNetV3 (red neuronal de renderizado de glifos por celda, con decodificación de Viterbi sobre la rejilla de glifos) |
| Parametros totales | no disponible (el fichero de pesos ocupa 1,72 MiB en safetensors; el recuento exacto de parámetros no aparece en la información proporcionada) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre fotogramas de vídeo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la salida es texto UTF-8 con glifos y colores ANSI, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (`aniterm_v32.safetensors`, 1,72 MiB) |

## Arquitectura y entrenamiento

aniterm se basa en GlyphNetV3, una red neuronal de renderizado que, dada una secuencia de fotogramas de vídeo, predice para cada celda de la rejilla del terminal el glifo a mostrar y los colores de primer plano y fondo en espacio de color Oklab. La decodificación se apoya en Viterbi para imponer coherencia temporal entre fotogramas consecutivos, lo que reduce el parpadeo estático. El motor de inferencia está escrito en C con kernels CUDA y Accelerate, y no depende de PyTorch, cuBLAS, cuDNN ni NumPy en tiempo de ejecución; los pesos safetensors se cargan directamente en ese motor nativo.

El entrenamiento combina aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), según las etiquetas del repositorio y la model card. No se detalla en la información proporcionada el número de tokens, la composición exacta del dataset ni si hubo fases adicionales de ajuste supervisado. La model card menciona ablaciones y un registro de modos de fallo en el informe técnico `docs/RESEARCH.md`, pero su contenido no está incluido en los datos disponibles.

## Capacidades

- Renderizado de vídeo a texto UTF-8 puro con colores ANSI de 24 bits, sin Sixel ni protocolo de imagen de Kitty.
- Predicción por celda de glifo, color de primer plano y color de fondo.
- Estabilidad temporal entre fotogramas mediante decodificación de Viterbi.
- Soporte de presets de pesos: `v3.2` (por defecto) y `vq1024` (con fuente PUA personalizada, que según la model card reduce el LPIPS aproximadamente a la mitad).
- Integración con el CLI `aniterm-cli` (v0.6.5) para reproducir demos, ficheros locales y streams de YouTube en 1080p.
- Verificación de pesos mediante sumas SHA-256 fijadas y descarga automática a `~/.cache/aniterm/`.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües en el sentido habitual.

## Casos de uso

- Reproducción de vídeo en terminales remotos: el modelo convierte fotogramas en secuencias ANSI que se pueden enviar por SSH a cualquier emulador de terminal sin soporte de gráficos, útil en servidores sin entorno gráfico.
- Visualización de animación en infraestructura ligera: al no requerir Sixel ni Kitty, permite mostrar clips de anime en terminales estándar y en sesiones de tmux o screen.
- Integración en pipelines de streaming: el CLI acepta URLs de YouTube en 1080p, de modo que el modelo puede renderizar vídeo remoto directamente en la terminal del usuario.
- Herramientas de accesibilidad y registro textual de vídeo: la salida es texto UTF-8 con colores, lo que facilita almacenar o registrar visualmente contenido de vídeo en logs y artefactos de texto.
- Demos y presentaciones en entornos de desarrollo: el comando `aniterm demo` y `uvx aniterm-cli demo` permiten mostrar el resultado sin instalación previa, adecuado para charlas técnicas y validaciones rápidas.
- Investigación en renderizado neuronal: los checkpoints y el informe técnico con ablaciones sirven como base para experimentar con decodificación de Viterbi, espacio Oklab y entrenamiento con GRPO en tareas de renderizado discreto.
- Uso con fuente PUA personalizada: el preset `vq1024` está pensado para escenarios donde se puede instalar una fuente personalizada en el terminal y se busca mayor fidelidad perceptual.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el `model-index` de la model card son los siguientes (todos marcados como `verified: false`):

| Modelo | Dataset | LPIPS (AlexNet) | Edge F1 | SSIM | Oklab ΔE | Pop % | Static Flicker % |
|---|---|---:|---:|---:|---:|---:|---:|
| aniterm v3.2 | Sol Levante 160x45, 384 fotogramas held-out | 0,1835 | 0,7115 | 0,8655 | 0,01628 | 1,859 | 0,036 |
| aniterm v3.2 | Sol Levante 288x81, 120 fotogramas held-out | 0,1379 | 0,7315 | 0,9105 | 0,01163 | 1,142 | 0,001 |
| aniterm vq1024 | Sol Levante 160x45, 384 fotogramas held-out | 0,0932 | 0,7615 | 0,9089 | 0,01329 | 1,740 | 0,037 |
| aniterm vq1024 | Sol Levante 288x81, 120 fotogramas held-out | 0,0690 | 0,8152 | 0,9428 | 0,00952 | 1,392 | 0,001 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estas mismas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el fichero de pesos ocupa 1,72 MiB, por lo que el modelo es muy ligero en memoria, aunque el consumo real del motor C/CUDA no se detalla.
- GPU recomendadas: no disponibles. El motor usa CUDA y tensor cores según las etiquetas del repositorio, y el paquete ofrece wheels precompiladas para Linux x86_64 CUDA, macOS arm64 y Windows x64.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño del checkpoint es plausible que quepa en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: CLI `aniterm-cli` v0.6.5 (instalable con `uv tool install aniterm-cli`, `pip install aniterm-cli` o `uvx aniterm-cli`), motor nativo C/CUDA/Accelerate. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se identifican modelos comparables de renderizado neuronal de vídeo a terminal con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); conviene tratarlos como cifras preliminares.
- La model card indica `inference: false` en los metadatos de Hugging Face, por lo que el modelo no se ejecuta mediante la inferencia estándar del Hub y requiere el motor nativo de aniterm.
- El modelo no es un modelo de lenguaje: no debe evaluarse ni usarse para generación de texto, razonamiento, código o tareas conversacionales.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento fuera del dominio de vídeo declarado (animación en terminal).
- El preset `vq1024` depende de una fuente PUA personalizada instalada en el terminal; sin ella, la salida puede no ser legible correctamente.
- La licencia MIT permite uso comercial, pero el material de demostración incluye contenido de terceros (Sol Levante, CC BY 4.0) con sus propias condiciones de atribución.
- No se detallan requisitos mínimos de hardware ni de versión de CUDA, lo que puede complicar el despliegue en entornos no cubiertos por los wheels publicados.

## Enlaces

- Hugging Face: https://huggingface.co/cheese-cakee/aniterm
- Repositorio de código: https://github.com/cheese-cakee/aniterm
- Informe técnico: https://github.com/cheese-cakee/aniterm/blob/main/docs/RESEARCH.md
- Métricas de evaluación: https://github.com/cheese-cakee/aniterm/blob/main/docs/eval_v32_unified.json
- Paquete PyPI: https://pypi.org/project/aniterm-cli/
- Banner (modo oscuro): https://huggingface.co/cheese-cakee/aniterm/resolve/main/media/banner-dark.svg
- Banner (modo claro): https://huggingface.co/cheese-cakee/aniterm/resolve/main/media/banner-light.svg
- Demo (GIF): https://huggingface.co/cheese-cakee/aniterm/resolve/main/media/sol_demo.gif
