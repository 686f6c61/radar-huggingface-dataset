# GALACTUS06/omniverse-design-sd3-lora

## Resumen

OMNIVERSE Design Studio — SD3 Medium LoRA es un adaptador de estilo compartido (LoRA) entrenado por OMNIVERSE Labs sobre Stable Diffusion 3 Medium, el modelo de difusion texto-a-imagen de Stability AI. No es un modelo fundacional, sino un adaptador PEFT que se carga sobre los pesos base de SD3 Medium para inducir un estilo visual concreto, activado mediante la palabra clave `omnilab`. El adaptador esta pensado para generar ilustraciones arquitectonicas y estudios de diseno con un lenguaje visual propio (fachadas geometricas, dibujos coloreados sobre papel, estructuras laminares).

El entrenamiento se realizo con Diffusers y PEFT sobre una GPU de consumo (RTX 4090 Laptop), con un conjunto de solo 116 imagenes a 768 × 768, rango 8 y 320 pasos. Es, por tanto, un adaptador ligero y de bajo coste, orientado a experimentacion y docencia mas que a produccion a gran escala. La distribucion se acoge a la Stability AI Community License, con uso no comercial cubierto por la seccion II y requisitos de registro para uso comercial.

El modelo es relevante para desarrolladores e investigadores que quieran evaluar rapidamente como un LoRA de estilo puede modificar la salida de SD3 Medium sin reentrenar el modelo base, y como se integra en pipelines de Diffusers con cuantizacion en fp16 y omision del tercer text encoder para ajustarse a GPUs de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Stable Diffusion 3 Medium (transformer de difusion MMDiT + text encoders CLIP) |
| Parametros totales | no disponible (adaptador LoRA de rango 8; el modelo base SD3 Medium tiene 2.000 millones de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; longitud de prompt limitada por los text encoders CLIP) |
| Tipos de cuantizacion | fp16 recomendado; el modelo base admite fp16 y bf16; no se documentan cuantizaciones GGUF/NF4 para el adaptador |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos; SD3 Medium soporta principalmente ingles) |
| Licencia | Stability AI Community License (stabilityai-ai-community) |
| Formato de pesos | safetensors (PEFT / Diffusers, `transformer.*.lora_A` / `lora_B`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 entrenado con Diffusers y PEFT sobre Stable Diffusion 3 Medium. SD3 Medium es un modelo de difusion con arquitectura MMDiT (Multimodal Diffusion Transformer) que combina un transformer de difusion con tres text encoders (CLIP-L, CLIP-G y T5-XXL); el adaptador se aplica sobre las capas del transformer. El archivo de pesos es `omniverse-expanded-style-sd3.safetensors`, con SHA-256 `ae60029b81b949fd01edde512c74d6b8c2766b974fb4ec37df2ed434794179b2`, y se activa con la palabra clave `omnilab`.

El entrenamiento se realizo sobre una RTX 4090 Laptop con 116 imagenes a 768 × 768, rango 8 y 320 pasos. La fuente de los pesos base es SD3 Medium con configuracion dual-CLIP (sin el tercer text encoder T5), lo que reduce los requisitos de VRAM. No se documentan datos sobre composicion del dataset, tecnicas de RLHF/DPO ni innovaciones de decodificacion; al tratarse de un LoRA de estilo, el entrenamiento se limita a ajuste supervisado sobre pares imagen-prompt. El autor indica que las imagenes de entrenamiento no se redistribuyen.

## Capacidades

- Generacion de imagenes texto-a-imagen con estilo visual inducido mediante el trigger `omnilab`.
- Especializado en ilustracion arquitectonica: fachadas geometricas, estudios de elevacion, dibujos coloreados sobre papel, estructuras laminares.
- Compatible con el pipeline `StableDiffusion3Pipeline` de Diffusers y carga mediante `load_lora_weights`.
- Permite ajuste de fuerza del LoRA (recomendado 0.85) y de los parametros de muestreo (24 pasos, CFG 6.5).
- Soporte de resoluciones de 768 × 768 (recomendada) y 512 × 512 para ahorrar VRAM.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo puramente generativo de imagen.
- Capacidades multilingues no documentadas; los ejemplos de prompt estan en ingles.

## Casos de uso

- Generacion de bocetos arquitectonicos: el LoRA produce estudios de fachada y elevaciones con un lenguaje geometrico consistente, util para exploracion conceptual rapida en estudios de arquitectura.
- Ilustracion editorial de tematica urbana: permite crear imagenes de edificios y estructuras con un estilo homogeneo para articulos, portadas o material divulgativo.
- Docencia sobre difusion y LoRA: al ser un adaptador pequeno (116 imagenes, 320 pasos) y entrenado en una GPU de portatil, sirve como caso de estudio reproducible en cursos de IA generativa.
- Pruebas de integracion en Diffusers: util para validar pipelines de carga de LoRA, gestion de tokens gated y configuracion dual-CLIP en entornos de 16 GB de VRAM.
- Prototipado de estilo para marca: permite evaluar rapidamente si un estilo visual concreto encaja en una identidad de marca antes de invertir en un entrenamiento mayor.
- Generacion de material para presentaciones de diseno: produce imagenes de referencia con estetica controlada para moodboards y presentaciones de proyecto.
- Experimentacion con fuerza de LoRA y CFG: sirve para estudiar como varian los resultados al modificar `weight` y `guidance_scale` en un adaptador de rango bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base SD3 Medium en fp16 requiere aproximadamente 10-12 GB; con `text_encoder_3=None` (dual-CLIP) se ajusta a GPUs de 16 GB, segun las indicaciones del autor.
- GPU recomendadas: RTX 4090, RTX 4080, A100, H100; el propio adaptador se entreno en una RTX 4090 Laptop.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080/4090, RTX 4070 Ti Super) usando dual-CLIP y fp16; a 512 × 512 reduce aun mas el consumo.
- Opciones de despliegue: Diffusers (`StableDiffusion3Pipeline`), con carga del LoRA via `load_lora_weights`; el autor proporciona un notebook de Colab y un repositorio de ejecucion local.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMNIVERSE Design Studio SD3 LoRA | LoRA sobre SD3 Medium | rango 8 (base 2.000 M) | 768 × 768 | Stability AI Community License | Hugging Face, 62 descargas |
| OMNIVERSE Design Studio SD 1.5 LoRA | LoRA sobre SD 1.5 | no disponible | no disponible | no disponible | Hugging Face (repo del mismo autor) |
| OMNIVERSE Design Studio SD 2.1 LoRA | LoRA sobre SD 2.1 | no disponible | no disponible | no disponible | Hugging Face (repo del mismo autor) |
| Stable Diffusion 3 Medium (base) | Modelo fundacional texto-a-imagen | 2.000 M | no disponible | Stability AI Community License | Hugging Face (gated) |

