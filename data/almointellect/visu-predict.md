# almointellect/visu-predict

## Resumen

VISU Predict es un conjunto de modelos de predicción de tráfico para redes de sensores de carretera desarrollado por almointellect. Dado el histórico de velocidades de cada sensor de una red viaria (por ejemplo, 12 pasos de cinco minutos, es decir, la última hora), el modelo predice la velocidad en todos los sensores simultáneamente para los 60 minutos siguientes en intervalos de cinco minutos.

Su variante principal, V20, combina dos redes que operan de forma conjunta: un Transformer espaciotemporal (V19) y una red que explota la topología del grafo viario (D2STGNN). El repositorio distribuye checkpoints específicos para dos redes de referencia de la literatura: METR-LA (Los Ángeles, 207 sensores, checkpoint de 7 MB) y PEMS-BAY (área de la bahía de San Francisco, 325 sensores, checkpoint de 19 MB).

Es relevante porque demuestra que un modelo de grafos y Transformer de tamaño reducido (0,2 GB de repositorio completo) puede igualar o superar a referencias publicadas en congresos como DCRNN, Graph WaveNet, D2STGNN o STAEformer, con inferencia en torno a 0,1 segundos en una CPU de escritorio y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Transformer espaciotemporal (V19) y red neuronal de grafo (D2STGNN) combinadas en V20 |
| Parametros totales | No disponible (el checkpoint V20 para METR-LA ocupa 7 MB y el de PEMS-BAY 19 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Última hora (12 pasos de 5 minutos) para METR-LA; última hora y última ventana de 14 días de histórico para PEMS-BAY |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); el repositorio declara también safetensors en sus etiquetas |

## Arquitectura y entrenamiento

V20 agrega dos redes que se entrenan por separado y luego se combinan: V19, un Transformer espaciotemporal, y D2STGNN, una red neuronal de grafo que modela la propagación del tráfico a lo largo de la topología de la carretera. El checkpoint de cada red vial incluye ambas redes, sus escalados y correcciones, el grafo de la carretera y los nombres de los sensores, de modo que basta un único archivo para la inferencia.

El entrenamiento sigue el protocolo habitual de la literatura de tráfico: partición temporal 70/10/20, mismas ventanas de test que los trabajos publicados y omisión de lecturas ausentes. Se seleccionan los hiperparámetros sobre validación y se evalúa una sola vez en test. La variante "with history" añade las últimas 14 días de datos. Los resultados del autor son medias sobre varias semillas aleatorias (cinco para V19 en METR-LA, tres en el resto). No se documentan en la información disponible el número de tokens ni la composición del dataset más allá de las particiones temporales, ni si se aplicó RLHF/DPO (no aplicable a este dominio).

## Capacidades

- Predicción de velocidad de tráfico para todos los sensores de la red a 15, 30 y 60 minutos, en pasos de cinco minutos.
- Modelado espaciotemporal conjunto: captura dependencias temporales e interacciones entre sensores mediante el grafo viario.
- Manejo de lecturas ausentes (valor 0, celda vacía o fila ausente).
- Modo con histórico extendido ("with history") que incorpora los últimos 14 días para PEMS-BAY.
- Inferencia rápida: aproximadamente 0,1 segundos por predicción en CPU de escritorio.
- Demostración interactiva en navegador que recalcula la predicción al modificar el tráfico en un punto.
- Reentrenamiento posible para otras redes viales mediante dos archivos y dos comandos.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- **Centro de control de tráfico municipal**: cargar el modelo V20 específico de la red de la ciudad y generar cada cinco minutos el pronóstico de la próxima hora para todos los sensores, alimentando paneles de operadores y alertas de congestión.
- **Planificación de semáforos y gestión de afluencia**: disponer de predicciones a 15, 30 y 60 minutos permite ajustar programaciones semafóricas o carriles reversibles antes de que la congestión se forme.
- **Plataformas de navegación y ETA**: integrar el pronóstico en un servicio que calcule tiempos de llegada incorporando la velocidad futura estimada de cada tramo, no solo la instantánea actual.
- **Sistemas de alerta temprana de atascos**: detectar en las predicciones de MAE bajo umbrales de velocidad caídas bruscas en corredores concretos y disparar avisos a los operadores o a los usuarios.
- **Investigación en forecasting espaciotemporal**: usar los checkpoints y el código como línea base reproducible para comparar nuevos modelos en METR-LA y PEMS-BAY con el mismo protocolo.
- **Despliegue en recursos limitados**: el checkpoint de 7 MB y la inferencia en CPU de 0,1 segundos permiten ejecutar el modelo en dispositivos de borde o en instalaciones sin GPU junto a los sensores.
- **Simulación y análisis what-if**: la demo interactiva y la API permiten modificar las lecturas de un sensor y observar cómo se propaga el efecto en el resto de la red, útil para estudios de incidentes.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo, en MAE (mph), menor es mejor:

| Modelo | METR-LA (test) | PEMS-BAY (test) |
|---|---|---|
| V20 | 2.850 | 1.493 |
| V19 | 2.925 | 1.542 |
| D2STGNN | 2.875 | 1.512 |
| V19 with history | No disponible | 1.469 |
| V20 with history | No disponible | 1.440 |

Resultados desglosados por horizonte (15/30/60 minutos, MAE en mph, información de la model card):

