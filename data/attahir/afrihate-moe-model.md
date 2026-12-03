# Attahir/AfriHate-MOE-Model

## Resumen

AfriHate-MOE-Model es un clasificador multilingue de discurso de odio y lenguaje abusivo desarrollado por el autor Attahir (usuario de Hugging Face) para 15 lenguas africanas, entrenado sobre el conjunto de datos AfriHate. Se construye sobre el encoder multilingue AfroXLMR-Social (una variante de XLM-R adaptada a redes sociales africanas) y anade una capa de clasificacion con arquitectura de mezcla de expertos (MoE) cuyo enrutamiento es determinista y se basa en la familia linguistica y el sistema de escritura de cada lengua.

El modelo resuelve la clasificacion de texto en tres clases (Normal, Abuse y Hate) y su aportacion principal es el esquema FS-MoE (Family-Script Mixture-of-Experts): en lugar de un gating aprendido, asigna cada lengua a uno de seis expertos segun su combinacion familia-escritura. Esto permite compartir representaciones multilingues en el encoder mientras cada grupo tipologico dispone de una cabeza de clasificacion especializada.

Es relevante porque aborda un problema de recursos limitados (deteccion de odio en lenguas africanas de bajos recursos) con una tecnica de especializacion linguistica barata y auditable. El checkpoint publicado tiene 559.890.432 parametros y una ventana de contexto maxima de 256 tokens, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (AfroXLMR-Social) con mezcla de expertos determinista por familia-escritura (FS-MoE) y cabezas de clasificacion especializadas |
| Parametros totales | 559.890.432 |
| Parametros activos | no disponible (no es un MoE disperso por token; el enrutamiento es por lengua, no por token) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repositorio publica safetensors y un fichero expert_heads.pt) |
| Idiomas soportados | 15 lenguas africanas: amh, arq, ary, hau, ibo, kin, orm, pcm, som, swa, tir, twi, xho, yor, zul |
| Licencia | MIT |
| Formato de pesos | safetensors (encoder) y PyTorch (.pt para las cabezas de expertos) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de encoder compartido con seis cabezas de clasificacion especializadas. El encoder es AfroXLMR-Social, que extrae representaciones contextuales del texto multilingue. Sobre el se aplica un enrutador determinista que, a partir de la familia linguistica y el sistema de escritura de la lengua de entrada, selecciona uno de los seis expertos: Afro-Asiatico + Etiopico (amharico, tigrina), Afro-Asiatico + Arabe (arabe argelino), Afro-Asiatico + Arabe/Latin (arabe marroqui), Afro-Asiatico + Latin (hausa, oromo, somali), Niger-Congo + Latin (igbo, kinyarwanda, suajili, twi, xhosa, yoruba, zulu) y Criollo Ingles + Latin (pidgin nigeriano). Cada experto produce la prediccion de tres clases (Normal, Abuse, Hate).

El entrenamiento se realizo con PyTorch y Hugging Face Transformers, optimizador AdamW, tasa de aprendizaje 1e-5, 5 epocas, tamano de lote 16 en entrenamiento y 32 en evaluacion, semilla 84 y particion 90/10 de entrenamiento y prueba. El conjunto AfriHate contiene 90.449 instancias en total repartidas entre las 15 lenguas. La metrica principal es el Macro-F1. No se detalla en la informacion disponible la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicable en un clasificador de este tipo).

## Capacidades

- Clasificacion de texto en tres clases: Normal, Abuse y Hate.
- Deteccion de discurso de odio y lenguaje abusivo en 15 lenguas africanas.
- Especializacion por familia linguistica y sistema de escritura mediante enrutamiento determinista.
- Manejo de texto multilingue en un unico encoder compartido.
- Capacidad de clasificacion por lengua con cabezas independientes por grupo tipologico.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), vision ni audio.
- No se documentan capacidades de generacion de codigo ni matematicas.

## Casos de uso

