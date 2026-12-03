# billygeekourson/linne-50m

## Resumen

Linné 50M es un modelo de lenguaje decoder-only de 51,4 millones de parámetros entrenado desde cero por el desarrollador independiente billygeekourson sobre códigos de barras de ADN, concretamente un fragmento del gen mitocondrial COI. El modelo lee ADN base a base y predice la siguiente base, sin haber recibido ninguna regla biológica explícita: no conoce el concepto de gen, codón ni proteína, ni sabe que existen insectos o vertebrados. La arquitectura es idéntica a la de Llama, por lo que se carga como un `LlamaForCausalLM` estándar, con 16 capas, anchura 512, 8 cabezas y un contexto de 1.024 bases.

Su relevancia reside en que demuestra que un transformer pequeño entrenado de forma puramente auto-supervisada sobre secuencias genéticas aprende estructura biológica emergente: el 94,2 % de sus generaciones libres mantienen un marco de lectura abierto sin codón de parada, y ajusta la frecuencia de los codones `AGA`/`AGG` según el linaje del que procede la secuencia. El vocabulario es de solo 24 tokens (los 15 códigos IUPAC de nucleótidos más tokens especiales y reservados), sin BPE ni segmentación por codones.

El modelo se distribuye con licencia MIT, está orientado a investigación y análisis de secuencias, y se acompaña de un modelo hermano (`linne-b-50m`) especializado en clasificación taxonómica. Su entrenamiento completo se realizó en una única RTX 3090 en 4 horas y 14 minutos, lo que lo convierte en un caso de estudio reproducible de entrenamiento eficiente desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), pre-norm, RMSNorm, RoPE, SwiGLU, tied embeddings |
| Parametros totales | 51.397.120 (sin contar embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 bases |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF no documentada) |
| Idiomas soportados | en, fr (metadatos); el dominio real es secuencia de ADN |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas, anchura 512, 8 cabezas de atención y MLP SwiGLU de dimensión 1.408, con pre-norm, RMSNorm, RoPE y embeddings atados. La arquitectura replica exactamente la de Llama, y el script de conversión verifica que la diferencia máxima de logits respecto a la implementación original se mantiene por debajo de 1e-4. El vocabulario consta de 24 tokens: los 15 códigos IUPAC de nucleótidos, `<pad>`, `<bos>`, `<eos>` y 6 tokens reservados. No hay BPE ni tokenización por codones, decisión deliberada para no revelar al modelo el marco de lectura.

Los datos provienen de GenBank (Metazoa, gen COI, secuencias de 400 a 2.000 bases publicadas antes del 2018-12-01), con 3.117.091 registros brutos que tras deduplicación exacta quedan en 1.922.376 secuencias únicas (61,7 %), cubriendo 600.587 especies y 1.149 G bases de entrenamiento. El split es por especie, nunca por secuencia, con 17.576 especies retenidas como conjunto de validación. El entrenamiento se realizó en una RTX 3090 limitada a 280 W durante 4 h 14 min, 34.000 pasos, 1,67 G tokens (unas 1,45 épocas), en bf16 con AdamW (β = 0,9/0,95, weight decay 0,1), learning rate 6e-4 con schedule coseno hasta 6e-5 y 1.000 pasos de warmup, 49.152 tokens por paso, throughput de 115 k tokens/s y MFU del 74,9 %.

## Capacidades

- Generación de secuencias de ADN base a base a partir de un cebador (primer), con muestreo estocástico (temperature, top_k).
- Puntuación de verosimilitud de secuencias mediante pérdida en bits por base, útil para discriminar ADN real de ADN corrupto o aleatorio.
- Detección de códigos de barras dañados por inserciones y deleciones (AUROC 0,997 con 5 % de indels).
- Modelado de estructura biológica emergente: mantiene marcos de lectura abiertos en el 94,2 % de las generaciones libres.
- Adaptación al linaje: ajusta la frecuencia de codones `AGA`/`AGG` según si la secuencia es de insecto o vertebrado (factor 49×).
- Tokenización robusta: acepta minúsculas, mapea caracteres desconocidos a `N` y trata los códigos de ambigüedad IUPAC como tokens propios.
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso en el sentido de los LLM de propósito general.
- Capacidades multilingües limitadas al etiquetado en/fr; el modelo no procesa lenguaje natural como dominio principal.

## Casos de uso

