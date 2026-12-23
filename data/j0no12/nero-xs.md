# j0no12/Nero-XS

## Resumen

Nero XS es un modelo de lenguaje causal de 2.996.480 parámetros entrenado desde cero en MLX sobre Apple Silicon por el autor j0no12 (con el identificador nerology en el código de ejemplo de la model card). Se trata de un modelo de investigación de escala muy reducida, orientado a explorar arquitecturas recurrentes eficientes en parámetros en lugar de competir en capacidad general. Su interés radica en la combinación de un layout recurrente (10 bloques físicos que producen 14 transformaciones efectivas) con una modificación de atención propia denominada XSA, que resta la proyección sobre el vector de valor del token actual a la salida de cada cabeza.

La arquitectura usa un vocabulario de 2.048 tokens con BPE a nivel de byte, anchura residual de 128, atención de 4 cabezas de 32 dimensiones con Q/K/V/O de rango completo y un MLP denso con compuertas de anchura 540. El entrenamiento se realizó en dos etapas de 4.999.999.488 tokens cada una (un total de 9.999.998.976 tokens): una etapa base sobre un corpus derivado de DCLM y una continuación de preentrenamiento sobre HuggingFaceFW/finephrase, equilibrada entre las configuraciones faq, math, table y tutorial.

Es relevante ahora como referencia reproducible de entrenamiento from-scratch en hardware de consumo y como banco de pruebas para técnicas de atención modificada en modelos por debajo de los tres millones de parámetros, un régimen poco cubierto por la oferta habitual de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal recurrente con atencion XSA (clase `NeroXSAForCausalLM`) |
| Parametros totales | 2.996.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con longitud de secuencia 256) |
| Tipos de cuantizacion | No disponible (pesos en safetensors para MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (formato MLX; repositorio de 0,2 GB) |

Configuración detallada declarada por el autor:

| Componente | Configuracion |
|---|---|
| Bloques fisicos / efectivos | 10 / 14 |
| Layout recurrente | 1 prelude + 4 bloques intermedios x 2 pasadas + 5 coda |
| Anchura residual | 128 |
| Atencion | 4 cabezas x 32 dimensiones, Q/K/V/O de rango completo |
| Modificacion de atencion | XSA: resta del valor tras la atencion causal |
| MLP | Denso con compuertas, anchura 540 |
| Vocabulario | BPE a nivel de byte de 2.048 tokens |
| Embeddings | Tabla de entrada/salida compartida (tied) |
| Senal posicional | Coordenadas sinusoidales fijas, base 20.000 |
| Normalizacion | Normalizacion unitaria centrada aprendida |

## Arquitectura y entrenamiento

El modelo es un transformer causal con un diseño recurrente: los cuatro bloques intermedios se aplican dos veces, de modo que se obtienen catorce transformaciones efectivas de bloque sin almacenar un segundo juego de pesos recurrentes. La innovación principal es XSA, que tras la atención causal elimina de la salida de cada cabeza su proyección sobre el vector de valor del token actual; según el autor, esto reduce la componente de identidad en la mezcla de valores. La señal posicional es sinusoidal fija con base 20.000 y la normalización es una normalización unitaria centrada aprendida. El tokenizador es un BPE a nivel de byte de 2.048 tokens, muy compacto, coherente con el tamaño del modelo.

El entrenamiento consta de dos etapas con presupuesto idéntico de 4.999.999.488 tokens cada una, para un total registrado de 9.999.998.976 tokens. La etapa base usó un corpus local derivado de DCLM (814.270.415 tokens únicos preparados, muestreados repetidamente hasta el presupuesto), con longitud de secuencia 256, batch de 16, semilla 7, AdamW con tasa máxima 0,012, warmup de 10 millones de tokens, decaimiento coseno hasta 0,0012, weight decay 0,1, betas (0,9; 0,95) y epsilon 1e-8. La continuación de preentrenamiento usó HuggingFaceFW/finephrase (revisión 78cf4a5ed0099214979c094c963e699c19163838), con 495.064.920 tokens únicos preparados, equilibrada entre las configuraciones faq, math, table y tutorial, usando solo el campo `rollout_results[0].text`, con tasa máxima 0,0012, sin warmup y decaimiento coseno hasta 0,00012. Se preservaron el modelo base y el estado completo del optimizador AdamW, reiniciando solo el muestreador del dataset y el contador de tokens de etapa. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés con prompts cortos y decodificación configurable (temperatura, top-p, penalización de repetición y semilla).
- Modelado de lenguaje causal de vocabulario reducido (2.048 tokens BPE a nivel de byte).
- Evaluación zero-shot de elección múltiple mediante verosimilitud exacta de continuación (protocolo usado en HellaSwag, ARC y PIQA).
- Razonamiento aritmético elemental a nivel de benchmark (ArithMark-3), con resultados muy por debajo de modelos de mayor escala.
- No dispone de soporte declarado de tool calling ni function calling.
- No dispone de soporte declarado de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe no disponible: solo inglés.
- No dispone de modo de razonamiento explícito, visión, audio ni otras modalidades.
- Inferencia mediante implementación propia en MLX (`modeling_nero_xs_mlx.py`), con funciones `load_model` y `generate`.

## Casos de uso

- Investigación sobre arquitecturas recurrentes en MLX: el modelo permite experimentar con el layout de 10 bloques físicos y 14 efectivos y con la modificación XSA en un entorno de entrenamiento e inferencia de coste mínimo, útil para validar hipótesis antes de escalar.
- Docencia y formación en entrenamiento from-scratch: con menos de tres millones de parámetros y un pipeline documentado (DCLM base más FinePhrase CPT, con hiperparámetros y presupuestos exactos), sirve como ejemplo completo y reproducible de un ciclo de preentrenamiento en Apple Silicon.
- Pruebas de infraestructura de inferencia MLX: su tamaño reducido y la inclusión de la implementación completa permiten verificar instalaciones de `mlx>=0.32`, `transformers>=5` y `huggingface_hub`, y medir latencias de referencia en hardware de consumo.
- Evaluación de pipelines de benchmarks: el repositorio incluye los ficheros de resultados en `evals/` y el protocolo de evaluación (lm-eval 0.4.12, `acc_norm`, zero few-shot), lo que facilita reproducir y auditar la metodología en tareas como HellaSwag, ARC y PIQA.
- Generación de texto exploratoria en inglés con vocabulario muy limitado: adecuado para estudiar el comportamiento de un tokenizador de 2.048 tokens y de embeddings compartidos en tareas de continuación de texto breve.
- Estudio de la contribución de la componente de identidad en la atención: XSA permite comparar, frente a una atención causal estándar, el efecto de eliminar la proyección sobre el valor del token actual, en un modelo donde el coste de cada experimento es muy bajo.
- Base para ajuste fino experimental: al ser un checkpoint pequeño con licencia CC-BY-4.0, puede usarse como punto de partida para probar técnicas de ajuste o destilación en dominios muy restringidos y con recursos mínimos.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot, precisión normalizada, split completo; no verificados):

