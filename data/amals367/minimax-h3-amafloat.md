# AmaLS367/MiniMax-H3-AmaFloat

## Resumen

MiniMax-H3-AmaFloat es una redistribución cuantizada en formato AmaFloat del transformer de 33 000 millones de parámetros de MiniMax H3, un modelo de difusión texto-a-vídeo con generación de audio sincronizado. Lo publica el usuario AmaLS367, autor del formato AmaFloat, y no MiniMax: el repo base es `MiniMaxAI/MiniMax-H3` y la relación declarada es de cuantización.

La aportación diferencial es el formato AmaFloat, una compresión sin pérdida de los pesos BF16 originales: cada capa se mantiene comprimida en VRAM y se restaura a sus valores BF16 exactos justo antes de ejecutarse. El resultado ocupa 46,0 GB en disco frente a los pesos BF16 de referencia (30,6 % menos) y unos 47,0 GB de VRAM frente a 50,5 GB según la ficha del autor, con verificación tensor a tensor.

Es relevante por dos motivos prácticos: reduce el coste de memoria para ejecutar el transformer de 33B en ComfyUI o Diffusers con un único acelerador de gama alta, y sirve como ejemplo de empaquetado de pesos personalizado frente a GGUF o FP8. La contrapartida es la licencia `minimax-h3-community-license-agreement`, que excluye explícitamente su uso en la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos, tanto de los pesos como de los vídeos generados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (pipeline texto-a-vídeo con audio); arquitectura interna detallada no disponible |
| Parámetros totales | 33B en el transformer |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Sin pérdida (los pesos se almacenan comprimidos y se restauran a BF16 exacto); repositorio base en BF16; codificador de texto Qwen3-VL 32B int8 del companion de Comfy-Org |
| Idiomas soportados | No disponibles (los prompts de ejemplo están en inglés) |
| Licencia | `minimax-h3-community-license-agreement` (etiqueta `other`; restricción territorial) |
| Formato de pesos | AmaFloat `.amaf.safetensors` (`minimax_h3_fl2va_bf16.amaf.safetensors` para ComfyUI, `transformer.amaf.safetensors` para Diffusers); safetensors y BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión de 33B perteneciente a MiniMax H3, integrado en el ecosistema Diffusers con el pipeline `text-to-video`. La generación es multimodal en el sentido de que produce imagen en movimiento y banda sonora conjuntamente, guiados por un prompt estructurado en tres campos: `integrated_multimodal_description` (plano, sujeto, cámara e iluminación), `overall_soundscape` (sonido diegético) y `non_diegetic_music` (música no diegética). En los ejemplos publicados se emplean 49 pasos de denoising y 124 fotogramas a 24 fps.

La innovación del repositorio no está en el entrenamiento sino en la representación de los pesos. AmaFloat comprime cada tensor de forma sin pérdida y lo descomprime capa a capa durante la ejecución, de modo que el resultado numérico es idéntico al BF16 de origen. Según el autor, todos los tensores fueron verificados. El repositorio no publica datos sobre volumen de entrenamiento, composición del dataset ni métodos de alineación (RLHF, DPO), y tampoco incluye información sobre cribado de datos o ajuste de instructivo. El repo ocupa 147,7 GB en total porque contiene las dos disposiciones de pesos (ComfyUI y Diffusers), de las que solo se necesita una.

## Capacidades

- Generación de vídeo a partir de texto con resolución de ejemplo 960 × 544, 124 fotogramas y 24 fps.
- Generación de audio sincronizado con la imagen: paisaje sonoro diegético y música no diegética descritos por separado en el prompt.
- Control de cámara y plano a través del texto (tracking shot, push in, plano medio, plano general, profundidad de campo).
- Consistencia de sujeto entre planos: los tres ejemplos mantienen un mismo zorro rojo en escenarios distintos.
- Prompts estructurados de tres campos, con descripción multimodal integrada.
- Integración con ComfyUI mediante nodos AmaFloat y con Diffusers mediante `transformer.amaf.safetensors`.
- No consta soporte de tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo generativo de medios, no un modelo de lenguaje conversacional.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Publicidad y vídeo de producto: generar clips cortos con sonido y música a partir de una ficha de producto y un guion de plano, usando el campo `overall_soundscape` para añadir el sonido de ambiente sin postproducción de audio.
- Prototipado de rodajes y previsualización: sustituir storyboards por clips de 5 segundos (124 fotogramas a 24 fps) para validar encuadres, movimiento de cámara e iluminación antes de rodar.
- Contenido de redes sociales: producción de piezas verticales o cuadradas con música no diegética incluida en una sola pasada, sin recurrir a bancos de audio con licencia aparte.
- Creación de fondos y b-roll para vídeo editorial: planos de paisaje, naturaleza o atmósferas con audio ambiental, donde el modelo destaca por prompts descriptivos detallados.
- Investigación en generación de vídeo y audio conjunto: el formato AmaFloat permite cargar un transformer de 33B en un solo acelerador, lo que facilita experimentos de ablación sobre pasos de denoising, semillas o prompts estructurados con un coste de memoria reducido.
- Prototipado de pipelines en ComfyUI: encadenar el modelo con nodos de escalado, interpolación o VAE para explorar flujos de postproceso, aprovechando que los nodos AmaFloat no requieren compilación y funcionan con driver NVIDIA 550 o superior en Windows y Linux.
- Generación de clips documentales de naturaleza: los ejemplos publicados (zorro en nieve, arroyo de otoño, auroras boreales) muestran un comportamiento sólido en escenas naturales con física plausible de nieve, agua y pelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica objetiva reportada por el autor es de eficiencia de memoria y tamaño:

