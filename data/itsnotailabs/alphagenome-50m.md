# ItsnotAilabs/AlphaGenome-50M

## Resumen

AlphaGenome-50M es un modelo de embeddings de secuencias genomicas y prediccion del impacto de variantes, afinado a partir de `InstaDeepAI/nucleotide-transformer-v2-50m-multi-species`. Lo publica la organizacion ItsnotAilabs (la model card cita internamente MedinaMemorySystems) y esta orientado al analisis de variantes no codificantes y a la clasificacion de elementos regulatorios cis (cCREs). Con 64,5 millones de parametros reales segun los pesos en safetensors y una ventana de 1024 tokens, se posiciona como una alternativa ligera para tareas de genomica computacional donde no se necesita un modelo de gran escala.

El modelo hereda la arquitectura Nucleotide Transformer v2: transformer tipo RoFormer con 12 capas, 12 cabezas de atencion y dimension oculta de 512. La tokenizacion se realiza mediante 6-mers con un vocabulario BPE de nucleotidos, lo que reduce la longitud efectiva de secuencia procesada y condiciona tanto el rendimiento como las limitaciones en regiones repetitivas. Su pipeline declarado en Hugging Face es `feature-extraction`, aunque la model card tambien describe tareas de clasificacion (prediccion de efecto de variantes, clasificacion de elementos regulatorios).

Es relevante ahora porque cubre un nicho concreto: la extraccion de representaciones de ADN y la estimacion del impacto funcional de variantes en regiones no codificantes, un area donde los modelos de lenguaje genomicos estan ganando traccion frente a enfoques basados en anotaciones manuales. Su tamano reducido (repo de 0,4 GB) permite desplegarlo en CPU y en GPUs de consumo, lo que facilita su integracion en pipelines bioinformaticos existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoFormer (Nucleotide Transformer v2), 12 capas, 12 cabezas, hidden dim 512 |
| Parametros totales | 64.504.482 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (tokenizacion 6-mer) |
| Tipos de cuantizacion | FP32, FP16, INT8, GGUF/Q4_K_M (segun model card) |
| Idiomas soportados | en (la model card declara ingles; la entrada real es secuencia de ADN) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); la model card menciona exportacion a ONNX y GGUF |
| Modelo base | InstaDeepAI/nucleotide-transformer-v2-50m-multi-species |
| Tokenizacion | 6-mer con vocabulario BPE de nucleotidos |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo RoFormer con 12 capas, 12 cabezas de atencion y dimension oculta 512, derivado del Nucleotide Transformer v2 de InstaDeepAI. La entrada se tokeniza en 6-mers mediante un vocabulario BPE de nucleotidos, con una longitud maxima de 1024 tokens, lo que equivale a una ventana efectiva de aproximadamente 6144 bases si se cuenta cada 6-mer como una unidad. El modelo base fue preentrenado de forma multi-especie; el afinamiento posterior se orienta a prediccion de efecto de variantes y clasificacion de elementos regulatorios.

Los datasets citados en la model card son Ensembl, ClinVar y gnomAD. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos genomicos de este tipo). La model card menciona funcionalidades adicionales como puntuaciones de impacto de variante (AVI), resolucion de ontologia de tejidos (UBERON/CL), escaneo por mutagénesis de saturacion y extraccion de coordenadas GENCODE v46, aunque no se especifica como se implementan tecnicamente ni si forman parte del modelo o de un pipeline externo.

## Capacidades

- Extraccion de embeddings de secuencias de ADN para tareas downstream (feature extraction).
- Prediccion del impacto funcional de variantes geneticas, con enfasis en regiones no codificantes.
- Clasificacion de elementos regulatorios cis (cCREs).
- Analisis de efecto de variantes individuales en multiples ensayos: RNA-seq, DNASE y ChIP.
- Puntuaciones de impacto de variante (AVI) segun la model card.
- Resolucion de ontologia de tejidos (UBERON/CL) y escaneo por mutagénesis de saturacion, segun la model card.
- Extraccion de coordenadas GENCODE v46, segun la model card.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de representacion de secuencias, no un LLM instruido.
- Capacidades multilingues: no aplica; la entrada es secuencia de ADN (A, T, C, G).

## Casos de uso

