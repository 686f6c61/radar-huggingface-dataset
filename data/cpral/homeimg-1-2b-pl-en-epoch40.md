# cpral/HomeIMG-1.2B-PL-EN-epoch40

## Resumen

HomeIMG-1.2B-PL-EN-epoch40 es un modelo de difusion texto-a-imagen desarrollado por el usuario cpral, concebido como una etapa intermedia dentro de un curriculum de entrenamiento progresivo en resolucion. No es un modelo de proposito general para generar imagenes en resolucion util, sino un checkpoint de investigacion que opera de forma nativa a 96x96 pixeles y que sirve como escalon entre la etapa de 64 px (epoch34) y las futuras etapas de 128 y 256 px. Su interes radica en la tecnica de interpolacion de posiciones RoPE con `rope_ref` 64, que permite que el modelo cubra el mismo campo de 64 posiciones por lado independientemente de la resolucion, evitando que el modelo vea posiciones desconocidas al cambiar de tamano.

El modelo es bilingue polaco-ingles, con 1.235.000.832 parametros totales (unos 1,2B) y una arquitectura de diffusion transformer con entrenamiento por rectified flow. Utiliza un denoiser propio y un text encoder basado en Poziomka-Baza (un modelo de lenguaje de 2B con expertos en int8, congelado durante el entrenamiento). El repositorio ocupa 9,8 GB e incluye pesos en safetensors junto con codigo personalizado (`custom_code`) que requiere `trust_remote_code=True` y una version de diffusers con `AutoencoderKLFlux2`.

La relevancia de esta ficha es doble: por un lado, documenta un experimento abierto sobre escalado de resolucion en modelos de difusion con RoPE interpolado; por otro, advierte con claridad de que el modelo no debe usarse en produccion para imagenes de calidad, ya que a 256 px la escena se repite y los objetos se descomponen en copias multiples, y a 96 px los detalles (caras, texto, objetos pequenos) son solo un esbozo. La licencia es Apache-2.0 para denoiser, refiner y codigo, mientras que el text encoder hereda la licencia de Poziomka-Baza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con flow matching / rectified flow; denoiser de 12 bloques; text encoder Poziomka-Baza (2B, expertos en int8) |
| Parametros totales | 1.235.000.832 |
| Parametros activos | no disponible (no es un MoE en el denoiser; el text encoder usa expertos en int8) |
| Longitud de contexto | no disponible (prompts de texto; sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible para el denoiser; text encoder en bf16 con expertos en int8 |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache-2.0 (denoiser, refiner y codigo); text_encoder sujeto a la licencia de Poziomka-Baza |
| Formato de pesos | safetensors; libreria diffusers con `custom_pipeline` y `trust_remote_code` |

## Arquitectura y entrenamiento

El denoiser es un diffusion transformer de 12 bloques y 1235M de parametros que parte de las weights EMA de HomeIMG-1.2B-PL-EN-epoch34. El entrenamiento sigue el objetivo de rectified flow con `z_t = (1−t)·x + t·ε`, objetivo `ε − x`, perdida MSE y `t ~ logit-normal(0, 1)`, sin desplazamiento de horario, con un 10% de prompts sustituidos por prompt vacio y sin REPA. La innovacion principal de esta etapa es la interpolacion de posiciones RoPE con `rope_ref` 64: las posiciones de los tokens de imagen se escalan de modo que en cada resolucion la imagen cubre el mismo campo de 64 posiciones por lado (el token i de un lado con n tokens tiene posicion `(i + 0,5)·64/n − 0,5`; el espaciado es de unos 10,7 en 96 px, 4 en 256 px y 1 en 1024 px). Los primeros 2560 pasos usaron posiciones enteras y a partir de ahi el entrenamiento se reanudo desde un checkpoint con `rope_ref` 64.

Los datos proceden de QLNI/FLUX-Reason-6M-flux2-latents (5,88 millones de imagenes) reescaladas a 96x96 px: latent de 256 px, decodificador completo FLUX.2, bicubic con antialiasing y reencodificado FLUX.2, dando un latent de 6x6x128. El 50% de los captions estan en polaco (cpral/FLUX-Reason-6M-captions-pl, traducciones automaticas de un modelo de 2B). El entrenamiento duro 6 epocas, 8613 pasos x 4096 = 35,3 millones de muestras, sobre 8x RTX 3090 Ti en bf16, con unas 900-1000 imagenes/s y unas 10 horas. El optimizador combina MuLoCo (8 replicas promediadas cada 64 pasos), Muon (CMuon, lr 3e-3, momentum en bf16, Newton-Schulz cada 3 pasos) y AdamW para el resto. El pipeline se invoca como `AuroraIMG2Pipeline` mediante `custom_pipeline`.

## Capacidades

- Generacion de imagenes texto-a-imagen a 96x96 px (resolucion de entrenamiento) y, con `resolution=`, a otros tamanos cuadrados multiplos de 16.
- Generacion bilingue: acepta prompts en polaco y en ingles.
- Composicion de escenas simples a partir de descripciones textuales, con seed controlable y CFG ajustable (valores de referencia: 50 pasos de Euler, CFG 3,0).
- Salida a 64 px funcional, con menos detalle que a 96 px.
- Salida a 128 px parcialmente usable: la composicion suele seguir el prompt, pero aparecen objetos mas pequenos y a veces copias duplicadas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de generacion de imagenes.
- No dispone de modo thinking, vision de entrada, audio ni otras modalidades.
- Integracion en aplicaciones moviles mediante Nightmare Mobile para HomeIMG (releases en GitHub).

## Casos de uso

- Investigacion sobre escalado de resolucion en difusion: el modelo sirve para estudiar como afecta la interpolacion RoPE (`rope_ref` 64) a la coherencia de la escena al cambiar de resolucion, comparando los grids de 64, 96, 128 y 256 px publicados por el autor.
- Reproduccion de experimentos de curriculum: permite partir de este checkpoint de 96 px para entrenar las siguientes etapas de 128 y 256 px, tal como plantea el plan 64 → 96 → 128 → 256 px.
- Generacion de miniaturas y placeholders: a 96x96 px el modelo produce composiciones reconocibles utiles como iconos o avatares de baja resolucion en prototipos de interfaz.
- Pruebas de pipeline en movil: la integracion en Nightmare Mobile permite validar el flujo completo de inferencia (carga de Poziomka, tokenizer, denoiser) en Android con imagenes de 96 px.
- Docencia y divulgacion: sirve para explicar de forma tangible el funcionamiento de rectified flow, el papel del text encoder congelado y el efecto de las posiciones RoPE en modelos de difusion.
- Generacion de datos sinteticos de baja resolucion para tareas auxiliares (clasificacion gruesa, deteccion de composicion escena-objeto) donde no se requiere detalle fino.
- Evaluacion comparativa de tecnicas de entrenamiento: al documentar el autor la perdida EMA val/loss (0,7021 a 96 px), permite contrastar variantes de optimizador (MuLoCo, Muon) en un entorno reproducible con 8x RTX 3090 Ti.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, etc.) en la informacion disponible. El autor unicamente reporta la perdida de validacion EMA:

