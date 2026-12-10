# davidmelash/wechsel_base_v7_2026-10-09_r5_s43

## Resumen
wechsel_base_v7_2026-10-09_r5_s43 es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de datos personales (PII) en resoluciones judiciales ucranianas y otros textos legales. Lo desarrolla el usuario davidmelash y deriva de un fine-tuning de benjamin/roberta-base-wechsel-ukrainian, un RoBERTa-base adaptado al ucraniano mediante la tecnica WECHSEL. Su proposito es facilitar la anonimizacion o pseudonimizacion de documentos judiciales antes de su publicacion, etiquetando nombres, direcciones, identificadores y otra informacion identificativa segun las cuatro categorias que emplean los tribunales ucranianos.

El modelo cuenta con 124.061.961 parametros y una ventana de contexto de 512 tokens (aproximadamente 1.500-2.000 caracteres de ucraniano), por lo que los documentos largos deben procesarse mediante ventanas solapadas. Se entreno exclusivamente con datos sinteticos: 16.067 resoluciones publicadas cuyos marcadores de posicion se rellenaron con valores ficticios, evitando asi el uso de datos personales reales durante el entrenamiento.

Es relevante porque ofrece un rendimiento alto (macro F1 de 0,956 en modo relajado) con un coste computacional minimo: funciona en CPU sin GPU y se distribuye con licencia MIT. Esta pensado para pipelines de desidentificacion en el ambito legal ucraniano, un nicho con pocas herramientas especificas y con requisitos estrictos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) |
| Parametros totales | 124.061.961 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un RoBERTa-base (transformer encoder de 12 capas, 124M de parametros) inicializado desde benjamin/roberta-base-wechsel-ukrainian, un checkpoint adaptado al ucraniano mediante WECHSEL, una tecnica de transferencia de vocabulario y embeddings entre idiomas. Sobre esa base se realizo un fine-tuning para token classification con esquema BIO y cuatro etiquetas: ОСОБА (persona), АДРЕСА (direccion), НОМЕР (numero identificador) e ІНФОРМАЦІЯ (otra informacion identificativa).

El entrenamiento utilizo 16.067 resoluciones judiciales publicadas del dataset lang-uk/court-decisions-uk, cuyos marcadores de anonimizacion originales se rellenaron con valores sinteticos para generar ejemplos etiquetados sin exponer datos personales reales. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo discriminativo de etiquetado). La innovacion principal es el uso de datos sinteticos derivados de documentos reales ya anonimizados, lo que permite entrenar un detector de PII sin riesgo de fuga de datos.

## Capacidades
- Deteccion de entidades nombradas de tipo PII en textos legales ucranianos con cuatro categorias: personas, direcciones, numeros identificadores e informacion adicional.
- Etiquetado de nombres de personas en cualquier forma y caso gramatical (nombre completo, iniciales, orden invertido).
- Deteccion de identificadores: numero de contribuyente (РНОКПП/ІПН), pasaporte, telefono, IBAN, tarjeta bancaria, matricula de vehiculo, VIN, numero de unidad militar y numero de procedimiento de ejecucion.
- Deteccion de fechas de nacimiento y defuncion, correos electronicos, URL, alias de redes sociales y nombres de unidades militares.
- Soporte de textos largos mediante ventanas solapadas (el pipeline estandar no cubre documentos de mas de 512 tokens).
- Ejecucion en CPU sin GPU, adecuada para entornos con recursos limitados.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo discriminativo de etiquetado, no generativo.
- Capacidad multilingue limitada al ucraniano.

## Casos de uso
- Anonimizacion de resoluciones judiciales antes de su publicacion: el modelo detecta nombres, direcciones e identificadores para sustituirlos por marcadores, cumpliendo las convenciones del registro judicial ucraniano.
- Pseudonimizacion en pipelines de datos abiertos: integrado en un proceso ETL que procesa lotes de documentos, permite reemplazar datos personales por valores sinteticos consistentes antes de liberar el corpus.
- Cumplimiento normativo en despachos y administraciones: automatiza la revision de documentos antes de compartirlos con terceros o archivarlos, reduciendo el riesgo de exposicion de PII.
- Preprocesamiento para entrenamiento de modelos legales: limpia corpus de resoluciones para que otros modelos (por ejemplo, de resumen o clasificacion) se entrenen sin datos personales.
- Revision humana asistida: genera candidatos de entidades que un revisor valida, acelerando el trabajo de desidentificacion manual en grandes volumenes documentales.
- Investigacion en privacidad y NLP legal: sirve como linea base reproducible (licencia MIT, codigo y generador de datos publicos) para comparar tecnicas de deteccion de PII en ucraniano.
- Procesamiento en entornos con recursos limitados: al funcionar en CPU (unas 100 s para 240 resoluciones de 1,4M de caracteres con PyTorch en un portatil), es viable en servidores sin GPU o en despliegues locales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el conjunto de test de pseudonimizacion de resoluciones judiciales ucranianas (240 documentos):

