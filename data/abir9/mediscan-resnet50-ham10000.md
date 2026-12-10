# Abir9/mediscan-resnet50-ham10000

## Resumen

MediScan es un clasificador de imagenes dermatologicas construido sobre una ResNet-50 preentrenada en ImageNet y afinada para distinguir siete clases de lesiones cutaneas del dataset HAM10000. Lo publica Abir Das (usuario Abir9) como pesos auxiliares de su demo Streamlit MediScan-AI, con fines exclusivamente educativos y de investigacion. El problema que aborda es la clasificacion automatica de imagenes dermoscopicas, una tarea con alta relevancia clinica pero tambien con riesgos evidentes si se usa sin validacion.

La arquitectura es una CNN clasica: el backbone ResNet-50 de torchvision se mantiene congelado y solo se entrena una cabeza nueva de dos capas lineales (2048 a 512 a 7) con dropout de 0,3. El entrenamiento se limita a 10 epocas con Adam a tasa 1e-4 sobre la cabeza, entrada de 224x224 sin normalizacion mean/std y una particion aleatoria 80/20 sin conjunto de test independiente. El repositorio pesa unos 0,1 GB y contiene un unico state_dict de PyTorch de aproximadamente 94 MB.

Es relevante ahora como ejemplo de modelo pequeno y reproducible para prototipos de imagen medica, pero conviene subrayar que no es un dispositivo medico, no tiene evaluacion en test publicada y su utilidad practica esta acotada a demos y experimentos docentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-50 (torchvision, backbone congelado) con cabeza lineal personalizada |
| Parametros totales | no disponible (ResNet-50 estandar, aproximadamente 25,6 M en el backbone mas la cabeza) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (solo se distribuye state_dict en FP32) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch state_dict (`resnet50_medical.pth`, CPU, aproximadamente 94 MB) |

## Arquitectura y entrenamiento

El modelo parte de una ResNet-50 preentrenada en ImageNet descargada de torchvision. El backbone se congela y se sustituye la capa de clasificacion original por una cabeza secuencial: `Linear(2048, 512)`, activacion ReLU, `Dropout(0.3)` y `Linear(512, 7)`. La entrada es de 224x224 pixeles y el preprocesado se reduce a `ToTensor()`, sin normalizacion por media y desviacion tipica de ImageNet, lo que es una decision poco habitual y que puede afectar a la transferencia de las caracteristicas preentrenadas.

El entrenamiento se realizo sobre HAM10000, un conjunto de imagenes dermoscopicas con siete clases, usando Adam con learning rate 1e-4 unicamente sobre la cabeza, durante 10 epocas y con una particion aleatoria 80/20 entre entrenamiento y validacion. No se documenta el numero de tokens ni de imagenes exactas procesadas, ni el uso de aumento de datos, RLHF, DPO ni tecnicas de calibracion. Tampoco se detalla el desbalanceo por clase mas alla de la advertencia de que los nevus melanociticos representan aproximadamente el 67 por ciento del dataset. La innovacion tecnica mas destacable es la inclusion de Grad-CAM como herramienta de interpretabilidad en la demo asociada, no como parte del entrenamiento.

## Capacidades

- Clasificacion de imagenes dermoscopicas en siete clases de lesiones cutaneas definidas en el repositorio del autor.
- Extraccion de caracteristicas visuales mediante un backbone ResNet-50 preentrenado en ImageNet.
- Generacion de mapas de calor Grad-CAM para visualizar las regiones que influyen en la prediccion (integrado en la demo, no en los pesos).
- Inferencia en CPU, ya que el state_dict se distribuye para ese dispositivo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera de la clasificacion de imagenes.

## Casos de uso