| Metrica | Valor | Notas |
|---|---|---|
| EMA val/loss a 96 px | 0,7021 | MSE de velocidad sobre 4096 imagenes reservadas, a 96 px; seguia bajando al final (0,7025 en el paso 8192) |
| EMA val/loss a 64 px (epoch34) | 0,7568 | No comparable con la de 96 px |
| EMA val/loss a 256 px (epoch22) | 0,6170 | No comparable con la de 96 px |
| FD-DINOv2 | no medido | El autor indica explicitamente que no se midio |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,2B parametros en el denoiser y un text encoder de 2B en bf16 (expertos en int8), es razonable esperar varios GB, pero el autor no publica una cifra concreta.
- GPU de entrenamiento documentadas: 8x RTX 3090 Ti en bf16, con unas 900-1000 imagenes/s y unas 10 horas para 6 epocas.
- GPU recomendadas para inferencia: no disponible en la informacion; por tamano, cabe en GPUs de consumo con suficiente VRAM, pero no se confirma un modelo concreto.
- Despliegue: diffusers con `DiffusionPipeline.from_pretrained(..., custom_pipeline=REPO, trust_remote_code=True)`, requiriendo una version de diffusers con `AutoencoderKLFlux2`; tambien existe integracion movil via Nightmare Mobile para HomeIMG.
- Latencia y throughput de inferencia: no disponibles; solo se documenta el throughput de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion nativa | Contexto/idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HomeIMG-1.2B-PL-EN-epoch40 | 1,235B | 96x96 px | pl, en | Apache-2.0 (text encoder con licencia Poziomka) | Hugging Face, 67 descargas |
| HomeIMG-1.2B-PL-EN-epoch34 | 1,235B (12 bloques) | 64x64 px | pl, en | Apache-2.0 | Hugging Face (checkpoint previo) |
| HomeIMG-1.2B-PL-EN-epoch22 | no disponible | 256x256 px | pl, en | Apache-2.0 | Hugging Face (etapa posterior del curriculum) |

No se dispone de datos de benchmarks comparables entre estos checkpoints, ya que las perdidas de validacion no son comparables entre resoluciones. No se han identificado en la informacion proporcionada otros modelos de difusion bilingues pl-en de tamano similar para comparar.

## Limitaciones y advertencias

- Es un checkpoint intermedio de curriculum, no un modelo para generar imagenes en resolucion habitual; el autor lo advierte explicitamente.
- A 96 px hay poco espacio para detalles: caras, texto y objetos pequenos quedan solo esbozados.
- A 256 px el modelo no es usable: la escena se repite y los objetos se descomponen en multiples copias pequenas (varios robots, cometas, zorros) y las fotografias presentan estelas; la interpolacion RoPE no elimino este problema y se requiere entrenamiento en 128 y 256 px.
- A 128 px la composicion suele respetar el prompt, pero los objetos son mas pequenos y a veces aparecen copias duplicadas.
- Los captions en polaco son traducciones automaticas de un modelo de 2B, por lo que heredan los sesgos y errores de ese traductor.
- Riesgo de alucinacion visual y de composiciones incorrectas, propio de un modelo de difusion de baja resolucion y pocas epocas en esta etapa.
- La licencia Apache-2.0 cubre denoiser, refiner y codigo, pero `text_encoder/` incluye pesos de Poziomka-Baza bajo su propia licencia, que debe revisarse para uso comercial.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo del repositorio antes de ejecutarlo en produccion.
- Solo soporta polaco e ingles; no hay soporte documentado de otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch40
- Checkpoint previo (64 px): https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch34
- Checkpoint de 256 px: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch22
- Text encoder Poziomka-Baza: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset de latents: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Codigo de entrenamiento: https://github.com/adamo1139/trenowanie_generatora_obrazkow
- Aplicacion movil Nightmare Mobile para HomeIMG: https://github.com/adamo1139/nightmare-mobile-HomeIMG/releases
