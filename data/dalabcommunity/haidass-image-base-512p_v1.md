# DALabCommunity/Haidass-Image-Base-512p_v1

## Resumen

Haidass-Image-Base-512p v1 es un modelo compacto de generacion de imagenes a partir de texto (text-to-image) desarrollado por DALabCommunity. Su columna vertebral de generacion es un transformer de difusion de flujo unico (single-stream diffusion transformer) de 0,6B de parametros, basado en la arquitectura Qwen-Image-2.1 y entrenado con flow matching, acompanado de un codificador de texto congelado Qwen3-0.6B y un VAE congelado Qwen-Image-2.1.

El modelo se entrena en dos fases, de 256p a 512p, y fue entrenado sobre NPUs Huawei Ascend, lo que lo convierte en una de las pocas alternativas de generacion de imagenes disenadas para el ecosistema Ascend. Su relevancia actual radica en que ofrece un backbone de solo 0,6B de parametros con pesos en safetensors bajo licencia Apache 2.0, lo que facilita el despliegue en entornos con recursos limitados.

La model card reporta resultados en GenEval (PixelGenEva) de 67,0481 y DPG-Bench de 83,9811, y publica pesos en version raw y EMA junto con ajustes de muestreo recomendados (Euler, 50 pasos, CFG 8,0, 512 x 512).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer single-stream basado en Qwen-Image-2.1, entrenado con flow matching |
| Parametros totales | 0,6B en el backbone de generacion (el codificador de texto Qwen3-0.6B y el VAE son componentes congelados adicionales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; la model card recomienda BF16 autocast con actualizaciones de latente en FP32) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint/model.safetensors y checkpoint/ema.safetensors) |

## Arquitectura y entrenamiento

El backbone de generacion es un transformer de difusion de flujo unico (single-stream diffusion transformer) inspirado en Qwen-Image-2.1 y entrenado mediante flow matching. El pipeline completo combina tres componentes: el backbone de generacion (0,6B de parametros), un codificador de texto Qwen3-0.6B congelado y un VAE Qwen-Image-2.1 congelado. El entrenamiento se realizo en dos etapas: primero a 256p y despues un entrenamiento continuado a 512p, ejecutado sobre NPUs Huawei Ascend.

La model card publica dos conjuntos de pesos del mismo checkpoint: `checkpoint/model.safetensors` (pesos raw, usados para la galeria) y `checkpoint/ema.safetensors` (pesos EMA). La configuracion del backbone se detalla en `model_config.json`. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) a resolucion 512 x 512.
- Estilos diversos: la galeria oficial muestra fotografia, paisajes, anime, pintura, pixel art y brick art.
- Muestreo con flow matching y scheduler Euler; la configuracion recomendada es 50 pasos con CFG 8,0.
- Soporte multilingue de prompts en ingles y chino.
- Disponibilidad de pesos raw y EMA para seleccionar el comportamiento de generacion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.

## Casos de uso

- Generacion de ilustraciones para prototipado rapido: con 0,6B de parametros y pesos en BF16, el modelo cabe en GPUs de consumo y permite iterar sobre prompts a 512 x 512 con 50 pasos Euler en entornos de desarrollo sin infraestructura dedicada.
- Creacion de assets para videojuegos indie: la galeria oficial demuestra estilos de pixel art y brick art, utiles para generar sprites, tiles y fondos coherentes con una direccion artistica definida.
- Maquetas y concept art: para equipos de diseno que necesitan explorar variaciones de escena (paisajes, fotografia, pintura) antes de encargar produccion final.
- Generacion de contenido para redes sociales: prompts en ingles o chino con CFG 8,0 y 512 x 512, adecuado para publicaciones cuadradas y variantes rapidas.
- Despliegue en infraestructura Huawei Ascend: al haber sido entrenado sobre NPUs Ascend, es una opcion natural para entornos que ya operan con este hardware y buscan un modelo de generacion con licencia permisiva.
- Investigacion en flow matching y difusion compacta: el par de pesos raw/EMA y la configuracion publicada permiten reproducir la galeria y experimentar con tecnicas de muestreo en un backbone de 0,6B.
- Integracion en demos y Spaces: la model card enlaza una aplicacion publica en Hugging Face Spaces, lo que facilita evaluar el modelo antes de integrarlo en un pipeline propio.

## Benchmarks y rendimiento

| Benchmark | Puntuacion |
|---|---|
| GenEval (PixelGenEva) | 67,0481 |
| DPG-Bench | 83,9811 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 4,8 GB e incluye dos checkpoints (raw y EMA) mas el VAE y el codificador de texto congelados, por lo que la inferencia en BF16 deberia caber en GPUs de consumo con 8-12 GB de VRAM como referencia orientativa.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en NPUs Huawei Ascend; no se documenta hardware de inferencia recomendado.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del backbone (0,6B) y la resolucion de 512 x 512, aunque no se especifican modelos concretos.
- Opciones de despliegue: descarga via `hf download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a difusion). La model card enlaza un Space de Hugging Face como demo.
- Latencia y throughput: no disponibles. La configuracion recomendada es Euler con 50 pasos, CFG 8,0, BF16 autocast y actualizaciones de latente en FP32.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia estructural, el modelo comparte componentes con la familia Qwen-Image (VAE Qwen-Image-2.1 y arquitectura derivada), pero no se han publicado tablas comparativas frente a alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haidass-Image-Base-512p v1 | 0,6B (backbone) | No disponible | GenEval 67,0481; DPG-Bench 83,9811 | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Resolucion fija de 512 x 512 en la configuracion recomendada; no se documenta soporte para resoluciones superiores.
- Idiomas limitados a ingles y chino; no se garantiza calidad con prompts en castellano.
- No se documentan sesgos conocidos, pero al ser un modelo de difusion entrenado con datos no especificados, existe riesgo de sesgos de representacion y de contenido no deseado.
- Riesgo de alucinacion visual: como todo modelo text-to-image, puede generar detalles incoherentes o texto ilegible en las imagenes.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento ni sobre los componentes congelados (Qwen3-0.6B y VAE Qwen-Image-2.1), cuyas licencias propias deben verificarse antes de produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en noviembre de 2026; se trata de un checkpoint muy reciente con poca validacion comunitaria.
- No se documenta el numero de tokens de entrenamiento ni la composicion del dataset, lo que dificulta evaluar la cobertura y la calidad de los datos.
- El entrenamiento en NPUs Ascend puede implicar diferencias de comportamiento al ejecutar en GPUs NVIDIA; no se documenta paridad numerica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Image-Base-512p_v1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/HanWangTJU/Haidass-Image-App
- README en chino: README_zh.md (referenciado en la model card, sin URL directa disponible)
- Galeria de ejemplos y prompts: assets/gallery_prompts.json (referenciado en la model card, sin URL directa disponible)
