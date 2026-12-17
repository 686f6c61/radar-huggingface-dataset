# melser/es-en-translate-small-es-en-v67

## Resumen

melser/es-en-translate-small-es-en-v67 es un modelo de traduccion automatica espanol-ingles basado en la arquitectura Marian (encoder-decoder transformer) y afinado a partir de Helsinki-NLP/opus-mt-es-en. Lo desarrolla el usuario melser y pertenece a la familia es-en-translate, en su version v67, orientada a un equilibrio entre calidad y velocidad para inferencia en CPU en entornos de produccion. Con 77,9 millones de parametros, es un modelo pequeno que prioriza el rendimiento en hardware modesto frente a la capacidad de un modelo grande.

El modelo se entrena con datos de tipo lengthmix (100.000 pares: 80.000 originales y 20.000 concatenados) y se selecciona mediante una continuacion de 1000 pasos promediada al 50% con el checkpoint original (model soup) para evitar la regresion en OPUS que producia la continuacion en bruto. Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) para traduccion es-en en produccion, con exportacion a CTranslate2 int8 y metricas publicadas de velocidad y BLEU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 77.484.009 (77,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la evaluacion usa max_len=256) |
| Tipos de cuantizacion | int8 (exportacion CTranslate2) |
| Idiomas soportados | espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); exportacion CTranslate2 int8 en `ctranslate2/small-es-en-int8` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica, heredada de Helsinki-NLP/opus-mt-es-en. Se trata de un modelo denso de 77,9 millones de parametros, sin componentes MoE ni mecanismos de atencion lineal.

El entrenamiento parte del modelo base opus-mt-es-en y se afina con lengthmix escalado a 100.000 pares (80.000 originales mas 20.000 concatenados). El checkpoint v67 se obtiene mediante una continuacion de 1000 pasos sobre lengthmix100k, promediada al 50% con el checkpoint original de lengthmix (model soup), porque la continuacion en bruto mejoraba WMT pero degradaba OPUS. No se documenta en la informacion disponible el uso de RLHF, DPO ni datos de composicion adicionales.

## Capacidades

- Traduccion automatica de espanol a ingles (direccion es→en).
- Generacion de texto secuencial mediante decodificacion con beam search (beam 2 recomendado).
- Procesamiento por lotes (batch) para traducir multiples frases en paralelo.
- Exportacion a CTranslate2 int8 para inferencia optimizada en CPU y GPU.
- Compatibilidad con la libreria transformers (MarianMTModel, MarianTokenizer).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI/CD: el modelo puede traducir cadenas y ficheros de documentacion es→en en lotes, integrandose en procesos automatizados gracias a su bajo consumo de recursos y su exportacion int8.
- Atencion al cliente multilingue: permite traducir mensajes de usuarios en espanol a ingles antes de pasarlos a un sistema downstream, con un rendimiento de 15,72 frases/s en CPU Xeon y 86,67 frases/s en Tesla T4.
- Localizacion de contenido web: traduccion de articulos, fichas de producto o paginas estaticas en lotes de cientos de frases, donde el BLEU de 38,08 en WMT24++ es-MX resulta adecuado para contenido no critico.
- Subtitulado y transcripcion: traduccion de transcripciones o subtitulos en espanol a ingles con max_len de 256 tokens, aprovechando el procesamiento por lotes.
- Preprocesado para modelos mayores: uso como traductor rapido en CPU para normalizar entradas en espanol antes de alimentar un LLM o un sistema de recuperacion en ingles.
- Traduccion en dispositivos con recursos limitados: despliegue en servidores sin GPU mediante CTranslate2 int8, con 15,72 frases/s por CPU, para aplicaciones de bajo volumen.
- Evaluacion comparativa de sistemas de traduccion: uso como linea base ligera y de licencia permisiva en experimentos de investigacion sobre traduccion es-en.

## Benchmarks y rendimiento

Metricas publicadas por el autor con la exportacion CTranslate2 int8 y beam 2 (es→en):

| Benchmark | Frases | BLEU |
|---|---|---|
| WMT24++ es-MX (max_len=256) | 959 | 38,08 |
| FLORES-200 devtest | 1012 | 27,77 |
| OPUS test | 300 | 41,72 |

Rendimiento medido (es→en):

| Hardware | Configuracion | Velocidad |
|---|---|---|
| Tesla T4 | CTranslate2 int8, batch 96 | 86,67 frases/s |
| CPU Xeon | batch 32, intra_threads 4 | 15,72 frases/s |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 77,9 M de parametros en fp32 el modelo ocupa aproximadamente 0,3 GB, y en int8 alrededor de 0,08 GB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: Tesla T4 (rendimiento medido de 86,67 frases/s con CTranslate2 int8 y batch 96); cualquier GPU con suficiente memoria para el modelo (RTX 4090, A100, H100) puede ejecutarlo sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, dado el tamano reducido del modelo.
- Opciones de despliegue: transformers (MarianMTModel), CTranslate2 (exportacion int8 incluida en el repositorio), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado). TGI y vLLM no estan documentados para este modelo.
- Latencia y throughput estimados: 86,67 frases/s en Tesla T4 (CTranslate2 int8, batch 96) y 15,72 frases/s en CPU Xeon (batch 32, intra_threads 4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| melser/es-en-translate-small-es-en-v67 | 77,9 M | no disponible (eval max_len=256) | BLEU 38,08 WMT24++ es-MX; 27,77 FLORES-200; 41,72 OPUS | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-es-en (modelo base) | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Otros modelos de la familia es-en-translate | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo base Helsinki-NLP/opus-mt-es-en es el punto de partida del afinado; no se dispone de metricas comparativas directas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con corpus OPUS, puede heredar los sesgos de dichos corpus.
- Riesgo de alucinacion: como modelo de traduccion, puede producir traducciones incorrectas o inventar contenido en frases ambiguas o fuera de dominio; el BLEU de 27,77 en FLORES-200 indica margen de mejora en dominios diversos.
- Limitaciones de contexto o idioma: solo soporta espanol e ingles; la longitud de contexto no esta documentada, aunque la evaluacion usa max_len=256, lo que sugiere limitaciones para textos muy largos.
- Restricciones de licencia: la licencia del modelo es Apache 2.0, pero el autor advierte de revisar las licencias de los corpus de entrenamiento OPUS subyacentes antes de redistribuir.
- Caveats para produccion: el autor recomienda beam 2 por defecto (beam 1 es mas rapido pero de menor calidad); la continuacion en bruto del entrenamiento mejoro WMT pero degradaba OPUS, por lo que se uso model soup; el modelo esta pensado para inferencia en CPU en produccion, no para tareas generativas generales.

## Enlaces

- Hugging Face: https://huggingface.co/melser/es-en-translate-small-es-en-v67
- Repositorio de scripts de entrenamiento y evaluacion: https://github.com/nglmercer/es-en-translate
- Notas de version y metricas completas: https://github.com/nglmercer/es-en-translate/blob/main/release/README.md
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
