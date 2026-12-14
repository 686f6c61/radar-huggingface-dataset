# Jugan1996/Wan2.2-I2V-A14B-WarpBit-H4

## Resumen

Wan2.2-I2V-A14B-WarpBit-H4 es una cuantizacion de terceros del modelo Wan2.2-I2V-A14B-Diffusers de Wan-AI (Alibaba), un transformer de difusion (DiT) para generacion de video a partir de una imagen (image-to-video). La version original es un modelo MoE dual de dos expertos de 14B parametros cada uno; esta ficha la distribuye Jugan1996 mediante el runtime WarpBit v0.6 de Lishu Technologies, aplicando una cuantizacion de 4,125 bits por peso (esquema H4-Chirp) sin datos de calibracion ni destilacion.

El resultado comprime los aproximadamente 57 GiB en BF16 del modelo original hasta 14,40 GiB totales, con 7,20 GiB por experto activo. Como Wan2.2 solo activa un experto de 14B en cada fase de denoising (el de alto ruido para t >= 900 y el de bajo ruido para t < 900), cada experto activo cabe en una GPU de consumo de 12 GB como la RTX 3060 o la RTX 4070, manteniendo aceleracion FP16 y SageAttention.

Es relevante porque democratiza la inferencia de un modelo de video de gama alta en hardware de consumo, a costa de una perdida de fidelidad declarada del 10,125 % de RMSE ponderado (aproximadamente 20 dB de SQNR). La ficha no aporta datos de benchmarks cualitativos ni comparativas de calidad visual frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) MoE dual de dos expertos de 14B (alto ruido y bajo ruido) |
| Parametros totales | Dos expertos de 14B (28B en total, segun la estructura del modelo base) |
| Parametros activos | 14B por fase de denoising (un experto a la vez) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4,125 bits por peso nominal (H4-Chirp), 4,328 b/w efectivos; 98,33 % de las capas lineales cuantizadas (400 por experto) |
| Idiomas soportados | en, zh |
| Licencia | Pesos: Apache-2.0 (heredada del modelo base); runtime y kernels CUDA de WarpBit: AGPL-3.0 o licencia comercial |
| Formato de pesos | Pesos cuantizados propietarios de WarpBit, cargados con `load_warpbit_dit_into_module` sobre `WanTransformer3DModel` de diffusers |
| Tamano total | 14,40 GiB (7,20 GiB por experto) |
| RMSE ponderado | 10,125 % (10,124 % experto alto ruido, 10,126 % experto bajo ruido) |
| Repositorio | 15,5 GB |

## Arquitectura y entrenamiento

El modelo base Wan2.2-I2V-A14B es un transformer de difusion para image-to-video organizado como mezcla de expertos con dos subredes de 14B parametros: una especializada en la fase de alto ruido del proceso de denoising (timesteps t >= 900) y otra en la fase de bajo ruido (t < 900). Esta ficha no modifica la arquitectura, sino que sustituye los pesos lineales por representaciones cuantizadas de 4,125 bits generadas por WarpBit v0.6.

La cuantizacion se presenta como data-free: no requiere conjunto de calibracion ni proceso de destilacion, y cubre el 98,33 % de las capas lineales (800 lineales en total entre ambos expertos). El runtime incorpora aceleracion FP16 (`set_dit_fast_fp16_acc`) y un contexto de atencion SageAttention (`warpbit_sage_sdpa_context`). No se detallan en la informacion disponible los datos de entrenamiento originales del modelo base, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de una imagen de entrada (image-to-video) mediante difusion.
- Generacion condicionada por texto (prompt) en ingles y chino, segun los idiomas declarados.
- Dos expertos especializados por franja de ruido que se alternan durante el muestreo.
- Inferencia acelerada con FP16 y SageAttention en GPUs de consumo.
- Carga compatible con `WanTransformer3DModel` de la libreria diffusers.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de video generativo en estaciones de trabajo con GPU de 12 GB: permite probar pipelines image-to-video de un modelo de 14B activo sin acceso a A100 o H100, gracias a los 7,20 GiB del experto activo.
- Generacion de animaciones a partir de storyboards o fotogramas clave: el modelo toma una imagen fija y produce una secuencia de video, util para previsualizar escenas en produccion audiovisual.
- Creacion de contenido para redes sociales en local: al caber en una RTX 3060 o 4070, un creador individual puede generar clips sin depender de servicios en la nube.
- Investigacion sobre cuantizacion de modelos de difusion: sirve como referencia practica para medir el impacto de 4,125 bits frente al BF16 original en tareas de video.
- Desarrollo y depuracion de pipelines diffusers: la integracion con `WanTransformer3DModel` facilita experimentar con el scheduler, el prompt y las fases de ruido en entornos de investigacion.
- Despliegue en entornos con presupuesto de VRAM ajustado: el modo de un solo experto activo reduce el pico de memoria y permite servir inferencia en hardware modesto, siempre que se acepte la perdida de fidelidad del 10,125 % de RMSE.
- Generacion bilingue de video para audiencias en ingles y chino: los prompts en ambos idiomas estan soportados de forma nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa aportada es el RMSE ponderado de la cuantizacion (10,125 % global, aproximadamente 20 dB de SQNR), que mide la desviacion de los pesos respecto al modelo BF16, no la calidad perceptual del video generado.

