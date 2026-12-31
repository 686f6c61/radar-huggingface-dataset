# ddalcu/MiniMax-H3-FL2VA-MLX-Serve-8bit

## Resumen
MiniMax-H3-FL2VA-MLX-Serve-8bit es una conversion cuantizada a 8 bits del checkpoint FL2VA de MiniMax-H3, preparada por el usuario ddalcu para su uso con mlx-serve sobre Apple Silicon. El modelo base, desarrollado por MiniMaxAI, es un modelo de generacion de video y audio (text-to-video y image-text-to-video con salida de audio estereo) basado en una arquitectura DiT (Diffusion Transformer) que denoisa video y audio de forma conjunta en una unica secuencia empaquetada.

La relevancia de este paquete reside en que es autocontenido: reune los pesos, ambos VAE y el tokenizer en un solo directorio, cuando el proyecto original los reparte entre Comfy-Org/MiniMax-H3 (pesos, sin tokenizer) y MiniMaxAI/MiniMax-H3 (tokenizer). Ademas incluye como adaptador el LoRA de aceleracion larryvrh MiniMax-H3 Turbo v4 EMA (step 600), que permite reducir el numero de pasos de muestreo a 4-8.

La cuantizacion aplica un esquema affine de 8 bits con group size 64 sobre los pesos de las matmuls del DiT y del text encoder; las tablas de embedding dispersas, las islas fp32 del checkpoint (proyecciones de patch, cabezas de salida, time embedder) y ambos VAE se mantienen densos. El repo ocupa 71.6 GB y acumula 7248 descargas y 21 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con denoising conjunto de video y audio estereo en una secuencia empaquetada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (solo DiT y text encoder; VAEs e islas fp32 en precision original) |
| Idiomas soportados | no disponible (el tag de idiomas no esta informado en el repo) |
| Licencia | MiniMax H3 Community License Agreement (restriccion territorial: excluye UE, Reino Unido, Corea del Sur y EE. UU.) |
| Formato de pesos | MLX (libreria mlx); LoRA en safetensors (`turbo_lora.safetensors`) |

## Arquitectura y entrenamiento
El modelo emplea un Diffusion Transformer que genera video y audio estereo de forma conjunta: ambas modalidades se empaquetan en una unica secuencia y se denoisan simultaneamente en cada paso de difusion. El paquete incluye dos VAE (uno para video y uno para audio) y el tokenizer, y la generacion se realiza mediante muestreo iterativo (con el LoRA Turbo se recomienda bajar a 4 pasos en dialogos y planos con poco movimiento, y a 6-8 pasos en accion rapida para reducir smearing y ghosting).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esta informacion no aparece en la model card ni en los metadatos proporcionados. La innovacion tecnica destacable del paquete es su cuantizacion en 8 bits con group size 64, que segun el autor reduce la huella de memoria pero no acelera la inferencia, ya que la carga de trabajo esta limitada por computo (aproximadamente 192.000 FLOPs por byte de peso). El LoRA Turbo v4 EMA incluido (step 600, de larryvrh) es un adaptador de aceleracion bajo licencia Apache-2.0 que mlx-serve aplica en tiempo de ejecucion junto con otros LoRA de estilo.

## Capacidades
- Generacion de video a partir de texto (text-to-video) con salida de audio estereo sincronizado.
- Generacion a partir de imagen y texto (image-text-to-video), segun los tags del repositorio.
- Generacion conjunta de video y audio (audio-video-generation) en una sola pasada de denoising.
- Muestreo acelerado mediante el LoRA Turbo incluido (4 pasos para dialogos, 6-8 pasos para accion rapida).
- Aplicacion de LoRA de estilo adicionales junto al LoRA Turbo en tiempo de ejecucion, gestionado por mlx-serve.
- Inferencia nativa en Apple Silicon a traves de mlx-serve.
- Soporte de tool calling, agentes, vision general, matematicas o razonamiento: no disponible (es un modelo de generacion de medio, no un LLM de texto).

