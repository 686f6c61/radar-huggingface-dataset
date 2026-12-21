# Mrbizarro/ltx-2.5-mlx-q8

## Resumen

LTX-2.5 MLX Q8 es una conversión del modelo de generación de vídeo LTX-2.5 de Lightricks al framework MLX de Apple, empaquetada por el usuario Mrbizarro para ejecutarse de forma nativa y offline en Apple Silicon (M1 a M6). El modelo genera vídeo y audio estéreo a 48 kHz de forma conjunta a partir de texto, imagen o audio, con el transformer de difusión cuantizado a 8 bits (group size 64) y el resto de componentes en bf16.

La relevancia de este repositorio radica en que traslada un modelo de difusión vídeo+audio de gran tamaño al ecosistema local de macOS sin depender de la nube, con un empaquetado orientado a la app Phosphene (MIT, código abierto) y con benchmarks medidos en más de 5.500 Macs. La cuantización a 8 bits, frente a la variante Q4 del mismo autor, preserva mejor la identidad facial y los pesos de adaptadores LoRA, por lo que está pensada para Macs de 24 GB o más (48 GB o más para el recetario completo de entrenamiento facial).

El repo ocupa 30,0 GB e incluye transformer, connector de texto, VAE de vídeo, VAE de audio, vocoder, upscalers latentes y predictor de duración. El text encoder se distribuye por separado (`Mrbizarro/gemma4-12b-ltx25-q4`). La licencia es la LTX-2.x Community License Agreement, con restricciones de uso comercial para entidades con ingresos anuales de 10 millones de dólares o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (vídeo + audio) con connector de texto, VAE de vídeo, VAE de audio, vocoder y upscalers latentes espacial/temporal |
| Parametros totales | No disponible (repo de 30,0 GB; transformer 8-bit de 20,6 GB, connector bf16 de 6,3 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (group size 64) en el transformer de difusión; resto de componentes en bf16. Existe variante Q4 del mismo autor (`ltx-2.5-mlx-q4`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | LTX-2.x Community License Agreement (`ltx-2.x-community-license-agreement`) |
| Formato de pesos | safetensors (MLX), con configuraciones JSON de layout y cuantización y manifiesto sha256 |
| Libreria / runtime | MLX (Apple Silicon) |
| Pipeline | text-to-video (también image-to-video, audio-to-video y text-to-audio-video según tags) |
| Resolución y duración | Hasta 1280×704 (720p) en clips de 5 s según benchmarks; duración variable gestionada por `duration_head` |
| Audio | Estéreo a 48 kHz generado conjuntamente con el vídeo |

## Arquitectura y entrenamiento

El modelo base LTX-2.5 de Lightricks es un sistema de difusión para generación conjunta de vídeo y audio. En esta conversión MLX, el transformer de difusión (que procesa latentes de vídeo y audio) está cuantizado a 8 bits con group size 64, mientras que el connector de texto (6,3 GB, bf16), los VAE de vídeo y audio, el vocoder, los upscalers latentes (`spatial_upscaler_x2_v1_1`, `temporal_upscaler_x2_v1_0`) y el `duration_head` se mantienen en bf16. El text encoder es un Gemma de 12B cuantizado a 4 bits distribuido en un repo aparte.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card tampoco detalla innovaciones técnicas internas del transformer original; sí documenta que la variante Q8 comparte kernels MLX con la Q4 y que el empaquetado incluye un manifiesto de hashes sha256 para verificar la integridad de los ficheros. El modelo base se describe como "distilled" en el nombre del fichero del transformer (`transformer-distilled.safetensors`), lo que sugiere una destilación respecto al modelo original, aunque no se aportan detalles del procedimiento.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), imagen (image-to-video), audio (audio-to-video) y texto+audio (text-to-audio-video).
- Generación conjunta de audio estéreo a 48 kHz sincronizado con el vídeo.
- Generación de voz y canciones según la descripción de Phosphene ("video with sound, pictures, songs and speech").
- Resoluciones de salida de al menos 1024×576 (576p), 768×448 (480p) y 1280×704 (720p) para clips de 5 segundos.
- Upscaling latente espacial x2 y temporal x2 mediante módulos dedicados.
- Control de duración mediante `duration_head`.
- Soporte de adaptadores LoRA de personaje entrenados y de voces (la cuantización de 8 bits preserva mejor la identidad facial y los pesos de adaptadores que la de 4 bits).
- Ejecución 100 % local y offline en Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; se trata de un modelo generativo multimedia, no de un LLM conversacional.

## Casos de uso

- Generación de clips de vídeo con sonido para redes sociales: con 5 segundos a 720p en menos de 2 minutos en un M5 Max, el modelo permite iterar prompts de vídeo con audio sincronizado en local sin coste por render en la nube.
- Previsualización de escenas en flujos de postproducción: integrado con Final Cut Pro, DaVinci Resolve o Blender mediante el flujo FCPXML documentado por el autor, sirve para generar planos de referencia con audio antes de rodar o animar.
- Creación de personajes consistentes con LoRA: la variante Q8 está pensada para entrenar y aplicar LoRA de personaje preservando identidad facial, útil para series cortas o contenido de marca con un mismo rostro.
- Generación de voz y canciones para vídeo musical o doblaje: el pipeline text-to-audio-video y audio-to-video permite producir voz o música junto al vídeo, con audio estéreo a 48 kHz.
- Prototipado de anuncios y storyboards: image-to-video permite animar una imagen fija (producto, ilustración) con movimiento y sonido para validar conceptos creativos rápidamente.
- Investigación en generación vídeo-audio: el empaquetado MLX con pesos separados (transformer, VAE, vocoder, upscalers) facilita experimentar con componentes individuales y comparar cuantizaciones Q4 frente a Q8 en Apple Silicon.
- Automatización offline en entornos sin conexión: al ejecutarse completamente en local, es adecuado para estudios con requisitos de confidencialidad que no pueden subir material a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (tipo MMLU, HumanEval, FVD o similares) en la información disponible. El autor publica tiempos de render medidos en 5.580 Macs (203.240 renders contabilizados, entre el 21 de septiembre y el 20 de diciembre de 2026) para un clip de 5 segundos con sonido sincronizado en calidad Balanced, sobre el pack base de 4 bits (el 8-bit comparte kernels MLX con mayor uso de ancho de banda de memoria):

| Chip Apple Silicon | Memoria unificada | 1024×576 (5 s) mediana | 768×448 (5 s) mediana | 1280×704 (5 s) mediana |
|---|---|---|---|---|
| M5 Ultra | 96–256 GB | 0 min 45 s | 0 min 30 s | 1 min 10 s |
| M5 Max | 36–128 GB | 1 min 20 s | 0 min 50 s | 1 min 50 s |
| M3 Ultra | 96–512 GB | 1 min 50 s | 1 min 05 s | 2 min 30 s |
| M5 Pro | 24–64 GB | 2 min 35 s | 1 min 40 s | 3 min 50 s |
| M4 Max | 36–128 GB | 3 min 15 s | 2 min 00 s | 3 min 50 s |
| M6 (base) | 16–32 GB | 4 min 10 s | 2 min 35 s | 6 min 40 s |
| M3 Max | 36–128 GB | 4 min 10 s | 2 min 30 s | 6 min 20 s |
| M2 Max | 32–96 GB | 4 min 15 s | 2 min 50 s | 6 min 50 s |
| M4 Pro | 24–64 GB | 5 min 40 s | 3 min 35 s | 7 min 50 s |
| M1 Max | 32–64 GB | 6 min 00 s | 3 min 25 s | 8 min 10 s |
| M5 (base) | 16–32 GB | 7 min 00 s | 3 min 45 s | 12 min 40 s |
| M4 (base) | 16–32 GB | 13 min 30 s | 7 min 50 s | 24 min 00 s |

Los tiempos incluyen la carga del modelo. No se proporcionan métricas de calidad objetiva (FVD, CLIP score, MOS de audio) ni comparativas con otros modelos de generación de vídeo.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon (M1 a M6, incluidos M5 Max, M5 Ultra y M6), mediante MLX. No hay soporte CUDA ni CPU x86 documentado.
- Memoria: el autor recomienda 24 GB o más para LoRA de personaje y voces con Q8, y 48 GB o más para el recetario completo de entrenamiento facial de alta calidad. Para Macs de 8 GB y 16 GB, Phosphene usa automáticamente el pack Q4 (`Mrbizarro/ltx-2.5-mlx-q4`), que cabe en 8 GB a 640×384 con unos 4,2 GB de memoria pico.
- Tamaño en disco: 30,0 GB para este repo, más el text encoder Gemma 12B Q4 en repo aparte y el add-on HQ (`Mrbizarro/ltx-2.5-mlx-hq`) para los niveles High, Extend y Keyframes.
- Despliegue: app Phosphene (MIT, DMG, Homebrew `brew install --cask mrbizarro/phosphene/phosphene` o Pinokio). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este runtime MLX.
- Rendimiento: según la tabla anterior, entre 45 segundos (M5 Ultra, 576p) y 24 minutos (M4 base, 720p) por clip de 5 segundos en calidad Balanced. No se publican cifras de throughput por segundo de vídeo generado ni latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duración | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5 MLX Q8 (este repo) | No disponible (repo 30 GB; transformer 20,6 GB en 8-bit) | Clips de 5 s hasta 720p; duración vía `duration_head` | Apple Silicon (MLX) | LTX-2.x Community License | Hugging Face, app Phosphene |
| LTX-2.5 MLX Q4 (`Mrbizarro/ltx-2.5-mlx-q4`) | Mismo modelo base, cuantización 4-bit | Igual; cabe en 8 GB a 640×384 | Apple Silicon (MLX) | LTX-2.x Community License | Hugging Face |
| LTX-2.5 original (`Lightricks/LTX-2.5`) | No disponible en la información | Igual (modelo base) | GPU NVIDIA / CUDA (presumible) | LTX-2.x Community License | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros de modelos de terceros (por ejemplo, otros generadores vídeo+audio) en la información proporcionada, por lo que no se ofrece una comparativa cuantitativa frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Licencia restrictiva: la LTX-2.x Community License Agreement exige una licencia de pago a Lightricks para cualquier uso distinto del no comercial si la entidad factura 10 millones de dólares anuales o más. Es obligatorio aceptar la licencia (gate) para descargar.
- Idioma: el modelo está etiquetado solo para inglés (`en`); no se garantiza calidad con prompts en castellano u otros idiomas.
- Plataforma: solo Apple Silicon con MLX; no es ejecutable en GPUs NVIDIA, AMD ni CPU convencional sin reconversión.
- Cuantización: el transformer está en 8-bit; aunque preserva mejor la identidad facial que Q4, puede introducir degradaciones frente al modelo base en bf16. No se publican métricas de calidad comparativas.
- Memoria: requiere 24 GB o más para el caso de uso principal (LoRA de personaje y voces); los Macs de 16 GB o menos deben usar el pack Q4 con menor resolución.
- Dependencias externas: el text encoder (Gemma 12B Q4) y el add-on HQ se descargan de repos separados; sin ellos el pipeline no funciona completo.
- Riesgo de alucinación visual y de audio: como todo modelo generativo, puede producir artefactos, incoherencias temporales, texto ilegible en escena o audio no sincronizado; no se documentan tasas de fallo.
- Sesgos: no se documenta evaluación de sesgos demográficos ni de contenido; el entrenamiento del modelo base no está descrito en la información disponible.
- Uso comercial: verificar la sección 4 y el anexo A de la licencia antes de desplegar en producción, especialmente para entidades por encima del umbral de ingresos.
- Madurez del ecosistema: el número de descargas (333) y likes (0) es bajo; el soporte depende en gran medida de la app Phosphene del mismo autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mrbizarro/ltx-2.5-mlx-q8
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Variante Q4: https://huggingface.co/Mrbizarro/ltx-2.5-mlx-q4
- Add-on HQ: https://huggingface.co/Mrbizarro/ltx-2.5-mlx-hq
- Text encoder: https://huggingface.co/Mrbizarro/gemma4-12b-ltx25-q4
- App Phosphene: https://phosphene.video/
- Descarga de Phosphene: https://phosphene.video/download/
- Requisitos por RAM en Mac: https://phosphene.video/mac-requirements/
- Benchmarks Apple Silicon: https://phosphene.video/benchmarks/
- Space de benchmarks: https://huggingface.co/spaces/Mrbizarro/apple-silicon-mlx-benchmarks
- Guía para ejecutar LTX-2.5 en Mac: https://phosphene.video/blog/how-to-run-ltx-on-a-mac/
- Flujo FCPXML con Final Cut Pro, DaVinci Resolve y Blender: https://phosphene.video/blog/final-cut-pro-davinci-resolve-blender-ai-workflow-mac/
- Licencia LTX-2.x: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
