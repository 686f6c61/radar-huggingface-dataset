# GENTEL-Lab/EVA

## Resumen

EVA (Evolutionary Versatile Architect) es un modelo fundacional generativo para el modelado y diseno universal de ARN, desarrollado por GENTEL-Lab y publicado en *Nature Machine Intelligence* (2026). Se trata de un transformer decoder-only con mezcla de expertos (MoE) disenado especificamente para secuencias de ARN, entrenado sobre OpenRNA v1, un atlas curado de 114 millones de secuencias de ARN de longitud completa que abarca todos los dominios de la vida.

El modelo resuelve un problema concreto: la mayoria de los modelos genomicos existentes estan optimizados para ADN o proteinas, y no capturan la estructura, las clases funcionales ni la evolucion del ARN. EVA incorpora etiquetas de tipo de ARN y de linaje taxonomico como condicionamiento, lo que permite generacion controlada por clase funcional y por especie sin necesidad de fine-tuning.

La variante principal, EVA_1.4B_GLM, combina objetivos de modelado de lenguaje causal (CLM) y generalizado (GLM), con una ventana de contexto de 8.192 tokens. Se distribuye bajo licencia Apache-2.0 junto con variantes mas pequenas (21M, 145M, 437M) y un checkpoint adicional de 1.4B entrenado solo con CLM, lo que facilita su uso tanto en investigacion como en pipelines de diseno biologico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) |
| Parametros totales | 1.4B (variantes: 21M, 145M, 437M, 1.4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas y documentacion); el dominio real es secuencia biologica (ARN) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repo PyTorch, 7,5 GB) |

## Arquitectura y entrenamiento

EVA es un transformer decoder-only con capas de mezcla de expertos (MoE). Se entrena con dos objetivos complementarios: modelado de lenguaje causal (CLM) para generacion autorregresiva y modelado de lenguaje generalizado (GLM) para infilling enmascarado. El condicionamiento se realiza mediante etiquetas de tipo de ARN (11 clases: mRNA, lncRNA, circRNA, tRNA, rRNA, miRNA, piRNA, sRNA, snRNA, snoRNA y ARN viral) y etiquetas de linaje taxonomico, lo que permite controlar la generacion por clase funcional y por especie.

El corpus de entrenamiento es OpenRNA v1, con 114 millones de secuencias de ARN de longitud completa. La model card cita como fuentes principales RNAcentral (edicion 2026), Rfam 14 y el pipeline de deduplicacion MMseqs2. No se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona pipelines de pretraining, midtraining y evaluacion, asi como analisis de interpretabilidad mediante autoencoders dispersos (SAE).

## Capacidades

- Prediccion zero-shot de fitness: estima el efecto de mutaciones en ARN, regiones genicas de ADN y proteinas mediante verosimilitud evolutiva, sin fine-tuning.
- Generacion controlada de ARN: generacion de novo y rediseno de regiones dirigidas en 11 clases de ARN sin fine-tuning.
- Diseno de vacunas: optimizacion de codones dependiente de especie para vacunas de mRNA y circRNA, y rediseno de IRES mediante infilling enmascarado con GLM.
- Ingenieria funcional de ARN: base para fine-tuning en optimizacion de aptameros de ARN y generacion de ARN guia de CRISPR (omegaRNA).
- Modos de inferencia: scoring, design, extend, infill y evolve, accesibles via CLI, repositorio y servidor web.
- Capacidades de infilling: el objetivo GLM permite rellenar regiones enmascaradas, util para rediseno localizado.
- Modelado de contexto largo: ventana de 8.192 tokens, adecuada para transcritos completos.
- Multilingue: no aplica en el sentido convencional; el modelo opera sobre alfabeto de nucleotidos y etiquetas en ingles.

## Casos de uso