- Docencia en vision por computador: sirve como ejemplo completo de transfer learning con backbone congelado para explicar fine-tuning de cabezas de clasificacion en cursos de deep learning.
- Prototipo de demo interactiva: la integracion con Streamlit y Grad-CAM permite mostrar en una interfaz como un modelo CNN clasifica imagenes dermoscopicas y donde focaliza la atencion.
- Investigacion sobre interpretabilidad: los mapas Grad-CAM permiten estudiar que regiones de la lesion activan las predicciones y compararlas con anotaciones clinicas en experimentos academicos.
- Benchmark de pipelines de imagen medica: puede usarse como linea base ligera para comparar tecnicas de preprocesado, aumento de datos o desbalanceo sobre HAM10000.
- Pruebas de integracion de Hugging Face Hub en flujos PyTorch: el patron `hf_hub_download` mas `load_state_dict` es un ejemplo minimo para validar despliegues de pesos en entornos de investigacion.
- Generacion de material divulgativo: permite ilustrar en charlas y articulos las limitaciones de los clasificadores entrenados con particiones aleatorias y sin test independiente.
- Filtrado preliminar en estudios retrospectivos: con supervision humana y solo como herramienta de triaje interno en un entorno de investigacion, podria ayudar a agrupar imagenes por clase antes de la revision por especialistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe una evaluacion sobre un conjunto de test reservado y que la exactitud simple resulta enganosa por el fuerte desbalanceo de HAM10000.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para el state_dict de aproximadamente 94 MB mas activaciones de una sola imagen a 224x224; en la practica, cualquier GPU con 2 GB o mas es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, una GTX 1650, RTX 3060 o superiores aceleran la inferencia, aunque el cuello de botella sera el backbone congelado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (recomendado por el autor), TorchScript o exportacion a ONNX para servir con ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; al tratarse de una ResNet-50 a 224x224, la latencia en CPU suele ser del orden de decenas de milisegundos por imagen y en GPU de pocos milisegundos, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Evaluacion publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MediScan ResNet-50 (este modelo) | ResNet-50 con backbone congelado | no disponible (ResNet-50 estandar) | Imagen 224x224 | No | MIT | Hugging Face |
| ResNet-50 ImageNet (torchvision) | ResNet-50 completa | aproximadamente 25,6 M | Imagen 224x224 | Si (ImageNet) | BSD-3-Clause | torchvision |
| EfficientNet-B0 (torchvision) | CNN EfficientNet | aproximadamente 5,3 M | Imagen 224x224 | Si (ImageNet) | BSD-3-Clause | torchvision |
| ViT-B/16 (torchvision) | Transformer de vision | aproximadamente 86 M | Imagen 224x224 | Si (ImageNet) | BSD-3-Clause | torchvision |

La comparativa se limita a arquitecturas genericas de vision porque no se dispone de datos publicados de otros clasificadores especificos de HAM10000 en la informacion proporcionada. Las alternativas de torchvision ofrecen pesos con evaluacion reproducible y licencias permisivas, mientras que MediScan aporta un ajuste especifico al dominio dermatologico pero sin metricas verificables.

## Limitaciones y advertencias

- No es un dispositivo medico: la model card advierte explicitamente que es solo para investigacion y educacion y que no debe usarse para diagnostico.
- No hay evaluacion en un conjunto de test independiente; solo existe una particion aleatoria 80/20, lo que impide estimar la generalizacion real.
- HAM10000 esta fuertemente desbalanceado (aproximadamente 67 por ciento de nevus melanociticos), por lo que la exactitud simple es enganosa y no se reportan metricas por clase como sensibilidad o AUC.
- Entrenado exclusivamente con imagenes dermoscopicas; las fotografias de piel tomadas con movil tienen distribucion visual muy distinta y el modelo no esta preparado para ellas.
- Preprocesado sin normalizacion mean/std, lo que puede degradar la transferencia de las caracteristicas ImageNet y afectar a la calibracion.
- Riesgo de alucinacion en el sentido de falsos positivos y negativos con alta confianza; no se documenta calibracion ni umbrales de decision.
- Sesgos potenciales por composicion demografica del dataset HAM10000, no analizados por el autor.
- Licencia MIT permite uso comercial del codigo y los pesos, pero ello no exime de las responsabilidades regulatorias si se aplica en contexto clinico.
- El orden de las siete clases depende de `utils/classes.py` del repositorio GitHub; un desajuste en ese orden invalida las predicciones.
- Solo se distribuye un `state_dict` en FP32; no hay versiones cuantizadas ni formato GGUF/ONNX oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/Abir9/mediscan-resnet50-ham10000
- Repositorio GitHub de la demo: https://github.com/AbirDas-5151/MediScan-AI
- Perfil GitHub del autor: https://github.com/AbirDas-5151
- LinkedIn del autor: https://www.linkedin.com/in/abirdas-ai
- Dataset HAM10000 (DOI): https://doi.org/10.7910/DVN/DBW86T
