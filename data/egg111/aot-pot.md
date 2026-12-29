# egg111/AOT-POT

## Resumen

AOT-POT (Adaptive Operator Transformation for Large-Scale PDE Pre-training) es un operador neuronal desarrollado por investigadores del Instituto de Automática de la Academia China de Ciencias y la Universidad de Tsinghua, presentado en NeurIPS 2026. Su tarea es la predicción de la evolución de campos fisicos bidimensionales: dado un historial de 10 frames consecutivos sobre una rejilla de 128 x 128, predice el siguiente frame y permite encadenar predicciones para rollouts mas largos o ajustar el modelo a nuevas ecuaciones en derivadas parciales (PDE).

Se publican tres checkpoints preentrenados de distinto tamano (Tiny, Small y Medium), con 7,94 M, 32,03 M y 124,58 M de parametros respectivamente. El modelo combina agregacion temporal, expansion en cuatro flujos paralelos, mezcla adaptativa controlada por normalizacion Sinkhorn y bloques de Fourier, un diseno عصبي hibrido entre operadores tipo FNO y mecanismos de enrutado estilo mixture-of-experts.

Es relevante ahora porque aborda el preentrenamiento a gran escala de operadores neuronales sobre 12 conjuntos de datos de fluidodinamica (Navier-Stokes, aguas poco profundas, difusion-reaccion), ofreciendo checkpoints reutilizables y un flujo de fine-tuning documentado para adaptarlos a nuevas ecuaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal con mezcla adaptativa multi-flujo y bloques de Fourier (clase `DPOTNet`) |
| Parametros totales | 7,94 M (Tiny) / 32,03 M (Small) / 124,58 M (Medium); configuracion Large disponible sin pesos publicados |
| Parametros activos | No disponible (no es un MoE clasico; cuatro flujos paralelos con mezcla adaptativa) |
| Longitud de contexto | 10 frames de historial sobre rejilla 128 x 128, con 4 canales de entrada y salida |
| Tipos de cuantizacion | No disponible (solo se publican checkpoints PyTorch en precision original) |
| Idiomas soportados | No aplicable (modelo de campos fisicos, no linguistico) |
| Licencia | No disponible |
| Formato de pesos | PyTorch checkpoint (`.pth`) con diccionarios `model`, `args` y `optimizer` |

## Arquitectura y entrenamiento

AOT-POT agrega temporalmente el historial de entrada y expande las caracteristicas resultantes en cuatro flujos paralelos. En cada capa, la entrada determina como se combinan los flujos antes de la mezcla de Fourier, y distribuye la salida de vuelta a cada flujo. La normalizacion Sinkhorn fuerza a que las filas y columnas de la matriz de mezcla residual sumen uno, actuando como una regularizacion tipo doubly-stochastic sobre el enrutado entre flujos. Una capa de lectura aprendida combina los flujos para predecir el campo siguiente. La implementacion expone parametros como `n_streams`, `sinkhorn_iter`, `complex_norm`, `sandwich_norm` y `use_mhc` (adaptacion de hiperconexiones de tipo multi-hyper-connection).

El preentrenamiento utiliza 12 conjuntos de datos de cuatro fuentes: FNO (3 conjuntos, Navier-Stokes incompresible), PDEBench (6 conjuntos, Navier-Stokes compresible, aguas poco profundas, difusion-reaccion), PDEArena (2 conjuntos, Navier-Stokes y Navier-Stokes condicionado) y CFDBench (1 conjunto con mezcla preprocesada de tareas de fluidos). El cargador de referencia redimensiona campos con interpolacion bilineal y rellena canales no usados con unos. No se documenta en la informacion disponible el numero exacto de tokens, el volumen de datos ni el uso de RLHF o DPO; al tratarse de un modelo fisico, esta ultima cuestion no aplica en el sentido habitual.

## Capacidades

- Prediccion de campos fisicos 2D en rejilla fija 128 x 128 con 4 canales de entrada y 4 de salida.
- Rollout autoregresivo: realimentando la prediccion como nuevo frame (ventana deslizante de 10 frames) se obtienen predicciones multi-paso.
- Preentrenamiento multi-PDE que actua como base para fine-tuning en nuevos sistemas fisicos.
- Inferencia en CPU y GPU via PyTorch (ejemplo oficial que funciona en CPU sin datos de entrenamiento).
- Soporte de seleccion de checkpoint mediante `hf_hub_download`, con lectura de arquitectura desde los argumentos guardados.
- No soporta tool calling, agentes, generacion de lenguaje, vision general ni capacidad multilingue.

## Casos de uso