| Modelo | METR-LA | PEMS-BAY |
|---|---|---|
| V20 | 2.55 / 2.88 / 3.28 | 1.25 / 1.55 / 1.82 |
| V20 with history | — | 1.23 / 1.50 / 1.73 |
| V19 alone | 2.64 / 2.95 / 3.33 | 1.30 / 1.60 / 1.87 |
| V19 alone, with history | — | 1.27 / 1.53 / 1.75 |
| D2STGNN alone (trained here) | 2.56 / 2.91 / 3.35 | 1.26 / 1.57 / 1.86 |
| D2STGNN alone, with history | — | 1.24 / 1.54 / 1.80 |
| D2STGNN (VLDB 2022, as published) | 2.56 / 2.90 / 3.35 | 1.24 / 1.55 / 1.85 |
| STAEformer (CIKM 2023, as published) | 2.65 / 2.97 / 3.34 | 1.31 / 1.62 / 1.88 |
| Graph WaveNet (IJCAI 2019, as published) | 2.69 / 3.07 / 3.53 | 1.30 / 1.63 / 1.95 |
| DCRNN (ICLR 2018, as published) | 2.77 / 3.15 / 3.60 | 1.38 / 1.74 / 2.07 |
| Repeat the last reading (baseline) | 4.02 / 5.09 / 6.80 | 1.59 / 2.17 / 3.04 |

Notas del autor: los resultados propios son medias sobre semillas distintas; V20 es la combinación de dos redes, por lo que no es comparable en un ranking de modelos individuales; "with history" solo debe compararse con modelos que usan días de histórico; los datos aparecen marcados como no verificados en el model-index.

## Requisitos de hardware

- VRAM estimada: no disponible con detalle; los checkpoints son muy pequeños (7 MB para METR-LA y 19 MB para PEMS-BAY), por lo que la memoria necesaria es reducida y no requiere GPU.
- GPU recomendadas: innecesaria; el autor reporta aproximadamente 0,1 segundos por pronóstico en un procesador de escritorio.
- Compatibilidad con GPU de consumo: sí, cualquier GPU moderna es suficiente; incluso CPU resulta adecuada.
- Opciones de despliegue: paquete Python `visu-predict` instalable desde el repositorio de GitHub (API `V20.from_pretrained()` y CLI `visu-predict forecast`), cuaderno de Colab para arranque rápido y demo en Hugging Face Spaces. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (son motores de LLM, no aplicables a este tipo de modelo).
- Latencia y throughput: aproximadamente 0,1 segundos por predicción en CPU de escritorio (dato del autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | METR-LA MAE 60 min | PEMS-BAY MAE 60 min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISU Predict V20 | Híbrido Transformer + GNN | 3.28 | 1.82 (1.73 con histórico) | MIT | Hugging Face y GitHub |
| D2STGNN (VLDB 2022) | Red de grafo espaciotemporal | 3.35 | 1.85 | No disponible | Publicación académica |
| STAEformer (CIKM 2023) | Transformer espaciotemporal | 3.34 | 1.88 | No disponible | Publicación académica |
| Graph WaveNet (IJCAI 2019) | Red de convolución sobre grafo | 3.53 | 1.95 | No disponible | Publicación académica |
| DCRNN (ICLR 2018) | Difusión sobre grafo con RNN | 3.60 | 2.07 | No disponible | Publicación académica |

## Limitaciones y advertencias

- Los modelos están entrenados para redes de carretera concretas (METR-LA y PEMS-BAY); una red nueva necesita un reentrenamiento propio, ya que las redes aprenden la identidad de cada sensor.
- Los resultados del model-index figuran como no verificados y proceden de las evaluaciones del propio autor.
- El modelo V20 combina dos redes y no es directamente comparable con modelos individuales publicados.
- Las variantes "with history" solo se pueden comparar con modelos que usen histórico de varios días.
- Las métricas están expresadas en mph y los datos de tráfico reales contienen lecturas ausentes y ruido; no hay información sobre calibración ante eventos atípicos (accidentes, obras, meteorología adversa).
- Al ser un modelo numérico de series temporales, no genera texto, no comprende lenguaje y no soporta agentes ni tool calling; no tiene sesgos lingüísticos ni riesgo de alucinación textual, pero sus predicciones pueden ser inexactas ante condiciones fuera de la distribución de entrenamiento.
- Licencia MIT: uso comercial, modificación y redistribución permitidos con atribución y aviso de licencia; no se documentan restricciones adicionales.
- Se recomienda fijar una semilla y validar en datos propios antes de producción, dado que los resultados publicados son medias sobre semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/almointellect/visu-predict
- Demo en Spaces: https://huggingface.co/spaces/almointellect/visu-predict-demo
- Código en GitHub: https://github.com/almo-intellect/visu-predict
- Resultados completos: https://github.com/almo-intellect/visu-predict/blob/main/docs/results.md
- Documentación de arquitectura: https://github.com/almo-intellect/visu-predict/blob/main/docs/architecture.md
- Artículo (en portugués): https://visu.almo.co.mz/estudos/predict
- README en portugués: https://github.com/almo-intellect/visu-predict/blob/main/README.pt-PT.md
- Cuaderno Colab de inicio rápido: https://colab.research.google.com/github/almo-intellect/visu-predict/blob/main/notebooks/quickstart_colab.ipynb
- Referencias citadas en las etiquetas: arXiv:2308.10425, arXiv:2206.09112 y DOI 10.57967/hf/12803
