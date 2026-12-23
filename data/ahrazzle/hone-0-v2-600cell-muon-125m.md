# ahrazzle/Hone-0-v2-600Cell-Muon-125M

## Resumen

Hone-0 v2 (600-Cell+8 2.00 bpw S^3 + Positive-Basin Muon) es un modelo de lenguaje causal entrenado desde cero por el autor ahrazzle, con 100,3 millones de parámetros y una arquitectura transformer compacta de 6 capas con bucle de 2 pasos (12 capas efectivas). Su objetivo no es competir en calidad de texto, sino demostrar que es posible mantener todo el núcleo del transformer y su memoria dentro de una caché L3 de CPU de 24 MiB (huella activa de 22,583 MiB) mediante cuantización esférica de 2,0000 bits por peso.

La innovación principal es un codebook de 64 direcciones sobre la esfera S^3 construido a partir de los 60 pares de vértices antípodas del politopo 600-cell más 4 vértices duales tetraédricos: cada bloque de 4 pesos se codifica en 1 byte (6 bits de dirección, 1 bit de signo y 1 bit de ganancia radial de dos niveles). Se añade una memoria de clave-producto de 180 x 180 = 32.400 ranuras en int8 y se entrena con el optimizador Muon (cuenca positiva) con acumulación exacta de microbatches ponderada por tokens.

Es relevante como pieza de investigación en cuantización de muy bajo bit y en kernels de inferencia residentes en caché, no como modelo de producción: su contexto es de 256 tokens, su vocabulario de 8.192, solo soporta inglés y la decodificación greedy repite frases. Aun así, a 2,0000 bits por peso obtiene 47,9927 de perplejidad en WikiText-103 frente a 51,5392 de una línea base densa en bfloat16 de 133,1M, con una huella 10,53 veces menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal compacto con bucle: 6 capas con 2 pasos (12 capas efectivas), proyecciones lineales cuantizadas en esfera S^3, memoria de clave-producto |
| Parametros totales | 100.293.890 (100,3M) segun model card; 54.026.130 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | 2,0000 bits por peso (1 byte por cada 4 pesos), codebook esferico 600-cell+8 de 64 direcciones, ganancia radial de 2 niveles, sesgos de clave sin bits extra, memoria de clave-producto empaquetada en int8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado (60,78 MiB), requiere trust_remote_code=True con archivo de modelado autocontenido |

Otros datos de la model card: vocabulario de 8.192 tokens; checkpoint en disco de 60,78 MiB incluyendo embeddings bfloat16 con pesos atados; huella activa de núcleo más memoria de 22,583 MiB frente a 237,750 MiB de la línea base densa.

## Arquitectura y entrenamiento

El núcleo es un transformer causal de 6 capas con bucle de 2 pasos, lo que da 12 capas efectivas, con un vocabulario de 8.192 tokens. En lugar de cuantización ternaria escalar o entera por coordenada, cada proyección lineal mapea bloques de 4 pesos a la esfera unidad S^3 usando los 60 pares de vértices antípodas del politopo regular 600-cell más 4 vértices duales tetraédricos (64 direcciones, 6 bits), un bit de signo y una ganancia radial de dos niveles con valores {1,356056, 2,430043}. Cada bloque de 4 pesos ocupa exactamente 1 byte. Se añaden sesgos de clave alineados con rotary y centrados en la media sin coste adicional de bits, y una tabla de memoria de clave-producto empaquetada en int8 con 180 x 180 = 32.400 ranuras, val_dim=896 y top_k=8.

El entrenamiento se realizó desde cero con 13.626.140 tokens de entrenamiento procedentes de WikiText-103 y streaming de FineWeb-Edu, tokenizador BPE-8192 estricto solo de entrenamiento, 1.500 pasos de optimizador, batch_size=32, grad_accum=4, seq_len=256 (32.768 tokens por paso, 49.152.000 tokens vistos en total) y semilla 42, en una única GPU NVIDIA H200 SXM. El optimizador es Muon en cuenca positiva con maestros en FP32: construye cada actualización a partir de la norma espectral del gradiente y la mantiene acotada (norma máxima 1,5, por debajo de raíz de 3). La acumulación de microbatches está ponderada exactamente por tokens, de modo que microbatches de tamaño desigual suman como un único batch grande.

## Capacidades

- Generación de texto causal en inglés con contexto de 256 tokens.
- Modelado de lenguaje de bajo bit con cuantización esférica S^3 de 2,0000 bits por peso.
- Memoria de clave-producto con combinación de subclaves (180 x 180) en lugar de tabla plana.
- Inferencia residente en caché L3 de CPU (huella activa de 22,583 MiB).
- Ejecución mediante transformers con trust_remote_code=True y archivo de modelado autocontenido.
- No soporta tool calling ni function calling (no disponible en la información).
- No soporta agentes ni razonamiento multi-paso (no disponible en la información).
- No soporta visión, audio ni modo de pensamiento (no disponible en la información).
- No está entrenado para chat ni para seguir instrucciones, según la propia model card.

## Casos de uso

