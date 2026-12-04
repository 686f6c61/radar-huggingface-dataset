# aevionlabs/Kandinsky-ImageSR-2.0

## Resumen

Kandinsky ImageSR 2.0 es un modelo de superresolución de imágenes desarrollado por KandinskyLab (el repositorio de Hugging Face que nos ocupa lo publica bajo la cuenta aevionlabs, pero la model card original referencia kandinskylab). Se distribuye como un bundle para la librería Diffusers y resuelve la mejora de resolución nativa (×1) y el reescalado ×2 y ×4 de imágenes, es decir, tanto la restauración de detalle sin cambio de tamaño como el aumento de resolución propiamente dicho.

Técnicamente se trata de un transformer de difusión (DiT) en BF16 de aproximadamente 3.958 millones de parámetros, con un VAE empaquetado procedente de FLUX.1-schnell. El transformer incorpora condicionamiento de texto cero precalculado y modulación visual para 26 pasos de tiempo, lo que elimina la necesidad de un codificador de texto en inferencia. El transformer ocupa 7,39 GiB en disco y el repositorio completo 8,1 GB.

Su relevancia práctica está en el rendimiento medido: en una H100 80 GB con entrada de 1024 × 1024, procesa ×1 en 0,172 s, ×2 en 1,46 s y ×4 en 4,04 s con los bloques DiT y el decodificador VAE compilados y FlashAttention-3. La licencia MIT del transformer y del pipeline facilita su integración comercial, y dispone de nodo para ComfyUI y una versión GGUF Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con VAE empaquetado; modulacion visual y condicionamiento de texto cero precalculado para 26 timesteps |
| Parametros totales | 3.958.950.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF Q8_0 disponible en repo separado |
| Idiomas soportados | No disponible (sin entrada de texto) |
| Licencia | MIT (transformer y pipeline); VAE subyacente Apache-2.0 (FLUX.1-schnell) |
| Formato de pesos | safetensors (BF16); GGUF Q8_0 en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión (DiT) que opera sobre latentes de imagen. La innovación principal descrita en la model card es la incorporación de condicionamiento de texto cero precalculado y de modulación visual para 26 pasos de tiempo dentro del propio transformer en BF16. Esto implica que no hay un codificador de texto separado en el pipeline de inferencia: el condicionamiento está "horneado" en los pesos, lo que simplifica el despliegue y reduce la huella en memoria. El VAE utilizado para codificar y decodificar latentes proviene del release FLUX.1-schnell, con licencia Apache-2.0.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a modelos de difusión, pero no se especifica ningún proceso de ajuste por preferencias). Tampoco se documentan innovaciones adicionales como decodificación especulativa; sí se menciona el uso de FlashAttention-3 y de compilación de bloques DiT y del decodificador VAE para acelerar la inferencia. El control de "creatividad" (de 0 a 8, con 4 por defecto) y el parámetro `t` por escala (0,05 en ×1, 0,15 en ×2, 0,244 en ×4) actúan como perillas de compromiso entre fidelidad y generación de detalle.

## Capacidades

- Superresolución de imágenes con factores ×1 (mejora a resolución nativa), ×2 y ×4.
- Restauración de detalle sin cambio de tamaño mediante el modo ×1.
- Control de creatividad en cada escala (rango 0–8, valor por defecto 4) para modular cuánto detalle nuevo genera el modelo frente a la fidelidad al original.
- Procesamiento por teselas con solapamiento configurable (el ejemplo de rendimiento usa 25 % de solapamiento y una tesela por llamada), lo que permite trabajar con imágenes de gran tamaño.
- Escalado de 2048 × 2048 a 8192 × 8192 en una o dos H100 (19,56 s en una, 11,88 s en dos, con BF16 compilado).
- Integración con ComfyUI mediante nodo oficial (`kandinsky-imagesr`).
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso: es un modelo puramente image-to-image.
- No soporta texto, audio ni vídeo; para vídeo existe un modelo separado (Kandinsky 6.0 Video Super-Resolution).

## Casos de uso

- Restauración de fotografía antigua o de baja calidad: el modo ×1 con creatividad baja reconstruye detalle fino sin alterar la resolución, útil para digitalización de archivos y patrimonio.
- Reimpresión y preparación para impresión: el modo ×4 permite pasar de 2048 × 2048 a 8192 × 8192 en menos de 20 s en una H100, adecuado para ampliar imágenes destinadas a formatos grandes.
- Mejora de miniaturas y assets web: el modo ×2 con 1,46 s por imagen de 1024 × 1024 en H100 compilada encaja en pipelines de generación de assets a escala.
- Preprocesado para modelos generativos posteriores: elevar la resolución de imágenes de entrada antes de pasarlas a un modelo de imagen-a-imagen o de vídeo, mejorando la calidad del condicionamiento.
- Integración en flujos de ComfyUI: el nodo oficial permite incorporar el upscaling como etapa dentro de grafos de generación de imagen existentes sin escribir código.
- Procesado por lotes en servidores con GPU: el consumo medido de 9,35 GiB de VRAM en la ejecución ×4 compilada permite ejecutar varias instancias o lotes en una sola H100 de 80 GB.
- Mejora de imágenes médicas o de satélite (con cautela): el modo ×1 puede recuperar detalle aparente, aunque no debe usarse como sustituto de datos reales en contextos donde la fidelidad diagnóstica o métrica sea crítica.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad perceptual (PSNR, SSIM, LPIPS) ni comparaciones con otros modelos de superresolución. Sí aporta tiempos de inferencia medidos en H100 80 GB con entrada de 1024 × 1024, 25 % de solapamiento, una tesela por llamada, mediana de tres ejecuciones en caliente y excluyendo la exportación a PNG:

| Escala | Eager | Compilado |
|---|---:|---:|
| ×1 | 0,327 s | 0,172 s |
| ×2 | 2,86 s | 1,46 s |
| ×4 | 7,96 s | 4,04 s |

La ejecución ×4 compilada alcanzó un pico de 9,35 GiB de VRAM en PyTorch. Para ×4 de 2048 × 2048 a 8192 × 8192, una ejecución BF16 compilada tardó 19,56 s en una H100 y 11,88 s en dos. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,35 GiB de pico en la ejecución ×4 compilada en BF16 sobre H100; el transformer en BF16 ocupa 7,39 GiB en disco, por lo que la carga en memoria es del orden de esa cifra más activaciones y VAE.
- GPU recomendadas: H100 80 GB (mediciones oficiales); una sola H100 basta para ×4 de 1024 × 1024, y dos H100 reducen a casi la mitad el tiempo en el caso 2048 → 8192.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; con 9,35 GiB de pico en ×4 sería viable en GPUs de 16 GB o más, pero no hay mediciones oficiales que lo confirmen.
- Opciones de despliegue: Diffusers con el runtime `kandinsky-image-sr` (rueda Python publicada en el repo GGUF), ComfyUI mediante el nodo `kandinsky-imagesr`, y GGUF Q8_0 para entornos con ese formato.
- Latencia y throughput: ver tabla de benchmarks; en ×1 compilado, 0,172 s por imagen de 1024 × 1024, lo que permite decenas de imágenes por segundo en una H100 si se paraleliza.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con otros modelos de superresolución. A continuación se comparan únicamente los datos objetivos disponibles frente a alternativas conocidas del ecosistema, marcando como "no disponible" lo que no se puede verificar:

| Modelo | Parametros | Enfoque | Licencia | Formato |
|---|---|---|---|---|
| Kandinsky ImageSR 2.0 | 3.958.950.976 | DiT de difusion, ×1/×2/×4 | MIT (VAE Apache-2.0) | safetensors BF16, GGUF Q8_0 |
| FLUX.1-schnell (VAE reutilizado) | No disponible | Modelo generativo completo, no específico de SR | Apache-2.0 | safetensors |
| Alternativas de SR (p. ej. Real-ESRGAN, SwinIR) | No disponible | GAN / transformer no difusivo | Varía | Varía |

No se han publicado comparaciones de calidad (PSNR, SSIM, LPIPS) entre este modelo y alternativas en la información disponible.

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos del modelo; al ser un modelo de imagen sin condicionamiento de texto, el riesgo de sesgo textual es bajo, pero puede amplificar patrones presentes en los datos de entrenamiento (no documentados).
- Riesgo de alucinación visual: el control de creatividad permite generar detalle que no existe en la imagen original; en contextos forenses, médicos o científicos, usar creatividad baja (cercana a 0) y validar los resultados.
- El condicionamiento de texto cero precalculado implica que el modelo no acepta prompts de texto; no se puede guiar la mejora con instrucciones semánticas.
- No se especifican los idiomas soportados porque el modelo no procesa texto; la fila correspondiente queda como no disponible.
- Licencia MIT para transformer y pipeline, pero el VAE subyacente es Apache-2.0 (FLUX.1-schnell); conviene revisar ambas licencias antes de un uso comercial.
- El rendimiento medido es exclusivamente en H100 80 GB; no hay datos de latencia ni de consumo de VRAM en GPU de consumo, por lo que el despliegue en estaciones de trabajo requiere validación propia.
- El repositorio tiene muy pocas descargas (17) y ningún "like", lo que sugiere un modelo reciente o poco adoptado; la validación comunitaria es escasa.
- La model card original referencia la cuenta kandinskylab, mientras que el repositorio consultado está bajo aevionlabs; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aevionlabs/Kandinsky-ImageSR-2.0
- Repositorio original referenciado en la model card: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Versión GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GitHub del proyecto: https://github.com/kandinskylab/kandinsky-image-sr
- Guía de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Nodo de ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Web de KandinskyLab: https://kandinskylab.ai/
- Modelo de superresolución de vídeo relacionado: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de superresolución de vídeo: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- GitHub de superresolución de vídeo: https://github.com/kandinskylab/kandinsky-video-sr