- Filtrado de calidad en pipelines de metabarcoding: calcular `bits_par_base` sobre cada lectura para descartar secuencias corruptas o contaminantes antes del ensamblaje, usando los umbrales publicados (mediana 0,31 en reales frente a 2,05 en aleatorias).
- Detección de errores de secuenciación: localizar picos locales de sorpresa por base para identificar inserciones aisladas que no se reflejan en la pérdida media (AUROC 0,67 a nivel global, pero detectable como pico local).
- Generación de cebadores sintéticos y secuencias de control: producir barcodes plausibles con marco de lectura abierto para validación de pipelines o pruebas de herramientas bioinformáticas.
- Análisis de linaje sin alineamiento: inferir si una secuencia procede de un linaje con `AGA`/`AGG` como codón de parada (vertebrados) o no (insectos) a partir de las primeras bases.
- Investigación en biología computacional: estudiar qué estructura genética emerge de un entrenamiento puramente auto-supervisado, con protocolo y 13 predicciones pre-registradas reproducibles.
- Educación y divulgación: demostrar de forma tangible cómo un modelo pequeño entrenado en una sola GPU doméstica aprende regularidades biológicas sin supervisión.
- Base para fine-tuning taxonómico: punto de partida para el modelo hermano `linne-b-50m`, que añade clasificación orden › familia › género.

## Benchmarks y rendimiento

| Medición | Linné 50M | Baseline |
|---|---|---|
| Pérdida en 17.576 especies nunca vistas | 0,349 bit/base | entropía bruta ≈ 1,9 |
| Pérdida en secuencias nuevas de especies conocidas | 0,233 bit/base | no disponible |
| Generaciones libres con marco de lectura abierto | 94,2 % | cadena de Markov de orden 5: 0,1 % (ADN real: 98,0 %) |
| Frecuencia `AGA`+`AGG`, cebador insecto / cebador vertebrado | 49× | ADN real: 2.178× |
| Detección de barcodes con 5 % indels (AUROC) | 0,997 | vecino más cercano 8-mer: 0,767 |
| Incertidumbre residual en tercera base de codón | 78 % | no disponible |
| Incertidumbre residual en segunda base de codón | 4 % | no disponible |
| Identificación de género (AUROC, embedding medio) | 59,8 % | vecino más cercano 8-mer: 83,4 % |

Comparación de escalado a igual cómputo: un modelo de 30 M es un 3,2 % peor en especies no vistas; uno de 75 M es un 0,6 % peor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en fp16/bf16 (51,4 M parámetros, unos 0,1 GB de pesos más activaciones y contexto de 1.024 bases).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.); también CPU. El entrenamiento se realizó en una RTX 3090 a 280 W.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos integrados.
- Opciones de despliegue: transformers (referencia), text-generation-inference (el repo declara `endpoints_compatible`); cuantización a GGUF/llama.cpp no documentada pero viable dado el tamaño.
- Latencia y throughput estimados: no disponibles para inferencia; el entrenamiento alcanzó 115 k tokens/s con MFU del 74,9 % en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Linné 50M | 51,4 M | 1.024 bases | ADN (COI) | MIT | Hugging Face |
| Linné-B 50M | ~51 M (mismo tronco) | 1.024 bases | ADN + taxonomía | MIT | Hugging Face |
| Cadena de Markov de orden 5 | n/a | n/a | ADN | n/a | baseline del autor |
| Vecino más cercano 8-mer | n/a | n/a | ADN | n/a | baseline del autor |

No se dispone de comparación con otros modelos de lenguaje genómico de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- No identifica especies mejor que el método simple de 8-mer: 59,8 % de acierto de género frente a 83,4 % del vecino más cercano 8-mer. Para identificación debe usarse `linne-b-50m`.
- Una inserción aislada apenas se refleja en la pérdida media (AUROC 0,67); solo se detecta como pico local de sorpresa por base.
- Entrenado exclusivamente con datos publicados antes del 2018-12-01: todo lo publicado después le es desconocido, lo que sesga su conocimiento hacia taxones y secuencias antiguas.
- Riesgo de alucinación biológica: puede generar secuencias plausibles pero no reales; no debe usarse como fuente de verdad taxonómica.
- Sesgo de dominio: solo modela el gen COI de metazoos; su comportamiento fuera de ese gen o de ese reino no está caracterizado.
- Licencia MIT permite uso comercial, pero las secuencias de GenBank no se redistribuyen con el modelo; el usuario debe respetar las condiciones de NCBI para los datos de origen.
- El modelo no procesa lenguaje natural de forma fiable; los metadatos en/fr no implican capacidades conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billygeekourson/linne-50m
- Modelo hermano: https://huggingface.co/billygeekourson/linne-b-50m
- Repositorio con código, protocolo y predicciones pre-registradas: https://github.com/geekourson/linne