## Limitaciones y advertencias

- Es un adaptador de estilo, no un modelo generalista: fuera del dominio arquitectonico y del trigger `omnilab` su efecto es limitado o impredecible.
- Entrenado con solo 116 imagenes y 320 pasos: riesgo de sobreajuste al estilo y baja diversidad de composiciones.
- No se documentan sesgos conocidos, pero al heredar el modelo base SD3 Medium puede reproducir sesgos de representacion presentes en sus datos de entrenamiento.
- Riesgo de alucinacion visual: puede generar estructuras arquitectonicas fisicamente imposibles o incoherentes.
- Licencia restrictiva para uso comercial: la Stability AI Community License exige registro en stability.ai/community-license para uso comercial y licencia Enterprise para organizaciones con ingresos anuales superiores a 1.000.000 USD.
- Prohibido usar las salidas para crear o mejorar modelos generativos fundacionales fuera de lo permitido por el acuerdo.
- El modelo base SD3 Medium es gated: requiere aceptar la licencia en Hugging Face y pasar un token.
- No se redistribuyen las imagenes de entrenamiento; la reproducibilidad del estilo depende del checkpoint publicado.
- Idiomas no documentados; los prompts de ejemplo estan en ingles, por lo que el rendimiento en castellano no esta verificado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/GALACTUS06/omniverse-design-sd3-lora
- Modelo base SD3 Medium: https://huggingface.co/stabilityai/stable-diffusion-3-medium-diffusers
- Licencia del modelo base: https://huggingface.co/stabilityai/stable-diffusion-3-medium/blob/main/LICENSE.md
- Registro de licencia comunitaria: https://stability.ai/community-license
- Guia para principiantes: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/BEGINNER_GUIDE_EN.md
- Notebook de Colab: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/OMNIVERSE_Design_Studio.ipynb
- Ejecucion local: https://huggingface.co/GALACTUS06/omniverse-design-studio-local
- Space de demostracion: https://huggingface.co/spaces/GALACTUS06/omniverse-design-studio
- LoRAs companeros SD 1.5: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora
- LoRA companero SD 2.1: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora
