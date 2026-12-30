# f1rediablo/minigolfo-machado-eco-s101

## Resumen

machado-eco (minigolfo-machado-eco-s101) es un modelo de lenguaje causal publicado por el usuario f1rediablo bajo el paraguas del proyecto "Parámetro Minigolfo". Se trata de un modelo de tipo Mixture-of-Experts (MoE) con 280,91 millones de parámetros totales y 31,27 millones activos, entrenado sobre 1.500 millones de tokens en tres épocas secuenciales exactas sobre las primeras 500.000 filas de un shard de datos (shard 0, sin barajar).

El modelo se presenta como una iteración ("Wave 6") centrada en el idioma español (etiqueta spanislm) y con interés en lenguas peninsulares, como indican las métricas separadas para ES, CA, GL y EU. Su principal reclamo es un rendimiento de 0,9737 BPB ponderado, inferior a 1,00 desde el checkpoint intermedio, con una arquitectura de tronco de 14 capas y dimensión 384 con atención desacoplada, MoE en todas las capas y mecanismos de recuperación léxica y contextual.

Es relevante ahora porque se publica el 30 de diciembre de 2026, es de acceso abierto con licencia Apache 2.0 y ocupa un repositorio de 5,6 GB en safetensors, lo que permite su estudio y reproducción, aunque no cuenta con descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con tronco de 14 capas (d=384), atencion desacoplada (Q=256 / KV=128, GQA 4/2, head_dim=64), MoE-48 top-3 con experto compartido con puerta aprendida en las 14 capas, spline-KAN C1 de 7 nudos compartida por capa, U-Net skips por canal, Canon-A/C (k=8) |
| Parametros totales | 280,91 M |
| Parametros activos | 31,27 M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente BF16; la model card cita BF16 compilado) |
| Idiomas soportados | no disponibles en los campos de la ficha; la model card define metricas para ES, CA, GL y EU |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura causal transformer de 14 capas con dimensión de modelo 384. La atención está desacoplada: la atención interna usa Q=256 y KV=128 con GQA 4/2 y head_dim=64, mientras que la cabeza LM es completa de 384 a 16.384. Incorpora U-Net skips por canal, Canon-A/C con k=8, ValueRes v0, XSA (attention mejorada) y GatedAttn. Las 14 capas son MoE-48 top-3 con experto compartido (shared=448, gated) y 48 expertos de 256 con top-3, además de una spline-KAN C1 de 7 nudos compartida por capa implementada con grouped_mm en BF16 compilado. El balanceo dual está ponderado por idioma desde el paso 0 (40/20/20/20 × byte-density^0,35, gamma=0,005 al 90 % y aux_loss=0,005).

La memoria léxica es compacta y anti-overfitting, con 10 tablas coprimas de 131k × 96 UTF-8 ByteLevel y PLE de rango 40 en todas las capas; cubre bigramas y trigramas crudos, canónicos de 2g a 5g, skip-2g y sufijo/prefijo de 3 y 4 caracteres. Incluye recuperación contextual en dos profundidades (ROSA crudo 6g en la capa 0 y ROSA canónico/crudo en la capa 7) y una salida adaptativa v5 de 10 ramas con puntero multicapa de 4×32=128, cinco sufijos con descuento aprendido D_k, diversidad exacta U_k/C_k y entropía H_k (14 estadísticas). El entrenamiento se realizó con 1.500 M de tokens, 15.000 pasos exactos con B=100, optimizadores NorMuon V4 (NS=5/3, lr=0,015, wd=0,03, Cautious WD), AdEMAMix (alpha=4,0, beta3=0,999, wd_tokens=0,005) y AdamW con wd_pairs=0,005 en las 10 tablas hash, programación WSD 1-sqrt al 40 % con floor=0,005, EMA 0,002 y Domain Annealing en dos fases con global_rw_norm. El cómputo total está acotado a 2,8144e17 <= 3,0e17 FLOPs (ext=2,6675e17, margen +6,19 %). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto causal en español y lenguas peninsulares (ES, CA, GL, EU), con métricas de BPB específicas por idioma.
- Modelado del lenguaje con memoria léxica integrada (n-gramas y subcadenas UTF-8 ByteLevel) y recuperación contextual en dos capas.
- MoE con 48 expertos por capa y routing top-3, lo que permite activar solo 31,27 M de parámetros por token.
- Salida adaptativa de 10 ramas con diversidad y entropía explícitas, orientada a control de distribución de probabilidades.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: parcialmente documentadas (ES, CA, GL, EU); no se especifica cobertura adicional.
- Modo de pensamiento (thinking mode), visión o audio: no disponibles.
- Cuantización o despliegue ligero: no documentado en la información disponible.