| Benchmark | Ejemplos | Nero XS |
|---|---:|---:|
| HellaSwag | 10.042 | 27,38 % |
| ARC-Easy | 2.376 | 30,98 % |
| ARC-Challenge | 1.172 | 20,73 % |
| PIQA | 1.838 | 53,86 % |
| ArithMark-3 | 1.000 | 32,10 % |
| Media no ponderada | — | 33,01 % |

HellaSwag, ARC y PIQA se evaluaron con `lm-eval` 0.4.12 usando verosimilitud exacta de continuación, cero ejemplos few-shot y `acc_norm`. ArithMark-3 usó el protocolo oficial de continuación con tokenización independiente y `acc_norm`. Los ficheros de resultados en bruto están en `evals/`. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB y el modelo tiene 2.996.480 parámetros, por lo que la huella en memoria es del orden de decenas de megabytes en precisión nativa.
- GPU recomendadas: el modelo está implementado en MLX, orientado a Apple Silicon (chips de la serie M). No se declara soporte para GPU NVIDIA.
- Cabe en GPU de consumo: sí, con amplio margen; cualquier equipo Apple Silicon con MLX instalado puede ejecutarlo.
- Opciones de despliegue: MLX (implementación propia `modeling_nero_xs_mlx.py` con `load_model` y `generate`). No es un checkpoint compatible directamente con `AutoModelForCausalLM` de Transformers. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de la misma categoría. Como referencia de escala, el modelo se sitúa en el rango de los modelos de investigación por debajo de tres millones de parámetros, para los que no se dispone de datos comparativos en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nero XS | 2.996.480 | No disponible (entrenado a 256) | CC-BY-4.0 | Hugging Face, formato MLX |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Escala muy reducida: con 2.996.480 parámetros, la competencia lingüística general es mínima; los propios resultados del autor (media no ponderada del 33,01 %) deben interpretarse como diferencias frente a líneas base aleatorias, no como capacidad de lenguaje amplia.
- Riesgo alto de alucinación y de texto incoherente en generaciones largas, dado el tamaño del modelo y el vocabulario de 2.048 tokens.
- Solo inglés: no hay soporte declarado de otros idiomas.
- Longitud de contexto: entrenado con secuencia de 256; no se especifica la ventana máxima efectiva en inferencia.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia.
- Compatibilidad: no es un checkpoint drop-in de `AutoModelForCausalLM`; requiere la implementación MLX incluida en el repositorio y la librería `mlx`, lo que limita su despliegue fuera de Apple Silicon.
- Sesgos: no se documentan análisis de sesgos; el entrenamiento sobre DCLM y FinePhrase puede heredar los sesgos de esos corpus.
- Resultados de benchmarks no verificados (`verified: false`) y sin comparación con líneas base publicadas en la model card.
- La model card está truncada en la información proporcionada (sección de linaje de datos), por lo que pueden faltar detalles de entrenamiento o evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/j0no12/Nero-XS
- Dataset de continuación de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/finephrase
- Dataset de evaluación ArithMark-3: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Repositorio MLX: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