| Metrica | Experto alto ruido | Experto bajo ruido | Combinado |
|---|---|---|---|
| Capas lineales cuantizadas | 400 | 400 | 800 |
| Cobertura | 98,33 % | 98,33 % | 98,33 % |
| Bits nominales / efectivos | 4,125 / 4,328 | 4,125 / 4,328 | 4,125 / 4,328 |
| Tamano | 7,200 GiB | 7,200 GiB | 14,400 GiB |
| RMSE ponderado | 10,124 % | 10,126 % | 10,125 % |

## Requisitos de hardware

- VRAM para inferencia: 7,20 GiB por experto activo; el autor indica que el modelo completo (14,40 GiB) no necesita estar residente a la vez, ya que solo un experto se activa por fase.
- GPU verificada: RTX 3060 de 12 GB (segun la model card); tambien cabe en RTX 4070 de 12 GB.
- Opcion de menor huella: la variante T2.5 del mismo autor reduce el experto activo a 4,56 GiB (pico de 8,11 GiB) para GPUs de 8 GB.
- GPUs de datacenter (A100, H100) no se mencionan en la informacion disponible, aunque por capacidad de memoria no habria impedimento.
- Despliegue: runtime WarpBit (clonado desde GitHub, `pip install --no-build-isolation -e .`) sobre diffusers, con FP16 y SageAttention; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de pesos | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B-WarpBit-H4 (esta ficha) | 2 x 14B (14B activos) | 14,40 GiB (7,20 GiB activo) | 4,125 bits H4-Chirp | Apache-2.0 (pesos) + AGPL-3.0/comercial (runtime) | GPU de 12 GB |
| Wan-AI/Wan2.2-I2V-A14B-Diffusers (base) | 2 x 14B (14B activos) | ~57 GiB BF16 | Sin cuantizar | Apache-2.0 | GPU de datacenter o varias GPU |
| Jugan1996/Wan2.2-I2V-A14B-WarpBit-T2.5 | 2 x 14B (14B activos) | 4,56 GiB activo (8,11 GiB pico) | Cuantizacion mas agresiva (T2.5) | Apache-2.0 + AGPL-3.0/comercial | GPU de 8 GB |

No se dispone en la informacion proporcionada de comparativas con otros modelos image-to-video de terceros (por ejemplo, variantes de la familia Wan 2.1 u otros DiT de video), ni de datos de calidad perceptual que permitan comparar resultados.

## Limitaciones y advertencias

- Perdida de fidelidad cuantificada en un 10,125 % de RMSE ponderado respecto al BF16; el impacto en la calidad visual del video no se documenta.
- Cuantizacion de terceros no afiliada ni respaldada por Alibaba o Wan-AI, segun indica la propia model card.
- El runtime WarpBit y sus kernels CUDA estan bajo AGPL-3.0 o licencia comercial; el uso en productos propietarios requiere licencia comercial de Lishu Technologies.
- Los pesos heredan Apache-2.0 del modelo base, pero la combinacion con el runtime AGPL-3.0 puede condicionar el despliegue comercial.
- Idiomas limitados a ingles y chino; no se declara soporte para castellano.
- Solo se ha verificado en una RTX 3060 de 12 GB; el comportamiento en otras GPUs no esta documentado.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion, potencialmente amplificados por la cuantizacion; no se aportan evaluaciones cualitativas.
- Sin datos de benchmarks, latencia ni throughput, lo que dificulta estimar su idoneidad en produccion.
- Ficha con cero descargas y cero likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-I2V-A14B-WarpBit-H4
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Variante T2.5 (8 GB): https://huggingface.co/Jugan1996/Wan2.2-I2V-A14B-WarpBit-T2.5
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Documentacion de arquitectura v6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Licencia AGPL-3.0 del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/LICENSE
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Wan2.2-I2V-A14B-WarpBit-H4
