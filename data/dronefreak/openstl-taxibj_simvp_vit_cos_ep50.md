# dronefreak/OpenSTL-taxibj_simvp_vit_cos_ep50

## Resumen

OpenSTL-taxibj_simvp_vit_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre el conjunto de datos TaxiBJ de flujos de multitudes de taxis en Pekin. No es un modelo de lenguaje: es un modelo de vision por video que, dadas 4 observaciones consecutivas de un mapa de flujo de 2 canales y 32x32 pixeles, predice los 4 fotogramas siguientes. Lo publica el usuario dronefreak como espejo no oficial del checkpoint `taxibj_simvp_vit_cos_ep50.pth` del repositorio OpenSTL (CAIRI AI Lab, Westlake University), con pesos convertidos a safetensors de forma bit-exacta.

La arquitectura combina SimVP (SimVP: Simplified Video Prediction, un codificador-decodificador convolucional) con un bloque de Vision Transformer (ViT) para modelar dependencias globales entre parches espacio-temporales. El modelo tiene 9,66 millones de parametros, consume 2,80 GFLOPs por inferencia y alcanza 1301 FPS segun la documentacion de OpenSTL. Se entrena durante 50 epocas con un schedule de learning rate coseno.

Es relevante como pieza reproducible y ligera para tareas de forecasting espacio-temporal: trafico, flujos de personas, precipitacion o cualquier serie de mapas de rejilla con estructura temporal. Su tamano reducido permite desplegarlo en CPU o GPU de gama baja, y su licencia Apache-2.0 facilita su uso comercial, aunque los terminos del dataset TaxiBJ subyacente deben revisarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ViT (codificador-decodificador convolucional con bloque transformer) |
| Parametros totales | 9.657.698 (9,66 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 4 fotogramas (pre_seq_length=4) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en float32) |
| Idiomas soportados | no aplica (modelo de vision, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Forma de entrada | 4 x 2 x 32 x 32 (T, C, H, W) |
| Forma de salida | 4 x 2 x 32 x 32 (T, C, H, W) |
| FLOPs por inferencia | 2,80 GFLOPs |
| Throughput reportado | 1301 FPS |
| Epocas de entrenamiento | 50 |
| Schedule | coseno |
| Dataset de entrenamiento | TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017) |
| Tamano del repositorio | 0,1 GB |
| Libreria | PyTorch (con timm<=0.6.11) |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP con un bloque ViT intercalado. SimVP es una arquitectura encoder-decoder puramente convolucional que comprime la secuencia de entrada en un espacio latente y la expande para generar los fotogramas futuros; la variante con ViT anade atencion multi-cabeza sobre los tokens espaciales para capturar dependencias de largo alcance entre regiones del mapa que las convoluciones locales no modelan bien. La entrada son 4 fotogramas de 2 canales (flujo de entrada y flujo de salida de la ciudad) a resolucion 32x32, y la salida replica esa misma forma para los 4 fotogramas siguientes.

El entrenamiento se realiza sobre TaxiBJ, un benchmark clasico de prediccion de flujos de multitudes en rejilla, con 50 epocas y un schedule de learning rate coseno. No se documenta en la informacion proporcionada el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo tecnicas de RLHF o DPO (no aplicables a un modelo de vision de este tipo). La innovacion tecnica principal es la combinacion de un backbone convolucional eficiente con atencion tipo ViT para mejorar la prediccion de patrones espacio-temporales manteniendo un coste computacional muy bajo (2,80 GFLOPs).

## Capacidades

- Prediccion de video espacio-temporal: genera 4 fotogramas futuros a partir de 4 observaciones pasadas en mapas de rejilla 32x32.
- Forecasting de flujos de trafico y multitudes: disenado especificamente para el benchmark TaxiBJ de flujos de taxis en Pekin.
- Modelado de dependencias espaciales globales gracias al bloque ViT.
- Inferencia muy rapida: 1301 FPS reportados, apta para escenarios de tiempo real o cuasi real.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de thinking mode, vision general, audio ni otras capacidades multimodales fuera del video de rejilla.
- Carga estricta verificada con OpenSTL v0.3.0 y forward en CPU funcional.

## Casos de uso

