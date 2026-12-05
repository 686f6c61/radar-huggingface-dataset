# dronefreak/OpenSTL-human_dmvfn_cos_ep50

## Resumen

OpenSTL-human_dmvfn_cos_ep50 es un checkpoint de prediccion espaciotemporal de video publicado por el usuario dronefreak como espejo no oficial del release `human-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. A pesar del nombre, el autor del repo advierte de que el checkpoint no es una red DMVFN sino una SimVP con bloque gSTA: el propio log de entrenamiento registra `method: simvp` y `model_type: gsta`. El modelo resuelve la tarea de forecasting de fotogramas: recibe 4 frames de 3x256x256 y predice los 4 siguientes, sobre el benchmark Human3.6M.

Se trata de un modelo muy pequeno (8,62 millones de parametros, repo de 0,1 GB) orientado a investigacion en aprendizaje predictivo espaciotemporal, no a generacion de texto ni a tareas de lenguaje. No procesa tokens ni dispone de ventana de contexto linguistica: su "entrada" son tensoras de video. Es relevante como pieza reproducible para comparar metodos de prediccion de video y como ejemplo de publicacion de pesos en safetensors con cargador propio y verificacion bit a bit.

La ficha se basa exclusivamente en la model card, los tags de Hugging Face y los metadatos del repo. El propio autor indica que las metricas de test estan al final del fichero de log y que no fueron re-evaluadas, por lo que no se dispone de cifras verificadas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloque gSTA (transformer espaciotemporal), etiquetado DMVFN en el nombre del checkpoint |
| Parametros totales | 8.622.339 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 4 frames de 3x256x256 |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal) y .pth original de PyTorch |

## Arquitectura y entrenamiento

El modelo es una red SimVP (Simple Video Prediction) con bloque de atencion espaciotemporal gSTA, segun el log de entrenamiento incluido en el repo. La entrada es un tensor de forma `(batch, 4, 3, 256, 256)` con valores en [0, 1] y la salida es `(batch, 4, 3, 256, 256)`. El checkpoint se entreno durante 50 epocas con un schedule de learning rate coseno. El nombre del fichero (`dmvfn`) no corresponde a la arquitectura real, una discrepancia que el autor del espejo documenta explicitamente.

Los datos de entrenamiento son Human3.6M (Ionescu et al., TPAMI 2014), un dataset de captura de movimiento humano con licencia academica propia que no se redistribuye en el repo. No se detalla en la informacion disponible el numero de tokens o frames de entrenamiento, la composicion exacta del split ni si se aplicaron tecnicas de regularizacion adicionales. La innovacion tecnica destacable es la publicacion en safetensors con verificacion bit-exacta, el prefijo `module.` de DDP eliminado y un cargador (`openstl_hub.py`) que reconstruye la configuracion a partir del log para hacer una carga estricta.

## Capacidades

- Prediccion de video a corto plazo: dado un contexto de 4 frames, genera los 4 siguientes con resolucion 256x256 y 3 canales RGB.
- Forecasting espaciotemporal sobre secuencias de movimiento humano (Human3.6M).
- Inferencia por lotes sobre tensores normalizados en [0, 1]; compatible con CPU y GPU via PyTorch.
- Carga estricta con OpenSTL v0.3.0 mediante el script `openstl_hub.py` incluido.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del video.

## Casos de uso

- Investigacion en prediccion de video: usar el checkpoint como baseline SimVP+gSTA en experimentos comparativos dentro del benchmark OpenSTL, con la ventaja de que la carga estricta y el safetensors verifican la reproducibilidad.
- Reproduccion de resultados academicos: cargar el modelo con `openstl_hub.py` para replicar el forward pass documentado y contrastar con las metricas del log original.
- Prototipado de interpolacion temporal: predecir frames intermedios o futuros en secuencias de movimiento para tareas de aumentacion de datos en vision por computador.
- Docencia y formacion: ejemplo compacto (8,62 M de parametros) de arquitectura espaciotemporal y de buenas practicas de publicacion de pesos en safetensors.
- Analisis de movimiento humano: forecasting de poses y trayectorias en clips de Human3.6M para estudiar dinamica corporal en entornos controlados de laboratorio.
- Validacion de pipelines de despliegue: modelo ligero para probar integraciones de PyTorch, carga desde Hugging Face Hub y ejecucion en CPU antes de escalar a modelos mayores.
- Pruebas de regresion de infraestructura: su tamano reducido permite ejecutarlo en CI para verificar que el entorno de OpenSTL y las dependencias (`timm<=0.6.11`) funcionan correctamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas de test estan al final de `human_dmvfn_cos_ep50.log` y que no fueron re-evaluadas por el autor del espejo. No se aportan cifras de MSE, MAE, PSNR ni SSIM, por lo que no se incluye tabla comparativa de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote pequeno, dado el tamano de 8,62 M de parametros y tensores de 4x3x256x256.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-human_dmvfn_cos_ep50 (este) | 8,62 M | 4x3x256x256 a 4x3x256x256 | no aplica | Apache-2.0 | Hugging Face (espejo no oficial) |
| SimVP original (OpenSTL) | no disponible | variable segun benchmark | no aplica | Apache-2.0 | GitHub OpenSTL |
| DMVFN original | no disponible | variable segun benchmark | no aplica | no disponible | Repo de los autores |
| PredRNN / PredRNN-v2 | no disponible | variable segun benchmark | no aplica | no disponible | Implementaciones en OpenSTL |

La comparativa se limita a metodos del mismo benchmark (OpenSTL) porque no se dispone de especificaciones cerradas de los alternativos en la informacion proporcionada. No se incluyen cifras de rendimiento comparado al no haber benchmarks publicados en el repo.

## Limitaciones y advertencias

- El nombre del checkpoint induce a error: se llama `dmvfn` pero la red es SimVP+gSTA, segun el log incluido. Cualquier comparacion que asuma DMVFN sera incorrecta.
- Modelo de vision sin capacidades de lenguaje: no genera texto, no razona y no soporta tool calling; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Entrenado exclusivamente sobre Human3.6M, un dataset de captura de movimiento en laboratorio; el dominio de aplicacion es estrecho y la generalizacion a video real es incierta.
- La licencia del dataset Human3.6M es academica y puede restringir el uso comercial del modelo entrenado, aunque los pesos se distribuyan como Apache-2.0. Es necesario revisar los terminos del dataset antes de cualquier uso en produccion.
- Riesgo de alucinacion en el sentido de predicciones visuales plausibles pero incorrectas: el forecasting de video no garantiza consistencia fisica ni temporal fuera del dominio de entrenamiento.
- No se han publicado metricas verificadas en el repo; las cifras del log no fueron re-evaluadas por el autor del espejo.
- Es un espejo no oficial sin afiliacion con los autores de OpenSTL; la trazabilidad depende del release original `human-weights`.
- Dependencia de versiones concretas (`timm<=0.6.11`, OpenSTL v0.3.0); cambios de version pueden romper la carga estricta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_dmvfn_cos_ep50
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
