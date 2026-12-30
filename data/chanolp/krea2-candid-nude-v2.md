# Chanolp/Krea2-Candid-Nude-v2

## Resumen

Krea2 Candid Nude v2 es un ajuste fino (checkpoint derivado) del modelo de generacion de imagenes Krea 2 Turbo, publicado por el usuario Chanolp. Se trata de un modelo texto-a-imagen especializado en fotografia realista de estilo amateur, con enfasis en textura de piel natural, anatomia y poses de caracter intimo, e incluye tanto contenido SFW como NSFW. El autor presenta una revision v2.1 que mejora poses y posiciones corporales mediante la fusion de un LoRA de pose propio con un coeficiente de 0.8.

El modelo es relevante para desarrolladores y artistas que necesitan un checkpoint afinado para ComposfyUI con requisitos de VRAM flexibles: se distribuye en cuatro o cinco cuantizaciones que van desde bf16 (~25-26 GB) hasta GGUF Q4_0 (~7 GB), lo que permite ejecutarlo desde GPUs de consumo de 8 GB. El repo completo ocupa 136.6 GB y contiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion derivado de Krea 2 Turbo; el encoder de texto asociado es Qwen3-VL-4B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp8, GGUF Q8_0, GGUF Q5_1 (solo v2.1), GGUF Q4_0 |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | Krea 2 Community License Agreement (`krea-2-community-license`) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion proporcionada. El modelo es un ajuste fino del checkpoint Krea 2 Turbo (base `krea/Krea-2-Turbo`), orientado a fotografia candid y amateur con piel realista. La v2.1 incorpora un LoRA de pose propio fusionado en el modelo con un coeficiente de 0.8, lo que mejora la generacion de poses sexuales, posiciones corporales y escenas de caracter intimo, segun el autor.

No hay informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni el uso de tecnicas como RLHF o DPO (conceptos no aplicables a un modelo de difusion). El pipeline de inferencia documentado en ComfyUI usa un scheduler euler/simple, 8 pasos de muestreo y CFG 1, lo que es coherente con un modelo destilado tipo Turbo y permite reducir el coste computacional frente a modelos de 30-50 pasos.

## Capacidades

- Generacion de imagenes texto-a-imagen con calidad fotorrealista en resoluciones 1024x1024, 1024x1536 (vertical) y 1536x1024 (horizontal).
- Generacion de contenido SFW y NSFW, con enfasis en escenas amateurs, cuerpos naturales y texturas de piel detalladas.
- Generacion con 8 pasos de muestreo y CFG 1, lo que permite inferencias rapidas.
- Control de estilos de iluminacion y poses en las imagenes generadas mediante prompt de texto detallado.
- Integracion en ComfyUI mediante el nodo «Load Diffusion Model» (safetensors) o el nodo «Unet Loader (GGUF)» con la extension de molbal/ComfyUI-GGUF.
- Compatibilidad con encoder de texto Qwen3-VL-4B (tipo `krea2`) y VAE `qwen_image_vae.safetensors`.
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades propias de modelos de lenguaje, al no ser un modelo de texto.

## Casos de uso

- Creacion de fotografia artística de autor: el modelo permite generar imagenes fotorrealistas de cuerpo completo con especial enfasis en piel y anatomia, adecuado para proyectos de arte digital o galerías tematicas.
- Produccion de contenido editorial para plataformas para adultos: la especializacion en escenas amateurs y pose facilita la creacion rapida de material visual en vertical 1024x1536 sin necesidad de modelos adicionales de pose.
- Prototipado de personajes en flujos de trabajo de ComfyUI: los prompts de 80-140 palabras con instrucciones de textura de piel permiten iterar rapidamente sobre variaciones de un mismo personaje.
- Generacion de boards de referencia para animacion o ilustracion: las escenas con multiples poses (documentadas en v2.1) sirven como referencia visual para animadores.
- Integracion en pipelines de generacion en lote: ofrece un coste bajo de inferencia (8 pasos, CFG 1) y cuantizaciones de 7-14 GB, adecuado para ejecucion prolongada en GPUs de consumo.
- Investigacion sobre fine-tuning de modelos de difusion: el repo documenta el proceso v2 -> v2.1 con fusion de LoRA a 0.8, lo que sirve de referencia reproducible para experimentos similares.
- Evaluacion de sesgos y contenido sensible: al estar entrenado explicitamente para contenido NSFW, puede emplearse en estudios sobre limites y fallos de modelos de generacion de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun el autor):
  - `bf16` (~25-26 GB): 24-32 GB o mas de VRAM.
  - `fp8` (~13 GB): 16-24 GB de VRAM, con calidad casi identica a bf16.
  - GGUF `Q8_0` (~13-14 GB): calidad cercana a bf16, indicado para Mac o GPUs con menos VRAM.
  - GGUF `Q5_1` (~10 GB, solo v2.1): VRAM baja.
  - GGUF `Q4_0` (~7-7.7 GB): GPU de 8 GB de VRAM.
