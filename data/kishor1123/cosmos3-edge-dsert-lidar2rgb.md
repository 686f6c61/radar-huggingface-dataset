# kishor1123/Cosmos3-Edge-DSERT-LiDAR2RGB

## Resumen

Cosmos3-Edge-DSERT-LiDAR2RGB es un ajuste fino (fine-tune) completo del modelo de generacion de video nvidia/Cosmos3-Edge, realizado por el usuario kishor1123 sobre el conjunto de datos de conduccion autonomica DSERT-RoLL. El modelo resuelve una tarea concreta de video-a-video: transformar un video de control derivado de LiDAR (que codifica reflectividad sobre la calzada y profundidad en el resto de pixeles) junto con un prompt textual en JSON en un video RGB realista de camara frontal para conduccion.

Su relevancia radica en que demuestra que la senal de reflectividad del LiDAR, combinada con la profundidad, mejora de forma sustancial la reconstruccion de marcas viales pintadas frente a modelos guiados solo por profundidad: el F1 de deteccion de pintura sube de 0,30 a 0,64 en el conjunto de validacion. Con 3.773.848.496 parametros en el generador y un tamano de repositorio de 15,3 GB, el modelo esta orientado a investigacion no comercial bajo licencia CC BY-NC 4.0.

Actualmente registra 68 descargas y 0 likes, fue creado el 24 de diciembre de 2026 y su biblioteca asociada es cosmos, con pipeline video-to-video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de video Cosmos3 (familia Cosmos3-Edge de NVIDIA), con flujo de control de video; detalles internos de la arquitectura no disponibles |
| Parametros totales | 3.773.848.496 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (repo de 15,3 GB), con custom_code |
| Tarea (pipeline) | video-to-video |
| Modelo base | nvidia/Cosmos3-Edge (revision 09e9b12) |
| Dataset de entrenamiento | jeongyh98/DSERT-RoLL (revision a8e1162) |
| Resolucion y duracion de salida | 480p, 61 fotogramas, 10 fps (832x480 en evaluacion) |
| Framework de inferencia | NVIDIA cosmos-framework (commit probado b52271d); VAE Wan2.2 obtenido por el framework |

## Arquitectura y entrenamiento

El modelo parte de los pesos de nvidia/Cosmos3-Edge y aplica un ajuste fino completo del generador (no LoRA) siguiendo la receta vision_sft_edge de NVIDIA, anadiendo un flujo de video de control. La tarea se modela como video-to-video condicionado: el video de control es una imagen en escala de grises de 832x480, 61 fotogramas a 10 fps, que fusiona dos senales LiDAR —reflectividad normalizada sobre la superficie de la calzada (dividida por la intensidad tipica del asfalto a esa distancia, con asfalto aproximadamente 85 y pintura mas brillante) y profundidad en el resto de pixeles, con fusion de barridos +/-12 usando la pose del vehiculo—. El prompt es una leyenda JSON estructurada en formato Cosmos3.

El entrenamiento utilizo 119 clips de entrenamiento (15.274 fotogramas) y 48 de validacion (5.040 fotogramas) del split oficial de DSERT-RoLL, con mezcla de condiciones: Clear 63, Fog 20, Light rain 12, Heavy rain 11, Light snow 8 y Heavy snow 5. Se excluyeron 5 clips inutilizables (4 con camara sobreexpuesta, 1 sin retornos LiDAR) y 18 clips con menos de 61 fotogramas. Las leyendas se generaron con Qwen3-VL-8B-Instruct, incorporando clima e iluminacion de las etiquetas del dataset. La mezcla de tareas fue 5 partes LiDAR a RGB y 3 partes imagen/texto a video. Se entrenaron 1.500 pasos con lote de 16 clips por paso (1 por GPU, 8 GPU, 2 de acumulacion), optimizador con learning rate 1e-4, betas 0,9/0,95, weight decay 0, gradient clip 0,1, 50 pasos de warm-up y decaimiento a cero en el paso 1.500, en precision bfloat16 con exportacion de pesos EMA. El hardware fueron 8 GPU NVIDIA H10; la model card aparece truncada en este punto.

## Capacidades

- Generacion de video RGB de camara frontal a partir de un video de control LiDAR y un prompt JSON.
- Reconstruccion de marcas viales pintadas gracias a la senal de reflectividad sobre la calzada.
- Generacion condicionada por texto (leyendas estructuradas en formato Cosmos3).
- Mezcla de tareas: tambien fue entrenado en imagen/texto a video (3 partes frente a 5 de LiDAR a RGB), lo que indica capacidad generativa general de video.
- Fusion temporal de barridos LiDAR (+/-12 barridos, aproximadamente +/-1,2 s) usando la pose del vehiculo.
- No se dispone de informacion sobre tool calling, agentes, modo de razonamiento, vision general ni capacidades multilingues.
- No hay informacion sobre soporte de audio.

## Casos de uso

