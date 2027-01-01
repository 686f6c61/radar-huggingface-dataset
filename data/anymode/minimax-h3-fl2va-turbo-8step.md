# anyMODE/minimax-h3-fl2va-turbo-8step

## Resumen

El repositorio `anyMODE/minimax-h3-fl2va-turbo-8step` contiene una coleccion de LoRAs de destilacion de pasos y de CFG para MiniMax H3 en su variante `fl2va`, empaquetadas para su uso en ComfyUI. El autor, anyMODE, las distribuye como adaptadores `safetensors` que se aplican sobre el modelo base `MiniMax-H3-FL2VA` para reducir la generacion de video (con audio asociado) a 8 pasos de muestreo con `CFG=1.0`, en lugar de los regimenes de decenas de pasos y CFG clasico. El modelo objetivo es un generador texto-a-video y audio-video.

La relevancia practica esta en el coste de inferencia: al combinar destilacion de pasos y de clasifier-free guidance, se recorta drasticamente el numero de evaluaciones del modelo base por muestra, lo que hace viable la generacion de video de alta resolucion (hasta 1920x1088 segun el autor) en hardware de consumo. El paquete incluye variantes con distintos tamanos (desde 11 MB hasta 1268 MB) segun se preserve el modulo `adaln` o se comprima con tecnicas tipo SVD/ASVD, y un VAE recomendarado de 5.0 GB.

No se dispone de datos sobre parametros totales, arquitectura interna ni contexto del modelo base en la informacion proporcionada; esta ficha describe el adaptador y el ecosistema de despliegue documentado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de destilacion (pasos + CFG) sobre el modelo base MiniMax-H3-FL2VA; arquitectura del base no disponible |
| Parametros totales | no disponible (el repo ocupa 18.6 GB en total, incluyendo VAE y variantes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El autor recomienda base en `pruned_int8_convrot` o `bf16`; el LoRA se distribuye en `safetensors` (variantes `raw`, `fro9999`, `noadaln`, `r16` SVD y `r1` ASVD) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (`other`) |
| Formato de pesos | safetensors |
| LoRA recomendado | `minimax_h3_8step_turbo_v4.1_s3c160_80_raw.safetensors` (1268 MB) |
| Variantes de tamano | 1268 MB (`raw`), 665 MB (`fro9999`), 594 MB (`raw_noadaln`), 582 MB (`fro9999_noadaln`), 150 MB (`noadaln_r16` SVD), 11 MB (`noadaln_asvd_r1`, experimental) |
| VAE recomendado | `minimax_h3_video_vae_degrid_r4_fp16.safetensors` (5.0 GB) |
| Ajustes recomendados | 8 pasos, `CFG=1.0`, sampler `res_multistep`/`euler`/`er_sde`, scheduler `simple`, `shift_video=6.0`, `shift_audio=3.0`, fuerza LoRA `1.0` |
| Resoluciones probadas | 480p, 1152x640, 1344x768, 1920x1088 |

## Arquitectura y entrenamiento

El componente publicado es un LoRA de destilacion que actua sobre MiniMax-H3 en la variante `fl2va`. Segun el autor, combina destilacion de pasos y de CFG para permitir generacion en 8 pasos con `CFG=1.0`, y se ha iterado en versiones sucesivas (v1.0a a v4.1), incluyendo tecnicas de destilacion auto-generada (`self_distill_soup`), mezcla de adaptadores (`soup`), recortes sin capas `adaln`, y compresion via SVD (`r16`) y ASVD (`r1`, con un 98.9 % de energia de activacion preservada segun el autor). El VAE incluido (`degrid_r4_fp16`) parece incorporar un modulo de eliminacion de rejilla (`degrid`).

No se proporciona informacion sobre el numero de tokens, composicion del dataset de destilacion, ni proceso de alineacion (RLHF/DPO) del modelo base. El LoRA no aporta informacion sobre la arquitectura del transformer subyacente; solo se documentan los valores de `shift_video` y `shift_audio` que sugieren un esquema de difusion con schedule diferenciado para video y audio.

## Capacidades

- Generacion de video a partir de texto o condiciones de imagen (la variante `fl2va` implica entrada de frame o similar, aunque el README no lo detalla).
- Generacion conjunta de video y audio (`audio-video-generation`).
- Generacion en 8 pasos de muestreo con `CFG=1.0`, lo que reduce el coste de inferencia.
- Compatibilidad con ComfyUI mediante nodos nativos (`MiniMaxH3SigmaShift`).
- Encadenamiento con LoRAs de sujeto o estilo (el autor indica colocarlos antes del turbo LoRA).
- Resoluciones de salida probadas desde 480p hasta 1920x1088 en relaciones como 3:4 y 16:9.
- Soporte multi-version para compatibilidad: variantes `noadaln`, `r16` y `asvd_r1` para entornos con memoria o ancho de banda limitados.

## Casos de uso

- Prototipado de anuncios y clips sociales: generar videos cortos 3:4 con audio a 480p–1152x640 en 8 pasos permite iterar rapidamente en ComfyUI sobre multiples variantes creativas antes de producir la version final.
- Generacion de contenido musical o atmosferico con audio: la generacion simultanea de video y audio evita pipelines separados y reduce el tiempo por muestra, util en creadores que producen clips con sonido sincronizado.
- Visuales para entornos de simulacion o previsualizacion en videojuegos: a 1344x768 o 1920x1088 el modelo puede aportar clips de referencia para animatics o fondos renderizados offline.
- Pipelines de preproduccion en cine y publicidad: usar la variante 16:9 a 1920x1088 para previsualizacion de escenas (previz) con audio provisional, integrable en estudios que ya usan ComfyUI.
- Investigacion sobre destilacion de modelos de difusion: el paquete y sus variantes SVD/ASVD sirven para estudiar el equilibrio calidad/tamano y la compresion de adaptadores en modelos de video.
- Integracion en herramientas de bajo consumo: las variantes `r16` (150 MB) y `asvd_r1` (11 MB) permiten probar el modelo en GPUs consumer, ideales para evaluacion y demostraciones.
- Marketing con LoRAs de sujeto: el autor documenta compatibilidad con LoRAs de sujeto/estilo, lo que habilita personajes consistentes en clips generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FVD, VBench, CLIP score, etc.) en la informacion disponible. El autor solo reporta cualitativamente metricas internas como "lowest 768p diag" para v4.0 y "best overall across FFT+CLIP and DINOv2+LAION" para v4.1, sin valores numericos.

| Metrica | Valor |
|---|---|
| FVD / VBench | no disponible |
| CLIP / DINOv2 score | no disponible (el autor cita seleccion por CLIP/DINOv2 sin numeros) |
| Latencia (8 pasos) | no disponible |
| Comparacion con base | no disponible |

## Requisitos de hardware

- VRAM estimada para el adaptador LoRA: entre 11 MB y 1268 MB segun variante, independiente de la VRAM del modelo base.
- VRAM total dependera del modelo base `MiniMax-H3-FL2VA` en `bf16` o `pruned_int8_convrot`; no se indica cifra en la informacion disponible. Los pesos del repo pesan 18.6 GB, incluido el VAE de 5.0 GB (fp16).
- GPU recomendadas: no especificadas por el autor. Las resoluciones probadas (hasta 1920x1088) sugieren que el modelo base con cuantizacion int8 puede caber en GPUs de 24 GB como la RTX 4090; no se confirma.
- Posibilidad de caber en GPU consumer: viable con la variante `pruned_int8_convrot` segun la model card, aunque sin cifras de VRAM.
- Opciones de despliegue: ComfyUI (nodo `MiniMaxH3SigmaShift`); no se mencionan vLLM, llama.cpp ni TGI (no aplican a difusion de video).
- Latencia y throughput estimados: no disponibles en los datos; solo se afirma que 8 pasos con CFG=1.0 reduce coste frente a un regimen estandar.

## Comparativa con modelos similares

No se han encontrado comparativas detalladas en la informacion proporcionada. Como referencias de categoria (modelos de video con audio y destilacion de pasos) podrian citarse otros modelos texto-a-video con adaptadores turbo, pero sin datos verificables en la ficha se omiten cifras.

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3-FL2VA + turbo LoRA (este repo) | Video+audio, 8 pasos CFG=1.0 | no disponible | minimax-h3-community-license-agreement | Hugging Face + ComfyUI |
| Otros LoRAs turbo para H3 | no disponible | no disponible | no disponible | no disponible |
| Alternativas open video (p. ej. familias Wan, LTX) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `minimax-h3-community-license-agreement`: conviene revisar los terminos (enlace en el README) antes de uso comercial; no se detalla en la informacion disponible si hay restricciones por ingresos o uso empresarial.
- El LoRA es de destilacion: reduce pasos pero puede degradar detalle, motion o coherencia temporal frente al modelo base sin destilar.
- El autor advierte de "4-frame strobing" cuando se combina con LoRAs de sujeto pesados; recomienda bajar la fuerza o usar `v1.0a_lora_stacking`.
- Solo debe aplicarse un turbo LoRA a la vez (`strength = 1.0`); encadenar varios puede romper la generacion.
- Las variantes `noadaln` renuncian a capas `adaln`, lo que puede afectar el condicionamiento (no se cuantifica la perdida).
- Las variantes `r16` y `asvd_r1` son compresiones agresivas; la `asvd_r1` se etiqueta como experimental.
- El repo es de un tercero (`anyMODE`) sobre un modelo base de MiniMax; la calidad y el mantenimiento dependen del autor.
- No se documentan sesgos ni cobertura lingüistica/multicultural: no disponible.
- Riesgo de alucinacion visual (artefactos, incoherencias de audio) inherente a modelos generativos de video; no se aportan metricas.
- El modelo trabaja en ingles/etiquetas de la model card; los idiomas soportados no estan documentados.

## Enlaces

- Hugging Face (repo del LoRA): https://huggingface.co/anyMODE/minimax-h3-fl2va-turbo-8step
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Repositorio MiniMax-H3 (modelo base): https://huggingface.co/MiniMaxAI/MiniMax-H3
- Ejemplos visuales en el repo: `assets/v40_jazz_sax.mp4`, `assets/v40_neon_ramen.mp4`, `assets/v40_lighthouse_storm.mp4` (relativos a la raiz del repo)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
