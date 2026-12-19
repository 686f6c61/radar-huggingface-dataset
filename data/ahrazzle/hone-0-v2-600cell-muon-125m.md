# ahrazzle/Hone-0-v2-600Cell-Muon-125M

## Resumen

Hone-0 v2 (600-Cell+8, 2.00 bpw, Positive-Basin Muon) es un modelo de lenguaje causal entrenado desde cero por el autor independiente ahrazzle, con 100,3 millones de parametros y una arquitectura compacta disenada para que todo su nucleo transformer y su memoria quepan dentro de una cache L3 de CPU de 24 MiB. La propuesta no es competir en calidad de texto, sino explorar cuantizacion esferica de muy bajo bit-depth: cada bloque de 4 pesos se codifica como una direccion sobre la esfera S^3 usando el codebook del politopo 600-cell (64 direcciones, 6 bits) mas 1 bit de signo y 1 bit de ganancia radial, lo que da exactamente 2,0000 bits por peso (1 byte por cada 4 pesos).

El modelo es un transformer causal de 6 capas con un bucle de 2 pasos (12 capas efectivas), contexto de solo 256 tokens y vocabulario de 8.192 tokens. Incorpora una tabla de memoria product-key empaquetada en int8 (180 x 180 = 32.400 slots) y se entrena con el optimizador Muon en su variante Positive-Basin, junto con acumulacion exacta de microbatches ponderada por tokens. Su relevancia es de investigacion: demuestra que a 2,00 bpw se puede superar a un baseline denso en bfloat16 de 133,1M de parametros en perplejidad de WikiText-103 (47,99 frente a 51,54) con una huella activa 10,53 veces menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal compacto con nucleo en bucle (6 capas, 2 pasos = 12 capas efectivas), cuantizacion esferica 600-cell+8 sobre S^3 y memoria product-key |
| Parametros totales | 100.293.890 (100,3M) segun la model card; los metadatos del Hub informan de 54.026.130 pesos completos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | 2,0000 bits por peso (1 byte por 4 pesos, codebook esferico de 64 direcciones + signo + ganancia radial); memoria product-key en int8; embeddings bfloat16 con pesos atados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado (60,78 MiB en disco; repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El nucleo es un transformer causal de 6 capas que se ejecuta en un bucle de 2 pasos, lo que equivale a 12 capas efectivas. Cada proyeccion lineal mapea bloques de 4 pesos a una de las 64 direcciones unitarias de S^3: los 60 pares de vertices antipodales del 600-cell mas 4 vertices del dual tetraedrico, acompanados de 1 bit de signo y 1 bit de ganancia radial en dos capas ({1,356056, 2,430043}), empaquetados en exactamente 1 byte. Se anaden sesgos de clave centrados en la media y alineados con la rotacion, sin coste adicional de bits, y una tabla de memoria product-key int8 de 180 x 180 = 32.400 slots con val_dim=896 y top_k=8, donde las claves se dividen en dos mitades cuyas puntuaciones se combinan por pares.

El entrenamiento se realizo desde cero sobre 13.626.140 tokens de WikiText-103 y FineWeb-Edu en streaming, con un tokenizador BPE-8192 estricto entrenado solo con datos de entrenamiento, 1.500 pasos del optimizador, batch_size=32, grad_accum=4, seq_len=256, 32.768 tokens por paso y 49.152.000 tokens vistos en total, con semilla 42 y una unica GPU NVIDIA H200 SXM. El optimizador es Muon en variante Positive-Basin con maestro en FP32: construye cada actualizacion a partir de la norma espectral del gradiente y la acota a un maximo de 1,5 (por debajo de raiz de 3). La acumulacion de microbatches pondera el gradiente de cada token por su recuento real, de modo que microbatches irregulares suman como un unico batch grande. El checkpoint completo ocupa 60,78 MiB en safetensors empaquetados, con la huella activa de nucleo y memoria en 22,583 MiB frente a los 237,750 MiB del baseline denso.

## Capacidades

- Generacion de texto autoregresiva en ingles con vocabulario de 8.192 tokens y contexto de 256 tokens.
- Modelado de lenguaje de bajo bit-depth con cuantizacion esferica de 2,0000 bits por peso.
- Inferencia residente en cache L3 de CPU, sin necesidad de gran presupuesto de memoria GPU.
- Memoria product-key para combinar patrones almacenados en lugar de mantener cada par clave-valor.
- Ejecucion mediante transformers con trust_remote_code=True y un archivo de modelado autocontenido.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No esta entrenado para chat ni para seguir instrucciones.

## Casos de uso

- Investigacion de cuantizacion esferica de bajo bit-depth: el modelo sirve como banco de pruebas reproducible para comparar codebooks sobre S^3 (600-cell+8) frente a ternario o cuantizacion entera por coordenada, con un baseline denso bfloat16 ya medido en la misma configuracion.
- Desarrollo de kernels de inferencia residentes en cache: su huella activa de 22,583 MiB cabe en una cache L3 de 24 MiB, por lo que es adecuado para experimentar con kernels que eviten trafico a memoria principal en CPU.
- Estudio de optimizadores: la ablacion controlada de 4 brazos permite aislar el efecto de Muon Positive-Basin frente a AdamW con datos, semilla y pasos identicos.
- Experimentos de memoria product-key: la tabla de 180 x 180 slots con top_k=8 y val_dim=896 permite investigar recuperacion por subclaves frente a tablas planas con mucho menos almacenamiento.
- Validacion de tecnicas de acumulacion de gradientes: la acumulacion exacta ponderada por tokens es verificable comparando microbatches irregulares contra un batch unico.
- Docencia y divulgacion de arquitecturas compactas: el modelo ilustra con numeros concretos el compromiso entre bits por peso, huella de memoria y perplejidad.
- Pruebas de despliegue en entornos sin GPU: al ejecutarse con transformers y trust_remote_code, puede cargarse en CPU para validar pipelines de evaluacion de perplejidad.

## Benchmarks y rendimiento

Ablacion controlada de 4 brazos con datos, semilla (42), pasos (1.500) y configuracion identicos, entrenada en una NVIDIA H200 SXM y evaluada en WikiText-103 validation (294.810 tokens) y FineWeb-Edu validation (524.288 tokens):

| Brazo | Parametros | Huella nucleo + memoria | Optimizador / acumulacion | CE final de entrenamiento | WikiText-103 Val PPL | FineWeb-Edu Val PPL | Brecha cerrada vs denso BF16 |
|---|---:|---:|---|---:|---:|---:|---:|
| Baseline denso BF16 (12L) | 133.063.680 | 237,750 MiB | AdamW | 3,4294 | 51,5392 | 76,7539 | Referencia |
| Hone-0 v1 ternario (1,67 bpw) | 129.992.450 | 25,422 MiB | AdamW | 3,9067 | 56,7245 | 82,3249 | 0,0% |
| Hone-0 v2 600-Cell+8 (2,00 bpw) | 100.293.890 | 22,583 MiB | AdamW | 3,8064 | 54,8681 | 80,1894 | 35,8% / 38,3% |
| Hone-0 v2 600-Cell+8 + Muon (esta release) | 100.293.890 | 22,583 MiB | Muon Positive-Basin con maestro FP32 + acumulacion exacta ponderada por tokens | 3,5978 | 47,9927 | 69,7296 | 168,4% / 226,1% |

Rendimiento medido: 39,581 tokens por segundo en una unica H200, con bucle eager y sin cache KV.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint empaquetado ocupa 60,78 MiB en disco y la huella activa de nucleo mas memoria es de 22,583 MiB; el modelo esta disenado para ejecutarse en CPU dentro de una cache L3 de 24 MiB, por lo que la VRAM necesaria es minima (del orden de decenas de MiB mas el runtime).
- GPU recomendadas: cualquiera con suficiente memoria para el runtime de transformers; la medicion publicada se hizo en una NVIDIA H200 SXM.
- Cabe en GPU de consumo: si, en cualquier GPU consumer actual, dado el tamano de decenas de MiB; el cuello de botella no es la memoria sino el soporte de custom_code y del codebook esferico.
- Opciones de despliegue: transformers con trust_remote_code=True y el archivo de modelado autocontenido. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 39,581 tokens por segundo en una H200 con bucle eager sin cache KV; no hay datos de latencia publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | WikiText-103 Val PPL | FineWeb-Edu Val PPL | Licencia |
|---|---:|---:|---|---:|---:|---|
| Hone-0 v2 600-Cell+8 + Muon | 100.293.890 | 256 | 2,0000 bpw esferica | 47,9927 | 69,7296 | Apache 2.0 |
| Hone-0 v2 600-Cell+8 (AdamW) | 100.293.890 | 256 | 2,0000 bpw esferica | 54,8681 | 80,1894 | Apache 2.0 |
| Hone-0 v1 ternario | 129.992.450 | 256 | 1,67 bpw ternaria | 56,7245 | 82,3249 | No disponible |
| Baseline denso BF16 (12L) | 133.063.680 | 256 | bfloat16 | 51,5392 | 76,7539 | No disponible |

Los tres primeros brazos pertenecen a la misma ablacion controlada del autor, por lo que la comparacion es directamente valida. No se dispone de comparativas con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de texto muy por debajo de produccion: la perplejidad de 47,9927 en WikiText-103 y 69,7296 en FineWeb-Edu indica un modelo de investigacion, no un asistente utilizable.
- La decodificacion greedy repite frases, segun reconoce el propio autor.
- No esta entrenado para chat ni para seguir instrucciones; no debe usarse como asistente conversacional.
- Contexto muy corto: 256 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Solo ingles; no hay soporte multilingue.
- Sin tool calling, function calling, agentes ni razonamiento multi-paso.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del repositorio del autor; conviene auditar el archivo de modelado antes de usarlo en entornos sensibles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para produccion por calidad y alcance.
- Discrepancia en el recuento de parametros: la model card declara 100.293.890 y los metadatos del Hub informan de 54.026.130 pesos completos; conviene verificarlo al cargar el checkpoint.
- Adopcion muy baja (43 descargas, 0 likes) y creado en diciembre de 2026; no hay comunidad ni soporte contrastado.
- No se documentan sesgos especificos, pero al entrenarse sobre WikiText-103 y FineWeb-Edu en ingles hereda los sesgos de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Hone-0-v2-600Cell-Muon-125M
