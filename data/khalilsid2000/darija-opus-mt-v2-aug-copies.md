# KhalilSid2000/darija-opus-mt-v2-aug-copies

## Resumen

darija-opus-mt-v2-aug-copies es un modelo de traduccion automatica neuronal fino-ajustado por KhalilSid2000 a partir de Helsinki-NLP/opus-mt-ar-en, orientado a la traduccion desde darija (arabe marroqui) hacia ingles. Se trata de un modelo encoder-decoder de la familia Marian, con 76.372.338 parametros, distribuido en formato safetensors y compatible con la libreria transformers y con endpoints de Hugging Face.

El problema que aborda es la escasez de recursos para darija, una variante del arabe con poca representacion en corpus paralelos y con una ortografia no estandarizada. Al partir de un modelo ya entrenado para arabe estandar a ingles, el ajuste fino permite reutilizar el conocimiento linguistico del modelo base y adaptarlo al registro dialectal.

Es relevante para desarrolladores e investigadores que necesitan un sistema de traduccion ligero y desplegable en infraestructura modesta, con licencia Apache 2.0 que permite uso comercial. El autor reporta BLEU 29,0614 y chrF 47,4392 en el conjunto de evaluacion, aunque no se especifica la composicion de dicho conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 76.372.338 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea declarada es darija a ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Marian, una arquitectura transformer encoder-decoder disenada especificamente para traduccion automatica, derivada de Helsinki-NLP/opus-mt-ar-en. El modelo base fue entrenado para traducir arabe a ingles y este checkpoint lo adapta mediante ajuste fino supervisado.

El entrenamiento se realizo con los siguientes hiperparametros: learning rate 5e-05, tamano de batch de entrenamiento y evaluacion de 32, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 1076 pasos de calentamiento, 10 epocas y precision mixta nativa (AMP). El conjunto de datos no se identifica en la model card (aparece como "None"). La evolucion registrada muestra perdida de entrenamiento decreciente desde 1,7864 en la epoca 1 hasta 0,4519 en la epoca 6, mientras que la perdida de validacion alcanza su minimo en la epoca 2 (1,7892) y aumenta despues hasta 2,0358 en la epoca 6, lo que sugiere sobreajuste en las epocas posteriores. El mejor BLEU se registra en la epoca 3 (29,6657) y el mejor chrF en la epoca 4 (47,4854).

## Capacidades

- Traduccion de texto de darija a ingles mediante generacion texto-a-texto.
- Generacion condicionada por secuencia con tokenizacion propia del modelo base.
- Integracion directa con la libreria transformers y con el pipeline de text2text-generation.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta soporte multilingue mas alla de la direccion declarada.

## Casos de uso

- Traduccion de contenido en redes sociales: el modelo puede procesar publicaciones y comentarios escritos en darija para generar versiones en ingles destinadas a moderacion o analisis de sentimiento, aprovechando que el ajuste fino se hizo sobre un modelo de traduccion ya entrenado en arabe.
- Localizacion de atencion al cliente: traduccion de mensajes de usuarios marroquies en chats de soporte hacia ingles para que equipos no arabofonos puedan responder, con la ventaja de un modelo de 76 millones de parametros que se despliega en CPU o GPU modesta.
- Construccion de corpus paralelos: generacion automatica de pares darija-ingles para entrenar o evaluar otros modelos, usando el BLEU y chrF reportados como referencia de calidad.
- Analisis de opinion en mercados del Magreb: traduccion previa de resenas y encuestas en darija a ingles para alimentar pipelines de NLP ya existentes en ingles.
- Investigacion linguistica sobre dialectos arabes: generacion de traducciones de referencia para estudiar variacion ortografica y lexical de la darija frente al arabe estandar.
- Sistemas de traduccion embebidos: al ser un modelo Marian de 76 millones de parametros, puede integrarse en aplicaciones con recursos limitados donde no es viable un modelo de traduccion de miles de millones de parametros.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (epoca 6, checkpoint final):

| Metrica | Valor |
|---|---|
| Loss | 2,0358 |
| chrF | 47,4392 |
| BLEU | 29,0614 |

Evolucion por epocas reportada en la model card:

| Epoca | Step | Validation loss | chrF | BLEU |
|---|---|---|---|---|
| 1 | 2152 | 1,9015 | 44,0676 | 26,3155 |
| 2 | 4304 | 1,7892 | 46,3371 | 29,3021 |
| 3 | 6456 | 1,8129 | 47,4556 | 29,6657 |
| 4 | 8608 | 1,8839 | 47,4854 | 28,5135 |
| 5 | 10760 | 1,9785 | 47,4644 | 28,1136 |
| 6 | 12912 | 2,0358 | 47,4392 | 29,0614 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,3 GB para los pesos (76,4 millones de parametros), mas el overhead de activaciones y del tokenizador; en la practica, menos de 1 GB.
- En fp16 o bf16, el peso del modelo ronda los 150 MB.
- Cabe con holgura en cualquier GPU de consumo, incluidas GTX 1060, RTX 3060, RTX 4090, y tambien en CPU.
- GPU recomendadas para alto throughput: A100, H100 o L4 para despliegues por lotes; para uso individual, cualquier GPU moderna con al menos 2 GB de VRAM es suficiente.
- Opciones de despliegue: transformers con pipeline text2text-generation, endpoints de Hugging Face, y servidores de inferencia compatibles con modelos Marian (por ejemplo, implementaciones basadas en ONNX o CTranslate2, aunque no se documentan en la ficha).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El tamano del repositorio es de 5,5 GB, lo que sugiere la presencia de checkpoints intermedios o artefactos de entrenamiento adicionales; el modelo final en si es mucho mas pequeno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darija-opus-mt-v2-aug-copies | 76,4 M | no disponible | BLEU 29,06 / chrF 47,44 (eval. del autor) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ar-en | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos de traduccion darija-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado es el modelo base Helsinki-NLP/opus-mt-ar-en, del que este checkpoint es un ajuste fino. No se dispone de datos de rendimiento del modelo base en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones sin completar ("More information needed"), por lo que no hay documentacion sobre usos previstos, limitaciones ni composicion del conjunto de entrenamiento.
- El conjunto de datos de entrenamiento no se identifica; no es posible evaluar sesgos ni cobertura dialectal.
- La perdida de validacion aumenta a partir de la epoca 2 mientras la de entrenamiento sigue bajando, lo que indica sobreajuste; el checkpoint final (epoca 6) no es el de mejor perdida de validacion.
- El BLEU reportado (29,06) es moderado y corresponde a un conjunto de evaluacion no descrito; no debe extrapolarse a dominios distintos.
- No se documenta la longitud maxima de secuencia soportada, lo que limita el diseno de pipelines con textos largos.
- La direccion de traduccion declarada es darija a ingles; no hay evidencia de que el modelo funcione en la direccion inversa ni con arabe estandar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no reflejadas en la ficha.
- Riesgo de alucinacion en traduccion: como todo modelo encoder-decoder, puede generar traducciones fluidas pero incorrectas en segmentos con vocabulario dialectal poco representado.
- El repositorio ocupa 5,5 GB, muy por encima del tamano de los pesos, lo que puede complicar la descarga y el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/KhalilSid2000/darija-opus-mt-v2-aug-copies
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
