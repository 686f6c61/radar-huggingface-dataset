# ericng17/traffic-dstfgcn-28cam

## Resumen

DSTFGCN (Dynamic Spatio-Temporal Fusion Graph Convolutional Network) es un modelo de prediccion de trafico a corto y medio plazo entrenado sobre 28 camaras de la ciudad de Ho Chi Minh (HCMC). Lo publica el usuario ericng17 como adaptacion de tesis del articulo de Pan et al. (Neural Networks, 2026), orientado a la prediccion de series temporales multivariantes con estructura de grafo espacial. El objetivo no es el flujo de vehiculos que cruzan un punto, sino la presencia media de vehiculos dentro de una region de interes (ROI) en cada camara.

El modelo procesa 60 pasos historicos de un minuto y predice 60 pasos futuros independientes, con horizontes de evaluacion a 15, 30 y 60 minutos. Emplea una arquitectura de grafos espacio-temporales que combina un grafo kNN gaussiano fijo de 64 aristas no dirigidas con grafos espaciales dependientes de la entrada y grafos temporales de nodo y calendario aprendidos. Tiene 1.714.062 parametros y se distribuye en formato PyTorch (`.pt`) con pesos en FP32.

Es relevante para desarrolladores e investigadores que trabajan en prediccion de trafico urbano, porque proporciona un punto de partida reproducible (dataset con hash, splits cronologicos, configuracion exacta y metricas de test) sobre un dataset de 39.650 pasos de un minuto y 28 camaras, con la misma particion que usan STGCN, DCRNN y GraphWaveNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSTFGCN (graph convolutional network espacio-temporal dinamica) |
| Parametros totales | 1.714.062 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 60 pasos historicos de 1 minuto; salida de 60 pasos futuros |
| Tipos de cuantizacion | no disponible (pesos en FP32) |
| Idiomas soportados | no disponible (modelo numerico de series temporales) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (best.pt, last.pt) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno de DSTFGCN de Pan et al. (Neural Networks 201, 2026, 108989), implementada de forma independiente por el autor con verificacion de paridad de forward en CPU a tamano original y de gradiente respecto a la entrada. Sobre la base de un grafo kNN gaussiano fijo con 64 aristas no dirigidas (prior de vecindad por distancia, no conectividad vial dirigida), el modelo anade grafos espaciales dependientes de la entrada y grafos temporales aprendidos de nodo y calendario, lo que le permite adaptar la estructura de dependencias a cada ventana de entrada.

El entrenamiento se realizo con semilla 42, batch de 32, precision FP32, optimizador Adam, maximo de 100 epocas y paciencia de 15. El mejor checkpoint se selecciona por MAE medio de vehiculos totales en validacion en los tres horizontes (15, 30 y 60 minutos). El checkpoint final best.pt corresponde a la epoca 18; last.pt es reanudable en la epoca 33 tras early stopping. El dataset contiene 39.650 pasos de un minuto, 28 camaras y cuatro grupos de vehiculos, con splits cronologicos identicos a los usados por STGCN, DCRNN y GraphWaveNet. Las etiquetas originales elegibles son las unicas puntuadas; las etiquetas ausentes se enmascaran y los ceros reales se conservan. El entrenamiento se ejecuto en una RTX 2000 Ada de 16 GB con PyTorch 2.8.0+cu129.

## Capacidades