- Priorizacion de variantes en estudios de asociacion: el modelo genera embeddings de secuencias portadoras y no portadoras de una variante para estimar su impacto funcional, util como filtro previo a la validacion experimental en cohortes genomicas.
- Anotacion de elementos regulatorios: clasificacion de candidatos cCREs (promotores, enhancers, silenciadores) a partir de secuencias, integrable en pipelines de anotacion de genomas.
- Analisis de variantes no codificantes en diagnostico genomico: como capa de priorizacion en paneles de variantes de significado incierto, siempre con validacion experimental y revision experta.
- Extraccion de features para modelos downstream: los embeddings de 1024 tokens sirven como entrada a clasificadores de expresion genica, prediccion de splicing o modelos de riesgo poligenico.
- Escaneo por mutagénesis de saturacion: evaluacion sistematica del efecto de sustituciones en una ventana regulatoria para identificar posiciones criticas.
- Analisis multi-ensayo de variantes: estimacion del efecto de una variante sobre senales de RNA-seq, DNASE y ChIP, util en estudios de regulacion genica.
- Procesamiento por lotes en infraestructura modesta: con ~200 MB en FP32 y latencias declaradas de 45 ms en CPU y 12 ms en GPU T4 por secuencia, es viable en servidores sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark / tarea | Metrica | Resultado |
|---|---|---|
| ClinVar Pathogenic (prediccion de efecto de variantes) | AUC | 0,87 |
| ENCODE cCREs (clasificacion de elementos regulatorios) | F1 | 0,82 |
| Variant Effect Prediction (correlacion de efecto) | Spearman | 0,71 |
| Empirical Genomic Variant Impact | AUC | 0,4810 |
| Sequence Processing Throughput | seq/s | 8,93 |

Rendimiento de inferencia declarado en la model card:

| Formato / precision | Memoria | Latencia CPU (por secuencia) | Latencia GPU T4 (por secuencia) |
|---|---|---|---|
| FP32 | ~200 MB | 45 ms | 12 ms |
| FP16 | ~100 MB | 30 ms | 6 ms |
| INT8 | ~50 MB | 20 ms | 4 ms |
| GGUF/Q4_K_M | ~30 MB | 15 ms | no disponible |

No se han publicado comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~200 MB en FP32, ~100 MB en FP16, ~50 MB en INT8 y ~30 MB en GGUF/Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; la model card reporta latencias en T4. Funciona en A100, H100, RTX 4090 y GPUs de gama baja.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), exportacion a ONNX y GGUF segun la model card; no se documenta soporte explicito de vLLM, TGI u Ollama.
- Latencia y throughput: 45 ms/seq en CPU y 12 ms/seq en T4 en FP32; 8,93 seq/s de throughput declarado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaGenome-50M | 64,5 M | 1024 tokens (6-mer) | Embeddings de ADN y efecto de variantes | Apache 2.0 | Hugging Face |
| InstaDeepAI/nucleotide-transformer-v2-50m-multi-species | ~50 M | 1000 tokens (6-mer) | Embeddings de ADN multi-especie | no disponible en la informacion proporcionada | Hugging Face |
| Modelos genomicos de mayor escala (p. ej. variantes de Nucleotide Transformer de 500M o 2,5B) | 500 M - 2,5 B | 1000 tokens (6-mer) | Embeddings y prediccion genomica | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Predicciones limitadas al contexto del genoma de referencia humano GRCh38; no se garantiza su validez en otras especies o ensamblajes.
- Rendimiento degradado en regiones altamente repetitivas debido a la tokenizacion 6-mer.
- Ventana de contexto de 1024 tokens (aprox. 6 kb), insuficiente para analizar variantes estructurales o regiones largas.
- El AUC de 0,4810 en Empirical Genomic Variant Impact es practicamente equivalente a azar; conviene interpretar con cautela los resultados mas favorables de ClinVar y ENCODE.
- Los benchmarks estan declarados por el autor y no verificados de forma independiente.
- Riesgo de alucinacion: al ser un modelo de representacion, no genera texto, pero sus predicciones de impacto pueden ser erroneas y no deben usarse para decisiones clinicas.
- Aviso de bioseguridad explicito: uso exclusivamente de investigacion; no debe guiar diagnosticos humanos sin validacion experimental y revision experta.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de bioseguridad limita el uso clinico directo.
- Idiomas: la model card declara solo ingles, aunque la entrada real es secuencia de ADN; no hay soporte de texto natural.
- No es un LLM: no soporta instrucciones, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/ItsnotAilabs/AlphaGenome-50M
- Modelo base: https://huggingface.co/InstaDeepAI/nucleotide-transformer-v2-50m-multi-species
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
