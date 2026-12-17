# carpedkm/disentangled-subject-to-vid

## Resumen

`carpedkm/disentangled-subject-to-vid` es un conjunto de adaptadores LoRA para generacion de video condicionada por sujeto (subject-to-video) a partir de una imagen de referencia y un prompt de texto. Lo publica el autor `carpedkm` como material complementario de un proyecto aceptado en ECCV 2026 titulado "Learning Zero-Shot Subject-Driven Video Generation Using 1% Compute". El repositorio no contiene pesos completos, sino unicamente los adaptadores entrenados sobre dos backbones distintos: CogVideoX-5B (THUDM) y Wan2.2-TI2V-5B (Wan-AI).

El objetivo del modelo es resolver la generacion de video zero-shot con un sujeto concreto (por ejemplo, un objeto o personaje dado en una sola imagen) manteniendo su identidad a lo largo de los fotogramas y siguiendo una descripcion textual. La relevancia tecnica esta en que los autores afirman haberlo conseguido con aproximadamente un 1 % del coste computacional habitual, mediante adaptadores de bajo rango en lugar de reentrenar los backbones de video.

El repo ocupa 1,2 GB e incluye dos adaptadores: uno de rango 128 para CogVideoX-5B (checkpoint 4000) y otro de rango 32 para Wan2.2-TI2V-5B (step 5200). La libreria declarada es `wan2.2` y el pipeline es `image-to-video`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre backbones de difusion para video (CogVideoX-5B y Wan2.2-TI2V-5B) |
| Parametros totales | No disponible (solo se publican adaptadores; el backbone CogVideoX-5B tiene ~5 mil millones y Wan2.2-TI2V-5B ~5 mil millones segun sus nombres) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (aplica a video, no a texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (los prompts son de texto libre en ingles en los ejemplos) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`pytorch_lora_weights_transformer.safetensors`, `step-5200.safetensors`) |

## Arquitectura y entrenamiento

El modelo no es un backbone propio, sino un par de adaptadores LoRA que se acoplan a dos modelos de difusion para generacion de video. Para CogVideoX-5B se usa un LoRA de rango 128 con receta de entrenamiento conjunto ("joint training recipe") y tamano de dataset fijo, con preset de inferencia a 720 × 480, 49 fotogramas y alpha de LoRA 64. Para Wan2.2-TI2V-5B se usa un LoRA de rango 32 con la guia nativa de primer fotograma (TI2V first-frame guidance), preset de 1280 × 704, 81 fotogramas, image guidance 2.5 y text guidance 5.0.

La innovacion declarada en el titulo del proyecto es conseguir generacion de video condicionada por sujeto en regimen zero-shot con alrededor del 1 % del computo habitual. El articulo asociado es arXiv:2504.17816. No se detallan en la informacion disponible el numero de tokens o clips de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos de difusion). Tampoco se especifica el mecanismo exacto de condicionamiento por imagen de referencia, que reside en el codigo de entrenamiento e inferencia del repositorio de GitHub asociado.

## Capacidades

- Generacion de video condicionada por una imagen de sujeto y un prompt de texto (subject-to-video).
- Preservacion de la identidad del sujeto a lo largo de la secuencia de video en regimen zero-shot.
- Generacion image-to-video mediante los backbones subyacentes (CogVideoX-5B y Wan2.2-TI2V-5B).
- Control de la fidelidad al prompt y a la imagen de referencia mediante guias configurables (image guidance y text guidance en Wan2.2; alpha de LoRA en CogVideoX).
- Soporte de dos backbones alternativos, cada uno con su adaptador emparejado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento.

## Casos de uso