| Métrica | Valor | Referencia |
|---|---|---|
| Tamaño en disco | 46,0 GB | 30,6 % menor que BF16 |
| VRAM en inferencia | ~47,0 GB (50,5 GB durante el denoising según la insignia) | 29,2 % menos que BF16 |
| Tiempo por clip | ~6 minutos por clip (transformer) en una A100 80 GB | 960 × 544, 124 fotogramas, 24 fps, 49 pasos, seed 42 |

## Requisitos de hardware

- VRAM estimada: unos 47,0 GB en inferencia y 50,5 GB durante el denoising, según el autor. Es imprescindible añadir la memoria del codificador de texto (Qwen3-VL 32B en int8) y de los VAEs, por lo que el total del pipeline supera ampliamente los 60 GB.
- GPU recomendadas: A100 80 GB es la configuración con la que se generaron y midieron todos los clips de ejemplo. Por presupuesto de VRAM, solo aceleradores de 80 GB (A100, H100, H200) o configuraciones multi-GPU pueden alojar el pipeline completo sin estrategias de descarga a RAM.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en ninguna GPU de consumo actual; haría falta offloading agresivo a memoria del sistema, con una penalización de latencia no cuantificada por el autor.
- Requisito de sistema para ComfyUI: GPU NVIDIA con driver 550 o superior, en Windows o Linux.
- Opciones de despliegue: ComfyUI con los nodos AmaFloat y Diffusers. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable al no tratarse de un modelo de lenguaje.
- Latencia y throughput: ~6 minutos por clip en A100 80 GB con 49 pasos; no se publican cifras de throughput por paso ni de latencia en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidad | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 (AmaLS367/AmaFloat) | 33B (transformer) | Texto a vídeo + audio | No disponible | MiniMax H3 community, con exclusión de UE, RU, Corea del Sur y EE. UU. | Hugging Face, 511 descargas, 10 likes |
| MiniMaxAI/MiniMax-H3 (base) | 33B (transformer) | Texto a vídeo + audio | No disponible | MiniMax H3 community (misma) | Hugging Face, modelo oficial |
| Alternativas de vídeo abierto de similar escala | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de rendimiento de otros modelos de vídeo abierto, por lo que la comparación se limita a escala y licencia.

## Limitaciones y advertencias

- Restricción territorial grave: la licencia MiniMax H3 no cubre el uso en la Unión Europea, el Reino Unido, Corea del Sur ni Estados Unidos, y la exclusión se aplica tanto a los pesos como a los vídeos generados con ellos. Un lector en España no puede usar legalmente este modelo ni el material resultante sin revisión legal previa.
- Tamaño del repositorio: 147,7 GB, aunque solo se necesita una de las dos disposiciones de pesos; hay que seleccionar los archivos correctos para no descargar de más.
- El repositorio es una cuantización de terceros (AmaLS367), no una publicación oficial de MiniMax; la trazabilidad y el mantenimiento dependen del autor del formato.
- No hay información sobre sesgos, datos de entrenamiento, composición del dataset ni mitigaciones; los ejemplos publicados se centran en escenas naturales y no permiten inferir el comportamiento en personas, texto en pantalla o escenas sensibles.
- Riesgo de alucinación visual y de artefactos propios de la difusión de vídeo; no se reportan estudios de calidad ni evaluaciones humanas.
- Requisito de hardware elevado: no es ejecutable en GPU de consumo, lo que limita su uso a infraestructura de centro de datos.
- Los prompts de ejemplo son mucho más largos y estructurados que un prompt casual; no está documentado el comportamiento con prompts simples ni con idiomas distintos del inglés.
- No hay información sobre idiomas soportados ni sobre estabilidad de inferencia en lotes o en ejecuciones repetidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/MiniMax-H3-AmaFloat
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Proyecto AmaFloat (GitHub): https://github.com/AmaLS367/AmaFloat
- Nodos AmaFloat para ComfyUI: https://github.com/AmaLS367/AmaFloat/blob/master/comfyui/README.md
- Pesos para ComfyUI: https://huggingface.co/AmaLS367/MiniMax-H3-AmaFloat/resolve/main/minimax_h3_fl2va_bf16.amaf.safetensors
- Pesos para Diffusers: https://huggingface.co/AmaLS367/MiniMax-H3-AmaFloat/resolve/main/transformer.amaf.safetensors
- Codificador de texto y VAEs (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3