- Generacion de datos sinteticos para percepcion: crear videos RGB realistas etiquetados a partir de secuencias LiDAR existentes de DSERT-RoLL, utiles para aumento de datos en entrenamiento de detectores de marcas viales.
- Reconstruccion de escenarios de conduccion en investigacion: recrear visualmente secuencias capturadas en niebla o lluvia a partir de la senal LiDAR, para analisis de visibilidad y evaluacion de algoritmos.
- Alineacion de sensores y validacion de calibracion: comparar el video generado con la camara real (SSIM 0,605; PSNR 16,4 dB) como metrica de coherencia entre LiDAR y camara.
- Prototipado de pipelines de video-a-video con NVIDIA cosmos-framework: validar la integracion del flujo de control "depth" y la configuracion de inferencia (guidance 1,0) en entornos de investigacion.
- Estudio de la contribucion de la reflectividad LiDAR: reproducir el experimento de ablacion (control solo de profundidad, F1 0,30, frente a control con reflectividad, F1 0,64) para investigacion sobre senales de entrada.
- Generacion de escenarios de plaza virtual para pruebas de sistemas de asistencia: utilizar los videos generados como entrada para simuladores de percepcion, teniendo en cuenta las limitaciones de validez fisica.
- No apto para uso en produccion o seguridad critica, segun la model card.

## Benchmarks y rendimiento

Datos de la model card evaluados en 12 clips reservados del split oficial de validacion, semilla 2026, guidance 1,0. El modelo de comparacion usa la misma receta con control solo de profundidad (paso 800, su mejor checkpoint).

| Metrica | Modelo depth-only | Este modelo (paso 1.500) | Nivel aleatorio |
|---|---|---|---|
| Precision de marcas viales | 0,27 | 0,61 | 0,20-0,22 |
| Recall de marcas viales | 0,38 | 0,70 | 0,27-0,29 |
| F1 de marcas viales | 0,30 | 0,64 | 0,22-0,24 |
| SSIM | 0,575 | 0,605 | no disponible |
| PSNR (dB) | 15,6 | 16,4 | no disponible |
| Correlacion de bordes | 0,188 | 0,238 | no disponible |
| Brillo relativo real (mediana) | 0,95 | 0,84 | no disponible |

Notas de la evaluacion: las metricas de marcas usan los 10 clips donde la pintura es visible (los otros 2 estan sobreexpuestos); el F1 mejoro en los 10. "Pintura" se define como pixeles de calzada mas de un 30 % mas brillantes que su entorno, emparejados con tolerancia de 5 pixeles; el nivel aleatorio corresponde al mismo video desplazado 45 pixeles lateralmente. El checkpoint del paso 750 con entrada solo de profundidad obtuvo F1 de 0,24 (aleatorio 0,22), lo que atribuye la mejora a la senal de reflectividad. El checkpoint y el valor de guidance se seleccionaron sobre estos mismos 12 clips, por lo que se esperan puntuaciones algo inferiores en datos nuevos.

## Requisitos de hardware

- Parametros del generador: 3.773.848.496 (3,77 mil millones), pesos en bfloat16; el repositorio completo ocupa 15,3 GB (incluye custom_code y posiblemente otros componentes).
- VRAM estimada para inferencia: no disponible explicitamente; con ~3,8 B parametros en bf16 se requieren aproximadamente 7,5 GB solo para pesos, mas memoria del VAE Wan2.2 y del pipeline de video (no cuantificado en la informacion proporcionada).
- GPU de entrenamiento: 8 x NVIDIA H10.
- GPU recomendadas para inferencia: no disponible; el preset de inferencia usado es `--parallelism-preset=latency`.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible.
- Opciones de despliegue: NVIDIA cosmos-framework mediante `python -m cosmos_framework.scripts.inference`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (la biblioteca es cosmos, no transformers).
- El VAE Wan2.2 no esta incluido en el repositorio y lo descarga el framework.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-DSERT-LiDAR2RGB (este) | 3.773.848.496 | no disponible | F1 marcas 0,64; SSIM 0,605; PSNR 16,4 dB | CC BY-NC 4.0 | Hugging Face, 68 descargas |
| Variante depth-only (misma receta, paso 800) | no disponible | no disponible | F1 marcas 0,30; SSIM 0,575; PSNR 15,6 dB | no disponible | no disponible (comparativa en la model card) |
| nvidia/Cosmos3-Edge | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los videos generados son en promedio mas oscuros que el video real (brillo relativo mediano 0,84 frente a 0,95 del modelo depth-only).
- Los escenarios sobreexpuestos, noche lluviosa y noche nevada siguen siendo deficientes.
- La pintura amarilla a veces se genera naranja y las letras viales aparecen debiles.
- Edificios, senales y apariencia de vehiculos son plausibles, no reales: el LiDAR no los registra.
- La entrada de reflectividad fusiona barridos de +/-12 (aproximadamente +/-1,2 s), por lo que requiere datos grabados y no un flujo en vivo.
- Entrenado con solo 119 clips de una unica configuracion de sensores; otros vehiculos, LiDAR o regiones no estan probados. El split de validacion usado no contiene clips de nieve intensa.
- No validado para uso en seguridad critica ni como ground truth de percepcion.
- La licencia CC BY-NC 4.0 restringe el uso a investigacion no comercial.
- Riesgo de alucinacion en elementos no capturados por el LiDAR.
- El checkpoint y el guidance se eligieron sobre los mismos 12 clips de evaluacion, por lo que las metricas pueden ser optimistas.
- No se dispone de informacion sobre sesgos ni sobre idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kishor1123/Cosmos3-Edge-DSERT-LiDAR2RGB
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Dataset: https://huggingface.co/datasets/jeongyh98/DSERT-RoLL
- Framework cosmos-framework: https://github.com/NVIDIA/cosmos-framework
- DOI: 10.57967/hf/12763 (https://doi.org/10.57967/hf/12763)
- Licencia: https://creativecommons.org/licenses/by-nc/4.0/
