# Bornelov-lab/ARCTIC-344M-noSS

## Resumen

ARCTIC-344M-noSS es un modelo de lenguaje de codones para secuencias codificantes (CDS) eucariotas, desarrollado por el grupo Bornelov-lab. Se trata de un encoder basado en la arquitectura ModernBERT con 344 millones de parametros, preentrenado mediante prediccion enmascarada de codones sobre aproximadamente 34 millones de CDS de RefSeq. Su proposito es modelar el uso de codones en genomas eucariotas, una senal biologica relevante en la regulacion de la traduccion, el plegamiento de proteinas y la optimizacion de secuencias para expresion heterologa.

La variante "noSS" se diferencia del modelo ARCTIC-344M original en que opera sin tokens de sitio de splicing (SSS), por lo que esta disenada para CDS que no incluyen anotaciones de sitios de empalme. El modelo trabaja directamente sobre una tokenizacion a nivel de codon (64 codones mas tokens especiales), lo que lo aleja de los tokenizadores subword habituales en modelos de lenguaje naturales y lo especializa para datos genomicos.

Es relevante ahora porque los modelos de lenguaje genomicos estan emergiendo como herramientas para anotacion funcional, diseno de secuencias y analisis de sesgos de codones, y ARCTIC ofrece una alternativa ligera (344M) y con licencia permisiva (Apache-2.0) frente a modelos genomicos de mayor tamano. Su ventana de 2.046 codones cubre la mayoria de CDS eucariotas completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (28 capas, hidden size 1.024, 16 cabezas de atencion) |
| Parametros totales | 344.325.189 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 2.046 codones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ARCTIC-344M-noSS emplea un encoder ModernBERT de 28 capas, con tamano oculto de 1.024 y 16 cabezas de atencion, adaptado a una tokenizacion a nivel de codon. El vocabulario consta de los 64 codones del codigo genetico mas los tokens especiales `[PAD]`, `[UNK]`, `[CLS]`, `[SEP]` y `[MASK]`. El preentrenamiento se realizo mediante prediccion enmascarada de codones (masked codon prediction) sobre aproximadamente 34 millones de CDS de RefSeq, un objetivo auto-supervisado analogo al masked language modeling pero operando sobre unidades biologicas discretas.

La eleccion de ModernBERT como base aporta atencion eficiente y soporte para secuencias largas, lo que permite procesar CDS de hasta 2.046 codones en una sola pasada. La variante "noSS" elimina los tokens de sitio de splicing, de modo que el modelo se centra exclusivamente en la secuencia codificante. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento totales, la composicion taxonomica detallada del dataset ni sobre etapas de ajuste fino con RLHF o DPO, que en este dominio no resultan habituales. El autor indica que hay un paper en preparacion.

## Capacidades

- Generacion de embeddings por secuencia CDS: produce un vector unico por secuencia, util para tareas de representacion y similitud.
- Prediccion enmascarada de codones: permite inferir codones enmascarados en una CDS, lo que refleja el uso de codones aprendido.
- Probing de propiedades biologicas: los notebooks del repositorio muestran ejemplos de probing sobre las representaciones internas.
- Analisis de uso de codones en eucariotas: el modelo esta especializado en CDS eucariotas.
- Procesamiento de secuencias de hasta 2.046 codones.
- Inferencia en GPU o CPU mediante la utilidad `load_model_and_tokenizer`.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues linguisticas.

## Casos de uso

- Analisis de sesgo de codones: calcular embeddings de CDS de un genoma y agrupar secuencias por patrones de uso de codones para estudiar presion selectiva y adaptacion traduccional.
- Optimizacion de secuencias para expresion heterologa: evaluar candidatos de CDS con el modelo para identificar variantes con patrones de codones mas proximos a los observados en genes altamente expresados.
- Anotacion funcional de CDS: usar los embeddings como caracteristicas en clasificadores downstream (por ejemplo, prediccion de localizacion subcelular o de familias de proteinas) mediante probing.
- Deteccion de CDS anomalos: comparar la verosimilitud de codones enmascarados de una secuencia frente a la distribucion esperada para detectar posibles errores de anotacion o marcos de lectura incorrectos.
- Estudio de splicing y comparacion con la variante con SS: al carecer de tokens de sitio de splicing, este modelo sirve como control frente a ARCTIC-344M para aislar el efecto de las senales de empalme en las representaciones.
- Filtrado de secuencias en pipelines genomicos: generar embeddings de grandes lotes de CDS de RefSeq y usarlos para deduplicacion, clustering o seleccion de conjuntos de entrenamiento en modelos genomicos mayores.
- Investigacion en modelos de lenguaje biologicos: servir como base ligera para experimentos de interpretabilidad sobre representaciones de codones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que hay un paper en preparacion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 1,4 GB de pesos mas overhead de activaciones; en fp16/bf16 aproximadamente 0,7 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para lotes pequenos; A100, H100 o RTX 4090 sobredimensionadas para este tamano y utiles solo para procesar lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; tambien puede ejecutarse en CPU.
- Opciones de despliegue: el repositorio oficial proporciona utilidades propias (`load_model_and_tokenizer`, `inference/embed.py`); al ser un modelo safetensors compatible con transformers, puede cargarse con la libreria estandar. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARCTIC-344M-noSS | 344M | 2.046 codones | Encoder ModernBERT, codon-level | Apache-2.0 | Hugging Face |
| ARCTIC-344M | 344M | no disponible | Encoder ModernBERT con tokens de sitio de splicing | Apache-2.0 | Hugging Face |
| Modelos genomicos tipo Nucleotide Transformer | cientos de millones a miles de millones | variable | Encoder sobre k-mers | variable | Hugging Face |

La comparacion con otros modelos genomicos publicos no puede completarse con datos verificados en la informacion disponible; se indica como no disponible.

## Limitaciones y advertencias

- Modelo especializado en biologia: no es un modelo de lenguaje natural y no debe usarse para tareas de texto, codigo o conversacion.
- Entrenado solo sobre CDS eucariotas de RefSeq: su comportamiento fuera de esa distribucion (procariotas, secuencias no codificantes, genomas no representados en RefSeq) no esta caracterizado.
- La variante "noSS" no modela sitios de splicing; para CDS con tokens SSS debe usarse ARCTIC-344M.
- Ventana limitada a 2.046 codones: CDS mas largas requieren truncamiento o segmentacion.
- No hay benchmarks publicados ni paper revisado por pares; el rendimiento debe validarse de forma independiente antes de usarlo en produccion.
- Riesgo de sesgo derivado de la composicion del dataset RefSeq, que sobrerrepresenta ciertos organismos modelo.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluacion publicada desaconseja su uso en decisiones clinicas o biotecnologicas sin validacion adicional.
- No se documentan cuantizaciones oficiales ni soporte en frameworks de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bornelov-lab/ARCTIC-344M-noSS
- Variante con sitios de splicing: https://huggingface.co/Bornelov-lab/ARCTIC-344M
- Repositorio de codigo y notebooks: https://github.com/Bornelov-lab/ARCTIC
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
