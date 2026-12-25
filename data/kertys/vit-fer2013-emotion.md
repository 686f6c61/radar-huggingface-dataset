# kertys/vit-fer2013-emotion

## Resumen

`kertys/vit-fer2013-emotion` es un modelo de clasificacion de imagenes basado en un ajuste fino (fine-tuning) de `google/vit-base-patch16-224`, un Vision Transformer de 85,8 millones de parametros con parches de 16x16 y resolucion de entrada de 224x224. Lo publica el usuario `kertys` en Hugging Face y su nombre sugiere que el ajuste se ha realizado sobre el conjunto FER-2013 de reconocimiento de emociones faciales, aunque la model card no lo confirma explicitamente y solo declara el dataset generico `imagefolder`.

Resuelve una tarea acotada de vision por computador: asignar una etiqueta de emocion a una imagen de rostro. Su relevancia practica es limitada pero concreta: es un modelo pequeno, con licencia Apache 2.0, compatible con la libreria `transformers` y los endpoints de Hugging Face, lo que permite desplegarlo en hardware modesto o integrarlo como componente de un pipeline mayor de analisis de emociones, moderacion o investigacion academica. El autor declara una precision de 0,6694 y un F1 macro de 0,6143 en el conjunto de evaluacion.

El repo tiene un tamano de 1,4 GB y muy poca traccion en el Hub (13 descargas, 0 likes, creado el 24 de diciembre de 2026), por lo que debe tratarse como un modelo experimental o de uso interno mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16x16, imagen 224x224) |
| Parametros totales | 85.804.039 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; no procesa texto) |
| Tipos de cuantizacion | No disponible (no se documentan pesos cuantizados en el repo) |
| Idiomas soportados | No disponible (no aplica a la tarea de clasificacion de imagenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ViT-Base de `google/vit-base-patch16-224`: un transformer de vision con 12 capas, dimension oculta 768, 12 cabezas de atencion, parches de 16x16 píxeles y resolucion de entrada de 224x224, lo que produce 196 tokens de parche mas el token de clase. La cabeza de clasificacion se ha sustituido por una cabeza de clasificacion de imagenes ajustada al conjunto de datos de destino. El modelo no procesa texto, por lo que no tiene ventana de contexto ni tokenizador asociado en el sentido habitual de los LLM.

El entrenamiento se realizo con `Trainer` de `transformers` (metadatos `generated_from_trainer`) sobre un dataset `imagefolder`, con 3 epocas, learning rate 2e-5, batch de entrenamiento 32, batch de evaluacion 64, optimizador AdamW con betas (0,9, 0,999), epsilon 1e-8, planificador de learning rate coseno, semilla 42 y precision mixta nativa (AMP). No se documentan el numero de imagenes de entrenamiento, la composicion del dataset, las tecnicas de aumento de datos ni si hubo RLHF/DPO (no aplicable en una tarea de clasificacion). Las versiones de entorno declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de imagenes de un solo encuadre: asigna una etiqueta (en principio una emocion facial, segun el nombre del modelo) a una imagen de entrada.
- Inferencia via `transformers` con `ViTForImageClassification` y el procesador `ViTImageProcessor`.
- Compatible con los endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision multimodal generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas ni modo de pensamiento, audio o video.
- Entrada limitada a imagenes de 224x224 (redimensionadas y normalizadas por el procesador).

## Casos de uso

- Clasificacion por lotes de imagenes de rostros en un corpus academico: util para etiquetar automaticamente conjuntos de datos de emociones y acelerar estudios de analisis afectivo con un backbone ViT-Base ya entrenado.
- Prototipado de interfaz de usuario reactiva: integrar el modelo en un backend ligero que reciba una captura de camara y devuelva una etiqueta, con fines de demostracion o investigacion.
- Filtrado previo en pipelines de moderacion visual: como primer clasificador barato para detectar emociones negativas o expresiones faciales concretas antes de pasar las imagenes a un modelo mas grande o a revision humana.
- Analisis de comportamiento en entornos controlados (estudios de usabilidad, paneles de percepcion, experimentos de HCI): clasificar reacciones faciales registradas en grabaciones para obtener una senal agregada.
- Etiquetado activo (active learning): usar el modelo como anotador debil para priorizar imagenes inciertas que un anotador humano debe revisar en un proceso de construccion de dataset.
- Componente educativo o de investigacion sobre viabilidad de modelos ViT-base ajustados: sirve como ejemplo reproducible de fine-tuning de ViT-Base con `Trainer` y `imagefolder`.
- Integracion en servicios internos con requisitos de licencia permisiva: Apache 2.0 y 85,8 M de parametros permiten desplegarlo sin dependencias de licencias restrictivas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados):

