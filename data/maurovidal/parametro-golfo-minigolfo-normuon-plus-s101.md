# maurovidal/parametro-golfo-minigolfo-normuon-plus-s101

## Resumen

`parametro-golfo-minigolfo-normuon-plus-s101` es un modelo de lenguaje de tipo GPT-NeoX publicado por el usuario de Hugging Face `maurovidal` como parte del benchmark de entrenamiento **Parámetro golfo**, en su etapa "Minigolfo". Se trata de un conjunto de cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) de un experimento aislado (`EXP-02`, `normuon-plus-cosine-s101`) que evalúa el optimizador NorMuon++ frente a un baseline sobre 499.968.000 tokens y 2,929 × 10¹⁷ FLOPs con semilla 101.

El modelo usa la arquitectura `GPTNeoXForCausalLM` con 12 capas, dimensión oculta 768 y 97.638.912 parámetros, con embeddings compartidos y sin necesidad de `trust_remote_code`. Está orientado a lenguas peninsulares (castellano, catalán, gallego y euskera) y su interés principal es metodológico: medir el efecto de un optimizador concreto en el rendimiento en bits por byte (BPB) a lo largo del entrenamiento, no ofrecer un modelo listo para producción.

Su relevancia ahora es limitada desde el punto de vista de aplicación práctica, pero resulta útil para investigadores interesados en dinámicas de optimización en modelos pequeños multilingües de la península ibérica, porque publica la curva completa de cinco checkpoints con métricas por idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (`GPTNeoXForCausalLM`, transformer causal, 12 capas × 768 de dimensión oculta) |
| Parametros totales | 97.638.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea el `baseline/model.py` de Parámetro golfo sin modificaciones: un transformer causal tipo GPT-NeoX con 12 capas, dimensión 768, embeddings compartidos entre entrada y salida y sin dependencias de código remoto. El experimento, identificado como `EXP-02 (normuon-plus-cosine-s101)`, entrena durante 499.968.000 tokens (2,929 × 10¹⁷ FLOPs) con semilla 101 sobre el dataset `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`).

La principal aportación técnica es el optimizador NorMuon++: usa descomposición Polar Express con `T=5` iteraciones, Split QKV de 3×768×768, normalización por fila y columna (NorMuon) y Cautious Weight Decay de 0,01, con un warmup de momento de 0,85 a 0,95 en 250 pasos en las 48 matrices ocultas 2D. Los embeddings y parámetros 1D se optimizan con AdamW desacoplado (`lr_emb=1,5e-3`, `wd_emb=0`, `lr_1d=1,0e-3`). El calendario de aprendizaje es coseno con warmup del 2 % y suelo del 10 %, idéntico al baseline del benchmark.

## Capacidades

- Generación de texto causal en castellano, catalán, gallego y euskera.
- Modelado de lenguaje y puntuación mediante bits por byte (BPB), métrica empleada en el benchmark.
- Predicción autorregresiva estándar con un token de prefijo (`prefix_token_id=1`) para medición de BPB.
- Checkpoints intermedios que permiten estudiar trayectorias de entrenamiento en cinco cortes (50 M, 125 M, 250 M, 375 M y 500 M de tokens).
- No hay evidencia en la información disponible de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- No se documentan capacidades de código o matemáticas más allá del modelado general de texto.

## Casos de uso

- **Investigación en optimizadores**: sirve para reproducir el experimento `EXP-02` con la commit indicada y comparar la curva de BPB frente al baseline del benchmark Parámetro golfo.
- **Estudio de dinámicas de entrenamiento**: los cinco checkpoints permiten analizar cómo evolucionan las pérdidas por idioma (ES, CA, GL, EU) en distintos puntos de la trayectoria coseno.
- **Evaluación multilingüe peninsular**: útil para medir BPB por idioma en un corpus controlado de castellano, catalán, gallego y euskera con el protocolo `prefix_token_id=1`.
- **Análisis del efecto del Weight Decay cauteloso**: al incluir la configuración exacta del optimizador, se puede ablacionar con y sin Cautious Weight Decay sobre un baseline reproducible.
- **Bases para modelos pequeños en lenguas minoritarias**: el checkpoint `ck_100` puede servir como punto de partida experimental para continuar preentrenamiento en gallego o euskera, aunque no se documenta que haya sido validado para ello.
- **Reproducción de benchmarks académicos**: el repo publica código y dataset referenciado, lo que facilita replicar los números BPB en entornos de investigación.

