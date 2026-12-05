# dronefreak/OpenSTL-mmnist_mau_one_ep200

## Resumen

OpenSTL MAU · Moving MNIST (10 → 10 frames) es un checkpoint de predicción espacio-temporal entrenado con el método MAU (Motion-Aware Unit) sobre el conjunto sintético Moving MNIST. Lo publica el usuario dronefreak como espejo no oficial de los pesos `mmnist_mau_one_ep200.pth` del release `mmnist-weights` del repositorio OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo original se presentó en el artículo de benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track). No es un modelo de lenguaje: es una red de pronóstico de vídeo que, dadas 10 fotogramas de 64×64 en escala de grises, predice los 10 fotogramas siguientes.

Con 4,48 millones de parámetros y 17,8 GFLOPs por inferencia, es un modelo muy ligero pensado para investigación y validación de pipelines de forecasting espacio-temporal, no para producción general. Su relevancia es doble: por un lado sirve como referencia reproducible del método MAU dentro del ecosistema OpenSTL; por otro, el autor documenta un problema en el release upstream (el checkpoint MAU de 2000 épocas es byte-idéntico al de MIM, por lo que nunca se publicó realmente), lo que convierte a este espejo en una pieza útil para auditar resultados del benchmark.

El checkpoint se distribuye en safetensors con conversión verificada bit a bit, incluye el `config.json` con los hiperparámetros registrados y un loader (`openstl_hub.py`) que reconstruye el modelo con carga estricta sobre OpenSTL v0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAU (Motion-Aware Unit), red espacio-temporal para predicción de vídeo |
| Parametros totales | 4.483.588 (4,48 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 10 fotogramas × 1 canal × 64 × 64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`mmnist_mau_one_ep200.pth`) |

## Arquitectura y entrenamiento

MAU es una unidad de atención al movimiento diseñada para capturar dependencias espacio-temporales en secuencias de vídeo. El modelo opera sobre tensores de forma `(batch, 10, 1, 64, 64)` y produce una salida de la misma forma con los 10 fotogramas futuros. Según los datos del release, el checkpoint consume 17,8 GFLOPs por inferencia y alcanza 201 FPS en el hardware de referencia del benchmark, lo que confirma su carácter ligero y su idoneidad para experimentación rápida.

El entrenamiento se realizó durante 200 épocas con planificador OneCycle sobre Moving MNIST, un dataset sintético generado a partir de dígitos MNIST (Srivastava et al., ICML 2015) en el que dos dígitos se mueven con rebotes dentro del plano. No se documenta en la información disponible el número de tokens ni composición adicional del dataset, ni si hubo etapas de RLHF/DPO (no aplicables a este tipo de modelo). El espejo incluye el log de entrenamiento original y el `config.json` con los hiperparámetros registrados, y el autor verifica carga estricta y forward pass en CPU con OpenSTL v0.3.0.

## Capacidades

- Predicción de vídeo a corto plazo: genera 10 fotogramas futuros a partir de 10 observados en escala de grises y 64×64.
- Forecasting espacio-temporal: modela trayectorias de objetos en movimiento sobre fondo estático.
- Reconstrucción de secuencias sintéticas: útil para validar pipelines de difusión, forecasting y world models sencillos.
- Integración con el ecosistema OpenSTL: carga mediante `openstl_hub.load_openstl` y compatible con la API `_predict` del framework.
- Ejecución en CPU: verificado forward pass en CPU, además de GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera del vídeo en escala de grises.

## Casos de uso

