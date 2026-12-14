# lyj-flower/PaleVision

## Resumen

PaleVision es un modelo de investigacion para segmentacion semantica sobre imagenes hiperespectrales, desarrollado por el autor lyj-flower (repositorio de pesos en Hugging Face) y vinculado al trabajo "Paleoinspired Vision: From Exploring Colour Vision Evolution to Inspiring Camera Design", aceptado en NeurIPS 2026. El modelo propone una capa de percepcion visual evolutiva aprendible (EVPL, *evolutionary visual perception layer*) que modela las respuestas espectrales de las opsinas y actua como filtro previo a un encoder de segmentacion (MiT, PVT-v2, Twins-SVT) con cabeza SegFormer.

El problema que resuelve es el procesamiento de cubos hiperespectrales (por ejemplo, 31 bandas en el dataset Mars MSL) para tareas de segmentacion, deteccion y conteo, sustituyendo filtros espectrales fijos por respuestas de opsina aprendidas de forma diferenciable. Es relevante porque permite estudiar que longitudes de onda resultan informativas para cada tarea y transferir el diseno a sensores de camara, ademas de ofrecer checkpoints publicados con mIoU y AP medidos en cinco conjuntos de datos hiperespectrales.

El repositorio ocupa 0,4 GB, usa PyTorch 2.6.0 con CUDA 12.6 y licencia MIT. No es un modelo de lenguaje: no tiene ventana de contexto textual ni capacidades generativas, sino que opera sobre tensores de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa EVPL (opsin) + encoder de vision (MiT-B0 a MiT-B3, PVT-v2-B2, Twins-SVT-Small) + cabeza SegFormer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada hiperespectral de 31 bandas, H x W configurable) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch `.pth` en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoints de PyTorch; diccionarios con `backbone`, `head`, `evpl` para segmentacion, y `state_dict` unico para deteccion y conteo) |

## Arquitectura y entrenamiento

La arquitectura consta de tres piezas: una capa EVPL que proyecta el cubo hiperespectral (por ejemplo, 31 canales en Mars MSL, con una proyeccion 2-a-3 en el caso LIB-HSI) a un numero reducido de respuestas tipo opsina; un backbone de segmentacion (MiT-B0, MiT-B3, PVT-v2-B2 o Twins-SVT-Small segun el experimento); y una cabeza de segmentacion estilo SegFormer. En las variantes de deteccion y conteo (MinnApple) la EVPL se combina con cabezas especificas y puede estar fija, entrenable o en modo *free*.

El entrenamiento se realiza sobre cinco conjuntos hiperespectrales: MODID, MHSI, LIB-HSI, MinnApple y Mars MSL. No se documenta en la informacion disponible el numero de tokens o muestras, la composicion exacta de los datasets ni si se empleo RLHF/DPO (no aplica a este tipo de modelo). La innovacion tecnica destacable es la EVPL aprendible: las longitudes de onda pico de las opsinas se optimizan de forma diferenciable junto con la red, lo que permite inspeccionar que bandas espectrales aprende a usar el modelo. Los checkpoints liberados contienen solo parametros de modulo (sin estado del optimizador ni contadores de epoca) y la semilla por defecto es 42.

## Capacidades

- Segmentacion semantica sobre imagenes hiperespectrales (MODID, MHSI, LIB-HSI, MinnApple).
- Deteccion de objetos en imagenes hiperespectrales (MinnApple, AP@50 0.3105).
- Conteo de instancias (MinnApple, MAE 2.446).
- Modelado de respuestas espectrales de opsinas mediante EVPL, con modos de opsina fija, entrenable o libre (*free*).
- Inspeccion de longitudes de onda pico aprendidas para analisis cientifico.
- Intercambio de encoder (*encoder swap*) sobre MODID y MHSI para comparar backbones.
- Experimentos de filtrado espectral en el conjunto Mars MSL (checkpoint `mars_spectral.pth`, epoca 1000).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision puro.

## Casos de uso

- Segmentacion de cubos hiperespectrales en teledeteccion: usar los checkpoints de MODID o MHSI con encoder Twins-SVT-Small o PVT-v2-B2 para clasificar pixeles por material o cobertura, aprovechando la EVPL para reducir 31 bandas a pocas respuestas de opsina.
- Deteccion y conteo en agricultura de precision: los checkpoints de MinnApple permiten localizar y contar manzanas en imagenes hiperespectrales, con MAE 2.446 en conteo, integrables en pipelines de estimacion de cosecha.
- Diseno de sensores de camara: extraer las longitudes de onda pico de la EVPL entrenada para decidir que filtros espectrales fisicos implementar en un sensor de bajo coste.
- Analisis espectral planetario: el checkpoint de Mars MSL (epoca 1000) sirve para estudiar que bandas resultan discriminativas en datos marcianos antes de construir un segmentador completo.
- Reproduccion de investigacion: los scripts `modid_exp.py`, `mhsi_exp.py`, `lib_hsi_exp_v2.py`, `minneapple_exp.py` y `encoder_swap_exp.py` permiten reproducir los resultados del paper con semilla 42.
- Comparativa de backbones: `encoder_swap_exp.py` con `--opsin_mode free` permite evaluar MiT, PVT-v2 y Twins-SVT bajo la misma capa EVPL en MODID o MHSI.
- Prototipado en CPU: la carga de checkpoints en CPU no requiere GPU, lo que facilita la inspeccion de pesos y la extraccion de parametros de opsina en entornos sin acelerador.

## Benchmarks y rendimiento

Resultados reportados por el autor para los pesos liberados:

| Checkpoint | Conjunto | Configuracion | Metrica | Valor |
|---|---|---|---|---|
| `modid_twins_svt_small_free.pth` | MODID | Twins-SVT-Small, FreeConv | mIoU | 0.6006 |
| `mhsi_pvt_v2_b2_free.pth` | MHSI | PVT-v2-B2, FreeConv | mIoU | 0.5727 |
| `lib_hsi.pth` | LIB-HSI | MiT-B3, EVPL de 3 opsinas con proyeccion 2-a-3 | mIoU | 0.3407 |
| `minneapple.pth` | MinnApple | Segmentacion, opsin evolve | mIoU | 0.4845 |
| `minneapple_detection.pth` | MinnApple | Deteccion, opsin fija | AP@50 | 0.3105 |
| `minneapple_counting.pth` | MinnApple | Conteo, opsin entrenable | MAE | 2.446 |
| `mars_spectral.pth` | Mars MSL | EVPL espectral, epoca 1000 | sin mIoU reportado | no disponible |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que el entrenamiento se ejecuto en una GPU NVIDIA con memoria suficiente para MiT-B0 hasta Twins-SVT-Small a las resoluciones de `configs/`.
- GPU recomendadas: NVIDIA con CUDA 12.6 y PyTorch 2.6.0; no se especifica modelo concreto (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano del repo (0,4 GB) sugiere que la inferencia es viable en GPU de gama media, pero no hay dato oficial.
- Carga en CPU: soportada para los checkpoints, sin necesidad de GPU.
- Opciones de despliegue: scripts PyTorch con `torchrun` (`mars_exp.py`, `modid_exp.py`, `mhsi_exp.py`, `lib_hsi_exp_v2.py`, `minneapple_exp.py`, `encoder_swap_exp.py`, `minneapple_det_count_exp.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna, los propios checkpoints de PaleVision difieren entre si por backbone y conjunto: Twins-SVT-Small alcanza mIoU 0.6006 en MODID, PVT-v2-B2 alcanza 0.5727 en MHSI y MiT-B3 alcanza 0.3407 en LIB-HSI, lo que refleja la dificultad del conjunto mas que una comparativa entre arquitecturas.

## Limitaciones y advertencias

- Los checkpoints estan ligados a los conjuntos de datos y al numero de clases usados en entrenamiento; no generalizan a otras taxonomias sin reentrenar.
- No es un sistema medico ni de navegacion de proposito general; el autor lo restringe a reproduccion de experimentos e inspeccion de opsinas.
- El archivo de Marte (`mars_spectral.pth`) es la EVPL espectral de la epoca 1000 y no reporta mIoU de segmentacion.
- El checkpoint de LIB-HSI se ensamblo a partir del mejor backbone, cabeza y EVPL guardados por separado en la mejor ejecucion finalizada, no de un unico estado de entrenamiento.
- Los conjuntos de datos no se redistribuyen; es necesario descargarlos y colocarlos en `datasets/` con el layout del README.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica (modelo discriminativo, no generativo).
- Restricciones de licencia: MIT permite uso comercial, pero la utilidad practica esta limitada por el dominio hiperespectral y los datos de entrenamiento.
- Requiere instalar `mmcv` con una build de PyTorch compatible con CUDA 12.6 y el driver local; el wheel por defecto puede fallar.
- El repositorio de Hugging Face registra 0 descargas y 0 likes en el momento de la consulta, y el ID del autor (`lyj-flower`) difiere del repositorio de pesos enlazado (`smilelab/PaleVision`), lo que conviene verificar antes de usar los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/lyj-flower/PaleVision
- Pesos en Hugging Face: https://huggingface.co/smilelab/PaleVision
- Paper (arXiv): https://arxiv.org/abs/2412.19439
- Web del proyecto: https://luyijie-research.github.io/PaleVision/
- Codigo: https://github.com/luyijie-research/PaleVision