## Benchmarks y rendimiento

El modelo publica resultados propios de BPB v1.2 (`prefix_token_id=1`) por corte y por idioma:

| Corte | Tokens | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|---:|
| `ck_010` | 50 M | 1,3201 | 1,4945 | 1,5617 | 1,7280 | 1,4849 |
| `ck_025` | 125 M | 1,1733 | 1,3234 | 1,3875 | 1,5350 | 1,3185 |
| `ck_050` | 250 M | 1,0739 | 1,2043 | 1,2662 | 1,3938 | 1,2024 |
| `ck_075` | 375 M | 1,0173 | 1,1391 | 1,1987 | 1,3174 | 1,1379 |
| `ck_100` | 500 M | 0,9935 | 1,1089 | 1,1680 | 1,2805 | 1,1089 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni comparaciones frente a otros modelos.

## Requisitos de hardware

- Con 97,6 millones de parámetros en precisión de 16 bits, los pesos ocupan aproximadamente 195 MB; en 8 bits, unos 98 MB; en 4 bits, unos 49 MB.
- Cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) y también en CPU con llama.cpp o similar si se convierte a GGUF.
- Para entrenamiento o inferencia con lotes grandes, una GPU con 8 GB o más es suficiente; no se dispone de cifras de VRAM oficiales.
- Opciones de despliegue razonables: `transformers` con `GPTNeoXForCausalLM`, vLLM, TGI o conversión a GGUF para llama.cpp u Ollama. No hay instrucciones oficiales publicadas para ninguno de estos flujos.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `parametro-golfo-minigolfo-normuon-plus-s101` | 97,6 M | no disponible | Multilingüe peninsular (es, ca, gl, eu), benchmark Parámetro golfo | Apache-2.0 | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | Inglés, destilación de GPT-2 | MIT | Hugging Face |
| Pythia-70M | 70 M | 2048 | Inglés, suite de estudio de escalado | Apache-2.0 | Hugging Face |
| GPT-NeoX-20B | 20 B | 2048 | Inglés, referencia de la arquitectura GPT-NeoX | Apache-2.0 | Hugging Face |

No hay comparativas publicadas por el autor frente a estos modelos; la tabla recoge solo diferencias estructurales y de licencia basadas en datos conocidos.

## Limitaciones y advertencias

- Modelo muy pequeño (97,6 M de parámetros) entrenado con solo 500 M de tokens; su calidad generativa es limitada y no está pensado para uso en producción.
- No se han documentado sesgos específicos, pero la entrenamiento en un dataset propio de Parámetro golfo implica riesgos de sesgo no evaluados.
- Riesgo alto de alucinación y de incoherencias en generación libre, dado el tamaño y el presupuesto de entrenamiento.
- Tokens de contexto no documentados; no se debe asumir una ventana larga.
- Cobertura idiomática limitada a es, ca, gl y eu; no se garantiza comportamiento en otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no está validado para ello y el autor no ofrece garantías.
- Las métricas publicadas son BPB, no benchmarks de tareas; extrapolar rendimiento a aplicaciones concretas no está respaldado por datos.
- El repo incluye cinco checkpoints intermedios en un único paquete de 2 GB; es necesario seleccionar explícitamente el `ck_` deseado al cargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maurovidal/parametro-golfo-minigolfo-normuon-plus-s101
- Repositorio del benchmark Parámetro golfo: https://github.com/cervanteslabs/parametro-golfo
- Commit del código del experimento: https://github.com/maurovidal23/parametro-golfo/commit/5c05fe7822ce96211ffc01b036df4a3d7962725c
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
