# abia13/plant-disease-baseline-cnn

## Resumen

`abia13/plant-disease-baseline-cnn` es una red neuronal convolucional (CNN) pequena, de aproximadamente 0,4 millones de parametros, escrita desde cero en PyTorch para clasificar fotografias de hojas de plantas en una de las 39 clases del conjunto PlantVillage (cultivo y enfermedad, o estado sano). El modelo lo desarrollo el equipo FiveGuys en el marco del proyecto de grupo pequeno 5CCSAGAP del King's College London, y sirve de base para una aplicacion de demostracion publica.

El repositorio incluye dos checkpoints: `final.pt`, entrenado sobre el split completo de entrenamiento (38.812 imagenes) con dropout 0,0, y `best.pt`, el primer baseline entrenado sobre un subconjunto estratificado del 25 % con dropout 0,3. La entrada es una imagen RGB de 3 x 128 x 128 y la salida son 39 puntuaciones (una por clase), sin capa softmax incluida.

Su relevancia es fundamentalmente educativa y de referencia: es un ejemplo minimo, reproducible y con licencia MIT de un pipeline de clasificacion de imagenes desde cero, util para comparar frente a modelos preentrenados y para ilustrar buenas practicas de documentacion de limitaciones (sesgo de dominio, conjunto cerrado, calibracion de probabilidades).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de 4 bloques convolucionales (conv 3x3 + batch norm + ReLU + max pooling 2x2, con 32, 64, 128 y 256 canales), global average pooling, dropout y capa lineal de 39 salidas |
| Parametros totales | Aproximadamente 0,4 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada 3 x 128 x 128 RGB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`) con `state_dict`, `config` y `classes` |

## Arquitectura y entrenamiento

La red sigue un diseno convolucional clasico tipo VGG reducido: cuatro bloques secuenciales de convolucion 3x3, normalizacion por lotes, activacion ReLU y max pooling 2x2, con un numero creciente de filtros (32, 64, 128 y 256). Tras el ultimo bloque se aplica global average pooling, dropout (0,3 en el baseline, 0,0 en el modelo final) y una capa lineal que produce 39 logits. No se usaron pesos preentrenados: el entrenamiento es from scratch.

Los datos provienen de PlantVillage (`DScomp380/plant_village`, licencia CC0-1.0), con 55.447 fotos de hojas de 256 x 256 pixeles en 39 clases. El split es 70 % entrenamiento (38.812 imagenes), 15 % validacion (8.317) y 15 % test (8.318), estratificado por clase con semilla fija. El preprocesado redimensiona a 128 x 128, convierte a tensor y normaliza por canal con media (0,485, 0,456, 0,406) y desviacion tipica (0,229, 0,224, 0,22). El baseline `best.pt` se entreno sobre un 25 % estratificado del split de entrenamiento; el modelo final `final.pt` sobre el split completo. No se documenta el uso de RLHF, DPO ni tecnicas de aumento de datos.

## Capacidades

- Clasificacion de imagenes de hoja en 39 clases de PlantVillage (cultivo y enfermedad, o sano).
- Salida de 39 puntuaciones por imagen; aplicando softmax se obtienen probabilidades y un top-5.
- Entrada de imagen RGB de 128 x 128 pixeles con normalizacion por canal obligatoria.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (es un modelo de vision sin componente de texto).
- No dispone de modo de pensamiento, vision adicional, audio ni otras modalidades.

## Casos de uso

- Demostracion educativa en navegador: subir una foto de una hoja y mostrar las cinco clases mas probables con su probabilidad, tal como hace la aplicacion publica del proyecto.
- Docencia de vision por computador: ejemplo minimo y reproducible de entrenamiento from scratch, con codigo de carga, preprocesado y evaluacion documentado.
- Linea base de comparacion: referencia de rendimiento para medir la mejora que aportan modelos preentrenados (ResNet, EfficientNet, ViT) sobre el mismo conjunto PlantVillage.
- Prototipado de pipelines de clasificacion de imagenes: sirve para validar la infraestructura de carga de checkpoints, normalizacion y despliegue antes de escalar a un modelo mayor.
- Analisis de sesgos de dominio: permite estudiar experimentalmente la caida de precision al pasar de fotos de laboratorio a fotos de campo con fondos desordenados.
- Evaluacion de calibracion de probabilidades: util para ilustrar por que una probabilidad alta no garantiza una prediccion correcta en conjuntos cerrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se reportan resultados por clase, pero no incluye cifras concretas de accuracy, F1 ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 0,4 millones de parametros el modelo ocupa unos pocos megabytes en precision completa.
- GPU recomendadas: cualquier GPU consumer o incluso CPU; no requiere aceleradores de datacenter como A100 o H100.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, etc.) y en CPU sin problemas.
- Opciones de despliegue: inferencia directa con PyTorch; exportacion a TorchScript u ONNX posible, aunque no documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abia13/plant-disease-baseline-cnn` | ~0,4 M | Imagen 3 x 128 x 128 | No disponible | MIT | Hugging Face |
| ResNet-18 preentrenado en ImageNet (fine-tuning en PlantVillage) | ~11,7 M | Imagen 3 x 224 x 224 | No disponible en la informacion | BSD-3-Clause (torchvision) | Amplia |
| EfficientNet-B0 preentrenado en ImageNet (fine-tuning en PlantVillage) | ~5,3 M | Imagen 3 x 224 x 224 | No disponible en la informacion | Apache 2.0 (torchvision) | Amplia |

La comparativa se limita a arquitecturas de referencia habituales para la misma tarea; no se dispone de resultados numericos de estos modelos sobre PlantVillage en la informacion proporcionada.

## Limitaciones y advertencias

- Solo fotos de laboratorio: PlantVillage contiene hojas individuales sobre fondo plano y con iluminacion controlada; se espera una precision mucho menor en fotos de campo.
- Conjunto cerrado: solo conoce 39 clases; una hoja de otra especie o enfermedad se forzara a una de ellas, a menudo con alta confianza.
- Riesgo de fuga de datos: se detectaron 69 de las 8.318 imagenes de test (0,83 %) con una imagen de entrenamiento casi identica (similitud coseno >= 0,97), por lo que las metricas con split aleatorio pueden ser optimistas.
- Clases desbalanceadas: la precision varia entre clases.
- Probabilidades no calibradas: una probabilidad alta no garantiza acierto.
- Restricciones de uso: la licencia MIT permite uso comercial, pero la model card desaconseja explicitamente su uso para diagnosticar cultivos reales o decidir tratamientos.
- No apto para fotos con fondos desordenados, varias hojas o iluminacion inusual.
- Es un modelo de curso academico; no debe usarse en produccion agricola.

## Enlaces

- Hugging Face: https://huggingface.co/abia13/plant-disease-baseline-cnn
- Demo publica: https://five-guys-plant-disease.onrender.com/
- Dataset PlantVillage: https://huggingface.co/datasets/DScomp380/plant_village
- Paper de referencia (arXiv 1910.09700): https://arxiv.org/abs/1910.09700
- Paper de referencia (arXiv 1511.08060): https://arxiv.org/abs/1511.08060