| Dataset / division | Metrica | Valor |
|---|---|---|
| imagefolder / test (config default) | Accuracy | 0,6694 |
| imagefolder / test (config default) | Accuracy | 0,6694065199219839 (valor exacto del model-index) |

Adicionalmente, la model card reporta en el conjunto de evaluacion una perdida de 0,9031 y un F1 macro de 0,6143. La progresion por epocas fue:

| Epoca | Steps | Validation loss | Accuracy | F1 macro |
|---|---|---|---|---|
| 1 | 898 | 0,9561 | 0,6413 | 0,5416 |
| 2 | 1796 | 0,9038 | 0,6663 | 0,6125 |
| 3 | 2694 | 0,9031 | 0,6694 | 0,6143 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: alrededor de 0,34 GB de pesos (85,8 M x 4 bytes) mas activaciones; con batch pequeno cabe holgadamente en 1-2 GB de VRAM.
- VRAM estimada en FP16/BF16: alrededor de 0,17 GB de pesos mas activaciones; apto para cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100, T4). Para entrenamiento o fine-tuning con batch 32 y AMP se recomienda al menos 8-12 GB de VRAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos anos; tambien es ejecutable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (PyTorch), `optimum`/`onnxruntime` para exportacion a ONNX, TorchScript, y los endpoints de Hugging Face por ser `endpoints_compatible`. No se documenta soporte nativo de `llama.cpp`/Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con un ViT-Base y batch 64 en GPU moderna es esperable (estimacion, no dato) un rendimiento del orden de varios cientos a pocos miles de imagenes por segundo, pero no se ha publicado medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kertys/vit-fer2013-emotion | 85,8 M | Imagen 224x224 | Accuracy 0,6694 en el split test declarado | Apache 2.0 | Hugging Face Hub (13 descargas) |
| google/vit-base-patch16-224 | 85,8 M | Imagen 224x224 | Clasificacion general ImageNet-1k (1.000 clases); no entrenado para emociones | Apache 2.0 | Hugging Face Hub (muy extendido) |
| Modelos ViT ajustados en FER-2013 de terceros | No disponible | Imagen 224x224 | No disponible | Variable | Hugging Face Hub; no se identifican alternativas concretas en la informacion disponible |

La comparativa se limita a la relacion de afinamiento con su modelo base `google/vit-base-patch16-224`; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de muy escasa traccion en el Hub (13 descargas, 0 likes) y sin model card completada: las secciones "Model description", "Intended uses & limitations" y "Training and evaluation data" aparecen con "More information needed". La procedencia exacta de las etiquetas y del dataset (a pesar del nombre `fer2013`) no esta confirmada en la documentacion.
- Precision modesta (0,6694) y F1 macro bajo (0,6143), lo que indica un rendimiento desequilibrado entre clases: el modelo probablemente falla mas en las emociones minoritarias. No es adecuado para decisiones sensibles sin revision humana.
- Riesgo alto de sesgo de dataset: FER-2013 es un conjunto pequeno, de baja resolucion y con sesgos demograficos conocidos; un modelo entrenado sobre el puede presentar sesgos de genero, edad y etnia, y una precision deficiente en condiciones de iluminacion, pose o fondo distintas.
- No se recomienda su uso en aplicaciones de vigilancia, contratacion, diagnostico clinico o cualquier escenario que afecte a derechos o acceso a servicios.
- Sin datos sobre composicion de datos, balanceo de clases, tecnicas de aumento ni verificacion de la evaluacion: el split test declarado ni siquiera esta marcado como verificado (`verified: false`).
- La ausencia de cuantizaciones publicadas y de soporte documentado en motores de inferencia alternativos limita el despliegue optimizado; no se ha medido latencia ni throughput.
- Licencia Apache 2.0 permite uso comercial y modificacion con atribucion, pero la responsabilidad sobre sesgos y sobre la idoneidad del dataset de ajuste recae en el usuario.
- No hay ningun indicador de robustez frente a imagenes fuera de dominio, adversarios ni de calibracion de probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kertys/vit-fer2013-emotion
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
