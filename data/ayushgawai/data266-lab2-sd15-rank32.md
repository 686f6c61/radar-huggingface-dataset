# ayushgawai/data266-lab2-sd15-rank32

## Resumen

`ayushgawai/data266-lab2-sd15-rank32` es un adaptador LoRA de rango 32 entrenado sobre Stable Diffusion 1.5 para generar imagenes de estilo anime a partir de texto. No es un modelo fundacional, sino un ajuste fino ligero (6,38 millones de parametros entrenables) sobre el checkpoint `stable-diffusion-v1-5/stable-diffusion-v1-5`, fijado al commit `451f4fe`. Lo publica el usuario ayushgawai como parte de un trabajo practico de curso (DATA 266, "Lab 2"), con un objetivo declarado de comparacion controlada entre configuraciones de rango.

El interes tecnico del artefacto no esta en la calidad generativa, sino en la trazabilidad: la model card documenta la semilla (266), el dataset exacto (`lambda/naruto-blip-captions`, 1.221 imagenes, particion 1.099/122), la configuracion de entrenamiento (AdamW, LR 5e-05, 3.000 updates, batch fisico 1 con acumulacion 8, bf16 con pesos maestros en float32) y las metricas de evaluacion (KID 0,0267, CLIP 32,61, LPIPS 0,741). Es, por tanto, un ejemplo util de ficha reproducible mas que un modelo listo para produccion.

