# Linzhan/UniMate

## Resumen

UniMate es un modelo de generacion de movimiento condicionado por texto desarrollado por Linzhan (presentado en SIGGRAPH Asia 2026) que anima esqueletos de cualquier topologia: animales, humanoides y objetos riggeados. A diferencia de los modelos de text-to-motion clasicos, que estan atados a un esqueleto humano fijo (SMPL, Mixamo), UniMate acepta como entrada la T-pose del esqueleto, su jerarquia y etiquetas de joints limpias, y produce movimiento para entre 5 y 70 joints.

Tecnicamente es un denoiser transformer con atencion sobre grafo y condicionamiento de texto mediante AdaLN, entrenado con flow matching (trayectoria lineal, prediccion de velocidad). El codificador de texto es un `google/flan-t5-base` congelado. Los checkpoints publicados rondan los 47,8M a 74,1M de parametros (solo el denoiser), lo que los hace muy ligeros para inferencia.

Su relevancia actual radica en la unificacion: un unico modelo cubre esqueletos de distinta topologia sin reentrenar por rig, algo que simplifica pipelines de animacion procedural y prototipado en videojuegos, simulacion y robotica. La licencia CC-BY-NC-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denoiser con graph attention (variante con full attention y cross-attention disponible); flow matching con trayectoria lineal y prediccion de velocidad |
| Parametros totales | 74,1M (variantes UniML3D graph attention); 66,2M (variante cross-attention); 47,8M (Mixamo y Truebones). Solo denoiser; el encoder de texto `google/flan-t5-base` es congelado y se descarga aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de generacion de 60 frames a 30 fps; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `.pt`) |
| Idiomas soportados | Ingles (descripciones de movimiento) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints), con `config.json` y ficheros `.npy` auxiliares; repo de 67,9 GB |

## Arquitectura y entrenamiento

El denoiser es un transformer de anchura 512, 8 cabezas y 10 capas (6 capas en los modelos Mixamo y Truebones). La variante recomendada usa atencion sobre grafo con condicionamiento de texto por AdaLN; existe una variante con atencion completa y cross-attention de texto. El modelo opera como flow matching sobre una trayectoria lineal prediciendo el campo de velocidad, con classifier-free guidance (dropout de caption del 10%, escala por defecto 3,0). La entrada de texto se codifica con un `google/flan-t5-base` congelado.

La salida son 60 frames a 30 fps; por joint se emiten posicion (3), rotacion relativa a la T-pose (6) y velocidad (3). El entrenamiento usa AdamW (lr 1e-4, betas 0,9/0,99, weight decay 1e-5, clipping 1,0), warmup lineal del 3% y decaimiento coseno hasta el 5%, con EMA 0,9999 usada en inferencia. La funcion de perdida combina L2 de flow matching enmascarada, 0,5 x distancia geodesica de rotacion y 0,1 x suavidad de velocidad. Las ventanas son de 60 frames a 30 fps, batch 16 por GPU, con aumentaciones de adicion/eliminacion de joints, pooling y perturbacion (el modelo Mixamo usa batch 32 sin aumentaciones). Los modelos UniML3D v3 se entrenaron durante 150k pasos en 8x H100 (~35 h el graph attention, ~54 h el cross-attention); los modelos Mixamo y Truebones, 80k-120k pasos en 4x H100.

## Capacidades

- Generacion de movimiento condicionada por texto para esqueletos de 5 a 70 joints (hasta 85 en el modelo Truebones), incluyendo animales, humanoides y objetos riggeados.
- Generalizacion a topologias arbitrarias: acepta T-pose, jerarquia y etiquetas de joints como entrada.
- Generacion de 60 frames a 30 fps por inferencia, con salida por joint de posicion, rotacion relativa a la T-pose y velocidad.
- Control de fidelidad al texto mediante classifier-free guidance configurable (escala por defecto 3,0).
- Capacidades auxiliares mencionadas en la documentacion del codigo: in-betweening, edicion de joints y expansion de movimiento.
- No es un modelo de lenguaje: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles para las descripciones de movimiento.

## Casos de uso

