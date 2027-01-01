# kvmduc3/modaliff

## Resumen

Modaliff-L es un modelo de difusion de tokens unificado para generacion any-to-any entre texto, imagenes y audio, desarrollado por Kieu, Do, Le, Kieu, Nguyen y Thin en el marco de un trabajo aceptado como presentacion oral en AAAI 2027 (arXiv:2610.25533). El modelo resuelve la generacion cruzada entre modalidades con un unico denoiser compartido: cada condicion conserva sus tokens nativos (texto 32x256, imagen 1x768, audio 1x512), y las condiciones junto con el objetivo ruidoso se concatenan en una sola secuencia que se denoisa con un transformer compartido.

El denoiser es un DiT-L de 558,6 M de parametros (pesos EMA, 500K pasos de entrenamiento), empaquetado en 4,9 GB junto con el autoencoder de texto y una copia del checkpoint de AudioLDM-S full v2. Un mismo modelo cubre las seis rutas uno-a-uno (texto a imagen, texto a audio, imagen a texto, audio a texto, imagen a audio y audio a imagen) y permite combinar varias condiciones en inferencia mediante composicion de scores.

Su relevancia actual reside en que propone una alternativa compacta y de un solo tronco a los pipelines multimodales habituales, que suelen encadenar varios modelos especializados; la contrapartida es un consumo de VRAM de unos 24 GB al mantener codecs y denoiser simultaneamente en GPU, con licencia no disponible en la ficha de Hugging Face y una dependencia critica del decodificador de audio bajo CC BY-NC-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT-L) unificado sobre tokens concatenados de multiples modalidades; denoiser compartido para todas las rutas |
| Parametros totales | 558,6 M (denoiser DiT-L con pesos EMA, 500K pasos); adicionalmente autoencoder de texto (Qwen3-Embedding-0.6B + Qwen3-1.7B con LoRA) y codecs externos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de contexto convencional; representacion por tokens nativos: texto 32x256, imagen 1x768, audio 1x512 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en la ficha; el checkpoint de AudioLDM-S incluido es CC BY-NC-SA 4.0 (autores originales) |
| Formato de pesos | safetensors (denoiser), config.json, checkpoint .ckpt de AudioLDM-S |

## Arquitectura y entrenamiento

Modaliff emplea difusion de tokens (token diffusion) sobre un unico transformer tipo DiT-L de 558,6 M de parametros. Cada modalidad se tokeniza en su representacion nativa (texto 32x256, imagen 1x768, audio 1x512) y las condiciones se concatenan con el objetivo ruidoso en una sola secuencia, que se denoisa paso a paso. En inferencia se usan 50 pasos DDIM con classifier-free guidance (cond_scale por defecto 6). Varias condiciones pueden combinarse mediante composicion de scores, con pesos configurables por modalidad (por ejemplo text=2.0 y audio=2.0 en modo compuesto).

El texto se codifica y decodifica con un autoencoder propio: Qwen3-Embedding-0.6B como encoder, un resampler Perceiver que produce el latente 32x256 y un decodificador Qwen3-1.7B con LoRA. El decodificador de texto tiene dos estilos de caption, uno tipo COCO ("Caption:") y otro tipo AudioCaps ("Audio caption:"), el segundo usado cuando hay condicion de audio. La imagen usa el encoder CLIP ViT-L/14 y el decodificador Stable unCLIP-small; el audio usa el encoder CLAP y el decodificador AudioLDM-S full v2. Datos de entrenamiento: pares imagen-texto de LAION-Aesthetics, pares audio-texto de AudioCaps, pares imagen-audio de VGGSound e imagenes sintetizadas a partir de captions de AudioCaps (solo para la ruta texto a imagen). No se informa del numero total de tokens ni de si hubo RLHF o DPO; el entrenamiento es de difusion generativa.

## Capacidades

- Generacion texto a imagen, texto a audio, imagen a texto, audio a texto, imagen a audio y audio a imagen con un solo modelo.
- Composicion de condiciones en inferencia (por ejemplo texto y audio simultaneos) mediante composicion de scores con pesos por modalidad.
- Generacion condicionada de audio a 16 kHz en formato [B, 1, T].
- Generacion de captions de imagen en estilo COCO y de captions de audio en estilo AudioCaps.
- No incluye (segun la informacion disponible): tool calling, function calling, agentes, modo de razonamiento o etiquetas think, ni vision sobre video.

## Casos de uso