- Publicidad y marketing de producto: dada una foto de un producto (por ejemplo, un coche de juguete), generar clips donde el producto aparezca en escenarios descritos por texto, manteniendo su apariencia. El adaptador de Wan2.2 permite resoluciones de 1280 × 704 y 81 fotogramas, adecuadas para piezas cortas.
- Creacion de contenido para redes sociales: generar videos cortos a partir de una imagen de marca o personaje con prompts textuales, usando el preset de CogVideoX (720 × 480, 49 fotogramas) para iteracion rapida.
- Prototipado de storyboards y prevision de escenas: convertir una imagen de referencia en clips exploratorios para validar ideas antes de producir con pipelines mas costosos.
- Investigacion en generacion de video condicionada por sujeto: el repositorio sirve como referencia reproducible para comparar adaptadores LoRA sobre dos backbones distintos con presets documentados.
- E-commerce y catalogos animados: animar fotos de producto existentes con movimientos descritos por prompt, sin reentrenar el modelo por cada producto.
- Educacion y divulgacion: ilustrar conceptos con clips donde un objeto o personaje concreto actua segun una narracion textual.
- Integracion en pipelines de sintesis de video: el script `s2v.py` permite invocar la inferencia desde linea de comandos y verificar el digest SHA-256 del adaptador, lo que facilita su automatizacion en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, los backbones son de ~5 mil millones de parametros (CogVideoX-5B y Wan2.2-TI2V-5B), por lo que la inferencia requiere GPUs con memoria suficiente para modelos de difusion de video de ese tamano; el adaptador LoRA anade una sobrecarga pequena respecto al backbone.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de los backbones, cabria esperar GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090), pero el autor no lo especifica.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: el proyecto proporciona un script propio (`python s2v.py infer --model cogvideox|wan22 ...`) y codigo de entrenamiento e inferencia en GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `carpedkm/disentangled-subject-to-vid` (adaptadores) | LoRA r128 sobre CogVideoX-5B y r32 sobre Wan2.2-TI2V-5B | Hasta 1280 × 704, 81 fotogramas (Wan2.2) y 720 × 480, 49 fotogramas (CogVideoX) | No disponible | No disponible | Hugging Face + GitHub |
| CogVideoX-5B (THUDM) | ~5 mil millones | No disponible en esta ficha | No disponible | No disponible | Hugging Face |
| Wan2.2-TI2V-5B (Wan-AI) | ~5 mil millones | No disponible en esta ficha | No disponible | No disponible | Hugging Face |

Los datos de los backbones se limitan a lo indicado en la informacion proporcionada; no se dispone de cifras de benchmarks para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio contiene solo pesos de adaptadores; es obligatorio descargar los backbones base (CogVideoX-5B y Wan2.2-TI2V-5B) bajo sus propios terminos.
- Cada adaptador debe emparejarse con su backend correspondiente; no son intercambiables.
- La licencia del repositorio no esta disponible, por lo que el uso comercial no puede confirmarse sin consultar al autor.
- No se documentan sesgos conocidos ni tasas de alucinacion; en modelos de difusion de video el riesgo se traduce en artefactos visuales, perdida de identidad del sujeto o incoherencias temporales.
- El modelo esta orientado a generacion de video; no es un modelo de lenguaje y no soporta tareas de texto, codigo o razonamiento.
- Los idiomas soportados no estan disponibles; los ejemplos usan prompts en ingles.
- El proyecto se presenta como material de investigacion (ECCV 2026); no hay evidencia de validacion en produccion.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que indica un modelo recien publicado y sin adopcion verificada.
- La verificacion de integridad depende de ejecutar `sha256sum -c SHA256SUMS` tras la descarga manual.

## Enlaces

- Hugging Face: https://huggingface.co/carpedkm/disentangled-subject-to-vid
- Proyecto (ECCV 2026): https://carpedkm.github.io/projects/disentangled_sub/
- Codigo y recetas de entrenamiento: https://github.com/carpedkm/disentangled-subject-to-vid
- Articulo: https://arxiv.org/abs/2504.17816
- Backbone CogVideoX-5B: https://huggingface.co/THUDM/CogVideoX-5b
- Backbone Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
