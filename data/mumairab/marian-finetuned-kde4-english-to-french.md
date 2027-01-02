# MUmairAB/marian-finetuned-kde4-english-to-french

## Resumen

MUmairAB/marian-finetuned-kde4-english-to-french es un modelo de traduccion automatica ingles-frances especializado en texto de software (menus, mensajes, paginas de ayuda). Lo desarrolla el usuario de Hugging Face MUmairAB y parte de Helsinki-NLP/opus-mt-en-fr, un modelo Marian preentrenado por el grupo de Helsinki-NLP, al que se aplica un ajuste fino en 2023 sobre el corpus KDE4 de localizacion de escritorio Linux.

El modelo resuelve la necesidad de traducir cadenas cortas y tecnicas de interfaz con mayor fidelidad terminologica que un traductor generalista. Segun los datos del autor, mejora el SacreBLEU del modelo base de 41,2 a 51,1 en las 688 lineas de validacion cuyo texto ingles no aparece en el entrenamiento.

Se trata de un modelo seq2seq de aproximadamente 75,2 millones de parametros, con arquitectura transformer encoder-decoder de Marian, licencia Apache 2.0 y pesos en safetensors (mas un tf_model.h5 heredado de TensorFlow). Su relevancia actual reside en que sirve como ejemplo reproducible de ajuste fino ligero para localizacion, desplegable en CPU o en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 75.193.466 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y tf_model.h5 en precision completa; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) y frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y TensorFlow HDF5 (tf_model.h5) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian de Helsinki-NLP/opus-mt-en-fr: un transformer encoder-decoder con atencion completa, pensado para traduccion neuronal condicionada por secuencia. Los metadatos del Hub indican 75.193.466 parametros y un tamano de repositorio de 0,6 GB.

El ajuste fino se realizo sobre el dataset Helsinki-NLP/kde4, con 189.155 pares de entrenamiento de los 210.173 totales; los 21.018 restantes conforman el conjunto de validacion. Se emplearon lotes de 32, optimizador AdamW con weight decay 0,01 y una tasa de aprendizaje inicial de 0,00005 con decaimiento por paso. El entrenamiento cubrio 3 epocas completas y parte de una cuarta, planificado para 5 epocas y detenido manualmente por tiempo. La perdida de validacion fue de 0,893, 0,834 y 0,812 tras las epocas 1, 2 y 3. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El autor advierte que el texto de entrenamiento contiene el literal roto `& #160;` para el espacio, que el modelo aprendio a reproducir, y que el notebook original evaluo con TensorFlow obteniendo 46,4 de SacreBLEU en el conjunto completo de validacion sin estudiar la causa de la diferencia.

## Capacidades

- Traduccion de texto ingles a frances en el dominio de software: menus, mensajes de error, cadenas de interfaz y paginas de ayuda.
- Generacion de texto seq2seq mediante el pipeline `translation` de Transformers.
- Manejo de cadenas cortas con marcadores de formato como `%1` presentes en los textos de KDE.
- Inferencia tanto en PyTorch (safetensors) como en TensorFlow (tf_model.h5), segun indica el autor.
- No documenta tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multilingues mas alla de en y fr.
- No documenta vision, audio ni modo thinking.

## Casos de uso

- Localizacion de cadenas de interfaz en proyectos de escritorio Linux: traduccion por lotes de archivos .po o cadenas de menus y dialogos en ingles hacia frances, aprovechando que el ajuste se hizo precisamente sobre textos de KDE con cadenas cortas.
- Traduccion de mensajes de error y avisos tecnicos: el modelo mantiene marcadores como `%1`, utiles para traducir plantillas de log o notificaciones sin romper el formato.
- Documentacion de ayuda integrada: traduccion de paginas de ayuda y textos breves de manuales de aplicaciones, donde la terminologia de escritorio es dominante.
- Automatizacion de pipelines de release: integracion en CI/CD con Transformers para generar traducciones preliminares de nuevas cadenas antes de revision humana, dado su bajo coste de inferencia (75 M de parametros).
- Prototipado rapido en entornos sin GPU: despliegue en CPU para equipos pequenos o pruebas locales, al caber en un repositorio de 0,6 GB.
- Investigacion sobre ajuste fino de modelos Marian: base reproducible para comparar estrategias de fine-tuning en localizacion con el modelo original como referencia.
- Filtrado y borradores en herramientas de gestion de traduccion (CAT): generacion de borradores en frances que un revisor humano corrige, especialmente en cadenas repetitivas de KDE.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (SacreBLEU, tarea traduccion ingles-frances, dataset Helsinki-NLP/kde4):

| Conjunto evaluado | Modelo original (opus-mt-en-fr) | Este modelo |
|---|---|---|
| 1.000 lineas del conjunto de validacion | 40,8 | 51,4 |
| 688 lineas cuyo ingles no esta en entrenamiento | 41,2 | 51,1 |
| 1.000 lineas sin eliminar `& #160;` | 38,6 | 52,8 |
| Validacion completa (21.018 lineas), notebook en TensorFlow | No disponible | 46,4 |

El autor considera la segunda fila la medida justa, ya que KDE repite cadenas y la particion aleatoria provoco solapamientos entre entrenamiento y validacion. Los resultados del model-index no estan verificados de forma independiente (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 75,2 M de parametros el modelo es muy pequeno y en precision fp32 ronda los 300 MB de pesos, pero no se documenta una cifra oficial.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con unos pocos GB de VRAM es suficiente, aunque el autor no especifica modelos.
- Cabe en GPU de consumo: si, por el tamano de parametros y del repositorio (0,6 GB); no se indica una lista concreta de tarjetas.
- Opciones de despliegue: Transformers (pipeline `translation`, `AutoModelForSeq2SeqLM`) con PyTorch o TensorFlow; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Dependencias indicadas por el autor: `transformers`, `torch`, `sentencepiece` y `sacremoses`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en KDE4 (SacreBLEU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MUmairAB/marian-finetuned-kde4-english-to-french | 75,2 M | No disponible | 51,1 (688 lineas no vistas) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-fr (modelo base) | No disponible | No disponible | 41,2 (688 lineas no vistas) | No disponible en la informacion | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Espacios rotos: segun el autor, alrededor del 13% de las traducciones contienen el literal `& #160;`; debe reemplazarse por un espacio antes de usar la salida.
- Dominio limitado: el modelo esta disenado para texto de software; para texto general (noticias, cartas) el modelo original es probablemente mejor opcion, aunque el autor no lo ha probado.
- Mezcla de registro: el frances formal e informal se mezclan; por ejemplo, "Open the file" se traduce con tuteo pero "How are you doing today?" usa el tratamiento formal con `vous`.
- Riesgo de errores de traduccion: el autor recomienda revision por un hablante nativo de frances antes de publicar en producto.
- Multilingue restringido: unicamente en y fr; no hay soporte documentado para otros idiomas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero la licencia del modelo base Helsinki-NLP/opus-mt-en-fr no se detalla en la informacion disponible y conviene verificarla.
- Datos de evaluacion no verificados: el SacreBLEU de 51,1 procede del propio autor y no cuenta con verificacion independiente; ademas, el uso de TensorFlow en el notebook produjo una cifra distinta (46,4 en validacion completa) sin explicacion documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MUmairAB/marian-finetuned-kde4-english-to-french
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Dataset: https://huggingface.co/datasets/Helsinki-NLP/kde4
- Codigo en GitHub: https://github.com/MUmairAB/English-to-French-Translation-Model-using-HuggingFace-Transformers