- GPU recomendadas: A100/H100 para bf16; RTX 3090, RTX 4090 o RTX 4080 para bf16 y fp8; RTX 3060 12 GB, RTX 4060 Ti 16 GB o GPUs Apple con memoria unificada para cuantizaciones GGUF.
- Si cabe en GPU de consumo: si, a partir de 8 GB con GGUF Q4_0.
- Opciones de despliegue: ComfyUI (nodo «Load Diffusion Model» o «Unet Loader (GGUF)»), extension molbal/ComfyUI-GGUF para Krea 2. La extension original city96/ComfyUI-GGUF no carga Krea 2.
- Latencia y throughput estimados: no disponible; los ejemplos usan 8 pasos, CFG 1, euler/simple, lo que indica un coste por imagen reducido.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizaciones | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chanolp/Krea2-Candid-Nude-v2 | texto-a-imagen (diffusion) | bf16, fp8, GGUF Q8_0, Q5_1, Q4_0 | 7-26 GB | Krea 2 Community License | Hugging Face |
| krea/Krea-2-Turbo (modelo base) | texto-a-imagen (diffusion) | no disponible en este contexto | no disponible | Krea 2 Community License | Hugging Face |
| Otros modelos de la familia Krea 2 | texto-a-imagen (diffusion) | no disponible | no disponible | Krea 2 Community License | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado explicitamente para contenido NSFW. Su uso en produccion exige politicas de moderacion y cumplimiento de las normas de la plataforma de despliegue.
- Los ejemplos del autor representan exclusivamente adultos ficticios; la model card prohibe generar contenido de personas reales sin consentimiento, de menores o de caracter ilegal. La responsabilidad legal del output recae sobre el operador.
- Licencia: Krea 2 Community License Agreement; es un modelo derivado de Krea 2, distribuido bajo los mismos terminos. Hay que revisar las clausulas antes de uso comercial; no se detallan en la informacion disponible.
- No hay datos sobre sesgos etnicos o de genero del modelo; el autor menciona «fair skin tone» en el prompt recomendado, lo que sugiere un sesgo hacia pieles claras.
- No se han publicado benchmarks, por lo que no hay evaluacion objetiva de calidad frente a otros checkpoints.
- El modelo se diseñó para ComfyUI; requiere el encoder de texto Qwen3-VL-4B y el VAE qwen_image_vae.safetensors, no documentados como descargables desde el propio repo.
- El repo ocupa 136.6 GB: la descarga completa en un entorno con espacio limitado puede ser problematica.
- La model card no documenta el pipeline de entrenamiento ni la composicion del dataset, lo que dificulta evaluar la reproducibilidad.
- El prompt recomendado incluye el sufijo «Natural realistic skin with true-to-life fair skin tone, visible pores and subtle imperfections, no tan, no oily shine», lo que indica un estilo de piel muy acotado.
- CUADRO DE RIESGO: el modelo no permite controlar fielmente la anatomia en escenas complejas (limitacion habitual en diffusion checkpoints sin ControlNet ni LoRA de pose adicional).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chanolp/Krea2-Candid-Nude-v2
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Extension ComfyUI-GGUF compatible con Krea 2: https://github.com/molbal/ComfyUI-GGUF
- Extension ComfyUI-GGUF original (no carga Krea 2): https://github.com/city96/ComfyUI-GGUF
- Licencia del modelo: archivo `LICENSE` en el repositorio de Hugging Face (https://huggingface.co/Chanolp/Krea2-Candid-Nude-v2/blob/main/LICENSE)
