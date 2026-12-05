# dronefreak/OpenSTL-mmnist_prednet_one_ep2000

## Resumen

OpenSTL-mmnist_prednet_one_ep2000 es un checkpoint de prediccion espacio-temporal de video publicado en Hugging Face por el usuario dronefreak como espejo no oficial del release `mmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve la tarea de forecasting de fotogramas sobre el benchmark Moving MNIST: recibe 10 fotogramas de 64x64 en escala de grises y predice los 10 siguientes. Su relevancia es fundamentalmente academica y de reproduccion: sirve como referencia para comparar metodos de prediccion espacio-temporal dentro del ecosistema OpenSTL.

El checkpoint contiene 4.723.201 parametros reales segun el fichero safetensors, aunque la model card reporta 12,5M de parametros y 8,6 GFLOPs en la tabla de resultados oficial. Esta discrepancia, junto con una advertencia explicita del propio autor, indica que el fichero etiquetado como PredNet es en realidad una red SimVP: el log de entrenamiento registra `method: simvp` con un fichero de configuracion de PredNet, y los pesos cargan estrictamente bajo la arquitectura SimVP. Es, por tanto, un caso de nomenclatura heredada del release original.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni tiene capacidades multilingues. Es un modelo de vision por computador especializado en prediccion de video, entrenado durante 2000 epocas con schedule OneCycle sobre datos sinteticos de Moving MNIST. La licencia es Apache-2.0, heredada de OpenSTL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (etiquetado como PredNet en el release original); red convolucional espacio-temporal |
| Parametros totales | 4.723.201 (segun safetensors); la model card reporta 12,5M en la tabla de resultados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de 10 fotogramas de 1x64x64) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, .pth (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura real del checkpoint es SimVP, un modelo convolucional para prediccion espacio-temporal que codifica la secuencia de entrada en un espacio latente y decodifica los fotogramas futuros. La forma de entrada y salida es fija: 10 x 1 x 64 x 64 (10 fotogramas observados, 10 predichos, un canal, 64x64 pixeles). El entrenamiento se realizo durante 2000 epocas con schedule OneCycle sobre Moving MNIST, un dataset sintetico generado a partir de digitos MNIST en movimiento (Srivastava et al., ICML 2015). No se dispone de informacion sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO, ya que no aplica a este tipo de modelo.

La innovacion tecnica destacable es negativa: el fichero esta mal etiquetado en el release upstream. El autor del espejo documenta que `mmnist_prednet_one_ep2000.pth` es una red SimVP, no PredNet, y que los pesos cargan estrictamente bajo esa arquitectura. El espejo anade `model.safetensors`, `config.json` con los hiperparametros registrados y un loader (`openstl_hub.py`), verificando round-trip bit-exacto, carga estricta y forward pass en CPU con OpenSTL v0.3.0. Las metricas no fueron reevaluadas.

## Capacidades

- Prediccion de video: genera 10 fotogramas futuros a partir de 10 fotogramas observados de 64x64 en escala de grises.
- Forecasting espacio-temporal sobre secuencias sinteticas de digitos en movimiento (Moving MNIST).
- Inferencia determinista por forward pass; no dispone de modo thinking ni generacion autoregresiva de texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa lenguaje).
- Sin vision general: solo secuencias de 1 canal y 64x64, no imagenes naturales ni video RGB.
- Sin audio.

## Casos de uso

- Reproduccion de benchmarks academicos: cargar el checkpoint con OpenSTL v0.3.0 para verificar los resultados reportados (MSE 31,85, MAE 90,01, SSIM 0,9273, PSNR 21,85) en la tarea Moving MNIST 10 a 10 y comparar metodos de prediccion espacio-temporal.
- Docencia e investigacion en prediccion de video: usar el modelo como ejemplo minimo (4,7M parametros) para ilustrar arquitecturas convolucionales espacio-temporales y el flujo de trabajo de OpenSTL sin requerir grandes recursos de computo.
- Validacion de pipelines de carga de pesos: el repo incluye `openstl_hub.py` y `config.json` para probar cargas estrictas, round-trip safetensors y forward pass en CPU, util en tests de integracion de herramientas de serializacion.
- Estudio de nomenclatura y trazabilidad de checkpoints: el caso documenta un error de etiquetado upstream (PredNet vs SimVP) y sirve como ejemplo de buenas practicas de verificacion de pesos en espejos de modelos.
- Baseline para experimentos de forecasting en datasets sinteticos: punto de partida barato para comparar tecnicas nuevas sobre Moving MNIST antes de escalar a datasets reales.
- Pruebas de infraestructura de inferencia: al ser un modelo pequeno (4,7M parametros, repo de 0,0 GB), permite validar entornos PyTorch, versiones de timm (<=0.6.11) y flujos de descarga desde Hugging Face sin coste de GPU.

## Benchmarks y rendimiento

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 2000 epoch | 12,5M | 8,6G | 659 | 31,85 | 90,01 | 0,9273 | 21,85 |

Datos tomados de la documentacion de OpenSTL, no reevaluados por el autor del espejo. No se han publicado comparaciones adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 4,7M de parametros en fp32 el modelo ocupa aproximadamente 19 MB, y la activacion para un batch de 1 secuencia de 10x1x64x64 es del orden de megabytes. Cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; una RTX 4090, A100 o H100 estan sobredimensionadas. Cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Cabe en consumer GPU: si, en cualquier modelo (GTX 1050, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y timm<=0.6.11; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput estimados: la tabla oficial reporta 659 FPS, probablemente medido en GPU; en CPU la latencia sera mayor pero sigue siendo adecuada para pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-mmnist_prednet_one_ep2000 (este) | 4,7M (safetensors) / 12,5M (reportado) | 10x1x64x64 | MSE 31,85, SSIM 0,9273 | Apache-2.0 | Hugging Face (espejo no oficial) |
| OpenSTL-MovingMNIST (repo bundle) | no disponible | 10x1x64x64 | no disponible | Apache-2.0 | Hugging Face |
| PredNet original (Lotter et al.) | no disponible | variable | no disponible | no disponible | no disponible |
| SimVP original (Gao et al.) | no disponible | variable | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta mal etiquetado: se presenta como PredNet pero es una red SimVP, segun el log y la verificacion de carga estricta. Cualquier uso que asuma arquitectura PredNet fallara.
- Discrepancia de parametros: 4.723.201 en safetensors frente a 12,5M reportados en la tabla de resultados; conviene verificar antes de usar en produccion.
- Dominio muy restringido: solo Moving MNIST sintetico, 1 canal, 64x64, 10 fotogramas de entrada y 10 de salida. No generaliza a video real, imagenes naturales ni resoluciones mayores.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling, agentes ni multilingues.
- Riesgo de sobreajuste al benchmark sintetico; no hay evidencia de rendimiento fuera de distribucion.
- Licencia Apache-2.0 para el codigo y pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios terminos que pueden restringir algunos usos.
- Es un espejo no oficial, sin afiliacion ni respaldo de los autores de OpenSTL; el autor puede solicitar cambios o retirada.
- Las metricas no fueron reevaluadas por el autor del espejo; se toman de la documentacion oficial.
- Sin garantias de mantenimiento ni soporte; 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_prednet_one_ep2000
- Repo bundle Moving MNIST: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos mmnist-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