- Moderacion de contenido en plataformas sociales africanas: el modelo clasifica publicaciones en amharico, suajili, yoruba, zulú y otras lenguas en tres niveles (Normal, Abuse, Hate), lo que permite priorizar revision humana en funcion de la etiqueta.
- Deteccion de discurso de odio en foros y comentarios multilingues: al compartir encoder y enrutar por familia-escritura, se puede desplegar un unico modelo para varias lenguas en lugar de un clasificador por idioma.
- Investigacion en NLP de bajos recursos: sirve como linea base reproducible (Macro-F1 medio de 78,2 %) para comparar estrategias de especializacion linguistica en lenguas africanas.
- Filtrado previo en pipelines de anotacion: etiquetado automatico de grandes volumenes de texto para reducir el coste de anotacion manual antes de una revision experta.
- Analisis de toxicidad en redes sociales: clasificacion de tuits y comentarios en lenguas como el pidgin nigeriano o el arabe marroqui, con un experto dedicado por grupo linguistico.
- Estudio de arquitecturas MoE linguisticamente informadas: el checkpoint y el mapeo de expertos (expert_mapping.json) permiten reproducir y extender el esquema FS-MoE a otros dominios o lenguas.
- Monitorizacion de comunidades en tiempo casi real: con una ventana de 256 tokens y un encoder de 560 M de parametros, el coste de inferencia es contenido para clasificacion por lotes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre AfriHate con encoder AfroXLMR-Social (Macro-F1 medio, %):

| Configuracion | Macro-F1 medio (%) |
|---|---|
| Multilingual Fine-Tuning (MFT) | 77,2 |
| Language-Wise MoE (LW-MoE) | 78,0 |
| Language-Script MoE (LS-MoE) | 77,5 |
| Language-Family MoE (LF-MoE) | 77,8 |
| Family-Script MoE (FS-MoE) | 78,2 |
| Random-MoE | 78,4 |

El modelo publicado corresponde a la configuracion FS-MoE, con 78,2 % de Macro-F1 medio, 1,0 punto porcentual por encima del ajuste fino multilingue convencional. El mejor resultado global de la comparativa lo obtiene Random-MoE (78,4 %), ligeramente superior a FS-MoE. No se publican resultados por lengua en la informacion disponible (los ficheros language_class_f1.csv y per_language_f1.csv forman parte del repositorio pero su contenido no se detalla).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 2,2 GB para los 560 M de parametros; en fp16, alrededor de 1,1 GB; en int8, en torno a 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en fp16; para entrenamiento o ajuste fino se recomienda una A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, incluso en fp32.
- Opciones de despliegue: Hugging Face Transformers (libreria nativa), Text Embeddings Inference (el modelo esta marcado como compatible con endpoints), y servidores de inferencia estandar de PyTorch. No se documenta soporte nativo de vLLM, llama.cpp u Ollama (no disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (AfriHate) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriHate-MOE-Model (FS-MoE) | 559,9 M | 256 tokens | 78,2 % | MIT | Hugging Face |
| AfroXLMR-Social (MFT) | no disponible | 256 tokens | 77,2 % | no disponible | Hugging Face |
| Random-MoE (variante del estudio) | no disponible | 256 tokens | 78,4 % | no disponible | no disponible |

La comparativa se limita a las configuraciones evaluadas en el propio estudio, ya que no se dispone de datos de otros modelos de deteccion de odio en lenguas africanas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se limita a 15 lenguas africanas concretas; no cubre otras lenguas ni variantes no incluidas en el dataset AfriHate.
- La ventana de contexto es de solo 256 tokens, insuficiente para documentos largos o conversaciones extensas.
- El enrutamiento es determinista y depende de metadatos de lengua y escritura; una identificacion incorrecta de la lengua de entrada puede dirigir el texto a un experto inadecuado.
- Random-MoE obtiene un Macro-F1 ligeramente superior (78,4 % frente a 78,2 %), lo que sugiere que la ventaja del enrutamiento linguistico es marginal y podria no generalizar.
- Riesgo de sesgo y alucinacion: como clasificador de odio, puede producir falsos positivos o falsos negativos en funcion del contexto cultural y linguistico; se recomienda validacion humana en produccion.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantias y el autor no documenta evaluaciones de robustez ni de sesgo.
- No se documentan los datos de preentrenamiento del encoder base ni posibles sesgos heredados de AfroXLMR-Social.
- El repositorio incluye ficheros auxiliares (expert_heads.pt, expert_mapping.json) que requieren codigo especifico para cargar las cabezas de expertos; no es un pipeline estandar de Transformers sin adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/AfriHate-MOE-Model
- Modelo base AfroXLMR-Social: https://huggingface.co/Tadesse/AfroXLMR-Social
- Dataset AfriHate: https://huggingface.co/datasets/afrihate/afrihate
