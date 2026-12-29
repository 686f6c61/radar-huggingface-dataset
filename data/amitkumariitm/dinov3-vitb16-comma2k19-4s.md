# amitkumariitm/DINOv3-ViTB16-Comma2k19-4s

## Resumen

DINOv3-ViTB16-Comma2k19-4s es un modelo de vision por computador derivado de facebook/dinov3-vitb16-pretrain-lvd1689m (DINOv3 ViT-B/16, 85.871.632 parametros) y ajustado por el usuario amitkumariitm sobre el dataset de conduccion comma2k19. El modelo se plantea como un planificador de trayectorias: recibe observaciones visuales y predice ocho puntos XY (adelante/izquierda) en metros, correspondientes a un horizonte de 4 segundos en lazo abierto.

La relevancia de esta ficha es limitada: se trata de un modelo de investigacion con 0 descargas y 0 likes en el Hub, publicado el 29 de diciembre de 2026, con licencia dinov3-license y un aviso explicito del autor de que no debe usarse para control de vehiculos. El interes tecnico reside en el enfoque de adaptacion: se congelan casi todos los bloques del encoder ViT y solo se entrenan los dos ultimos bloques transformer, la normalizacion final y una cabeza de trayectoria, comparandolo con una variante completamente congelada.

El modelo no supera a la linea base de extrapolacion de velocidad en las metricas publicadas, lo que sugiere que el ajuste no aporta ganancia clara en el conjunto de evaluacion empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (dinov3_vit, ViT-B/16) con cabeza de trayectoria |
| Parametros totales | 85.871.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | dinov3-license (licencia "other" en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es un ViT-B/16 de la familia DINOv3, con 85.871.632 parametros, preentrenado por Meta en facebook/dinov3-vitb16-pretrain-lvd1689m. Sobre ese backbone, el autor entrena un planificador de trayectoria en PyTorch que incluye los dos ultimos bloques transformer, la normalizacion final y una cabeza de trayectoria. La variante "frozen" mantiene el encoder fijo y entrena la misma cabeza. Ambas variantes suman residuales sobre una extrapolacion de velocidad a 0,5 s.

El ajuste se realiza sobre comma2k19, con ventanas solapadas y cuatro IDs de grabacion reservados para evaluacion. El autor advierte de un posible solapamiento geografico y del uso previo del conjunto de evaluacion. No se indica el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO, que no aplican a este tipo de tarea. Se emplea una unica semilla de entrenamiento, sin evaluacion en lazo cerrado.

## Capacidades

- Prediccion de trayectoria: genera ocho puntos XY (adelante/izquierda) en metros para un horizonte de 4 segundos.
- Planificacion en lazo abierto a partir de observaciones visuales de conduccion.
- Extraccion de caracteristicas visuales mediante el backbone DINOv3 ViT-B/16.
- Reutilizacion del encoder congelado para comparar variantes de ajuste.
- Inferencia local mediante el script `drive.py` incluido en el repositorio del modelo.
- Carga personalizada mediante `drive.restore`; AutoModel por si solo omite la cabeza de trayectoria.
- No dispone de capacidades de generacion de texto, tool calling, agentes ni multilingues.

## Casos de uso

- Investigacion academica sobre planificacion de trayectorias: sirve como experimento reproducible para comparar ajuste parcial frente a encoder congelado en un benchmark de conduccion.
- Analisis de lineas base en conduccion autonoma: permite estudiar si un ViT-B/16 preentrenado con DINOv3 aporta senal util frente a una extrapolacion de velocidad de 0,5 s.
- Validacion de metodologias de evaluacion: el autor documenta el protocolo (cuatro IDs de grabacion reservados, ventanas solapadas) y las limitaciones, util para revisar sesgos de evaluacion en la literatura.
- Prototipado de cabezas de trayectoria: la cabeza de ocho puntos puede reutilizarse como punto de partida en proyectos propios de prediccion de trayectoria sobre otros datasets.
- Docencia en vision artificial y conduccion: ejemplo practico de fine-tuning parcial de un transformer de vision sobre datos de camara de coche.
- Pruebas de integracion de scripts PyTorch: el repositorio incluye `requirements.txt` y `drive.py`, lo que facilita reproducir el pipeline en entornos con torch 2.6.0 y torchvision 0.21.0.

## Benchmarks y rendimiento

Metricas publicadas por el autor en la model card (error en lazo abierto de 4 segundos, cuatro IDs de grabacion reservados; menor es mejor):

| Metodo | ADE (m) | FDE (m) | ADE medio por grabacion (m) |
|---|---:|---:|---:|
| velocity | 3,0391 | 7,1790 | 2,9097 |
| frozen | 3,1191 | 7,3401 | 2,9994 |
| tuned | 3,1174 | 7,3423 | 2,9942 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 85,871 millones de parametros en precision completa, la carga del modelo ronda los 0,34 GB de pesos, por lo que la memoria dominante sera la de las imagenes y activaciones intermedias.
- GPU recomendadas: no especificadas. Un ViT-B/16 de este tamano suele ejecutarse en GPUs consumer, aunque no hay datos oficiales de VRAM pico.
- Compatibilidad con GPU consumer: previsiblemente compatible con GPUs NVIDIA consumer de gama media, no confirmado por el autor.
- Opciones de despliegue: inferencia con PyTorch 2.6.0 y torchvision 0.21.0 mediante `drive.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3-ViTB16-Comma2k19-4s | 85.871.632 | 4 s de trayectoria (8 puntos XY) | ADE 3,1174 m (tuned) | dinov3-license | Publico en el Hub, 0 descargas |
| facebook/dinov3-vitb16-pretrain-lvd1689m (base) | no disponible | no disponible | no disponible | licencia DINOv3 | Publico en el Hub |
| Extrapolacion de velocidad (linea base del autor) | no aplica | 4 s | ADE 3,0391 m | no aplica | Referencia interna |
| Variante frozen del mismo ajuste | 85.871.632 | 4 s | ADE 3,1191 m | dinov3-license | Incluida en el mismo repositorio |

No se dispone de otros modelos comparables de planificacion de trayectoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo es solo para investigacion y que no debe usarse para control de vehiculos.
- Las metricas se obtienen en lazo abierto; no hay evaluacion en lazo cerrado.
- Se uso una unica semilla de entrenamiento, con ventanas solapadas, posible solapamiento geografico y un conjunto de evaluacion ya empleado previamente.
- El modelo no supera a la linea base de extrapolacion de velocidad (ADE 3,1174 m frente a 3,0391 m; FDE 7,3423 m frente a 7,1790 m).
- No se han documentado sesgos conocidos, pero el ajuste se limita a un unico dataset de conduccion (comma2k19).
- Riesgo de alucinacion: no disponible en el sentido de generacion de texto; en trayectoria, el riesgo es de predicciones poco fiables fuera de la distribucion de entrenamiento.
- Restricciones de licencia: se aplica dinov3-license; conviene revisar `LICENSE.md` antes de cualquier uso, en especial comercial.
- AutoModel no carga la cabeza de trayectoria; es necesario usar `drive.restore` o el script proporcionado.
- No se especifica el numero de idiomas ni soporte multilingue (no aplica a un modelo de vision).

## Enlaces

- Hugging Face: https://huggingface.co/amitkumariitm/DINOv3-ViTB16-Comma2k19-4s
- Dataset: https://huggingface.co/datasets/amitkumariitm/DINOv3-ViTB16-Comma2k19-4s-data
- Modelo base: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Licencia: LICENSE.md del repositorio del modelo (referenciada en la model card)