| Metrica | Valor |
|---|---|
| Macro F1 (relajado, IoU >= 0,5) | 0,956 |
| Macro precision (relajado) | 0,9751 |
| Macro recall (relajado) | 0,939 |
| Macro F1 (estricto, limites exactos) | 0,9018 |
| F1 ОСОБА (relajado) | 0,9975 |
| F1 АДРЕСА (relajado) | 0,9676 |
| F1 НОМЕР (relajado) | 0,9798 |
| F1 ІНФОРМАЦІЯ (relajado) | 0,879 |

El autor indica ademas que solo 11 de las 864 personas del conjunto de test conservan alguna mencion de su nombre sin enmascarar.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 124M de parametros; en la practica puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera el procesamiento por lotes, pero no es necesaria.
- Cabe en cualquier GPU consumer e incluso en CPU de portatil: 240 resoluciones (1,4M de caracteres) tardan unos 100 s con PyTorch en CPU.
- Opciones de despliegue: pipeline de transformers (token-classification), exportacion a ONNX, y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor). vLLM y TGI estan orientados a modelos generativos y no son el entorno natural para este modelo.
- Latencia y throughput: no se publican cifras detalladas mas alla del tiempo de CPU mencionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wechsel_base_v7_2026-10-09_r5_s43 | 124M | 512 tokens | NER de PII en ucraniano | MIT | Hugging Face |
| ukrainian-pii-ner-roberta-base (mismo autor) | 124M (RoBERTa-base) | 512 tokens | NER de PII en ucraniano | MIT (segun model card del autor) | Hugging Face; recomendado por el autor |
| wechsel_base_v7_2026-10-09_r5 (mismo autor, otra semilla) | 124M | 512 tokens | NER de PII en ucraniano | MIT | Hugging Face; diferencia de hasta 0,011 macro F1 respecto a este |
| benjamin/roberta-base-wechsel-ukrainian (modelo base) | 124M | 512 tokens | Modelo de lenguaje enmascarado en ucraniano | no disponible en la informacion | Hugging Face |

No se dispone de comparaciones con modelos de PII multilingues de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Ventana de contexto de 512 tokens: los documentos largos requieren division en ventanas solapadas y fusion de resultados; el pipeline estandar de transformers no cubre textos largos.
- Rendimiento mas bajo en la categoria ІНФОРМАЦІЯ (F1 0,879), la mas heterogenea y con mayor riesgo de falsos negativos.
- Entrenado exclusivamente con datos sinteticos: puede no generalizar a dominios legales distintos de las resoluciones judiciales ucranianas ni a registros linguisticos no representados.
- Solo ucraniano: no soporta otros idiomas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la deteccion de entidades.
- Sesgos potenciales derivados de la distribucion del corpus de resoluciones judiciales de origen (tipos de casos, regiones, formatos).
- Resultados de benchmarks declarados por el autor y no verificados de forma independiente.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de origen.
- El propio autor recomienda ukrainian-pii-ner-roberta-base como modelo principal; este checkpoint es una variante de semilla con rendimiento dentro del ruido del conjunto de test.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/davidmelash/wechsel_base_v7_2026-10-09_r5_s43
- Variante recomendada por el autor: https://huggingface.co/davidmelash/ukrainian-pii-ner-roberta-base
- Variante con otra semilla: https://huggingface.co/davidmelash/wechsel_base_v7_2026-10-09_r5
- Modelo base: https://huggingface.co/benjamin/roberta-base-wechsel-ukrainian
- Repositorio de codigo, generador de datos y evaluacion: https://github.com/EnderLancer/anonimimizer
- Dataset de origen: https://huggingface.co/datasets/lang-uk/court-decisions-uk
