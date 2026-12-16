# Alejo11931/XLMR-CoNLL2002-bs32-QLoRA

## Resumen

XLMR-CoNLL2002-bs32-QLoRA es un adaptador LoRA (entrenado con QLoRA en precisión NF4) sobre el modelo base FacebookAI/xlm-roberta-large, ajustado para la tarea de reconocimiento de entidades nombradas (NER) en espanol sobre el corpus CoNLL2002. Lo desarrolla el usuario Alejo11931 como parte de un taller academico de procesamiento de lenguaje natural, y se distribuye como repositorio PEFT en Hugging Face con pesos en safetensors.

El modelo resuelve la clasificacion de tokens BIO (B-X, I-X) para entidades en texto espanol, con una cabeza de clasificacion NER guardada junto al adaptador. Con 10 epocas configuradas, batch por GPU de 32 y longitud maxima de 128 tokens, alcanza un F1 de 0,8826 y una precision de 0,8728 en el conjunto de prueba segun el protocolo de evaluacion del autor (manteniendo todos los subtokens).

Su relevancia es limitada: se trata de un experimento docente con 0 descargas y 0 likes, sin licencia declarada, y su utilidad principal es como referencia reproducible de un pipeline QLoRA para NER en espanol, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con adaptador LoRA y cabeza de token classification |
| Parametros totales | No disponible (el adaptador LoRA tiene r=16, alpha=32; el modelo base xlm-roberta-large tiene ~560M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | QLoRA NF4 (bitsandbytes) durante el entrenamiento; pesos del adaptador en safetensors |
| Idiomas soportados | Espanol (es) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base FacebookAI/xlm-roberta-large |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-large, un encoder transformer multilingue de tipo RoBERTa, y le aplica un adaptador LoRA de rango 16, alpha 32 y dropout 0,1, entrenado con QLoRA en cuantizacion NF4 mediante bitsandbytes. Sobre el adaptador se anade y guarda una cabeza de clasificacion de tokens para NER, de modo que la recarga se realiza como tarea de token classification.

El entrenamiento se hizo sobre el corpus CoNLL2002 en espanol, con particiones train.txt, valid.txt y test derivado de test.docx en formato BIO, sin modificar las particiones originales. Se configuraron 10 epocas, batch por GPU de 32 y longitud maxima de 128, con seleccion del mejor checkpoint por F1 de validacion. El autor indica que las adaptaciones respecto al cuaderno de referencia incluyen ejecucion en Kaggle, FP16, etiquetas BIO por nombre, 10 epocas, cabeza NER guardada y recarga en modo token classification. La evaluacion mantiene todos los subtokens con etiquetas B-X/I-X e ignora las posiciones especiales.

## Capacidades

- Clasificacion de tokens para reconocimiento de entidades nombradas en espanol (formato BIO: B-X, I-X).
- Deteccion de entidades del esquema CoNLL2002 (personas, organizaciones, lugares y miscelanea, segun el corpus).
- Inferencia sobre textos de hasta 128 tokens; textos mas largos requieren truncado o fragmentacion manual.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al espanol declarado, aunque el modelo base XLM-RoBERTa es multilingue.
- Requiere GPU NVIDIA con PyTorch y CUDA para la recarga e inferencia segun el autor.

## Casos de uso

- Extraccion de entidades en documentos administrativos espanoles: el modelo etiqueta personas, organizaciones y lugares en textos cortos (hasta 128 tokens), adecuado para formularios, contratos o expedientes fragmentados previamente.
- Anonimizacion de datos personales en pipelines de cumplimiento: al detectar entidades tipo PER y ORG, puede alimentar un paso posterior de enmascarado o seudonimizacion en flujos RGPD.
- Etiquetado asistido en proyectos academicos de PLN: sirve como linea base reproducible para comparar configuraciones QLoRA frente a BETO u otros encoders en espanol.
- Procesamiento de noticias y boletines: extraccion de entidades en titulares y parrafos cortos para alimentar indices o bases de datos de entidades.
- Construccion de un sistema de busqueda por entidades: combinado con un indice, permite filtrar documentos por persona u organizacion detectada.
- Prototipado de un NER de dominio especifico: el adaptador LoRA puede reentrenarse o combinarse con datos adicionales manteniendo el modelo base congelado, reduciendo requisitos de VRAM.
- Validacion de pipelines de token classification: util como caso de prueba para verificar la recarga correcta de adaptadores PEFT y cabezas NER en entornos CUDA.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de prueba de CoNLL2002 espanol, con evaluacion a nivel de subtoken:

| Metrica | Valor |
|---|---|
| Precision | 0,8728 |
| Recall | 0,8926 |
| F1 | 0,8826 |
| Accuracy | 0,9859 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base xlm-roberta-large (~560M parametros) en FP16 requiere del orden de 1,1-1,5 GB de VRAM, mas el adaptador LoRA (r=16) y la cabeza NER, que anaden una cantidad marginal.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el autor indica que se requiere GPU NVIDIA y PyTorch con CUDA.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4070 o RTX 4090, dado el tamano reducido del modelo base.
- Opciones de despliegue: recarga mediante PEFT y Transformers con el script recargar_modelo.py proporcionado por el autor; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLMR-CoNLL2002-bs32-QLoRA | Adaptador LoRA sobre xlm-roberta-large (~560M) | 128 tokens | NER espanol (CoNLL2002) | No disponible | Hugging Face (0 descargas) |
| BETO (mencionado por el autor) | ~110M | Limite por defecto del tokenizador | NER espanol | No disponible en la informacion | No disponible |
| FacebookAI/xlm-roberta-large (base) | ~560M | 512 tokens | Representaciones multilingues | No disponible en la informacion | Hugging Face |

El autor senala que la comparacion con el primer BETO utilizado debe declarar diferencias de configuracion (QLoRA y longitud 128 frente al limite por defecto de BETO). No se dispone de metricas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial, por lo que no debe asumirse permiso de explotacion comercial.
- Ventana de contexto muy corta (128 tokens): textos largos requieren truncado o segmentacion, con riesgo de perder entidades en los bordes.
- Entrenado exclusivamente para espanol y para el esquema de entidades de CoNLL2002; el rendimiento fuera de ese dominio o esquema no esta garantizado.
- Riesgo de alucinacion de entidades: como todo clasificador de tokens, puede etiquetar falsos positivos, especialmente en textos con vocabulario fuera de dominio.
- La confianza de una entidad no equivale al F1, segun advierte el propio autor.
- Metricas calculadas a nivel de subtoken con un protocolo especifico; no son directamente comparables con evaluaciones a nivel de entidad completa.
- Modelo experimental de taller academico, con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni mantenimiento.
- Requiere GPU NVIDIA con CUDA y el script de recarga del autor; no se documenta soporte para despliegue en CPU ni en entornos sin CUDA.
- El repositorio ocupa 0,1 GB y contiene el adaptador y la cabeza NER; es necesario descargar por separado el modelo base FacebookAI/xlm-roberta-large.

## Enlaces

- Hugging Face: https://huggingface.co/Alejo11931/XLMR-CoNLL2002-bs32-QLoRA
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Datos del curso (Google Drive): https://drive.google.com/drive/folders/1bKs0fJHbsSugg3Eb5oB25yHzxbpCraCa