- Prediccion de efectos de mutaciones: usar el modo scoring para priorizar variantes en regiones no codificantes o en ARN regulatorios, aprovechando la verosimilitud evolutiva sin necesidad de datos etiquetados.
- Optimizacion de codones para vacunas de mRNA: condicionar la generacion por especie y tipo de ARN para producir secuencias con uso de codones adaptado al hospedador, manteniendo la proteina codificada.
- Rediseno de IRES: emplear infilling GLM para sustituir regiones de IRES preservando el resto del transcrito, util en construcciones de expresion genica.
- Generacion de novo de ARN no codificante: sintetizar candidatos de lncRNA o miRNA condicionados por linaje taxonomico para exploracion funcional.
- Diseno de ARN guia para CRISPR: fine-tuning sobre el checkpoint base para generar guias (omegaRNA) con propiedades deseadas.
- Optimizacion de aptameros: ajuste fino sobre EVA para mejorar afinidad y estabilidad de aptameros de ARN en sensores o terapeuticas.
- Analisis de interpretabilidad: usar los notebooks de SAE para identificar caracteristicas latentes asociadas a motivos estructurales o familias de ARN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint de 1.4B en precision completa requiere del orden de 5-6 GB solo para pesos, mas overhead de activaciones y KV cache; el repo ocupa 7,5 GB.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una GPU con 16-24 GB (RTX 4090, A10, L4) deberia ser suficiente para 1.4B en FP16/BF16 con contexto moderado.
- Cabe en GPU de consumo: previsiblemente si para la variante 1.4B en GPUs de 16 GB o mas; las variantes 21M, 145M y 437M caben en GPUs de gama media.
- Opciones de despliegue: inferencia local via repositorio GitHub (scripts y Docker), CLI documentada, y servidor web Tamarind Bio para ejecucion en la nube sin GPU local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos fundacionales de ARN) con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos: el modelo hereda los sesgos de composicion de OpenRNA v1 (sobrerrepresentacion de secuencias bien estudiadas y de organismos modelo), lo que puede infrarepresentar linajes poco secuenciados.
- Alucinacion: como modelo generativo, puede producir secuencias plausibles pero no funcionales; toda secuencia disenada requiere validacion experimental.
- Contexto e idioma: ventana de 8.192 tokens, insuficiente para algunos transcritos muy largos; las etiquetas y documentacion estan en ingles.
- Licencia: Apache-2.0 permite uso comercial, pero deben respetarse las licencias de las fuentes de datos originales (RNAcentral, Rfam) citadas en la model card.
- Caveat de produccion: no se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real en tareas concretas debe validarse antes de integrar el modelo en pipelines criticos.
- Formato de pesos y cuantizaciones no documentados: puede requerir conversion manual para usar con vLLM, llama.cpp u otros motores.

## Enlaces

- Hugging Face: https://huggingface.co/GENTEL-Lab/EVA
- Dataset OpenRNA v1: https://huggingface.co/datasets/GENTEL-Lab/OpenRNA-v1-114M
- Paper Nature Machine Intelligence: https://www.nature.com/articles/s42256-026-01321-w
- Preprint bioRxiv: https://www.biorxiv.org/content/10.64898/2026.03.17.712398v1
- Web del proyecto: https://evabio.net/
- GitHub: https://github.com/GENTEL-lab/EVA
- Servidor web Tamarind Bio: https://app.tamarind.bio/tools/eva
- Codigo de entrenamiento: https://github.com/GENTEL-lab/EVA/tree/main/training
- Codigo de fine-tuning: https://github.com/GENTEL-lab/EVA/tree/main/training/finetune
- Notebooks de interpretabilidad: https://github.com/GENTEL-lab/EVA/tree/main/examples/notebooks/interpretability_analysis
- Herramientas de inferencia y diseno: https://github.com/GENTEL-lab/EVA/tree/main/tools
- Guia de instalacion: https://github.com/GENTEL-lab/EVA/blob/main/docs/INSTALLATION.md
- Guia de uso: https://github.com/GENTEL-lab/EVA/blob/main/docs/USAGE.md
