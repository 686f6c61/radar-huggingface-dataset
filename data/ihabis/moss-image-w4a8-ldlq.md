# IHaBiS/MOSS-Image-W4A8-LDLQ

## Resumen

MOSS-Image-W4A8-LDLQ es una cuantizacion en formato nativo de ComfyUI (`asym_w4a8_int8`) de los checkpoints MOSS-Image Base y SFT, publicada por el usuario IHaBiS a partir del modelo base `Comfy-Org/MOSS-Image`. Se trata de un modelo de difusion para generacion de imagenes, no de un modelo de lenguaje: la cuantizacion reduce el peso de los checkpoint de 9,47 GiB en BF16 a 3,10 GiB, lo que permite ejecutarlo en GPU de consumo como una RTX 3060 de 12 GB.

La relevancia de esta ficha es practica: emplea el layout `AsymW4A8Int8Layout` de `comfy-kitchen`, por lo que no requiere nodos personalizados en ComfyUI (basta con copiar el `.safetensors` en `ComfyUI/models/diffusion_models/`). La cuantizacion combina pesos agrupados de 4 bits con activaciones INT8 dinamicas y una base ConvRot de Hadamard regular, calibrada con LDLQ mediante el proyecto ComfyUI-FITQ.

El autor reporta una evaluacion out-of-distribution sobre un prompt no visto durante la calibracion Hessiana (floristeria de Tokio a pleno sol, 1024x1024, sampler er_sde/simple, 16 pasos, CFG 2.5, seed 20261228) en una RTX 3060 12GB. Los resultados muestran una perdida de fidelidad notable frente a BF16 e INT8-ConvRot, especialmente en la variante Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (checkpoint de `Comfy-Org/MOSS-Image`); detalles internos de la red no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (el tamano de pesos en BF16 es 9,47 GiB; en W4A8, 3,10 GiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (`asym_w4a8_int8`): pesos agrupados de 4 bits + activaciones INT8 dinamicas; calibracion LDLQ sobre base ConvRot (Hadamard regular) |
| Idiomas soportados | No disponible (el prompt de evaluacion esta en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`moss_image_base-w4a8_ldlq.safetensors`, `moss_image_sft-w4a8_ldlq.safetensors`) |

## Arquitectura y entrenamiento

El repositorio contiene unicamente los pesos cuantizados del modelo de difusion MOSS-Image en dos variantes, Base y SFT, derivadas del modelo base `Comfy-Org/MOSS-Image`. La cuantizacion es post-entrenamiento (PTQ) y se realiza con ComfyUI-FITQ aplicando LDLQ (un metodo de asignacion de cuantizacion guiada por error) sobre una base ConvRot de Hadamard regular, con un esquema asimetrico de pesos de 4 bits agrupados y activaciones INT8 dinamicas. El resultado es el layout `AsymW4A8Int8Layout` de `comfy-kitchen`, que ComfyUI interpreta de forma nativa.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento del modelo original, la composicion del dataset ni la existencia de etapas de RLHF o DPO, dado que esta ficha se basa en un repositorio de cuantizacion. La innovacion tecnica destacable es la combinacion de ConvRot (rotacion de Hadamard regular) con LDLQ para reducir el error de cuantizacion a 4 bits sin nodos personalizados, y el uso de un encoder de texto Qwen3.5 9B cuantizado en W4A8 GPTQ (`qwen3.5_9b_w4a8_gptq.safetensors`) junto con el VAE `flux2-vae.safetensors`, ambos de `Comfy-Org/MOSS-Image`.

## Capacidades

- Generacion de imagenes a partir de texto mediante pipeline de difusion en ComfyUI (samplers `er_sde/simple` en la evaluacion).
- Dos variantes de checkpoint: Base y SFT, orientadas a distintos niveles de ajuste al seguimiento de instrucciones visuales.
- Integracion nativa en ComfyUI sin nodos personalizados gracias al layout `AsymW4A8Int8Layout`.
- Compatibilidad con cuantizacion de 4 bits en pesos y 8 bits en activaciones, reduciendo el peso del Repo a 6,7 GB totales.
- Empleo de encoder de texto cuantizado W4A8 GPTQ (Qwen3.5 9B) y VAE especifico (`flux2-vae`).
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio o modo "thinking": no disponibles (es un modelo de generacion de imagenes).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes en equipos con GPU de 12 GB: al ocupar 3,10 GiB el checkpoint W4A8 frente a 9,47 GiB en BF16, permite ejecutar MOSS-Image en una RTX 3060 12GB, donde el BF16 dejaria muy poco margen para el encoder de texto y el VAE.
- Prototipado rapido en ComfyUI: al usar el layout nativo `asym_w4a8_int8` de `comfy-kitchen`, se copia el archivo en `ComfyUI/models/diffusion_models/` y el grafo funciona sin instalar nodos extra, lo que acelera la iteracion de prompts.
- Flujos de trabajo locales y offline: el menor tamano de pesos facilita distribuir el modelo en entornos sin conexion o con almacenamiento limitado, manteniendo el pipeline de difusion completo con Qwen3.5 9B W4A8 y `flux2-vae`.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica metricas OOD (PSNR, WinSSIM, MAE) frente a BF16 e INT8-ConvRot, por lo que sirve como referencia para investigar el impacto de W4A8 LDLQ en modelos de difusion.
- Generacion de imagenes de 1024x1024 en produccion de contenido grafico: la configuracion reportada (1024x1024, 16 pasos, CFG 2.5, `er_sde/simple`) produce resultados en ~173 s por imagen en RTX 3060 12GB, adecuada para generacion por lotes no interactiva.
- Seleccion entre variantes Base y SFT: la variante SFT muestra mayor fidelidad frente a BF16 en la evaluacion OOD (PSNR 19,45 dB y WinSSIM 0,7735 frente a 12,72 dB y 0,4756 de Base), lo que la hace preferible cuando el prompt exige un seguimiento fiel de la instruccion.

## Benchmarks y rendimiento

Evaluacion OOD del autor en RTX 3060 12GB, prompt no visto en calibracion (1024x1024, `er_sde/simple`, 16 pasos, CFG 2.5, seed 20261228).

MOSS-Image Base:

| Modelo | Tamano de archivo | KSampler | PSNR vs BF16 | WinSSIM vs BF16 | MAE vs BF16 |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 9,47 GiB | 103,1 s | — | 1,0000 | 0,00 |
| INT8 ConvRot (LDLQ) | 5,04 GiB | 140,1 s | 19,72 dB | 0,7964 | 17,38 |
| W4A8 LDLQ (`moss_image_base-w4a8_ldlq.safetensors`) | 3,10 GiB | 172,8 s | 12,72 dB | 0,4756 | 45,86 |

MOSS-Image SFT:

| Modelo | Tamano de archivo | KSampler | PSNR vs BF16 | WinSSIM vs BF16 | MAE vs BF16 |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 9,47 GiB | 102,8 s | — | 1,0000 | 0,00 |
| INT8 ConvRot (LDLQ) | 5,04 GiB | 139,6 s | 24,76 dB | 0,9081 | 7,55 |
| W4A8 LDLQ (`moss_image_sft-w4a8_ldlq.safetensors`) | 3,10 GiB | 172,7 s | 19,45 dB | 0,7735 | 15,94 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIPScore) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint W4A8 ocupa 3,10 GiB; a ello se suman el encoder de texto Qwen3.5 9B W4A8 GPTQ y el VAE `flux2-vae.safetensors`, por lo que una GPU de 12 GB es suficiente segun la evaluacion del autor.
- GPU recomendadas: la medicion se realizo en una RTX 3060 12GB. No hay datos publicados para A100, H100, RTX 4090 u otras GPU.
- Cabe en GPU de consumo: si, al menos en RTX 3060 12GB segun los datos del autor. No hay informacion sobre GPU con menos VRAM.
- Opciones de despliegue: ComfyUI con `comfy-kitchen` (`AsymW4A8Int8Layout`) y ComfyUI-FITQ para la cuantizacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de checkpoint de difusion).
- Latencia y throughput estimados: 172,8 s por imagen (Base) y 172,7 s por imagen (SFT) en RTX 3060 12GB a 1024x1024, 16 pasos y CFG 2.5; el BF16 de referencia tarda 103,1 s y 102,8 s respectivamente en la misma GPU.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (PSNR vs BF16) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| MOSS-Image W4A8 LDLQ (Base) | 3,10 GiB | No disponible | 12,72 dB | Apache-2.0 | Hugging Face (`IHaBiS/MOSS-Image-W4A8-LDLQ`) |
| MOSS-Image W4A8 LDLQ (SFT) | 3,10 GiB | No disponible | 19,45 dB | Apache-2.0 | Hugging Face (`IHaBiS/MOSS-Image-W4A8-LDLQ`) |
| MOSS-Image INT8 ConvRot (LDLQ) | 5,04 GiB | No disponible | 19,72 dB (Base) / 24,76 dB (SFT) | Apache-2.0 (modelo base) | Hugging Face (`IHaBiS/MOSS-Image-FITQ`) |
| MOSS-Image BF16 (referencia) | 9,47 GiB | No disponible | Referencia | Apache-2.0 (modelo base) | Hugging Face (`Comfy-Org/MOSS-Image`) |