- Prediccion de series temporales multivariantes sobre grafos de 28 nodos (camaras).
- Pronostico multi-horizonte: 60 pasos futuros de un minuto, con evaluacion reportada a 15, 30 y 60 minutos.
- Modelado de dependencias espaciales dinamicas mediante grafos dependientes de la entrada.
- Modelado de dependencias temporales mediante grafos de nodo y calendario aprendidos.
- Manejo de etiquetas ausentes mediante enmascarado, preservando ceros reales.
- Prediccion de presencia media de vehiculos en ROI (no de flujo de cruce).
- No dispone de generacion de texto, codigo, tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Gestion de trafico urbano en tiempo real: el modelo consume los ultimos 60 minutos de presencia de vehiculos en 28 camaras y proyecta los proximos 60 minutos, lo que permite a los operadores anticipar congestiones con hasta una hora de antelacion.
- Planificacion de senalizacion semaforica adaptativa: las predicciones a 15 y 30 minutos pueden alimentar controladores que ajustan fases antes de que se forme la cola.
- Enrutamiento dinamico de flotas: los horizontes de 15 a 60 minutos permiten a sistemas de despacho estimar la ocupacion futura de corredores y desviar vehiculos.
- Evaluacion comparativa de arquitecturas de grafos: al compartir dataset y splits con STGCN, DCRNN y GraphWaveNet, sirve como referencia reproducible para nuevas propuestas de prediccion espacio-temporal.
- Investigacion academica en series temporales: el paquete incluye configuracion exacta, manifiesto de hashes y checkpoint reanudable, lo que facilita la replicacion y el analisis de ablaciones.
- Sistemas de alerta temprana de saturacion: el MAE por horizonte en validacion y test permite calibrar umbrales de aviso por camara y franja horaria.
- Integracion en gemelos digitales de movilidad: las predicciones por camara y grupo de vehiculos pueden alimentar simulaciones de demanda a escala de distrito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona que existe un archivo `test_metrics.json` con la evaluacion del mejor checkpoint congelado sobre 4.143 ventanas de test, pero los valores concretos no aparecen en la informacion proporcionada. El autor indica explicitamente que se trata de una adaptacion de tesis y no de una reproduccion de los resultados del articulo de PeMS.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos FP32 (1,71 M de parametros, aproximadamente 7 MB de pesos), mas el grafo y los tensores de entrada de 60 x 28 x 4.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una RTX 2000 Ada de 16 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: PyTorch nativo con `torch.load(path, map_location="cpu", weights_only=True)["model"]`; no se mencionan exportaciones a ONNX, TorchScript, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSTFGCN (este) | 1.714.062 | 60 pasos de 1 min | Grafos espacio-temporales dinamicos | no disponible | Hugging Face, PyTorch `.pt` |
| STGCN | no disponible | mismo dataset y splits | Grafos espacio-temporales estaticos | no disponible | referencia en la model card |
| DCRNN | no disponible | mismo dataset y splits | Difusion recurrente sobre grafo | no disponible | referencia en la model card |
| GraphWaveNet | no disponible | mismo dataset y splits | Convolucion sobre grafo con embedding adaptativo | no disponible | referencia en la model card |

Los tres modelos comparables se citan en la model card como referencias sobre el mismo dataset y splits cronologicos, pero no se proporcionan sus parametros, licencias ni resultados numericos en la informacion disponible.

## Limitaciones y advertencias

- Es una adaptacion de tesis, no una reproduccion de los resultados del articulo original sobre PeMS; los numeros no son directamente comparables con los publicados por los autores.
- La licencia no esta declarada, por lo que el uso comercial queda sin marco legal explicito.
- El grafo kNN gaussiano fijo es un prior de vecindad por distancia, no conectividad vial dirigida; puede no reflejar la topologia real de la red de carreteras.
- El objetivo es la presencia media de vehiculos en ROI, no el flujo de cruce, lo que limita su uso directo en aplicaciones que requieran conteos de paso.
- Solo se evaluan etiquetas originales elegibles; las etiquetas ausentes se enmascaran, lo que puede introducir sesgo si la ausencia no es aleatoria.
- El modelo esta especializado en 28 camaras concretas de HCMC; no generaliza sin reentrenamiento a otras ciudades o camaras.
- No se han publicado metricas numericas en la informacion disponible, lo que impide verificar el rendimiento real frente a las alternativas.
- Los archivos `.pt` incluyen estado del optimizador, scheduler y RNG; deben cargarse con `weights_only=True` por seguridad.
- No se incluyen imagenes originales ni credenciales en los artefactos, pero la arquitectura y el preprocesado dependen del ZIP portable preparado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ericng17/traffic-dstfgcn-28cam
- Repositorio del autor original: https://github.com/SYLan2019/DSTFGCN
- Articulo de referencia: Pan et al., Neural Networks 201 (2026), 108989
- Checkpoint best.pt: https://huggingface.co/ericng17/traffic-dstfgcn-28cam/blob/main/best.pt
- Checkpoint last.pt: https://huggingface.co/ericng17/traffic-dstfgcn-28cam/blob/main/last.pt
- Configuracion: https://huggingface.co/ericng17/traffic-dstfgcn-28cam/blob/main/config.json
- Metricas de test: https://huggingface.co/ericng17/traffic-dstfgcn-28cam/blob/main/test_metrics.json
- Manifiesto de pesos: https://huggingface.co/ericng17/traffic-dstfgcn-28cam/blob/main/weights_manifest.json