- Procesado de archivos multimedia en lote: generar captions de imagen y de audio de forma homogenea con el mismo modelo, lo que simplifica el pipeline de etiquetado para bases de datos audiovisuales.
- Prototipado de herramientas creativas: generar imagenes a partir de descripciones de texto y sonidos cortos (lluvia, perro ladrando) sin integrar dos modelos distintos.
- Generacion de imagenes condicionada por paisaje sonoro: la ruta audio a imagen permite producir ilustraciones a partir de grabaciones de ambiente, util en podcasting o audiodescripcion.
- Generacion de audio condicionada por imagen o texto combinados: el modo compuesto permite generar paisajes sonoros que respeten tanto una imagen como una descripcion de texto.
- Investigacion en difusion multimodal: el modelo sirve como referencia reproducible de difusion de tokens con un unico denoiser, con pesos EMA y 500K pasos documentados para experimentos comparativos.
- Enriquecimiento de catalogos: a partir de una imagen de producto se puede obtener una descripcion textual y una propuesta de audio asociado en dos llamadas al mismo pipeline.
- Demostraciones en entornos academicos: el codigo de ejemplo permite probar las seis rutas con unas pocas lineas, adecuado para docencia o pruebas de concepto con una GPU de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 24 GB para inferencia, ya que codecs y denoiser deben permanecer simultaneamente en la GPU.
- GPU recomendadas: A100 de 40/80 GB, H100 o GPU profesionales de 24 GB (L4, RTX A5000/RTX 4090 24 GB al limite). GPU consumer de 8-12 GB no son suficientes si no se reduce el pipeline.
- Cabe en consumer GPU: solo en tarjetas de 24 GB o superiores (RTX 3090, RTX 4090) sujeto a la gestion de memoria del entorno.
- Despliegue: libreria propia `modaliff` con `Modaliff.from_pretrained("kvmduc3/modaliff")`; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI, y el formato de pesos no es GGUF.
- Latencia y throughput: no disponibles; el muestreo por defecto usa 50 pasos DDIM con classifier-free guidance, lo que multiplica el coste computacional por paso.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion suministrada. Por categoria, otros enfoques any-to-any (por ejemplo pipelines encadenados de Stable Diffusion y AudioLDM, o modelos unificados multimodales) no aparecen comparados en la ficha, por lo que la comparativa cuantitativa queda como no disponible.

| Modelo | Parametros | Modalidades | Contexto/tokens | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Modaliff-L | 558,6 M (denoiser) | texto, imagen, audio | n/a (32x256, 1x768, 1x512) | no disponible | Hugging Face kvmduc3/modaliff |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible en la ficha de Hugging Face: no puede asumirse uso comercial sin confirmacion del autor. Ademas, el decodificador de audio incluido (AudioLDM-S full v2) esta bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial del pipeline completo.
- El modelo se apoya en codecs externos (CLIP ViT-L/14, Stable unCLIP-small, CLAP, AudioLDM-S) descargados de repositorios ajenos, con sus propias licencias y riesgos de cambio de disponibilidad.
- Riesgo de alucinacion en las rutas hacia texto: los captions generados pueden describir contenido no presente en la imagen o el audio.
- Sesgos heredados de los datos: LAION-Aesthetics, AudioCaps y VGGSound introducen sesgos de dominio (fotografia estetica, clips de audio cortos) difíciles de controlar.
- No hay informacion sobre idiomas soportados; el texto se maneja a traves de Qwen3 y los captions de referencia son en ingles, por lo que la calidad multilingue no esta garantizada.
- Limitacion de longitud: representacion fija de 32x256 tokens de texto, 1x768 de imagen y 1x512 de audio, sin ventana de contexto extensible documentada.
- Requisito de unos 24 GB de VRAM que impide su despliegue habitual en GPU consumer de gama media.
- Documentacion escasa: no hay datos de benchmarks, cuantizaciones soportadas, throughput ni latencias, lo que dificulta una evaluacion en produccion.
- Modelo con muy baja adopcion (82 descargas, 1 like) y recien publicado (diciembre de 2026): poco testeo externo.

## Enlaces

- Hugging Face: https://huggingface.co/kvmduc3/modaliff
- Pagina del proyecto: https://kvmduc.github.io/modaliff-website/
- Paper arXiv: https://arxiv.org/abs/2610.25533
- AudioLDM (repositorio del decodificador de audio): https://github.com/haoheliu/AudioLDM
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Repositorio de codigo de Modaliff: no disponible (la ficha remite al README de su repositorio)
