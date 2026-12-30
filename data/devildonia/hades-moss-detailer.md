# DeVilDoNia/HaDeS-MOSS-Detailer

## Resumen

HaDeS-MOSS-Detailer v0.1 es un LoRA de 28,3 MB desarrollado por DeVilDoNia para los modelos de generacion de imagen MOSS-Image Base y MOSS-Image SFT de OpenMOSS Team. Su funcion es anadir detalle fino y textura (poros y lineas de piel, tejidos, fibras de cuerda, pelaje, piedra) sobre imagenes generadas, manteniendo la composicion y los colores originales. Se aplica como adaptador sobre el modelo base con una fuerza recomendada de entre 0,3 y 0,7.

El LoRA surge como primer checkpoint de un entrenamiento de consistencia por fases (PCM) orientado a crear un turbo que conservase el CFG real; al usarse solo con pasos completos resulto aportar textura sin alterar la imagen, y por eso se publica como detailer. Es relevante para flujos de trabajo en ComfyUI que busquen mejoras de microdetalle sin reestilizar la generacion.

El archivo publicado tiene rango 16, aplica sobre las capas 24 a 41 y se guarda en fp16. Su licencia Apache 2.0 permite uso comercial. El modelo esta diseñado para renders con pasos completos (25 pasos medidos, CFG 2,5, sampler `er_sde / simple`, shift 5,0), no para combinarse con LoRA turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MOSS-Image; rank 16, capas 24–41 |
| Parametros totales | No disponible (archivo de 28,3 MB en fp16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de generacion de imagen) |
| Tipos de cuantizacion | No disponible; pesos en fp16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single file VAEs/ComfyUI) |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 16 aplicado sobre las capas 24 a 41 del modelo MOSS-Image Base, entrenado con el script `tools/moss_pcm_train.py` de HaDeS MOSS Suite. El metodo parte de un esquema de consistencia por fases (PCM, variante PCD*) adaptado a flow matching, con MOSS-Image Base actuando como profesor y alumno, 8 fases tomadas del calendario estandar `euler / simple` de 8 pasos, el paso del profesor sin CFG y un 10 % de condicion dropout para que el CFG real siga funcionando. No se emplearon los pesos de PCM, solo su formulacion metodologica (Wang et al., 2024).

El entrenamiento se realizo con tasa de aprendizaje 2e-5, batch 16, resolucion 512 px, sobre 2.048 imagenes generadas por MOSS-Image Base a 25 pasos (procedentes del entrenamiento de Turbo v2.0). El archivo publicado corresponde a la actualizacion 1.000 (4,3 s por actualizacion en una RTX 5090); checkpoints posteriores no resultaron mejores. Se guarda en fp16 porque ComfyUI aplica los LoRA en fp16 en esa GPU, de modo que la exportacion fp32 entrenada da el mismo calculo.

## Capacidades