- Simulacion de fluido rapida en tiempo real: sustituye resolutores numericos costosos por una inferencia de 7,94 M de parametros (Tiny) que cabe en una CPU o GPU integrada, adecuada para vistas de baja fidelidad durante el diseno.
- Correccion de errores en simulaciones de Navier-Stokes: usando Small o Medium como modelo de correccion residual sobre un solver clasico, prediciendo la siguiente iteracion con menos pasos de resolucion.
- Prototipado de nuevos modelos fisicos: el preentrenamiento multi-PDE actua como inicializacion para fine-tuning en una PDE objetivo con la configuracion `dpot_finetune.yaml`, reduciendo el coste frente a entrenar desde cero.
- Prediccion de series temporales de campos de difusion-reaccion en procesos quimicos: la ventana de 10 frames permite modelar evoluciones monotonicas con menos errores de acumulacion que un modelo de un solo paso.
- Investigacion reproducible con NeurIPS: el codigo y las configuraciones de entrenamiento estan publicados en GitHub, lo que permite reproducir el preentrenamiento y comparar metodologias FNO frente a Architecturas mixtas.
- Docencia y experimentacion sobre operadores neuronales: los checkpoints Tiny y Small (menos de 40 M de parametros) caben en una GPU de consumo, permitiendo experimentos de ablacion sobre `n_streams`, normalizacion Sinkhorn y numero de bloques de Fourier.
- Simulacion de aguas poco profundas en预警 de avenidas: con PDEBench como dominio de preentrenamiento, el modelo puede ajustarse para predecir elevacion y velocidad de la superficie en escenarios acotados a rejilla 128 x 128.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se han publicado cifras. Estimacion razonable a partir del tamano: Tiny (~30-60 MB en pesos fp32), Small (~130 MB), Medium (~500 MB); el consumo total depende del historial de 10 x 128 x 128 x 4 floats y de los mapas de activacion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar Tiny y Small; Medium se beneficia de GPUs con 4-8 GB. No hay datos sobre uso en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, la configuracion Tiny (7,94 M parametros) y Small (32 M) estan disenadas para caber en GPU de gama media e incluso CPU.
- Opciones de despliegue: codigo PyTorch oficial (repositorio NeurIPS2026_AOT-POT), carga directa con `hf_hub_download` y `torch.load`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (que son servidores de LLM y no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AOT-POT Tiny | 7,94 M | 10 frames x 128 x 128 x 4 canales | No disponible | Pesos publicados en HF |
| AOT-POT Small | 32,03 M | 10 frames x 128 x 128 x 4 canales | No disponible | Pesos publicados en HF |
| AOT-POT Medium | 124,58 M | 10 frames x 128 x 128 x 4 canales | No disponible | Pesos publicados en HF |
| FNO (referencia del paper) | No disponible | No disponible | No disponible | Referencia en paper |
| Operadores FNO/PDEBench comparables | No disponible | No disponible | No disponible | No se especifican en la informacion |

No se dispone de datos de rendimiento ni de licencias de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se indica licencia del modelo, lo que impide confirmar derechos de uso comercial; el uso en produccion queda sujeto a verificacion con los autores.
- Operadores neuronales como AOT-POT tienden a acumular error en rollouts largo; el propio autor recomienda "medir el error en el rollout completo" en los datos objetivo.
- Rejilla fija de 128 x 128: cualquier dominio fuera de esa dimension requiere redimensionar con interpolacion bilineal, lo que introduce sesgos de escala.
- La prediccion bicanal sirve solo para campos fisicos de fluidos; no es un modelo general de lenguaje, vision ni razonamiento simbolico.
- El preentrenamiento se limita a los cuatro dominios citados (Navier-Stokes, aguas poco profundas, difusion-reaccion, mezcla CFDBench); dominios fuera de esa familia de PDE requeriran fine-tuning y validacion propia.
- Riesgo de alucinacion en el sentido de predicciones fisicamente inconsistentes: no se documentan restricciones de conservacion (divergencia, energia) del campo predicho.
- No hay informacion sobre sesgos, privacidad ni estandar de reproducion numerica mas alla de Python 3.9.25 y PyTorch 2.4.0.

## Enlaces

- [Repositorio Hugging Face egg111/AOT-POT](https://huggingface.co/egg111/AOT-POT)
- [Paper arXiv:2605.15793](https://arxiv.org/abs/2605.15793)
- [Pagina de poster en NeurIPS 2026](https://nips.cc/virtual/2026/loc/sydney/poster/153792)
- [Repositorio GitHub con codigo y configuraciones](https://github.com/shiliu-egg/NeurIPS2026_AOT-POT)
- [Configuraciones de entrenamiento](https://github.com/shiliu-egg/NeurIPS2026_AOT-POT/tree/main/configs)
- [Guia de conjuntos de datos](https://github.com/shiliu-egg/NeurIPS2026_AOT-POT#-datasets)
- [Cargador de datos de referencia](https://github.com/shiliu-egg/NeurIPS2026_AOT-POT/blob/main/utils/griddataset.py)
- [Script de fine-tuning](https://github.com/shiliu-egg/NeurIPS2026_AOT-POT/blob/main/finetune.py)
- Checkpoints: [model_Ti.pth](https://huggingface.co/egg111/AOT-POT/resolve/main/model_Ti.pth) · [model_S.pth](https://huggingface.co/egg111/AOT-POT/resolve/main/model_S.pth) · [model_M.pth](https://huggingface.co/egg111/AOT-POT/resolve/main/model_M.pth)
- [Paper adicional arXiv:2403.03542](https://arxiv.org/abs/2403.03542)
