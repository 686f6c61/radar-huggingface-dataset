# dronefreak/OpenSTL-taxibj_mau_cos_ep50

## Resumen

OpenSTL-taxibj_mau_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo MAU (Motion-Aware Unit) dentro del framework de benchmarking OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de vision por computador especializado en predecir los siguientes 4 fotogramas de una secuencia de flujo de multitudes a partir de 4 fotogramas observados, sobre el conjunto de datos TaxiBJ (flujo de entrada y salida de pasajeros de taxis en Pekin).

El repositorio es un espejo no oficial creado por el usuario `dronefreak` del peso original `taxibj_mau_cos_ep50.pth` publicado en el release `taxibj-weights` de OpenSTL, convertido a safetensors con verificacion bit a bit. El modelo tiene 4,41 millones de parametros, una entrada y salida de forma 4 x 2 x 32 x 32 (secuencia, canales, alto, ancho) y fue entrenado durante 50 epocas con un schedule de learning rate coseno.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un baseline de prediccion espacio-temporal en un formato (safetensors + loader) que se puede cargar directamente desde Hugging Face sin depender de los releases de GitHub del proyecto original. Es util para investigadores que comparan metodos de forecasting de trafico o de video prediccion sobre TaxiBJ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAU (Motion-Aware Unit), red neuronal convolucional recurrente para prediccion espacio-temporal |
| Parametros totales | 4.409.868 (4,41 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 4 fotogramas (4 x 2 x 32 x 32) y salida de 4 fotogramas |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con copia `.pth` original incluida |

## Arquitectura y entrenamiento

MAU (Motion-Aware Unit) es una arquitectura convolucional recurrente disenada para modelar dependencias espacio-temporales en secuencias de mapas de densidad. El modelo recibe 4 fotogramas de entrada con 2 canales (flujo de entrada y flujo de salida de TaxiBJ) a resolucion 32 x 32 y produce 4 fotogramas futuros de la misma forma. Segun la model card, el checkpoint consume 6,02 GFLOPs por inferencia y alcanza 540 FPS en el hardware de referencia del benchmark original.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre el conjunto TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017). La model card no detalla el numero de tokens ni la composicion exacta del dataset, y no se documenta si hubo etapas de RLHF o DPO (no aplica en un modelo de vision de este tipo). La innovacion principal es el propio modulo MAU, que incorpora informacion de movimiento entre fotogramas consecutivos para mejorar la prediccion; OpenSTL lo reimplementa a partir del trabajo de otro grupo, por lo que la autoria del metodo no es de los autores de OpenSTL.

## Capacidades

- Prediccion espacio-temporal de mapas de flujo de multitudes: genera 4 fotogramas futuros de 2 canales a 32 x 32 píxeles a partir de 4 fotogramas observados.
- Forecasting de trafico y densidad de personas sobre la cuadricula de TaxiBJ (Pekin).
- Inferencia por lotes en CPU y GPU mediante el loader `openstl_hub.py` incluido en el repo.
- Carga estricta verificada con OpenSTL v0.3.0 (strict load y forward pass en CPU comprobados).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Benchmark de referencia para prediccion de flujo de trafico: sirve para comparar nuevos metodos de forecasting espacio-temporal contra un baseline MAU con metricas publicadas (MSE 0,3268, MAE 15,26, SSIM 0,9834, PSNR 39,52) sobre TaxiBJ.
- Reproducibilidad de experimentos: al estar en safetensors con SHA-256 verificado y loader propio, permite reproducir el forward pass sin depender de los releases de GitHub de OpenSTL.
- Prototipado de sistemas de gestion de multitudes: el modelo puede integrarse en un pipeline que reciba mapas de densidad de una ciudad y estime la evolucion a corto plazo (4 pasos) para planificacion de recursos.
- Investigacion en video prediccion: util como componente de comparacion en estudios sobre modelos convolucionales recurrentes frente a alternativas transformer o SSM.
- Docencia y formacion: ejemplo compacto (4,41 M de parametros) para explicar arquitecturas de prediccion espacio-temporal y evaluacion con MSE, SSIM y PSNR.
- Validacion de infraestructura de despliegue: por su tamano reducido permite probar pipelines de inferencia (carga de safetensors, forward en CPU/GPU) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epocas | 4,41 M | 6,02 G | 540 | 0,3268 | 15,26 | 0,9834 | 39,52 |

No se han publicado en la informacion disponible comparaciones directas con otros metodos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 4,41 M de parametros (unos 17,6 MB en fp32) y una entrada de 1 x 4 x 2 x 32 x 32.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GPU integrada pueden ejecutarlo.
- Cabe en cualquier GPU de consumo e incluso en CPU sin problema; el forward pass en CPU esta verificado segun la model card.
- Opciones de despliegue: el loader oficial es `openstl_hub.py` sobre PyTorch; requiere clonar OpenSTL en la rama OpenSTLv0.3.0 e instalar `timm<=0.6.11`, `huggingface_hub` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 540 FPS segun la documentacion de OpenSTL; la latencia concreta dependera del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-taxibj_mau_cos_ep50 | 4,41 M | 4 -> 4 fotogramas, 2 x 32 x 32 | Prediccion de flujo TaxiBJ | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros checkpoints OpenSTL sobre TaxiBJ (p. ej. PredRNN, SimVP, ConvLSTM) | Variable, no disponible en esta informacion | 4 -> 4 fotogramas | Prediccion de flujo TaxiBJ | Apache-2.0 | Release `taxibj-weights` de OpenSTL en GitHub |
| ST-ResNet (Zhang et al., AAAI 2017) | no disponible | no disponible | Prediccion de flujo TaxiBJ | no disponible | Codigo original del paper |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para establecer una comparacion numerica directa.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto ni mantiene conversaciones; cualquier uso fuera de prediccion espacio-temporal es inadecuado.
- Dominio muy restringido: entrenado exclusivamente sobre TaxiBJ (Pekin, 32 x 32, 2 canales); no generaliza a otras ciudades, resoluciones o tipos de datos sin reentrenamiento.
- Horizonte corto: solo predice 4 fotogramas futuros; no soporta ventanas mas largas sin cambios en la arquitectura.
- Metricas no re-medidas: los resultados de la tabla proceden de la documentacion de OpenSTL y no han sido re-evaluados por el autor del espejo.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el autor original puede solicitar cambios o retirada.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (TaxiBJ) tienen sus propios terminos, que pueden restringir ciertos usos.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de predicciones poco fiables en regimenes de trafico anomalos no vistos en entrenamiento.
- Sin soporte documentado de cuantizacion ni de despliegue en servidores de inferencia estandar (vLLM, TGI); el unico camino soportado es PyTorch + OpenSTL v0.3.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_mau_cos_ep50
- Repositorio benchmark OpenSTL-TaxiBJ: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