- Generacion de imagen mediante adaptador LoRA sobre MOSS-Image Base y MOSS-Image SFT.
- Aumento de microdetalle y textura: poros y lineas de piel, tejidos, fibras de cuerda, pelaje y piedra.
- Conservacion de composicion y color: la saturacion se mantiene en torno al 1 % en ambos conjuntos de prueba.
- Aplicable con fuerzas graduadas de 0,3 (toque ligero), 0,5 (por defecto) y 0,7 (textura claramente mayor).
- Compatible con ComfyUI mediante nodos estandar (`LoraLoaderModelOnly` + `KSampler`) y con HaDeS MOSS Suite (`MOSS KSampler`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de difusion para text-to-image.
- No incluye capacidades multilingues ni de audio identificadas en la informacion disponible.

## Casos de uso

- Renderizado fotorrealista de retratos: aplicar el LoRA a 0,5 sobre MOSS-Image Base mejora la nitidez de poros y lineas de piel (x1,08 de nitidez en un conjunto de 8 escenas) sin alterar color ni composicion.
- Ilustracion de producto o ropa: refuerza tramas de tejido en renders de 1024 x 1024 con 25 pasos y CFG 2,5; util en catalogos que requieren macrotextura creible.
- Escenas de fantasia o naturaleza: anade detalle en cuerdas, pelaje y roca con un incremento de nitidez x1,10 a fuerza 0,5 sobre 12 prompts de Base.
- Refinado en pipelines ComfyUI: se inserta como nodo `LoraLoaderModelOnly` antes del `KSampler` sin reentrenar ni modificar el modelo base, integrable en flujos existentes.
- Generacion de variantes con SFT: sobre MOSS-Image SFT a 0,5 mejora el detalle manteniendo su look propio (x1,11 de nitidez en 8 escenas a 1344 x 1792).
- Optimizacion de renders high-res: el LoRA ha sido medido hasta 1344 x 1792; adecuado para ilustracion editorial que necesite capas finas de textura sin reestilizar la paleta.
- Uso con API de Comfy: los archivos van acompanados de un workflow con nodos core (publicado en Civitai) para reproducir los ajustes medidos sin configuracion adicional.

## Benchmarks y rendimiento

Datos medidos por el autor comparando la misma imagen, prompt y semilla con y sin Detailer. La nitidez es la relacion entre la desviacion del laplaciano; MAE es el cambio medio de pixel a 512 px (escala 0–255). Referencia: MOSS-Image Base a 25 vs 50 pasos difiere en MAE 10,5 para los mismos prompts.

| Conjunto | Modelo | Fuerza | Cambio (MAE) | Nitidez | Saturacion |
|---|---|---:|---:|---:|---:|
| 12 prompts, semilla 1001, 1024x1024 | Base | 0,3 / 0,5 / 0,7 | 4,4 / 5,2 / 7,2 | x1,05 / x1,10 / x1,21 | x0,99 / x0,99 / x1,01 |
| 12 prompts, semilla 1001, 1024x1024 | SFT | 0,3 / 0,5 / 0,7 | 4,4 / 6,3 / 8,1 | x1,02 / x1,06 / x1,11 | x0,99 / x1,01 / x1,01 |
| 8 escenas, semilla 1200, 1344x1792 | Base | 0,5 | 6,3 | x1,08 | x1,01 |
| 8 escenas, semilla 1200, 1344x1792 | SFT | 0,5 | 6,7 | x1,11 | x1,01 |

Escalera de fuerza en dos escenas (0,3 / 0,7): Base nitidez x0,98 / x1,12 y saturacion x1,05 / x1,08; SFT nitidez x1,03 / x1,18 y saturacion x1,00 / x1,00.

No medidos: otros samplers y conteos de pasos, tamanos superiores a 1344 x 1792, finetunes y merges, img2img, editing y MOSS Control.

## Requisitos de hardware

- VRAM: no disponible de forma aislada; el LoRA pesa 28,3 MB en fp16, pero la inferencia requiere cargar MOSS-Image (archivos `moss_image_base_bf16` o `moss_image_sft_bf16`), el codificador de texto Qwen3.5-9B (`moss_image`) y el VAE FLUX.2.
- GPU recomendadas: no disponible. El autor midio el entrenamiento en una RTX 5090 (4,3 s por actualizacion).
- Inferencia en consumer GPU: no especificado; la combinacion del modelo base con codificador de texto 9B exige VRAM considerable (dato concreto no disponible).
- Despliegue: ComfyUI con nodos estandar (`LoraLoaderModelOnly` + `KSampler`) o HaDeS MOSS Suite (`MOSS KSampler`); otros backends como vLLM, TGI u Ollama no aplican a difusion de imagen.
- Latencia y throughput: no disponibles para el Detailer; los ajustes medidos usan 25 pasos, CFG 2,5, `er_sde / simple`, shift 5,0.
- Con LoRA turbo (8 pasos, CFG 1) el efecto es minimo (alrededor del 3 % mas de nitidez a fuerza 0,5); disenado para renders de pasos completos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaDeS-MOSS-Detailer v0.1 | LoRA r16 sobre MOSS-Image | 28,3 MB (fp16) | Hasta 1344 x 1792 | Apache 2.0 | Hugging Face, Civitai |
| MOSS-Image Base / SFT (sin Detailer) | Modelo de difusion completo | No disponible | No disponible | Apache 2.0 | OpenMOSS Team / Comfy-Org |
| HaDeS MOSS Turbo v2.0 | LoRA turbo (8 pasos) | No disponible | No disponible | No disponible | HaDeS MOSS Suite |
| MOSS Control | Adaptador de control | No disponible | No medido con Detailer | No disponible | No disponible |

La comparativa de metricas con alternativas equivalentes de detailer no esta disponible. Los datos del autor muestran que el Detailer eleva la nitidez sin cambiar el modelado ni el estilo, frente a los LoRA turbo que reducen el efecto al operar en 8 pasos.

## Limitaciones y advertencias

- Riesgo de alucinacion local: siendo un LoRA del modelo, puede introducir objetos no solicitados; en SFT aparecieron unas tijeras a fuerza 0,5 y se modifico una marca y ventana de reloj inventadas.
- Deriva ocasional de la escena: en una prueba de Base la escena del pan mostro MAE 23,4 y ligera perdida de saturacion.
- Rango de fuerza: por debajo de 0,3 el efecto es leve; por encima de 0,7 no esta caracterizado y la saturacion de Base subio 5–8 %.
- Ajustes no medidos: otros samplers, conteos de pasos distintos de 25, resoluciones superiores a 1344 x 1792, finetunes, merges, img2img, editing y MOSS Control.
- Interaccion con turbo: con LoRA turbo a 8 pasos y CFG 1 el beneficio cae a ~3 % de nitidez.
- Recomendacion de uso: no aplica con LoRA turbo; el autor lo disena para pasos completos y CFG real.
- Licencia Apache 2.0: uso comercial permitido; atribucion y avisos de licencia requeridos segun la licencia.
- Idioma: sin informacion sobre cobertura linguistica de prompts, mas alla del modelo base.
- Sesgos: no documentados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/DeVilDoNia/HaDeS-MOSS-Detailer
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Pesos Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image
- Repositorio HaDeS MOSS Suite: https://github.com/Devildonia/HaDeS-MOSS-Suite
- Resultados y scripts: https://github.com/Devildonia/HaDeS-MOSS-Suite/blob/main/tools/RESULTS.md
- Paper PCM (Wang et al., 2024): https://arxiv.org/abs/2405.18407
- Publicacion en Civitai: no disponible (enlace no incluido en la model card).
