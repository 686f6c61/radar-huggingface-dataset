# Alejo11931/XLMR-Prostata-bs16-QLoRA

## Resumen

XLMR-Prostata-bs16-QLoRA es un adaptador LoRA de tipo PEFT para reconocimiento de entidades nombradas (NER) clínicas en espanol, afinado sobre el modelo base FacebookAI/xlm-roberta-large. Lo desarrolla el usuario Alejo11931 y esta orientado especificamente al dominio de prostata, con 21 etiquetas BIO que cubren edad, cancer, biomarcadores, escala de Gleason, clasificacion TNM, cirugia, tratamiento, medicamentos, dosis y fechas.

El modelo resuelve la extraccion estructurada de informacion desde textos clinicos en espanol, un caso de uso tipico en procesamiento de informes medicos. Al estar entrenado mediante QLoRA en precision NF4 de 4 bits con un unico adaptador de bajo rango (r=16, alpha=32), el repositorio ocupa apenas 0,1 GB, lo que permite cargarlo sobre el backbone XLM-RoBERTa large sin duplicar los pesos completos.

Su relevancia actual es limitada pero concreta: demuestra un flujo de ajuste eficiente en parametros para NER clinico especializado, con metricas de prueba reportadas por el autor (F1 de 0,967) sobre un corpus restringido al dominio de prostata. No hay informacion sobre el dataset de entrenamiento, el volumen de ejemplos ni la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32, dropout=0,1; backbone XLM-RoBERTa large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | QLoRA NF4 de 4 bits durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | Espanol (es) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT); requiere cargar el modelo base FacebookAI/xlm-roberta-large |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-large, un encoder transformer multilingue basado en RoBERTa, y anade un adaptador LoRA de rango 16 con alpha 32 y dropout 0,1 sobre las capas del backbone. El ajuste se realizo con QLoRA en cuantizacion NF4 de 4 bits, batch 16, 10 epocas, semilla 42, learning rate 0,0002, weight decay 0,01 y longitud maxima de 128 tokens. El checkpoint final se selecciono por F1 de validacion.

La tarea es token classification con esquema BIO y 21 etiquetas orientadas a informes clinicos de prostata. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de regularizacion adicionales. El autor indica que se conservaron las palabras de las cuatro anotaciones defectuosas del corpus, lo que sugiere un dataset pequeno con ruido de etiquetado.

## Capacidades

- Reconocimiento de entidades nombradas clinicas en espanol con 21 etiquetas BIO.
- Extraccion de entidades relacionadas con prostata: edad, cancer, biomarcadores (por ejemplo PSA), escala de Gleason, clasificacion TNM, cirugia, tratamiento, medicamentos, dosis y fechas.
- Clasificacion a nivel de subtoken con alineacion a palabras, segun la evaluacion con seqeval.
- Procesamiento de textos de hasta 128 tokens por fragmento.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.
- No se documenta modo de pensamiento ni capacidades multimodales.

## Casos de uso

- Extraccion estructurada de informes de biopsia de prostata: el modelo identifica Gleason, TNM y biomarcadores en texto libre y los devuelve como entidades etiquetadas, utiles para poblar bases de datos clinicas.
- Normalizacion de historiales oncologicos: al detectar edad, fechas, tratamientos y dosis, permite construir registros estructurados a partir de notas medicas en espanol.
- Preprocesado para sistemas de soporte a la decision: las entidades extraidas alimentan reglas o modelos posteriores que evaluan riesgo o seguimiento de pacientes con cancer de prostata.
- Analisis de cohortes retrospectivas: procesar grandes volumenes de informes para contar pacientes por estadio TNM o por tratamiento administrado.
- Enriquecimiento de historias clinicas electronicas: etiquetar automaticamente campos relevantes en formularios y notas para revision humana.
- Investigacion clinica y farmacoepidemiologia: extraer dosis y medicamentos para estudios de adherencia o efectos adversos en poblaciones con patologia prostatica.
- Pipelines de anonimizacion asistida: las entidades de fecha y edad detectadas pueden ayudar a localizar informacion sensible antes de compartir documentos.

## Benchmarks y rendimiento

Metricas de prueba reportadas por el autor, calculadas con seqeval sobre subtokens alineados excluyendo las posiciones -100:

| Metrica | Valor |
|---|---|
| Precision | 0,966024 |
| Recall | 0,968973 |
| F1 | 0,967496 |
| Accuracy | 0,993632 |

No se han publicado comparaciones con otros modelos ni resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Los datos corresponden unicamente al conjunto de prueba del corpus propio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; el backbone XLM-RoBERTa large en fp32 requiere aproximadamente 2,2 GB de VRAM, y en fp16 alrededor de 1,1 GB. Con cuantizacion de 8 bits o 4 bits del backbone puede bajar de 1 GB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para esta carga.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: scripts Python con PyTorch y PEFT (el autor proporciona `recargar_modelo.py`), ademas de integracion con la libreria transformers mediante `PeftModel`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles. Al tratarse de un encoder de 128 tokens, la latencia esperada es de milisegundos por fragmento en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos publicados por el autor. Como referencia cualitativa:

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| XLMR-Prostata-bs16-QLoRA | Adaptador LoRA sobre XLM-RoBERTa large para NER clinico en espanol | 128 tokens | No disponible | Hugging Face (0 descargas) |
| FacebookAI/xlm-roberta-large | Encoder multilingue base, sin ajuste de NER clinico | 512 tokens | MIT (segun el modelo base) | Hugging Face |
| Modelos NER clinicos en espanol tipo RoBERTa-biomedico o BETO | Encoders ajustados para NER biomedico | 512 tokens | Variable segun autor | Hugging Face |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- El modelo esta restringido al dominio de prostata y a 21 etiquetas BIO concretas; no generaliza a otras especialidades medicas.
- Longitud maxima de 128 tokens, muy inferior a los 512 tokens tipicos de XLM-RoBERTa; textos mas largos deben fragmentarse.
- Entrenado solo en espanol; no se garantiza rendimiento en otros idiomas.
- El corpus contiene al menos cuatro anotaciones defectuosas segun el propio autor, lo que puede introducir ruido en las predicciones.
- Riesgo de alucinacion de entidades en textos fuera de dominio o con terminologia clinica atipica; se recomienda validacion humana en entornos clinicos.
- No hay informacion sobre sesgos demograficos ni sobre el volumen y procedencia de los datos de entrenamiento.
- Repositorio con 0 descargas y 0 likes; no existe evidencia de uso en produccion ni de mantenimiento continuado.
- Al ser un adaptador PEFT, requiere cargar correctamente el modelo base FacebookAI/xlm-roberta-large y la configuracion LoRA; un uso incorrecto produce salidas sin sentido.

## Enlaces

- Hugging Face: https://huggingface.co/Alejo11931/XLMR-Prostata-bs16-QLoRA
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