## Casos de uso
- Generacion de planos publicitarios en local: el modelo produce video con audio estereo sincronizado a partir de una descripcion textual, lo que evita contratar pipelines de video y audio por separado en prototipos creativos.
- Previsualizacion de storyboards con diálogo: la generacion conjunta de video y audio permite crear clips con voces y ambiente, util en fases tempranas de produccion audiovisual.
- Creacion de contenido para redes sociales en equipos con macOS: al ejecutarse con MLX sobre Apple Silicon, el equipo puede generar clips sin depender de GPU NVIDIA ni de servicios en la nube.
- Iteracion rapida de estilos visuales: el soporte de LoRA de estilo aplicados en tiempo de ejecucion junto al LoRA Turbo permite cambiar la estetica de los clips sin recargar los pesos base.
- Animo de escenas a partir de imagenes: la modalidad image-text-to-video sirve para animar ilustraciones o fotos de producto con audio generado, util en catalogos interactivos.
- Optimizacion de infraestructura de generacion: el paquete autocontenido (pesos, dos VAE y tokenizer en un directorio) simplifica el despliegue en entornos de investigacion que ya usan mlx-serve, eliminando la combinacion de dos repositorios.
- Reduccion de pasos de muestreo en produccion: activar `"turbo": true` con 4 pasos reduce el coste por clip en escenas de dialogo, donde el LoRA Turbo mantiene la calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Repo de 71.6 GB; el checkpoint 8-bit (group size 64) requiere memoria unificada suficiente para cargar el DiT cuantizado, el text encoder cuantizado y los dos VAE densos. No se indica una cifra exacta de VRAM/unified memory en la model card.
- Ejecucion nativa en Apple Silicon mediante mlx-serve; no se proporcionan modelos de GPU recomendados (A100, H100, RTX 4090 u otros).
- No se confirma si cabe en una GPU de consumo; el requisito es memoria unificada de Apple Silicon y no se especifica el minimo.
- Opciones de despliegue: mlx-serve (repositorio del autor, https://github.com/ddalcu/mlx-serve). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete MLX.
- Latencia y throughput: no disponibles. Segun el autor, la cuantizacion reduce la huella de memoria pero no la velocidad, dado que la carga esta limitada por computo (~192.000 FLOPs por byte de peso).
- Para acelerar, activar Turbo en el panel de video de mlx-serve o enviar `"turbo": true` y `"steps": 4` en la peticion; el autor recomienda 6-8 pasos para accion rapida.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la busqueda proporcionada; no disponible.

## Limitaciones y advertencias
- Restriccion territorial de licencia: la MiniMax H3 Community License Agreement define el territorio aplicable como todo el mundo excluyendo la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos, y la seccion V.4 prohibe uso, reproduccion, modificacion, distribucion y exhibicion fuera de ese territorio. En Espana (UE) no esta permitido el uso segun este texto; verificar la jurisdiccion antes de descargar.
- Riesgo de alucinacion visual y artefactos: el autor advierte de smearing y ghosting en accion rapida con pocos pasos, recomendando 6-8 pasos en ese caso.
- La cuantizacion a 8 bits puede introducir perdida de calidad frente al checkpoint original; no se han publicado evaluaciones comparativas.
- Los archivos estan MODIFICADOS respecto al original (transformer y text encoder cuantizados); los VAE y el tokenizer son copias sin modificar.
- No se informa de idiomas soportados ni de sesgos conocidos.
- El paquete depende de mlx-serve y de Apple Silicon; no es portable directamente a CUDA.
- Al actualizar un paquete existente, reemplazar solo `turbo_lora.safetensors` tras descargar el modelo; los pesos base no cambian.

## Enlaces
- Repo Hugging Face: https://huggingface.co/ddalcu/MiniMax-H3-FL2VA-MLX-Serve-8bit
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Repositorio mlx-serve: https://github.com/ddalcu/mlx-serve
- LoRA Turbo v4 EMA (larryvrh): https://huggingface.co/larryvrh/MiniMax-H3-Turbo-Lora
- Archivo LoRA concreto: https://huggingface.co/larryvrh/MiniMax-H3-Turbo-Lora/blob/43a74557ac3f6539db8e0f2a959d03feb7a81480/minimax_h3_turbo_v4_step600_ema.safetensors
- `turbo_lora.safetensors` del paquete: https://huggingface.co/ddalcu/MiniMax-H3-FL2VA-MLX-Serve-8bit/resolve/main/turbo_lora.safetensors
- Repo Comfy-Org/MiniMax-H3 (mencionado en la model card): no disponible como URL directa en la informacion proporcionada