- Prototipado rapido de animaciones en videojuegos: dado un rig GLB/glTF/FBX propio, se preprocesa con `data_process.rig_preprocess`, se etiquetan los joints y se generan clips de 2 segundos (60 frames a 30 fps) a partir de prompts en ingles, acelerando la iteracion de animacion antes de pasar a animacion manual.
- Animacion de criaturas no humanas: el modelo cubre esqueletos de animales (aguila, tiburon, oso, ciempiés, mono en los ejemplos y el dataset Truebones), algo que los modelos SMPL/Mixamo no pueden hacer sin reentrenar.
- Animacion de objetos riggeados y robots: el ejemplo incluido con el codigo usa el cuadrupedo Unitree Go2, lo que permite generar marcha, encabritamiento y otras conductas para simulacion robotica o demostraciones.
- Generacion de variantes de movimiento: con `--num_repetitions` se obtienen multiples muestras del mismo prompt para seleccionar la mejor o construir librerias de clips.
- In-betweening y expansion de movimiento: la documentacion del codigo expone utilidades para interpolar entre poses clave y expandir clips, utiles en pipelines de motion editing.
- Investigacion en text-to-motion: al ser un modelo ligero (47,8M-74,1M parametros) con receta de entrenamiento publicada y dataset UniML3D, sirve como baseline reproducible para experimentos de flow matching sobre esqueletos.
- Previsualizacion interactiva: existe una demo interactiva en la pagina del proyecto para probar prompts sin montar el entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 47,8M-74,1M de parametros en el denoiser mas el encoder `flan-t5-base` (~250M), el modelo cabe holgadamente en GPUs consumer, aunque no se publican cifras de VRAM.
- GPU recomendadas: no se especifican para inferencia; el entrenamiento se realizo en 8x H100 (modelos UniML3D) y 4x H100 (Mixamo y Truebones).
- Cabe en GPU consumer: si, por tamano de parametros, aunque no se indica un modelo concreto ni requisitos minimos.
- Opciones de despliegue: inferencia via el repositorio de codigo (`python -m unimate.inference.sample`) y script `scripts/run_animate_motion.sh` para aplicar el movimiento a la malla; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de movimiento).
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repo completo ocupa 67,9 GB, pero la descarga selectiva por checkpoint (con `hf download --include`) reduce mucho el espacio necesario.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna, las variantes del propio UniMate se diferencian asi:

| Modelo | Arquitectura | Joints | Pasos | Parametros | Estado |
|---|---|---|---|---|---|
| `unimate_uniml3d_f60_v3` | graph attention, AdaLN | 5-70 | 150k | 74,1M | Recomendado |
| `unimate_uniml3d_f60_v3_cross_attn` | full attention, cross-attention | 5-70 | 150k | 66,2M | Variante |
| `unimate_mixamo_f60_v2` | graph attention, AdaLN | 22 (un rig) | 120k | 47,8M | Recomendado para Mixamo |
| `unimate_truebones_f60_v2` | graph attention, AdaLN | 5-85 | 80k | 47,8M | Recomendado para Truebones |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin permiso del autor.
- Solo acepta descripciones de movimiento en ingles.
- Ventana fija de 60 frames a 30 fps (2 segundos) por generacion; clips mas largos requieren expansion o concatenacion.
- Los modelos UniML3D cubren esqueletos de 5 a 70 joints; el modelo Truebones amplia a 85 joints pero solo cubre 73 de las 74 especies del dataset (falta Dragon).
- El modelo Mixamo solo anima el rig de 22 joints de Mixamo.
- Requiere preprocesado del rig (etiquetado de joints y revision manual) antes de animar assets propios.
- Riesgo de alucinacion de movimiento: no se documentan metricas de fidelidad al prompt ni evaluaciones cuantitativas en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos; el dataset UniML3D y los modelos derivados de Mixamo/Truebones pueden heredar los sesgos de sus fuentes.
- No es un modelo de lenguaje ni de vision: no admite tool calling, agentes ni entrada multimodal.
- El repo completo ocupa 67,9 GB; conviene descargar solo el checkpoint necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Linzhan/UniMate
- Pagina del proyecto: https://linzhanmou.com/unimate/
- Paper (arXiv:2609.05415): https://arxiv.org/abs/2609.05415
- Video: https://youtu.be/xbndC-dEuVw
- Codigo: https://github.com/Friedrich-M/UniMate
- Dataset UniML3D: https://huggingface.co/datasets/Linzhan/UniML3D
- Demo interactiva: https://linzhanmou.com/unimate/interactive.html
