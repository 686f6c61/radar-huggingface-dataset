# cvprsubmission/metricstereo-model

## Resumen

MetricStereo es un modelo de difusion latente para generacion estereo a partir de una unica imagen. Dada una imagen izquierda y una linea base estereo en metros, genera directamente la vista derecha correspondiente sin estimar profundidad, sin warping y sin inpainting. Lo desarrolla un equipo anonimo como publicacion asociada a un envio a CVPR 2027, y se distribuye bajo licencia CreativeML Open RAIL++-M.

El modelo se construye sobre la disposicion de Stable Diffusion 2.1: un U-Net de difusion latente de dos vistas en el que la self-attention opera conjuntamente sobre los tokens de ambas vistas, de modo que la vista derecha se genera en correspondencia geometrica con la izquierda. La condicion de camara se introduce mediante mapas de rayos de Plucker concatenados al latente, un vector de 16 dimensiones derivado de la linea base sumado al embedding de timestep y un token CLIP de la imagen de entrada como contexto de cross-attention.

Es relevante porque aborda la sintesis de vistas novedosas estereo de forma metrica y end-to-end, con una configuracion de inferencia congelada (768 x 768, 25 pasos, DPM-Solver++(2M), CFG coseno 3 a 1) y resultados publicados en nueve benchmarks, incluyendo Middlebury, KITTI, ETH3D, Sintel, TUM y NYUv2. El repositorio pesa 3,8 GB y contiene unicamente pesos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente de dos vistas; U-Net denoiser con disposicion SD-2.1, self-attention conjunta sobre ambas vistas, VAE decoder SD-2 con LoRA y bloque de cross-view attention |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion fija 768 x 768) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; inferencia en bf16 autocast con pesos fp32) |
| Idiomas soportados | no aplica (modelo de vision; sin capacidades de texto) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (`metricstereo.safetensors`, 3,8 GB) |

## Arquitectura y entrenamiento

El denoiser es un U-Net de difusion latente de dos vistas con la disposicion de SD-2.1. La self-attention se ejecuta de forma conjunta sobre los tokens de ambas vistas, lo que fuerza la correspondencia entre izquierda y derecha durante la generacion. Cada vista se condiciona concatenando a su latente un mapa de rayos de Plucker y una mascara que indica cual es la vista dada; ademas, un vector de pose de rig de 16 dimensiones derivado de la linea base se suma al embedding de timestep, y un token de imagen CLIP ViT-H/14 (laion2b_s32b_b79k, obtenido via open_clip) actua como contexto de cross-attention. La normalizacion es sincronizada entre vistas (SyncVN): cada GroupNorm de los ResBlock agrupa sus estadisticas sobre ambas vistas. El decoder VAE de SD-2 incorpora un LoRA ligero y un bloque de cross-view attention para que ambas vistas se decodifiquen de forma consistente.

La prediccion es v-prediction con DPM-Solver++(2M), 25 pasos uniformes en log-SNR y classifier-free guidance coseno de 3 a 1. La configuracion de inferencia esta congelada a 768 x 768, precision bf16 con pesos fp32, y semilla igual al indice de imagen del benchmark. El LoRA del decoder se almacena sin fusionar para que las salidas sean identicas bit a bit al pipeline del paper en el mismo tipo de GPU. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset, ni si hubo RLHF o DPO (no aplicable en un modelo de imagen).

## Capacidades

- Generacion de vista estereo derecha a partir de una unica imagen izquierda y una linea base en metros.
- Generacion estereo metrica: la linea base se especifica en unidades fisicas, no en pixeles.
- Sintesis de vistas novedosas (novel-view synthesis) con correspondencia geometrica entre ambas vistas.
- Condicionamiento por camara mediante rayos de Plucker, vector de rig-pose y token CLIP de la imagen de entrada.
- Generacion image-to-image con pipeline `image-to-image`.
- Salida de imagen uint8 de 768 x 768 x 3.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Generacion de pares estereo para realidad virtual y aumentada: a partir de una imagen monocular se obtiene la vista derecha con una linea base fisica concreta, adecuada para renderizado estereo en visores con separacion interpupilar conocida.
- Post-produccion 3D y conversion 2D a 3D: el modelo genera la vista derecha de un fotograma o imagen sin pipeline de profundidad ni inpainting, simplificando la conversion de material monocular a estereo.
- Aumento de datos para entrenamiento de redes estereo: se pueden sintetizar pares con lineas base controladas para ampliar datasets de disparidad, usando la busqueda de linea base por escena que incluye el codigo.
- Evaluacion y benchmarking de algoritmos de estereo: el codigo incluye scripts de generacion para los nueve benchmarks y la evaluacion de protocolo comun, lo que permite usar el modelo como generador de pares de prueba.
- Robotes y vision embarcada simulada: generar vistas estereo sinteticas con baseline metrico para probar algoritmos de disparidad en escenarios simulados antes de desplegar en hardware real.
- Investigacion en sintesis de vistas novedosas: el modelo sirve como referencia reproducible (comprobacion bit-exacta incluida) para comparar metodos de generacion estereo en Middlebury, KITTI, ETH3D, Sintel, TUM y NYUv2.
- Creacion de contenido estereo para cine y video: generar la vista complementaria de planos con baseline ajustable por escena, con la busqueda de linea base por escena que reporta el paper.

## Benchmarks y rendimiento

Resultados con busqueda de linea base por escena (comparacion principal del paper). δ1 mas alto es mejor; AbsRel, SAWA-H, LPIPS, MEt3R e iSQoE mas bajo es mejor.

| Benchmark | δ1 ↑ | AbsRel ↓ | SAWA-H ↓ | LPIPS ↓ | MEt3R ↓ | iSQoE ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Booster | 0,9674 | 0,0420 | 0,8263 | 0,2578 | 0,0999 | 0,6445 |
| LayeredFlow | 0,8798 | 0,0802 | 1,1204 | 0,3395 | 0,1382 | 0,6730 |
| Middlebury | 0,8807 | 0,0873 | 1,1999 | 0,2447 | 0,0958 | 0,6638 |
| Spring | 0,7906 | 0,1158 | 1,4121 | 0,1292 | 0,0920 | 0,7846 |

Resultados con una linea base fija por benchmark (mediana de la linea base real en benchmarks estereo; 10 cm en benchmarks de profundidad):

| Benchmark | δ1 ↑ | AbsRel ↓ | SAWA-H ↓ | LPIPS ↓ | MEt3R ↓ | iSQoE ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Booster | 0,9684 | 0,0413 | 0,8378 | 0,3097 | 0,0887 | 0,6319 |
| LayeredFlow | 0,8755 | 0,0814 | 1,1245 | 0,4001 | 0,1216 | 0,6565 |
| Middlebury | 0,8862 | 0,0895 | 1,2115 | 0,3408 | 0,1005 | 0,6740 |
| Spring | 0,7840 | 0,1191 | 1,4005 | 0,1394 | 0,0942 | 0,7848 |
| KITTI | 0,9617 | 0,0571 | 1,3437 | no disponible | 0,0690 | 0,7214 |
| Sintel | 0,7019 | 0,2263 | 1,6260 | no disponible | 0,1494 | 0,8216 |
| ETH3D | 0,9271 | 0,0846 | 1,1209 | no disponible | 0,0666 | 0,5522 |
| TUM | 0,9109 | 0,0902 | 1,6667 | no disponible | 0,0905 | 0,7824 |
| NYUv2 | 0,9642 | 0,0582 | 1,4668 | no disponible | 0,1005 | 0,7419 |

Las metricas se miden con FoundationStereo sobre el par generado en un marco comun (relacion de aspecto de GT, lado corto 768) frente a la disparidad GT en Middlebury, pseudo-GT del par real en el resto de benchmarks estereo (su GT de test no es publica) o profundidad GT metrica en benchmarks de profundidad. LPIPS, MEt3R e iSQoE se calculan sobre el par nativo. Los numeros se produjeron en GPUs NVIDIA RTX PRO 6000 (Blackwell); en A100 cambian en el tercer decimal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 3,8 GB y la inferencia usa bf16 autocast con pesos fp32, por lo que se requiere margen adicional para el U-Net, el VAE y el encoder CLIP ViT-H/14.
- GPU recomendadas: el paper reporta resultados en NVIDIA RTX PRO 6000 (Blackwell); se menciona A100 como arquitectura alternativa con diferencias en el tercer decimal de las metricas.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el uso de pesos fp32 y un encoder CLIP ViT-H/14 adicional sugiere requisitos superiores a los de una GPU de gama media, pero no se especifica.
- Opciones de despliegue: el modelo se distribuye con codigo Python propio (`metricstereo.pipeline.MetricStereo`) y no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles; se fijan 25 pasos de muestreo con DPM-Solver++(2M).
- El encoder CLIP ViT-H/14 (laion2b_s32b_b79k) se descarga desde open_clip en el primer uso.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona StereoSpace como referencia metodologica para la busqueda de linea base por escena, pero no incluye una comparativa numerica con ese ni con otros modelos. Por tanto, la comparativa cuantitativa se indica como no disponible.

## Limitaciones y advertencias

- La salida esta fijada a 768 x 768; no se soportan otras resoluciones segun la model card.
- Es un modelo de investigacion anonimo asociado a un envio a CVPR 2027, sin publicacion aceptada ni revision por pares confirmada en la informacion disponible.
- La reproducibilidad bit a bit solo se garantiza en el mismo tipo de GPU (RTX PRO 6000 Blackwell); en otras arquitecturas las metricas varian (en A100, en el tercer decimal).
- Licencia CreativeML Open RAIL++-M heredada de Stable Diffusion 2.1: se aplican restricciones de uso basadas en el uso, que afectan al modelo y a sus derivados, incluido uso comercial.
- El modelo no incluye estimacion de profundidad ni warping; la calidad depende de la linea base proporcionada, y el paper requiere busqueda de linea base por escena para su comparacion principal.
- El rendimiento cae en benchmarks con condiciones dificiles: Sintel presenta δ1 de 0,7019 y AbsRel de 0,2263 con linea base fija, notablemente peor que Booster o NYUv2.
- No se detallan sesgos conocidos, riesgo de alucinacion visual ni limitaciones de idioma en la informacion disponible (no aplica idioma).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se especifican requisitos minimos de VRAM ni latencia, lo que dificulta planificar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cvprsubmission/metricstereo-model
- Codigo: https://github.com/cvpr-submission/MetricStereo
- Pesos (descarga directa): https://huggingface.co/cvprsubmission/metricstereo-model/resolve/main/metricstereo.safetensors
- Encoder CLIP ViT-H/14 (open_clip, laion2b_s32b_b79k): no disponible como enlace directo en la informacion proporcionada
- Paper: no disponible (envio anonimo a CVPR 2027, sin enlace publico en la model card)