- Prediccion de trafico urbano: el modelo toma los ultimos 4 mapas de flujo de una ciudad y predice los 4 siguientes, util para sistemas de gestion de trafico que necesitan anticipar congestiones con ventanas de pocos minutos y bajo coste computacional.
- Planificacion de flotas de taxi y ride-hailing: integrado en un pipeline de despacho, permite estimar la demanda futura por zona de la ciudad y reposicionar vehiculos antes de que se produzcan picos.
- Monitorizacion de aforo en eventos y estaciones: con mapas de rejilla de densidad de personas, el modelo anticipa la evolucion del flujo en los proximos intervalos, adecuado para seguridad y control de masas.
- Investigacion en prediccion espacio-temporal: sirve como baseline reproducible y ligero (9,66 M de parametros) para comparar nuevas arquitecturas en el benchmark TaxiBJ sin necesidad de reentrenar desde cero.
- Prototipado en entornos con recursos limitados: al caber en CPU y en GPUs de consumo, permite validar ideas de forecasting en portatiles o instancias pequenas antes de escalar a modelos mayores.
- Prediccion de precipitacion o variables climaticas en rejilla: la forma de entrada generica (T, C, H, W) permite reutilizar el checkpoint como punto de partida para otros mapas espacio-temporales con ajuste fino, aunque requerira reentrenamiento por el cambio de dominio.
- Educacion y demos: el GIF incluido y el loader `openstl_hub.py` facilitan demostraciones visuales de ground truth frente a prediccion en charlas y cursos.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epocas | 9,66 M | 2,80 G | 1301 | 0,3171 | 15,15 | 0,9841 | 39,64 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos sobre TaxiBJ.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para un batch de 1 (9,66 M de parametros, ~39 MB de pesos, mas activaciones minimas por la resolucion 32x32).
- GPU recomendadas: cualquier GPU moderna es sobrada; A100, H100, RTX 4090, RTX 3090, RTX 3060 o incluso GPUs integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, el loader `openstl_hub.py` del repositorio, o exportacion a ONNX/TorchScript para servir. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 1301 FPS reportados en la documentacion de OpenSTL; la latencia real dependera del hardware y del batch.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros modelos sobre el mismo benchmark TaxiBJ con los que comparar de forma rigurosa. Se indica "no disponible" para los datos comparativos de rendimiento. Como referencia de categoria, este checkpoint pertenece a la familia de metodos evaluados en OpenSTL (SimVP, PredRNN, ConvLSTM, PredNet, etc.), pero no se aportan sus metricas en este repositorio.

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-taxibj_simvp_vit_cos_ep50 | 9,66 M | 4 -> 4 fotogramas | MSE 0,3171 / SSIM 0,9841 | Apache-2.0 | Hugging Face |
| Otros metodos OpenSTL sobre TaxiBJ | no disponible | no disponible | no disponible | Apache-2.0 (repo) | GitHub / HF |
| Modelos de forecasting espacio-temporal genericos | no disponible | no disponible | no disponible | variable | variable |

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el autor original puede solicitar cambios o retirada.
- Dominio muy restringido: entrenado exclusivamente sobre TaxiBJ (flujos de taxis en Pekin, rejilla 32x32); su rendimiento fuera de ese dominio no esta garantizado.
- Resolucion fija de 32x32 y ventana fija de 4 fotogramas: no admite entradas de otra forma sin reentrenamiento o adaptacion.
- Metricas no re-evaluadas: los resultados de la tabla provienen de la documentacion de OpenSTL y no se han vuelto a medir en este repositorio.
- Riesgo de alucinacion en sentido amplio: como todo modelo predictivo, puede generar predicciones plausibles pero incorrectas en situaciones anomalas no vistas en entrenamiento.
- Sesgos: hereda los sesgos del dataset TaxiBJ (patrones de movilidad de una ciudad y periodo concretos), lo que puede infrarepresentar dinamicas de otras ciudades o epocas.
- Restricciones de licencia: los pesos son Apache-2.0, pero el dataset TaxiBJ tiene sus propios terminos que pueden restringir ciertos usos; debe revisarse antes de un despliegue comercial.
- Sin soporte de texto ni de tareas de lenguaje: no debe confundirse con un LLM ni usarse para generacion de texto, codigo o razonamiento.
- Dependencia de versiones: requiere OpenSTL v0.3.0 y timm<=0.6.11; versiones mas recientes pueden romper la carga estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_simvp_vit_cos_ep50
- Repositorio benchmark OpenSTL-TaxiBJ: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones (GIF): https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Paper original de ViT: no disponible en la informacion proporcionada
- Paper de TaxiBJ (ST-ResNet, AAAI 2017): no disponible como enlace directo en la informacion proporcionada
