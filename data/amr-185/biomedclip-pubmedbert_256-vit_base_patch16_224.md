# Amr-185/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224

## Resumen
BiomedCLIP es un modelo fundacional vision-lenguaje de dominio biomedico desarrollado por Microsoft Research. Combina un codificador de texto PubMedBERT (con contexto maximo de 256 tokens) y un codificador de imagen Vision Transformer ViT-B/16, entrenados mediante aprendizaje contrastivo sobre PMC-15M, un conjunto de 15 millones de pares figura-titulo extraidos de articulos de acceso abierto de PubMed Central. Resuelve tareas de clasificacion de imagenes biomedicas sin entrenamiento especifico (zero-shot), recuperacion cruzada entre imagen y texto y clasificacion de histopatologia, radiologia, microscopia y graficos cientificos.

La relevancia de esta ficha radica en que el repositorio `Amr-185/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` es una redifusion del checkpoint original de Microsoft (`microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224`), publicada con licencia MIT y pensada para su uso con la libreria `open_clip`. Con un tamano de repositorio de 0,8 GB, ocupa un rango medio de hardware y puede ejecutarse en GPU de consumo. La model card no incluye datos sobre parametros totales ni sobre el proceso de entrenamiento mas alla de la descripcion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble codificador contrastivo tipo CLIP: Vision Transformer ViT-B/16 (imagen, 224x224) y PubMedBERT (texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256 tokens (text encoder, segun el sufijo del nombre del modelo) |
| Tipos de cuantizacion | no disponible (checkpoint en precision completa en formato PyTorch, `open_clip_pytorch_model.bin`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`open_clip_pytorch_model.bin`) y configuracion `open_clip_config.json`; no se distribuye GGUF |
| Tamano del repositorio | 0,8 GB |
| Libreria | `open_clip` (`open_clip_torch`, version recomendada 2.23.0) |
| Pipeline | `zero-shot-image-classification` |
| Resolucion de entrada de imagen | 224x224 (parejas ViT-B/16) |

## Arquitectura y entrenamiento
BiomedCLIP sigue el esquema de dos torres de CLIP. El codificador de imagen es un ViT-B/16 que procesa parches de 16x16 a resolucion 224x224; el codificador de texto es PubMedBERT, adaptado al vocabulario y a la distribucion del lenguaje biomedico, con una ventana de 256 tokens. Ambos codificadores proyectan sus representaciones a un espacio multimodal comun y se optimizan con una funcion de perdida contrastiva sobre pares figura-titulo, de modo que imagenes y descripciones clinicamente relacionadas quedan proximos en el espacio de embedding. El autor del modelo indica "adaptaciones especificas del dominio", aunque la model card de esta redifusion no detalla cuales fueron ni cuantos pasos de entrenamiento se aplicaron.

El entrenamiento se realiza sobre PMC-15M, un dataset de 15 millones de pares figura-titulo extraidos de articulos biomedical de PubMed Central Open Access, cubriendo microscopia, radiografia, histologia y otros tipos de imagen biomedica. Microsoft publica el pipeline de extraccion en `microsoft/BiomedCLIP_data_pipeline`. No se documenta en esta ficha el uso de RLHF, DPO ni etapas de ajuste con instrucciones. La model card cita mejoras respecto a enfoques VLP previos en una amplia gama de datasets estandar, pero no aporta cifras concretas en la informacion disponible.

## Capacidades
- Clasificacion zero-shot de imagenes biomedicas mediante etiquetas textuales arbitrarias (histopatologia, radiologia, graficos cientificos).
- Recuperacion cruzada imagen-texto y texto-imagen en corpus biomedicos.
- Puntuacion de similitud entre una imagen y una descripcion mediante producto escalar de embeddings normalizados y temperatura aprendida (`logit_scale`).
- Clasificacion de subtipos histopatologicos como adenocarcinoma frente a carcinoma escamoso.
- Distincion de hallazgos radiologicos como derrame pleural izquierdo, derecho o ausencia de hallazgo en radiografia de torax.
- Reconocimiento de tipos de figura cientifica (graficos de lineas, diagramas de sectores).
- Soporte de plantillas de prompt textuales (`template = 'this is a photo of '`) para mejorar la clasificacion.
- No incorpora generacion de texto, tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles; no hay evidencia de soporte para castellano u otros idiomas.
- No se documentan capacidades de vision generalista fuera del dominio biomedico ni de audio.

## Casos de uso
- Triaje inicial de radiografias de torax: el modelo permite etiquetar estudios como derrame pleural izquierdo, derecho o normal sin entrenamiento adicional, usando solo texto como explicacion de cada clase. Es adecuado porque se ha entrenado con millones de pares radiologia-caption y la model card incluye un ejemplo explicito de este tipo de tarea.
- Clasificacion histopatologica rapida: permite asignar una biopsia a adenocarcinoma o carcinoma escamoso con una unica inferencia y sin etiquetas de entrenamiento, algo util para priorizar casos en un flujo de laboratorio.
- Filtrado de figuras en corpus cientificos: al generar embeddings de imagenes y texto, puede identificar figuras relevantes (graficos, histologia) dentro de un articulo o una coleccion de PubMed Central para construir datasets o indices de busqueda.
- Busqueda biomedica multimodal: con el espacio comun de embeddings se pueden implementar busquedas de imagen a texto ("encontrar figuras con este patron") y de texto a imagen ("recuperar radiografias de derrame pleural") sobre un archivo de publicaciones.
- Anotacion asistida de datasets: la etiqueta zero-shot sirve como propuesta previa que un patologo o radiologo valida, reduciendo el coste de anotacion manual frente a entrenar un clasificador desde cero.
- Deteccion de figuras no clinicas en articulos: permite separar graficos de sectores, diagramas de lineas o tablas de las imagenes propiamente clinicas para entrenar o evaluar otros modelos de vision biomedica.
- Prototipado de clasificadores sin datos etiquetados: un equipo puede definir un conjunto de etiquetas y obtener un clasificador funcional en minutos mediante inferencia en GPU de consumo, lo que acelera la validacion de una idea antes de invertir en anotacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card original de Microsoft menciona que el modelo alcanza un nuevo estado del arte en varios datasets estandar y supera a enfoques VLP previos, pero la ficha solo dispone de una referencia grafica (`biomed-vlp-eval.svg`) sin cifras numericas verificables, por lo que no se reproducen valores concretos.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1-2 GB en FP32/FP16 para el conjunto de ViT-B/16 y PubMedBERT (pesos en torno a 0,8 GB segun el tamano del repositorio), mas el espacio de activaciones; no hay cifras oficiales en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; por ejemplo RTX 3060, RTX 4060, RTX 4070, RTX 4090, T4, L4 o A100. En la model card se indica `torch.device('cuda') if torch.cuda.is_available() else torch.device('cpu')`, por lo que se ejecuta tambien en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `open_clip_torch` 2.23.0 junto a `transformers` 4.35.2, carga desde Hugging Face Hub con `create_model_from_pretrained('hf-hub:...')` o desde archivos locales (`open_clip_pytorch_model.bin` y `open_clip_config.json`) mediante `create_model_and_transforms`.
- Latencia y throughput estimados: no disponible. El modelo procesa lotes de imagenes de 224x224 y textos de 256 tokens en una unica pasada, pero no se publican cifras de latencia ni de imagenes por segundo.

## Comparativa con modelos similares
La model card de esta ficha no proporciona comparativas numericas con modelos comparables en la informacion disponible. Se muestran las diferencias estructurales mas relevantes y las alternativas habituales de la misma categoria, aunque sus cifras no constan en esta ficha.

| Modelo | Arquitectura | Contexto de texto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiomedCLIP (este repo, redifusion de Microsoft) | ViT-B/16 + PubMedBERT (CLIP contrastivo) | 256 tokens | Ingles | MIT | Hugging Face, `open_clip` |
| CLIP ViT-B/16 generico (OpenAI) | ViT-B/16 + Transformer de texto (CLIP) | 77 tokens | Ingles | MIT | Hugging Face, `open_clip` |
| MedCLIP | Doble codificador contrastivo biomedico | no disponible | Ingles | no disponible en esta ficha | repositorios academicos |
| PLIP (Pathology Language and Image Pre-training) | ViT + codificador de texto, dominio histopatologia | no disponible | Ingles | no disponible en esta ficha | Hugging Face |

No se dispone de cifras de rendimiento comparativo verificadas en la informacion proporcionada; cualquier comparacion cuantitativa requeriria consultar la evaluacion del paper original.

## Limitaciones y advertencias
- Dominio restringido: entrenado sobre figuras de articulos biomédicos; el rendimiento fuera de imagenes clinicas y cientificas no esta documentado.
- Ventana de texto corta: 256 tokens, lo que limita descripciones extensas o multiples frases por etiqueta; se recomienda usar plantillas breves.
- Solo ingles: no hay soporte verificado para castellan u otros idiomas, y las etiquetas deben formularse en ingles para obtener resultados fiables.
- Riesgo de alucinacion: aunque no genera texto libre, puede asignar etiquetas con alta confianza a imagenes fuera del dominio biomedico o a clases mal definidas; las puntuaciones deben revisarse en contextos clinicos.
- Sesgos de datos: el corpus PMC-15M procede de articulos de acceso abierto y puede estar sesgado hacia ciertos tipos de patologia, tecnicas de imagen y regiones geograficas.
- No sustituye diagnostico clinico: es un modelo de investigacion; no ha sido validado como dispositivo medico y no debe usarse para decisiones clinicas sin supervision facultativa.
- Redifusion no oficial: el repositorio `Amr-185/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` tiene 0 descargas y 0 likes; conviene contrastar su integridad con el checkpoint original de Microsoft antes de desplegarlo.
- Licencia MIT: permite uso comercial siempre que se conserve el aviso de copyright y la renuncia de responsabilidad; conviene revisar tambien los terminos del repositorio original de Microsoft.
- Formato de pesos: solo se distribuye en PyTorch (`open_clip_pytorch_model.bin`); no hay versiones GGUF para llama.cpp ni cuantizaciones publicadas en esta ficha.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Amr-185/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Repositorio original de Microsoft: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Paper de BiomedCLIP: https://aka.ms/biomedclip-paper
- Pipeline de datos PMC-15M: https://github.com/microsoft/BiomedCLIP_data_pipeline
- Documentacion de `open_clip`: https://github.com/mlfoundations/open_clip
- Ejemplo de imagen de derrame pleural (Wikimedia Commons): https://upload.wikimedia.org/wikipedia/commons/5/57/Left-sided_Pleural_Effusion.jpg