- Validación de pipelines de forecasting: sirve como baseline reproducible para comprobar que un entorno OpenSTL v0.3.0 carga y ejecuta correctamente antes de entrenar modelos propios.
- Reproducción de resultados del benchmark: permite recalcular MSE, MAE, SSIM y PSNR del método MAU en Moving MNIST y contrastarlos con la tabla publicada (26,86 / 78,22 / 0,9398 / 22,76).
- Auditoría del release upstream: al ser un espejo verificado del checkpoint de 200 épocas, facilita comprobar la discrepancia documentada con el checkpoint de 2000 épocas.
- Docencia y divulgación: su tamaño de 4,48 M de parámetros permite explicar atención espacio-temporal y predicción de vídeo en un portátil sin GPU dedicada.
- Prototipado de world models ligeros: como bloque de pronóstico en entornos simulados de bajo coste (robótica de juguete, videojuegos 2D).
- Pruebas de integración continua: al ejecutarse en CPU y con pesos de pocos MB, se puede incluir en tests automáticos que verifiquen la compatibilidad de versiones de OpenSTL y timm.
- Investigación comparativa de métodos: punto de partida para comparar MAU con PredRNN, SimVP, ConvLSTM u otros métodos del benchmark OpenSTL sobre el mismo dataset.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 200 epoch | 4,5 M | 17,8 G | 201 | 26,86 | 78,22 | 0,9398 | 22,76 |

No se han publicado en la información disponible resultados comparativos con otros métodos del benchmark (PredRNN, SimVP, ConvLSTM, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con lote 1 y precisión FP32; el modelo ocupa unos 18 MB en pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3050, RTX 4090, A100 o H100 son más que suficientes. El benchmark reporta 201 FPS en el hardware de referencia de OpenSTL.
- Cabe en cualquier GPU de consumo actual e incluso en CPU; el forward pass en CPU está verificado por el autor.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`, cargando pesos con `safetensors` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 201 FPS según la documentación de OpenSTL; no se han re-medido en este espejo.

## Comparativa con modelos similares

| Modelo | Params | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MAU (este) | 4,48 M | 10×1×64×64 | Moving MNIST 10→10 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| OpenSTL MIM | no disponible en esta ficha | 10×1×64×64 | Moving MNIST 10→10 | Apache-2.0 | Release OpenSTL |
| OpenSTL SimVP | no disponible en esta ficha | 10×1×64×64 | Moving MNIST 10→10 | Apache-2.0 | Release OpenSTL |
| PredRNN / ConvLSTM | no disponible en esta ficha | 10×1×64×64 | Moving MNIST 10→10 | según implementación | Repositorios originales |

Los datos de parámetros y rendimiento de los métodos alternativos no están incluidos en la información proporcionada; para una comparación rigurosa conviene consultar la tabla completa del artículo OpenSTL (arXiv:2306.11249).

## Limitaciones y advertencias

- Modelo de investigación, no de propósito general: solo predice fotogramas en escala de grises de 64×64 sobre Moving MNIST; no generaliza a vídeo real ni a otros dominios sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones ni razonamiento simbólico.
- Riesgo de degradación fuera de distribución: cambios de resolución, color, número de objetos o dinámicas distintas a las del dataset sintético invalidan las predicciones.
- El autor documenta un problema en el release upstream: `mmnist_mau_one_ep2000.pth` es byte-idéntico a `mmnist_mim_one_ep2000.pth` (mismo SHA-256) y su log corresponde a una ejecución MIM, por lo que el checkpoint MAU de 2000 épocas nunca se publicó realmente.
- Las métricas no han sido re-evaluadas por el autor del espejo; proceden de la documentación de OpenSTL.
- Licencia Apache-2.0 para el código y los pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios términos que pueden restringir ciertos usos.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; MAU es a su vez una reimplementación de un método de otro grupo, cuyos autores deben citarse también.
- Sin soporte de cuantización documentado; el uso en producción requeriría validar el pipeline completo (OpenSTL v0.3.0, timm<=0.6.11) para evitar incompatibilidades.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_mau_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Release de pesos original: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Rama utilizada (v0.3.0): https://github.com/chengtan9907/OpenSTL/tree/OpenSTLv0.3.0
- Licencia OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Paper OpenSTL: https://arxiv.org/abs/2306.11249
- Dataset Moving MNIST (Srivastava et al., ICML 2015): no se proporciona enlace directo en la información disponible.
