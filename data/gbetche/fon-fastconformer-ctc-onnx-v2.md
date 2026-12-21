# gbetche/fon-fastconformer-ctc-onnx-v2

## Resumen

`gbetche/fon-fastconformer-ctc-onnx-v2` es un modelo de reconocimiento automático del habla (ASR) para el idioma fon (fongbe), hablado principalmente en Benín y zonas de Nigeria y Togo. Lo publica el usuario gbetche a partir de `nvidia/stt_en_fastconformer_ctc_large`, un modelo FastConformer CTC en inglés de NVIDIA, adaptado al fon mediante fine-tuning con el dataset `JaimeMaLangue/JML-Hackathon-fon-asr-data`.

Se distribuye en formato ONNX cuantizado a INT8, lo que reduce el tamaño del repositorio a aproximadamente 0,1 GB y permite inferencia en CPU con requisitos de memoria muy bajos. Su relevancia radica en cubrir una lengua de bajos recursos con un modelo exportado y ligero, orientado a despliegues en entornos con hardware limitado.

La licencia es CC-BY-4.0 y el acceso está restringido (gated) en Hugging Face: es necesario aceptar las condiciones del repositorio antes de descargarlo. El modelo declara métricas de WER 21,31 y CER 9,87 sobre el conjunto de evaluación del hackathon, medidas en CPU con cuantización INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer CTC (familia NeMo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | INT8 (exportación ONNX) |
| Idiomas soportados | fon (fongbe) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo deriva de `nvidia/stt_en_fastconformer_ctc_large`, un encoder FastConformer con cabeza CTC entrenado originalmente para inglés por NVIDIA dentro del ecosistema NeMo. FastConformer es una variante del Conformer con atención de submuestreo que reduce la longitud de la secuencia antes de las capas de atención, lo que disminuye el coste computacional en tareas de audio.

El ajuste se realizó sobre el dataset `JaimeMaLangue/JML-Hackathon-fon-asr-data`, orientado al reconocimiento de voz en fon. No se dispone de información sobre el número de horas de audio, la composición exacta del corpus, el esquema de aumento de datos ni si se aplicaron técnicas de regularización específicas. La exportación final a ONNX con cuantización INT8 indica un objetivo claro de despliegue en CPU y en entornos de recursos restringidos.

## Capacidades

- Reconocimiento automático del habla en fon (fongbe) a partir de audio.
- Salida CTC (transcripción directa sin decoder autoregresivo).
- Inferencia en CPU gracias a la exportación ONNX cuantizada a INT8.
- Integración con el ecosistema NeMo y con runtimes ONNX (ONNX Runtime).
- No se declara soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento.
- Capacidad multilingüe limitada al fon; no se declaran otros idiomas.

## Casos de uso

- Transcripción de audio en fon para archivado y documentación lingüística: el modelo permite convertir grabaciones de campo en texto con un pipeline ONNX ligero, adecuado para investigadores que trabajan con lenguas de bajos recursos.
- Subtitulado y accesibilidad en contenido audiovisual en fon: se puede integrar en una cadena de procesamiento de vídeo para generar transcripciones automáticas en entornos sin GPU.
- Atención ciudadana y servicios públicos en Benín: despliegue en servidores modestos para transcribir consultas o mensajes de voz en fon y derivarlos a un sistema de gestión.
- Evaluación de calidad de datos ASR: sirve como línea base para comparar nuevos corpus o modelos en fon usando las métricas WER y CER declaradas.
- Prototipado en el hackathon JML: el modelo está pensado para flujos de trabajo de hackathon con recursos limitados, donde la inferencia en CPU y el tamaño reducido (0,1 GB) facilitan la iteración.
- Integración en aplicaciones móviles o embebidas: el formato ONNX INT8 permite ejecutar la inferencia en dispositivos con poca memoria, siempre que el runtime ONNX esté disponible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Entorno | Dataset |
|---|---|---|---|
| WER | 21,31 | INT8 CPU | JML-Hackathon-fon-asr-data |
| CER | 9,87 | INT8 CPU | JML-Hackathon-fon-asr-data |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está exportado en ONNX INT8 y el repositorio ocupa aproximadamente 0,1 GB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican; el modelo está orientado a inferencia en CPU.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño del repositorio, aunque no se declaran requisitos concretos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración con NeMo para la versión original, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base `nvidia/stt_en_fastconformer_ctc_large` es un ASR en inglés de la misma familia, pero no es directamente comparable en idioma ni en formato de despliegue.

| Modelo | Idioma | Arquitectura | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| gbetche/fon-fastconformer-ctc-onnx-v2 | fon | FastConformer CTC | ONNX INT8 | CC-BY-4.0 | no disponible |
| nvidia/stt_en_fastconformer_ctc_large | inglés | FastConformer CTC | NeMo | no disponible | no disponible |

## Limitaciones y advertencias

- El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de la descarga.
- Las métricas declaradas (WER 21,31 y CER 9,87) no están verificadas y proceden únicamente del model-index del autor.
- No se documenta el tamaño del conjunto de evaluación ni el número de horas de entrenamiento, lo que dificulta valorar la robustez del modelo.
- El modelo está especializado exclusivamente en fon; no se declara soporte para otros idiomas ni para mezcla de idiomas.
- Al ser un modelo CTC sin decoder de lenguaje, es probable que presente errores en palabras poco frecuentes o en audio con ruido, aunque no se dispone de datos concretos.
- No se especifican sesgos conocidos ni limitaciones de dominio (acentos, dialectos, calidad de micrófono).
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base de NVIDIA y del dataset de entrenamiento.
- No se declaran requisitos de normalización de audio ni de sample rate; es necesario consultar la model card para el preprocesado correcto.

## Enlaces

- Hugging Face: https://huggingface.co/gbetche/fon-fastconformer-ctc-onnx-v2
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_ctc_large
- Dataset: https://huggingface.co/datasets/JaimeMaLangue/JML-Hackathon-fon-asr-data
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