Alternativas de la misma categoria (modelos de difusion cuantizados para ComfyUI) no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad cuantificada y significativa: en la variante Base, PSNR de 12,72 dB, WinSSIM de 0,4756 y MAE de 45,86 frente a BF16; la degradacion es notable en comparacion con INT8-ConvRot (19,72 dB y 0,7964).
- La evaluacion se limita a un unico prompt OOD y una sola GPU (RTX 3060 12GB); no hay barrido de prompts, resoluciones ni seeds que permita generalizar el resultado.
- El modelo es una cuantizacion post-entrenamiento, por lo que los sesgos del modelo base `Comfy-Org/MOSS-Image` y los riesgos de generacion inapropiada o artefactos no se eliminan y pueden amplificarse.
- No hay informacion sobre idiomas soportados por el encoder de texto; el unico prompt evaluado esta en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo base `Comfy-Org/MOSS-Image` y de los modelos companion (`qwen3.5_9b_w4a8_gptq.safetensors`, `flux2-vae.safetensors`).
- En produccion, el cuantizado W4A8 puede introducir artefactos y perdida de detalle fino; la variante SFT es mas fiel que la Base en la evaluacion disponible.
- Repositorio recien creado (28-12-2026) con 0 descargas y 0 likes; no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/IHaBiS/MOSS-Image-W4A8-LDLQ
- Modelo base: https://huggingface.co/Comfy-Org/MOSS-Image
- Cuantizador ComfyUI-FITQ: https://github.com/IHaBiS02/ComfyUI-FITQ
- Checkpoint INT8 ConvRot (LDLQ) del autor: `IHaBiS/MOSS-Image-FITQ`
