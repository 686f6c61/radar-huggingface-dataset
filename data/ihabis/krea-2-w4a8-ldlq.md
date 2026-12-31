# IHaBiS/Krea-2-W4A8-LDLQ

## Resumen

Krea-2 W4A8 LDLQ es una comprobacion de pesos cuantizados de Krea-2 (variantes Raw y Turbo) en formato nativo `asym_w4a8_int8` de ComfyUI. La publica el usuario IHaBiS sobre el modelo base `Comfy-Org/Krea-2` y se distribuye como dos ficheros safetensors: `krea2_raw-w4a8_ldlq.safetensors` (7,61 GiB) y `krea2_turbo-w4a8_ldlq.safetensors` (8,21 GiB), frente a los 24,48 GiB del checkpoint BF16 de referencia.

La cuantizacion combina pesos de 4 bits agrupados con activaciones INT8 dinamicas y una base ConvRot de Hadamard regular, aplicando el metodo LDLQ con la herramienta ComfyUI-FITQ del mismo autor. El resultado es un modelo de difusion para generacion de imagenes que se carga directamente en `ComfyUI/models/diffusion_models/` sin nodos personalizados, requisito util para ejecutar Krea-2 en GPU de gama media como la RTX 3060 de 12 GB.

Su relevancia es practica: reduce aproximadamente un 69% el tamano del checkpoint respecto a BF16 y permite inferencia en 12 GB de VRAM, a costa de una perdida de fidelidad medible (PSNR de 29,12 dB en Raw a 20 pasos y 14,33 dB en Turbo a 8 pasos frente a la referencia BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de difusion (cuantizacion W4A8 `asym_w4a8_int8` con base ConvRot; arquitectura interna del base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 asimetrico: pesos de 4 bits agrupados y activaciones INT8 dinamicas, con basis ConvRot (Regular-Hadamard) y LDLQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (nativo ComfyUI, layout `AsymW4A8Int8Layout` de `comfy-kitchen`) |

## Arquitectura y entrenamiento

Los ficheros incluidos son checkpoints de cuantizacion, no modelos entrenados desde cero. El proceso parte de Krea-2 Raw y Krea-2 Turbo de `Comfy-Org/Krea-2` y aplica cuantizacion post-entrenamiento con ComfyUI-FITQ: pesos de 4 bits agrupados, activaciones INT8 dinamicas y una basis rotacional ConvRot (Hadamard regular) que reduce valores atipicos antes de cuantizar. El paso de optimizacion de errores usa LDLQ sobre matriz Hessiana, lo que inserta la informacion de calibracion en el error de cuantizacion.

El autor declara una evaluacion fuera de distribucion (OOD) sobre un prompt no visto durante la calibracion Hessiana, un escenario de floristeria de Tokio a pleno sol con semilla 20261228, comparando tres configuraciones en la misma RTX 3060 de 12 GB.

## Capacidades

- Generacion de imagenes con Krea-2 Raw en 20 pasos de muestreo (`euler/simple`, CFG 1.0).
- Generacion de imagenes con Krea-2 Turbo en 8 pasos, orientada a baja latencia.
- Carga directa en ComfyUI como modelo de difusion sin nodos personalizados, usando el layout `AsymW4A8Int8Layout` de `comfy-kitchen`.
- Ejecucion en GPU consumer de 12 GB de VRAM, con checkpoints de 7,61 GiB y 8,21 GiB.
- Requiere modelos acompanantes del mismo repositorio base: codificador de texto `qwen3vl_4b_int8_convrot.safetensors` y VAE `qwen_image_vae.safetensors`.
- No soporta texto generativo, tool calling, agentes, vision ni audio: es un modelo de difusion para imagenes.

## Casos de uso

- Generacion de imagenes en equipos consumer: los checkpoints de 7,61 y 8,21 GiB caben en una RTX 3060 de 12 GB junto con el codificador de texto INT8 y el VAE, lo que permite flujos de difusion que con el BF16 de 24,48 GiB no arrancarian.
- Iteracion rapida de prompts con la variante Turbo: 8 pasos y 75,6 s por imagen a 1024x1024 en RTX 3060, adecuado para explorar composiciones antes de un render final.
- Prototipado de pipelines ComfyUI: al ser un fichero nativo sin nodos extra, se integra en flujos existentes copiandolo en `ComfyUI/models/diffusion_models/` y seleccionando el cargador estandar.
- Despliegue en servidores con VRAM limitada: en GPUs de 16 o 24 GB permite mayor concurrencia o resoluciones superiores a 1024x1024 al liberar memoria frente a BF16.
- Evaluacion comparativa de cuantizacion: los mapas de diferencia OOD publicados en el repo sirven para medir la degradacion de W4A8 frente a INT8 ConvRot antes de adoptar el formato en produccion.
- Generacion por lotes en entornos sin GPU de datacenter: con el checkpoint Raw a 20 pasos y 186,3 s por imagen se pueden lanzar colas nocturnas en estaciones de trabajo con una unica GPU consumer.

## Benchmarks y rendimiento

Evaluacion OOD a 1024x1024, sampler `euler/simple`, CFG 1.0, RTX 3060 de 12 GB, frente a una referencia BF16 y a INT8 ConvRot (LDLQ).

Krea-2 Raw (20 pasos):

| Modelo | Tamano | KSampler | PSNR vs BF16 | WinSSIM vs BF16 | MAE vs BF16 |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 24,48 GiB | 95,5 s | — | 1,0000 | 0,00 |
| INT8 ConvRot (LDLQ) | 12,56 GiB | 137,8 s | 36,55 dB | 0,9892 | 1,35 |
| W4A8 LDLQ (`krea2_raw-w4a8_ldlq.safetensors`) | 7,61 GiB | 186,3 s | 29,12 dB | 0,9473 | 4,11 |

Krea-2 Turbo (8 pasos):

| Modelo | Tamano | KSampler | PSNR vs BF16 | WinSSIM vs BF16 | MAE vs BF16 |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 24,48 GiB | 39,1 s | — | 1,0000 | 0,00 |
| INT8 ConvRot (LDLQ) | 12,56 GiB | 57,5 s | 18,38 dB | 0,7461 | 14,92 |
| W4A8 LDLQ (`krea2_turbo-w4a8_ldlq.safetensors`) | 8,21 GiB | 75,6 s | 14,33 dB | 0,5434 | 29,06 |

## Requisitos de hardware

- VRAM: no se indica un minimo oficial. Los ficheros ocupan 7,61 GiB (Raw) y 8,21 GiB (Turbo); la evaluacion se hizo en una RTX 3060 de 12 GB, por lo que 12 GB es el minimo empirico verificado, sumando activaciones, codificador de texto INT8 y VAE.
- GPU recomendadas: RTX 3060 12 GB (verificado), y por encima cualquier RTX 4070/4080/4090 o GPU de datacenter con 16 GB o mas; no hay datos publicados para A100, H100 u otras.
- Cabe en GPU consumer: si, al menos en las de 12 GB o mas con los modelos acompanantes cargados segun el flujo de ComfyUI.
- Opciones de despliegue: ComfyUI nativo con `comfy-kitchen`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: 186,3 s por imagen a 1024x1024 en Raw (20 pasos) y 75,6 s en Turbo (8 pasos) en RTX 3060 12 GB. El throughput en otros modelos de GPU no esta publicado.

## Comparativa con modelos similares

| Modelo | Tamano | Pasos | PSNR vs BF16 | WinSSIM vs BF16 | MAE vs BF16 | KSampler (RTX 3060) |
|---|---:|---:|---:|---:|---:|---:|
| Krea-2 Raw BF16 | 24,48 GiB | 20 | — | 1,0000 | 0,00 | 95,5 s |
| Krea-2 Raw INT8 ConvRot (LDLQ) | 12,56 GiB | 20 | 36,55 dB | 0,9892 | 1,35 | 137,8 s |
| Krea-2 Raw W4A8 LDLQ | 7,61 GiB | 20 | 29,12 dB | 0,9473 | 4,11 | 186,3 s |
| Krea-2 Turbo BF16 | 24,48 GiB | 8 | — | 1,0000 | 0,00 | 39,1 s |
| Krea-2 Turbo INT8 ConvRot (LDLQ) | 12,56 GiB | 8 | 18,38 dB | 0,7461 | 14,92 | 57,5 s |
| Krea-2 Turbo W4A8 LDLQ | 8,21 GiB | 8 | 14,33 dB | 0,5434 | 29,06 | 75,6 s |

No hay comparativas publicadas frente a otros modelos de difusion ajenos a la familia Krea-2.

## Limitaciones y advertencias

- La cuantizacion W4A8 introduce una perdida de fidelidad notable: WinSSIM de 0,9473 en Raw y 0,5434 en Turbo frente a BF16, con MAE de 4,11 y 29,06 respectivamente.
- La variante Turbo de 8 pasos es la mas afectada por la cuantizacion (PSNR 14,33 dB); para fidelidad alta conviene Raw a 20 pasos o INT8 ConvRot.
- Aunque el tamano baja, el tiempo de muestreo aumenta frente a BF16 e INT8 ConvRot en la GPU probada (186,3 s frente a 95,5 s y 137,8 s en Raw).
- Los datos de evaluacion provienen de un unico prompt OOD y una unica semilla (20261228) a 1024x1024; no hay validacion estadistica ni otras resoluciones publicadas.
- El repositorio tiene 0 descargas y 2 likes, con creacion y actualizacion el 28 de diciembre de 2026: no existe historial de uso en produccion.
- Licencia apache-2.0 declarada por el cuantizador; deben verificarse las condiciones del modelo base `Comfy-Org/Krea-2` antes de uso comercial.
- Requiere los modelos acompanantes exactos indicados (`qwen3vl_4b_int8_convrot.safetensors` y `qwen_image_vae.safetensors`); no se garantiza compatibilidad con otros encoders o VAEs.
- La arquitectura interna, el numero de parametros y los idiomas del modelo base no estan documentados en la informacion disponible; no puede asumirse su comportamiento fuera de lo medido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IHaBiS/Krea-2-W4A8-LDLQ
- Modelo base: https://huggingface.co/Comfy-Org/Krea-2
- Cuantizador ComfyUI-FITQ: https://github.com/IHaBiS02/ComfyUI-FITQ
- Modelo INT8 ConvRot (LDLQ) del mismo autor, citado en la model card: https://huggingface.co/IHaBiS/Krea-2-FITQ
