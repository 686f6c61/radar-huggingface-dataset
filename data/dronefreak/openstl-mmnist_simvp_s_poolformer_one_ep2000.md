# dronefreak/OpenSTL-mmnist_simvp_s_poolformer_one_ep2000

## Resumen

OpenSTL-mmnist_simvp_s_poolformer_one_ep2000 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos Moving MNIST. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL, publicado en el track Datasets and Benchmarks de NeurIPS 2023. El modelo combina la arquitectura SimVP (un codificador-decodificador convolucional recurrente sin atencion) con bloques PoolFormer, y resuelve la tarea de pronostico de fotogramas: dado un clip de 10 fotogramas de 64x64 en escala de grises, predice los 10 fotogramas siguientes.

El checkpoint cuenta con 37,12 millones de parametros y un coste de 14,1 GFLOPs por inferencia, con una tasa de 341 FPS. Es un modelo de investigacion orientado a comparar metodos de aprendizaje predictivo espacio-temporal, no un modelo de lenguaje ni un generador de video general. Su relevancia radica en ser una referencia reproducible del benchmark OpenSTL, con pesos en safetensors verificados bit a bit frente a la release original en formato PyTorch.

Este repositorio es un espejo no oficial del checkpoint `mmnist_simvp_s_poolformer_one_ep2000.pth` de la release `mmnist-weights` de OpenSTL, con licencia Apache-2.0. No esta afiliado ni respaldado por los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + PoolFormer (codificador-decodificador convolucional con bloques PoolFormer) |
| Parametros totales | 37.115.393 (37,12 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 1x64x64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch (.pth) |

## Arquitectura y entrenamiento

SimVP es un modelo convolucional puro para prediccion espacio-temporal que evita mecanismos de atencion: un codificador reduce la resolucion espacial de los fotogramas de entrada, un traductor modela la dinamica temporal en el espacio latente y un decodificador reconstruye los fotogramas futuros. En esta variante, el traductor se sustituye por bloques PoolFormer, que emplean operaciones de pooling como mecanismo de mezcla de tokens en lugar de atencion, reduciendo el coste computacional. La entrada es un tensor de forma 10 x 1 x 64 x 64 y la salida tiene la misma forma para los 10 fotogramas pronosticados.

El entrenamiento se realizo durante 2000 epocas con un schedule OneCycle sobre Moving MNIST, un conjunto sintetico generado a partir de digitos MNIST (Srivastava et al., ICML 2015) en el que dos digitos se desplazan por el plano con rebotes y oclusiones. No se documenta en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a esta tarea). El checkpoint procede de la release oficial de OpenSTL y el espejo anade `config.json` con los hiperparametros registrados, un cargador (`openstl_hub.py`) y una verificacion de carga estricta y forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de fotogramas futuros: genera 10 fotogramas de 64x64 en escala de grises a partir de 10 fotogramas observados.
- Pronostico espacio-temporal de trayectorias de objetos sinteticos (digitos en movimiento con rebotes y oclusiones).
- Inferencia determinista por forward pass, sin muestreo estocastico.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento (thinking), vision general, audio ni otras modalidades fuera del video en escala de grises a 64x64.

## Casos de uso

- Evaluacion de metodos de prediccion de video: sirve como linea base reproducible del benchmark OpenSTL para comparar SimVP+PoolFormer con otros metodos (PredRNN, ConvLSTM, SwinLSTM) sobre Moving MNIST.
- Reproduccion de resultados academicos: permite verificar las metricas publicadas (MSE 20,96; MAE 64,31; SSIM 0,9539; PSNR 24,15) sin reentrenar, gracias a la copia safetensors bit a bit identica.
- Docencia y divulgacion: el modelo y su GIF comparativo de ground truth frente a prediccion son utiles para explicar prediccion espacio-temporal en cursos de vision por computador.
- Pruebas de integracion de pipelines de video: su bajo coste (14,1 GFLOPs, 341 FPS) permite usarlo como componente de prueba en sistemas de pronostico de secuencias antes de escalar a modelos mayores.
- Investigacion en eficiencia computacional: al carecer de atencion y usar pooling, es un banco de pruebas para estudiar alternativas a los transformers en tareas temporales.
- Desarrollo de prototipos de seguimiento de objetos sinteticos: util para validar tecnicas de forecasting de trayectorias en entornos controlados antes de aplicar modelos a datos reales.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epocas | 37,1 M | 14,1 G | 341 | 20,96 | 64,31 | 0,9539 | 24,15 |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos del benchmark con este mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para un batch de 1 con entrada 10x1x64x64 en precision FP32; el checkpoint ocupa aproximadamente 0,15 GB en FP32 y el repositorio completo 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU sin problema por el reducido coste computacional.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en placas integradas.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` y OpenSTL v0.3.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 341 FPS segun la documentacion de OpenSTL, lo que equivale a unos 2,9 ms por inferencia en el hardware de referencia (no especificado).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros checkpoints del benchmark OpenSTL (por ejemplo, variantes SimVP con ViT, ConvLSTM o PredRNN sobre Moving MNIST). La model card no incluye tabla comparativa frente a alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + PoolFormer (este) | 37,1 M | 10 fotogramas de entrada | MSE 20,96; SSIM 0,9539 | Apache-2.0 | Hugging Face |
| Alternativas OpenSTL | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente sobre Moving MNIST sintetico; no generaliza a video real ni a otras resoluciones o modalidades.
- Entrada y salida fijas de 10 fotogramas de 1x64x64; no admite variaciones de tamano ni de numero de fotogramas sin reentrenar.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento simbolico.
- Riesgo de alucinacion en el sentido de predicciones fisicamente inconsistentes en escenarios fuera de la distribucion de entrenamiento (mas de dos digitos, velocidades extremas, fondos no sinteticos).
- Sesgos limitados al dataset MNIST; los digitos manuscritos presentan sesgos demograficos y de estilo propios del corpus original.
- Licencia Apache-2.0 permite uso comercial del codigo y pesos, pero los datos de entrenamiento (MNIST y Moving MNIST) tienen sus propios terminos que pueden restringir ciertos usos.
- Es un espejo no oficial: los autores originales pueden solicitar cambios o retirada del repositorio.
- Las metricas no han sido re-evaluadas por el autor del espejo; se toman de la documentacion de OpenSTL.
- Requiere la version especifica de OpenSTL (v0.3.0) y `timm<=0.6.11` para cargar correctamente el checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_poolformer_one_ep2000
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper original de Moving MNIST (Srivastava et al., ICML 2015): no disponible en la informacion proporcionada
- Paper original de PoolFormer: no disponible en la informacion proporcionada