Su alcance es deliberadamente estrecho: dominio anime, captions BLIP repetitivas, licencia CreativeML OpenRAIL-M heredada y uso restringido a investigacion no comercial por derechos no resueltos sobre el dataset de origen. Cualquier evaluacion de calidad humana esta pendiente (no se han recogido votos reales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de atencion) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | 6.377.472 parametros entrenables en el adaptador; el modelo base SD1.5 no se redistribuye con el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; sin ventana de contexto de texto declarada) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en `pytorch_lora_weights.safetensors`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (los prompts se procesan via el text encoder CLIP de SD1.5, predominantemente ingles) |
| Licencia | CreativeML OpenRAIL-M (heredada del modelo base) |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`, 25.548.064 bytes, SHA256 `e354803b...`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA exclusivamente a las capas de atencion del UNet de SD1.5, con rango y alpha fijados a 32. El entrenamiento uso AdamW con LR 5e-05, calentamiento de 150 pasos y decaimiento coseno, durante 3.000 updates con batch fisico 1 y acumulacion de gradiente 8 (batch efectivo 8). Se empleo autocast bf16 con pesos LoRA y maestros en float32, semilla 266, y un coste medido de 5.900,08 segundos (1,639 GPU-horas) con un pico de memoria asignada de 3,794 GiB.

El dataset es `lambda/naruto-blip-captions` (commit `1ed13e8`), con 1.221 imagenes limpias, sin corruptas ni duplicados exactos, divididas en 1.099 de entrenamiento y 122 de test retenidas (excluidas del entrenamiento). El preprocesado consistio en redimensionado RGB y recorte central a 512 px. La model card advierte que las captions BLIP son repetitivas y el contenido es anime estrecho, lo que limita la generalizacion. No se menciona RLHF, DPO ni decodificacion especulativa; la innovacion metodologica es la comparacion controlada entre rango 8 y rango 32 bajo el mismo pipeline.

## Capacidades

- Generacion de imagenes texto-a-imagen dentro del dominio anime/Naruto sobre el que fue ajustado.
- Transferencia de estilo visual aprendida del dataset de entrenamiento (personajes y estetica del corpus).
- Integracion como adaptador cargable en pipelines `diffusers` mediante `load_lora_weights`.
- Compatibilidad con el safety checker original de SD1.5, que la model card indica mantener activado.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo de difusion, no un LLM).
- Capacidades multilingues: no disponibles; hereda el comportamiento del text encoder CLIP de SD1.5.
- No dispone de modo "thinking", vision ni audio.

## Casos de uso

- Reproduccion de experimentos academicos: cargar el adaptador con la revision y subcarpeta exactas (`adapter-003000`) para replicar las metricas KID/CLIP/LPIPS documentadas en un trabajo de curso.
- Estudio de metodologia LoRA: comparar rango 8 frente a rango 32 manteniendo constante el resto de hiperparametros, semilla y dataset, como ejemplo de diseno experimental controlado.
- Docencia sobre evaluacion de modelos generativos: usar las metricas reportadas (KID con desviacion por subconjuntos, CLIP, LPIPS) para discutir la diferencia entre estimador ruidoso e intervalo de confianza.
- Auditoria de memorizacion y sesgos: el repo incluye una auditoria que compara diez salidas del modelo seleccionado con las 1.099 imagenes de entrenamiento, util como caso practico de analisis de similitud CLIP frente al corpus.
- Prototipado interno de estilizacion anime en un entorno privado de investigacion no comercial, siempre con el safety checker activo.
- Analisis de seguridad de difusion: estudiar los recuentos de flags del safety checker (0/4/3 sobre 40 generaciones para base/rank8/rank32) y el tratamiento de las imagenes en negro devueltas por el pipeline.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| KID | 0,02665265 | Subset SD 0,00959887; 100 subconjuntos de 17; 17 imagenes in-domain frente a 122 de test |
| CLIP score (100 x max(0, coseno)) | 32,608521 | Sobre 37 imagenes no bloqueadas |
| LPIPS medio (dos semillas) | 0,74141133 | Sobre 17 pares |
| Tasa de flags del safety checker | 3 de 40 | Base 0/40, rank8 4/40, rank32 3/40 |
| Win rate humano estilo/prompt-match | pendiente | No se han recogido votos reales |

Configuracion de evaluacion: DDIM, 30 pasos, CFG 7,5, resolucion 512, 20 prompts congelados por semillas 0 y 1. La propia model card califica el KID como estimacion ruidosa de muestra pequena y aclara que la desviacion por subconjuntos no es un intervalo de confianza. No se declara ningun ganador de calidad entre rango 8 y rango 32.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa unos 25,5 MB; el consumo dominante es el del pipeline SD1.5 completo (tipicamente 4-8 GB en fp16 a 512 px, segun implementacion y optimizaciones).
- GPU recomendadas: cualquier GPU con al menos 8 GB para SD1.5 en fp16; A100/H100 no son necesarias para inferencia, solo utiles para reentrenar o evaluar a gran escala.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070/4080/4090 y equivalentes con al menos 8 GB.
- Opciones de despliegue: `diffusers` (via `load_lora_weights` con la revision fijada), asi como los runners habituales de SD1.5 (AUTOMATIC1111, ComfyUI) fusionando el adaptador; no se publican variantes GGUF ni ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada. El unico dato de computo es el entrenamiento: 1,639 GPU-horas y 3,794 GiB de pico asignado.

## Comparativa con modelos similares

| Modelo | Parametros (adaptador) | Contexto / resolucion | Metricas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| data266-lab2-sd15-rank32 | 6,38 M entrenables (LoRA r32) | 512 px, sin contexto de texto | KID 0,0267; CLIP 32,61; LPIPS 0,741 | CreativeML OpenRAIL-M | Publico en HF, pesos privados segun la card |
| data266-lab2-sd15-rank8 (mismo autor) | no disponible (rango 8) | 512 px | Flags 4/40; metricas no detalladas en esta ficha | CreativeML OpenRAIL-M | Referenciado en la card |
| Stable Diffusion 1.5 (base) | ~860 M (UNet) | 512 px | Flags 0/40 en la auditoria del autor | CreativeML OpenRAIL-M | Publico en HF |
| Otros LoRA anime sobre SD1.5 | variable | 512 px | no disponible | variable | Amplia disponibilidad en HF |

La comparacion mas significativa es interna: el propio autor mantiene un run de rango 8 bajo el mismo protocolo, pero no se declara superioridad de calidad entre ambos.

## Limitaciones y advertencias

- Dominio muy estrecho: solo anime/Naruto; las captions BLIP repetitivas limitan la generalizacion a otros estilos o conceptos.
- Fallos documentados en recuento de objetos y relaciones espaciales en los ejemplos guardados.
- Riesgo de memorizacion del corpus de entrenamiento; la similitud CLIP con el training set es solo diagnostico y no demuestra ausencia de copia.
- El safety checker de SD1.5 bloquea algunas generaciones (3 de 40 en este adaptador); las imagenes en negro devueltas se conservan y se excluyen de las metricas.
- Licencia CreativeML OpenRAIL-M con sus restricciones de uso; ademas, el dataset de origen no declara licencia y contiene personajes con copyright, por lo que la card restringe el uso a investigacion no comercial y privada.
- Los pesos se describen como privados en la model card; el acceso a la cuenta no garantiza acceso del evaluador.
- Sin validacion humana: los win rates de estilo y ajuste al prompt estan pendientes.
- El KID reportado procede de una muestra pequena (17 imagenes in-domain) y es ruidoso; no debe interpretarse como rendimiento estable en produccion.
- No apto para uso comercial ni para redistribucion sin aclarar previamente los derechos del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayushgawai/data266-lab2-sd15-rank32
- Modelo base SD1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset: https://huggingface.co/datasets/lambda/naruto-blip-captions
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Paper sobre memorizacion en difusion: https://arxiv.org/abs/2301.13188
