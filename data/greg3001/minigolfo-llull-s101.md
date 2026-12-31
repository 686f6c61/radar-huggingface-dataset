# Greg3001/minigolfo-llull-s101

## Resumen

minigolfo-llull-s101 es un modelo de lenguaje entrenado desde cero por Greg3001, presentado como un envío de "Parámetro Minigolfo" de CervantesLabs (semilla 101). Se trata de un transformer de tipo ALBERT/BERT (arquitectura `alberti-v3`, heredada de Iznardo, PR #159) con un mecanismo de "engram multicapa" inspirado en engram-moe-20m (hsilvosa, PR #124), entrenado sobre las primeras 500.000 filas del dataset común con un presupuesto compute de ≤ 3 × 10¹⁷ FLOPs y una ventana fija de 1.000 tokens.

Es relevante como ejemplo de entrenamiento de un modelo multilingüe en lenguas ibéricas (castellano, catalán, gallego y euskera) con un presupuesto de cómputo extremadamente bajo, publicando checkpoints intermedios (ck_010 a ck_100) y métricas de bits por byte (BPB) en un examen held-out. El repo pesa 20,8 GB y se distribuye en safetensors con licencia Apache 2.0.

No se dispone de información sobre número de parámetros, pipeline o detalles de configuración más allá de la sobrescritura del preset `alberti_v3` (`{"lex_v4_buckets": 720896}`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ALBERT/BERT (preset `alberti_v3`), con engram multicapa inspirado en engram-moe-20m |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.000 tokens (ventana fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `ck_XXX` por porcentaje de cómputo) |

## Arquitectura y entrenamiento

El modelo parte del preset `alberti_v3` de Iznardo (PR #159, commit `140f9d5`), con una sobrescritura de hiperparámetros: `lex_v4_buckets` fijado a 720.896 y semilla 101. Incorpora un mecanismo de "engram multicapa" tomado de la idea de engram-moe-20m (hsilvosa, PR #124), una variante de capas de memoria/engramas apiladas. No se documenta si emplea RLHF, DPO o ajuste por instrucciones; el entrenamiento parece ser de tipo preentrenamiento de lenguaje autorregresivo/masked según la arquitectura base de `alberti_v3`.

El dato de entrenamiento indicado es: primeras 500.000 filas del dataset común, en orden y sin filas repetidas, con un coste acumulado de cómputo inferior a 3 × 10¹⁷ FLOPs. Se publican checkpoints `ck_010`, `ck_025`, `ck_050`, `ck_075` y `ck_100` correspondientes al 10 %, 25 %, 50 %, 75 % y 100 % del cómputo. La carga requiere `trust_remote_code=True`.

## Capacidades

- Modelado de lenguaje sobre cuatro lenguas ibéricas (es, ca, gl, eu) con ventana fija de 1.000 tokens.
- Evaluación mediante bits por byte (BPB) sobre un conjunto held-out por cada idioma y ponderado.
- Checkpoints intermedios para análisis de escalado de cómputo.
- No se documentan capacidades de generación instructiva, tool calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking" (etiquetas think).

## Casos de uso

- Investigación en escalado de cómputo: usar los checkpoints ck_010 a ck_100 para trazar curvas de pérdida/BPB frente a FLOPs y validar leyes de escalado en un presupuesto de ≤ 3 × 10¹⁷ FLOPs.
- Modelado de lenguaje en lenguas ibéricas de bajo recurso: preentrenamiento o perplejidad base para euskera, gallego y catalán, donde hay menos modelos abiertos con ventana fija de 1.000 tokens.
- Evaluación comparativa de BPB: reproducir la tabla de bpb_heldout por idioma para comparar variantes de arquitectura `alberti_v3` (por ejemplo, con y sin engram multicapa).
- Clasificación y etiquetado de secuencias cortas: usar la representación de un modelo de 1.000 tokens como backbone para tareas de NLP breve (clasificación de textos, detección de idioma/tema) tras ajuste.
- Experimentos de memoria en arquitecturas: estudiar el efecto de `lex_v4_buckets = 720.896` y del engram multicapa como ablación frente al preset `alberti_v3` base.
- Docencia y prototipado: caso didáctico de entrenamiento multilingüe de bajo presupuesto con checkpoints intermedios y métricas de BPB trazables.

## Benchmarks y rendimiento

Los únicos datos publicados son los bits por byte (BPB) en el examen held-out (`bpb_heldout`):

| Corte | ES | CA | GL | EU | Ponderado |
|---|---|---|---|---|---|
| ck_010 | 1,1048 | 1,2301 | 1,2881 | 1,4081 | 1,2272 |
| ck_025 | 0,9896 | 1,0991 | 1,1567 | 1,2633 | 1,0996 |
| ck_050 | 0,9339 | 1,0258 | 1,0832 | 1,1739 | 1,0301 |
| ck_075 | 0,9076 | 0,9907 | 1,0478 | 1,1340 | 0,9975 |
| ck_100 | 0,8907 | 0,9689 | 1,0249 | 1,1060 | 0,9762 |

Nota: la fila ck_100 de la model card aparece con una errata ("500.000.000" en la columna ES y columnas desplazadas); se recogen aquí los valores de ES=0,8907, CA=0,9689, GL=1,0249, EU=1,1060 y ponderado=0,9762.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el número de parámetros no se documenta; el repo completo pesa 20,8 GB con múltiples checkpoints).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `trust_remote_code=True` en la librería de Hugging Face; no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| minigolfo-llull-s101 | no disponible | 1.000 tokens | es, ca, gl, eu | Apache 2.0 | BPB held-out (ck_100 ponderado 0,9762) |
| alberti_v3 (Iznardo, base) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| engram-moe-20m (hsilvosa) | 20M (según nombre) | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ventana de contexto fija de 1.000 tokens: no apta para tareas de contexto largo.
- Entrenamiento con solo 500.000 filas del dataset común y ≤ 3 × 10¹⁷ FLOPs: capacidad de modelado limitada y alto riesgo de alucinación si se usa generativamente sin ajuste.
- Cobertura lingüística restringida a es, ca, gl, eu; rendimiento desigual (BPB en euskera 1,1060 frente a 0,8907 en español en ck_100).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; revisar el código antes de usarlo en producción.
- No se documentan sesgos, composición del dataset ni procesos de alineación.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías de calidad para producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Greg3001/minigolfo-llull-s101
- Referencia a `alberti-v3` (Iznardo, PR #159, commit `140f9d5`): no disponible como URL directa en la información proporcionada.
- Referencia a `engram-moe-20m` (hsilvosa, PR #124): no disponible como URL directa en la información proporcionada.
