# FrugalSDCPP/LTX-2.5-Distilled-INT8-INT4

## Resumen

LTX-2.5-Distilled-INT8-INT4 es una cuantizacion no oficial del modelo de generacion de video Lightricks/LTX-2.5 en su variante destilada de 22.000 millones de parametros, publicada por el usuario FrugalSDCPP para el runtime stable-diffusion.cpp (FrugalSDCPP). El modelo original genera video con audio sincronizado a partir de texto, de una imagen inicial o entre una primera y una ultima imagen; la cuantizacion reduce el peso en disco y en memoria para que la inferencia quepa en tarjetas graficas de consumo con 8 GB de VRAM.

La publicacion incluye pesos de difusion en INT8 (23,49 GB) e INT4 (14,21 GB), un codificador de texto Gemma 4 de 12.000 millones de parametros cuantizado en INT8/INT4, y los VAE de video y audio mas un upscaler latente x2 en bf16. Todo el conjunto ocupa 39,2 GB en el repositorio.

Es relevante porque acerca un modelo de video-audio de escala 22B a hardware consumer: segun el autor, una generacion de 5 segundos a 1280x704 con sonido tarda 161 s en INT8 y 136 s en INT4 sobre una RTX 5060 de 8 GB. No es una release oficial de Lightricks y hereda la licencia comunitaria LTX-2.x, con umbrales comerciales que afectan a empresas con ingresos anuales iguales o superiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para generacion de video y audio (modelo base Lightricks/LTX-2.5 destilado, 22B); codificador de texto Gemma 4 12B; VAE de video y VAE de audio |
| Parametros totales | 22.000 millones (modelo de difusion) + 12.000 millones (codificador de texto Gemma 4) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 y INT4 (esquema `comfy_quant` de ComfyUI, convrot); VAE y upscaler en bf16; modelo original bf16 |
| Idiomas soportados | no disponible |
| Licencia | LTX-2.x Community License Agreement (licencia "other", con secciones 4 y 6 y restricciones del anexo A) |
| Formato de pesos | safetensors (INT8/INT4 en `diffusion_models` y `text_encoders`; bf16 en `vae` y `latent_upscale_models`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Lightricks/LTX-2.5 en version destilada, con un backbone de difusion de 22.000 millones de parametros que genera simultaneamente video y audio. La cuantizacion parte directamente de los pesos bf16 originales de Lightricks, no de una copia ya comprimida en fp8, y produce dos variantes: INT8 mas fiel al original y INT4, la mas pequena, en la que "la escena se mantiene" pero los detalles finos pueden diferir. El codificador de texto es Gemma 4 de 12.000 millones de parametros, tambien cuantizado a INT8 e INT4.

El pipeline usa dos VAE (video y audio) y un upscaler latente espacial x2 opcional. Segun el autor, los VAE y el upscaler de LTX-2.5 son identicos byte a byte a los de LTX-2.3, salvo el texto de licencia incrustado. El aviso de la model card indica que el nuevo decodificador de video de LTX-2.5 (`ltx-2.5-video-vae-bf16`) no es utilizado por el programa FrugalSDCPP. Los archivos emplean el layout `comfy_quant` de ComfyUI (convrot) y solo han sido verificados en FrugalSDCPP. No hay datos publicados sobre corpus de entrenamiento, tokens, RLHF/DPO ni innovaciones tecnicas adicionales. La liberacion se esta completando: a fecha del 2 de enero de 2027 el autor advierte de que los archivos que faltan llegaran en horas.

## Capacidades

- Generacion de video con audio sincronizado a partir de texto (text-to-video).
- Generacion a partir de una imagen inicial (image-to-video).
- Generacion entre una primera y una ultima imagen (first-last frame).
- Generacion de voz hablada: se introducen las palabras entre comillas en el prompt; la cara hablante requiere 1024 px o no aplicar upscaler.
- Control de duracion y resolucion segun los datos publicados (hasta 12 s a 1280x704 en 8 GB; 20 s no caben en 8 GB).
- Soporte de upscaling latente espacial x2 mediante archivo opcional.
- No se documentan tool calling, agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Prototipado de video corto en equipos con GPU de 8 GB: generar clips de 5 a 12 segundos a 1280x704 con audio en cuentas de consumo (RTX 5060/3060/4060), con tiempos de 136 a 257 s por clip.
- Animacion de storyboards y pitch decks: alimentar una imagen fija como primer fotograma y obtener una toma en movimiento con ambiente sonoro antes de llevarla a produccion.
- Generacion de personajes que hablan en demos de producto: el prompt con las palabras entre comillas permite pruebas de dialogo a baja escala sin montaje de sonido posterior.
- Creacion de contenido para redes en trabajo por lotes: con 8 pasos de inferencia y CFG 1 la destilacion permite generar varios clips por hora en una sola GPU consumer.
- Recreacion de transiciones entre dos fotogramas (first-last frame) para material de montaje o efectos de continuidad.
- Investigacion sobre cuantizacion en modelos de difusion de video: comparar calidad y velocidad entre bf16, INT8 e INT4 con el mismo pipeline y configuracion de 8 pasos.
- Evaluacion de pipelines de difusion en `stable-diffusion.cpp`: los archivos usan el layout `comfy_quant` y permiten probar compatibilidad con herramientas que adoptan ese formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor si publica mediciones de velocidad en una GeForce RTX 5060 de 8 GB con Core i3-12100F y 64 GB de RAM, CUDA, a 1280x704 con sonido:

| Tarea | INT8 | INT4 |
|---|---|---|
| 5 segundos desde texto (primer video tras arrancar) | 161 s | 136 s |
| 10 segundos desde una imagen inicial | 205 s | no disponible |
| 12 segundos desde texto | 257 s | no disponible |

Configuracion recomendada: 8 pasos de inferencia, CFG 1, 24 fps. Una generacion de 5 s a 1024x1024 desde una imagen con el archivo INT8 tardo 204 s con seed 4.

## Requisitos de hardware

- VRAM: minimo 8 GB para el modelo de difusion cuantizado en INT8 o INT4 (el propio autor indica que 20 segundos a 1280x704 no caben en 8 GB).
- RAM del sistema: 48 GB o mas para INT8; 32 GB para INT4 (recomendacion del autor).
- GPU recomendadas: RTX 5060 8 GB (medida de referencia); el requisito declarado es cualquier GPU con 8 GB. Para INT8 sin compresion adicional conviene aritmetica INT8 en RTX 40/50, Ada o Hopper; no se han publicado pruebas en A100/H100.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas (segun el autor).
- Opciones de despliegue: FrugalSDCPP (Windows y Linux, version 0.4.0 o superior) es el unico runtime verificado; este nombre se asocia al proyecto `stable-diffusion.cpp`. El autor no ha probado ComfyUI ni vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de difusion de esta naturaleza.
- Latencia y throughput orientativos: ver tabla de rendimiento anterior; no hay mediciones en otras GPU publicadas.
- Almacenamiento: 39,2 GB para el repositorio completo (23,49 GB INT8 o 14,21 GB INT4 de difusion, mas 15,35 GB INT8 o 9,88 GB INT4 de codificador de texto, 1,45 GB y 0,36 GB de VAE, 1,00 GB de upscaler opcional).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5 (bf16, Lightricks) | 22B destilado | no disponible | no disponible | LTX-2.x Community | Oficial, Hugging Face |
| LTX-2.5-Distilled-INT8-INT4 (este) | 22B + Gemma 4 12B | no disponible | 161 s (5 s desde texto, 1280x704, INT8) | LTX-2.x Community | No oficial, Hugging Face |
| LTX-2.3 | no disponible | no disponible | no disponible | licencia anterior de LTX-2.3 | Oficial, Hugging Face |

No se han encontrado en la informacion disponibles mediciones comparativas con otros modelos de generacion de video de su categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion y artefactos visuales: la cuantizacion INT4 puede alterar detalles pequenos segun el autor; no hay evaluacion cuantitativa de fidelidad al bf16.
- El uso solo se ha verificado en FrugalSDCPP; no hay pruebas publicadas con ComfyUI ni con otros pipelines.
- La inferencia se limita por memoria: 20 s a 1280x704 no entran en 8 GB; ademas, INT8 exige al menos 48 GB de RAM del sistema.
- Restricciones de licencia: empresas con ingresos anuales de 10 millones de dolares o mas necesitan una licencia de pago de Lightricks antes de usar estos archivos; los consumidores estan sujetos a las secciones 4 y 6 y a las restricciones del anexo A.
- Obliga a etiquetar los videos como hechos por IA y a no imitar a personas reales sin consentimiento; no se deben eliminar marcas de origen.
- El release no es oficial de Lightricks y no esta respaldado por el autor del modelo.
- El codificador de texto es Gemma 4 12B; los datos de idioma no estan publicados, por lo que el comportamiento multilingue no esta documentado.
- El decodificador nuevo de video de LTX-2.5 no se utiliza en FrugalSDCPP, con lo que el pipeline no aprovecha esa pieza.
- Marca temporal de la ficha: los enlaces pueden estar incompletos en el momento de la publicacion (el 2 de enero de 2027 el autor seguia subiendo archivos).
- Todas las mediciones de rendimiento provienen de una sola configuracion de hardware (RTX 5060 de 8 GB, Core i3-12100F, 64 GB de RAM).

## Enlaces

- Repositorio del modelo: https://huggingface.co/FrugalSDCPP/LTX-2.5-Distilled-INT8-INT4
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Arbol de archivos del modelo base (pesos bf16): https://huggingface.co/Lightricks/LTX-2.5/tree/main
- Licencia del modelo: https://huggingface.co/FrugalSDCPP/LTX-2.5-Distilled-INT8-INT4/blob/main/LICENSE
- Texto completo de la licencia LTX-2.x: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Runtime FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