- Investigación en cuantización de muy bajo bit: sirve como banco de pruebas reproducible para comparar codebooks esféricos (600-cell+8) frente a ternario o cuantización entera por coordenada, con ablación controlada de 4 brazos sobre los mismos datos.
- Experimentos de kernels de inferencia residentes en caché: su huella activa de 22,583 MiB encaja en una caché L3 de 24 MiB, lo que permite probar rutas de ejecución sin presupuesto de VRAM de GPU.
- Estudio de optimizadores: el brazo con Muon frente al brazo con AdamW sobre la misma arquitectura aísla el efecto del optimizador (47,9927 frente a 54,8681 de perplejidad en WikiText-103).
- Validación de acumulación exacta de microbatches: útil para verificar que gradientes de microbatches desiguales suman como un batch grande en pipelines de entrenamiento distribuido.
- Evaluación de memorias de clave-producto: la tabla de 32.400 ranuras con val_dim=896 y top_k=8 sirve para medir el compromiso entre almacenamiento y calidad en mecanismos de memoria.
- Docencia y divulgación: modelo pequeño (100,3M) y checkpoint de 60,78 MiB que se puede inspeccionar y ejecutar en hardware modesto para explicar cuantización, bucles de capas y optimizadores.
- Línea base para ablaciones de arquitectura compacta: referencia cuantitativa (perplejidad y huella) para futuros modelos del mismo autor o de terceros.

## Benchmarks y rendimiento

Ablación controlada de 4 brazos con datos idénticos (13.626.140 tokens de entrenamiento, 1.500 pasos, seq_len=256, semilla 42, una H200 SXM). Evaluación en validación de WikiText-103 (294.810 tokens) y en validación fuera de dominio de FineWeb-Edu (524.288 tokens).

| Brazo | Parametros | Huella nucleo + memoria | Optimizador / acumulacion | CE final de entrenamiento | PPL WikiText-103 | PPL FineWeb-Edu | Brecha cerrada vs denso BF16 |
|---|---:|---:|---|---:|---:|---:|---:|
| Baseline denso BF16 (12L) | 133.063.680 | 237,750 MiB | AdamW | 3,4294 | 51,5392 | 76,7539 | Referencia |
| Hone-0 v1 ternario (1,67 bpw) | 129.992.450 | 25,422 MiB | AdamW | 3,9067 | 56,7245 | 82,3249 | 0,0% |
| Hone-0 v2 600-Cell+8 (2,00 bpw) | 100.293.890 | 22,583 MiB | AdamW | 3,8064 | 54,8681 | 80,1894 | 35,8% / 38,3% |
| Hone-0 v2 600-Cell+8 + Muon (esta release) | 100.293.890 | 22,583 MiB | Muon en cuenca positiva con maestros FP32 + acumulacion exacta ponderada por tokens | 3,5978 | 47,9927 | 69,7296 | 168,4% / 226,1% |

Velocidad medida: 39,581 tokens por segundo en una H200 con bucle eager sin caché KV.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint empaquetado ocupa 60,78 MiB y la huella activa de núcleo más memoria es de 22,583 MiB, por lo que el modelo está diseñado para ejecutarse en CPU dentro de una caché L3 de 24 MiB.
- GPU recomendadas: la model card solo reporta mediciones en una NVIDIA H200 SXM (39,581 tok/s en bucle eager sin caché KV); no se indican otras GPU.
- GPU de consumo: no se proporcionan datos de compatibilidad con RTX 4090 u otras GPU de consumo; el diseño apunta a CPU, no a GPU.
- Opciones de despliegue: transformers con trust_remote_code=True y archivo de modelado autocontenido. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 39,581 tokens por segundo en una H200, bucle eager sin caché KV. No hay datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-103 | PPL FineWeb-Edu | Bits por peso | Huella nucleo + memoria | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| Hone-0 v2 600-Cell+8 + Muon | 100.293.890 | 256 | 47,9927 | 69,7296 | 2,0000 | 22,583 MiB | Apache 2.0 |
| Hone-0 v2 600-Cell+8 + AdamW | 100.293.890 | 256 | 54,8681 | 80,1894 | 2,0000 | 22,583 MiB | Apache 2.0 |
| Hone-0 v1 ternario | 129.992.450 | 256 | 56,7245 | 82,3249 | 1,67 | 25,422 MiB | no disponible |
| Baseline denso BF16 (12L) | 133.063.680 | 256 | 51,5392 | 76,7539 | 16 (bfloat16) | 237,750 MiB | no disponible |

## Limitaciones y advertencias

- No está entrenado para chat ni para seguir instrucciones; su uso previsto es la investigación de arquitectura, la cuantización esférica de bajo bit y los kernels de inferencia residentes en caché.
- La decodificación greedy repite frases, según la propia model card.
- Las puntuaciones de perplejidad (47,9927 en WikiText-103 y 69,7296 en FineWeb-Edu) están lejos de la calidad de texto de producción.
- Contexto muy corto: 256 tokens, lo que limita tareas que requieran contexto largo.
- Vocabulario reducido de 8.192 tokens.
- Solo inglés; no hay soporte multilingüe.
- Entrenado con 13.626.140 tokens y 1.500 pasos, un presupuesto muy pequeño que condiciona la calidad y favorece el sobreajuste a los dominios de WikiText-103 y FineWeb-Edu.
- Riesgo de alucinación no evaluado en la información disponible; dado el tamaño y los datos de entrenamiento, la fiabilidad factual no está garantizada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para producción por sus limitaciones de calidad y contexto.
- Requiere trust_remote_code=True, lo que implica ejecutar código del repositorio del autor.
- Discrepancia de parámetros entre la model card (100.293.890) y los metadatos del Hub (54.026.130); conviene verificar el conteo real antes de usar el modelo en comparaciones.
- La model card está truncada en la información proporcionada; faltan detalles de la sección de ablación.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Hone-0-v2-600Cell-Muon-125M
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