## Casos de uso

- Evaluación de modelos compactos en español: el BPB de 0,9737 ponderado y por idioma permite comparar frente a alternativas como alberti-v3 (0,9780) en tareas de modelado de lenguaje.
- Investigación en arquitecturas MoE eficientes: con 280,91 M totales y 31,27 M activos, sirve para estudiar routing top-3 con experto compartido y balanceo por idioma en un entorno reproducible.
- Modelado de lenguas peninsulares: las métricas separadas de CA (0,9650), GL (1,0271) y EU (1,1090) permiten analizar el rendimiento por idioma y el impacto del balanceo dual.
- Estudio de mecanismos de recuperación léxica: las 10 tablas hash y PLE de rango 40 permiten investigar cómo la memoria léxica afecta a la perplejidad en corpus reducidos.
- Pruebas de regularización multi-época: el régimen de 3 épocas exactas sin barajar sobre 500.000 filas es un caso controlado para estudiar sobreajuste y filas repetidas (1.000.000).
- Prototipado de salidas controladas: la salida adaptativa de 10 ramas con diversidad y entropía puede usarse en experimentos de generación con control de distribución, aunque no hay documentación de API ni de uso en producción.

## Benchmarks y rendimiento

| Metrica | machado-eco | alberti-v3 |
|---|---|---|
| BPB ponderado v1.2 (ck_100) | 0,9737 | 0,9780 |
| BPB ES | 0,8836 | no disponible |
| BPB CA | 0,9650 | no disponible |
| BPB GL | 1,0271 | no disponible |
| BPB EU | 1,1090 | no disponible |
| BPB en ck_050 | 0,9962 | no disponible |

La model card indica una mejora de −4,3 mBPB frente a alberti-v3 en el checkpoint final (ck_100) y que el modelo ya está por debajo de 1,00 en ck_050. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, 280,91 M de parámetros en BF16 equivalen a unos 560 MB de pesos; en cuantización de 8 bits, unos 280 MB; en 4 bits, unos 140 MB. Para contexto largo habría que sumar la caché KV, no documentada.
- GPU recomendadas: no disponible. Por tamaño de pesos, cabría en GPU de consumo como RTX 4090, RTX 3090 o tarjetas con 8-16 GB, pero la model card no lo confirma.
- Cabe en consumer GPU: probable por tamaño, pero no confirmado en la documentación.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El repositorio usa safetensors, por lo que la carga requeriría una implementación compatible con la arquitectura personalizada descrita.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento BPB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| machado-eco (minigolfo-machado-eco-s101) | 280,91 M totales / 31,27 M activos | no disponible | 0,9737 ponderado; ES 0,8836 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| alberti-v3 | no disponible | no disponible | 0,9780 ponderado | no disponible | citado como referencia en la model card |

No se dispone de información suficiente para comparar con otros modelos de la misma categoría; el único punto de comparación documentado es alberti-v3.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el balanceo dual ponderado por idioma (40/20/20/20) sugiere una distribución deliberada que puede sesgar el comportamiento entre ES, CA, GL y EU.
- Riesgo de alucinación: no evaluado ni documentado.
- Longitud de contexto: no disponible; la evaluación se realizó con max_length=1000, lo que sugiere un contexto de evaluación corto.
- Idiomas: no hay campo de idiomas en los metadatos; las métricas cubren ES, CA, GL y EU, pero no se garantiza cobertura fuera de ese conjunto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, es de publicación reciente y no incluye pipeline declarado, plantilla de chat, tokenizador documentado ni instrucciones de despliegue. La arquitectura personalizada (MoE-48, Canon-A/C, spline-KAN, tablas hash) probablemente requiera código de inferencia específico, no incluido en la model card.
- El entrenamiento usa filas repetidas (filas_repetidas = 1.000.000) y 3 épocas exactas sin barajar, lo que puede implicar memorización y sobreajuste al shard de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/f1rediablo/minigolfo-machado-eco-s101
