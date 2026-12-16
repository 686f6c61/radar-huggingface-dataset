# AAJ007/bitcut-qwen2.5-0.5b-gsm8k-adapters

## Resumen

`AAJ007/bitcut-qwen2.5-0.5b-gsm8k-adapters` es un artefacto de investigación publicado por A. Adarsh Jagannath (usuario AAJ007) que contiene adaptadores de bajo rango basados en un método propio llamado BitCut, aplicados sobre el modelo Qwen2.5-0.5B-Instruct. El objetivo del experimento, pre-registrado, era comprobar si un conjunto muy reducido de direcciones en las capas MLP podía transportar señal de corrección en tareas de razonamiento aritmético (GSM8K) a partir de retroalimentación binaria sí/no.

El resultado es explícitamente negativo: todos los adaptadores publicados empeoran el rendimiento del modelo base en GSM8K. El autor los publica como evidencia reproducible de un fallo, no como pesos utilizables. La model card incluye la etiqueta `not-for-use` y advierte de que no deben emplearse en producción ni en experimentos que esperen mejorar el modelo.

El interés de esta ficha es, por tanto, documentar un caso de transparencia científica en IA open source: un resultado negativo pre-registrado, con métricas concretas y código para reconstruir los adaptadores a partir de una semilla, sobre un modelo base pequeño (0,5 mil millones de parámetros) y ampliamente disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptadores BitCut en las capas MLP (`down_proj`) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); el adaptador añade K coeficientes compartidos entre las 24 capas (K = 8 o K = 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (coeficientes θ y codigo); el modelo base Qwen2.5-0.5B-Instruct es Apache-2.0 y no se redistribuye |
| Formato de pesos | JSON (`adapters.json`) con los coeficientes θ; script Python (`adapter.py`) que reconstruye las direcciones desde semilla y carga el modelo base |

## Arquitectura y entrenamiento

El adaptador no modifica la arquitectura del transformer de Qwen2.5-0.5B-Instruct. En cada capa decodificadora *l* se añade una perturbación de bajo rango a la proyección descendente del MLP: `down_proj(x) += Σ_k θ_k (x·v_lk) u_lk`, donde `u_lk` y `v_lk` son vectores unitarios aleatorios fijos generados con `torch.Generator().manual_seed(1234 + l)`. El vector θ de K coeficientes es compartido por las 24 capas, de modo que el adaptador completo son solo K números (8 o 32).

El entrenamiento consistió en ajustar θ por máxima probabilidad a posteriori (MAP) sobre las 32.768 etiquetas de corrección de un pool de 4.096 prompts de GSM8K, lo que constituye el adaptador `all_label`, el techo contra el que se comparó la señal pre-registrada. El adaptador BitCut aprendido (K = 32, semilla 0) se entrenó con el procedimiento BitCut, pero sus coeficientes exactos no se conservaron: vivían en un `runs.csv` por checkpoint en un pod GPU que se eliminó tras la fase 2, por lo que no se pueden recuperar sin volver a ejecutar el pipeline. No se aplicó RLHF ni DPO; el entrenamiento es puramente de ajuste de coeficientes sobre etiquetas binarias.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento aritmético y resolución de problemas de matemáticas de primaria (GSM8K), aunque el adaptador degrada esta capacidad en lugar de mejorarla.
- Re-ranking de respuestas muestreadas mediante log-probabilidad, evaluado en el experimento (sin mejora frente al modelo base).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card declara únicamente inglés.

## Casos de uso

- Reproducción de resultados negativos en investigación: el repositorio permite verificar que un adaptador de K = 8 o K = 32 direcciones aleatorias en las capas MLP no transporta señal de corrección en GSM8K, cargando `adapter.py` y comparando la precisión de re-ranking con el modelo base (47,9 %).
- Auditoría de experimentos pre-registrados: sirve como ejemplo de trazabilidad científica, con pre-registro, resultados publicados y código para reconstruir los adaptadores desde semilla.
- Estudio de métodos de post-entrenamiento con retroalimentación binaria: los coeficientes θ permiten analizar cómo se comporta un ajuste MAP sobre 32.768 etiquetas de corrección frente a un modelo base.
- Docencia sobre evaluación de adaptadores de bajo rango: el caso ilustra por qué un adaptador con norma pequeña (6,0 en `all_label_K32`) puede degradar la precisión codiciosa de 46,2 % a 35,6 %.
- Análisis de sensibilidad a la inicialización: las direcciones aleatorias fijadas por semilla permiten estudiar la varianza del efecto del adaptador sin reentrenar.
- Referencia para el diseño de puertas de señal (signal gates): el fallo de la puerta pre-registrada (que exigía al menos 2 puntos de mejora) documenta cómo definir criterios de éxito antes de ejecutar el experimento.

## Benchmarks y rendimiento

GSM8K test, 1.319 problemas.

| Metodo | Precision de re-ranking (8 respuestas muestreadas) |
|---|---|
| Modelo base, log-probabilidad sin adaptador | 47,9 % |
| `all_label_K8` | 47,8 % |
| `all_label_K32` | 47,3 % |

| Adaptador | Precision codiciosa | Ganadas / perdidas vs base |
|---|---|---|
| Ninguno (base) | 46,2 % | — |
| `all_label_K32` (norma 6,0) | 35,6 % | +93 / −233 |
| BitCut aprendido, K = 32, semilla 0 (norma 138) | 1,5 % | +12 / −602 |

Fase 3 (direcciones construidas a partir de datos etiquetados en 512 prompts de validación): re-ranking de 47,1 % (K = 8) y 47,3 % (K = 32) frente a 47,9 % del base; falló la misma puerta de señal en ambos K y no se ejecutó prueba de transferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 0,5 mil millones de parámetros cabe holgadamente en GPU de consumo (del orden de 1-2 GB en FP16/BF16, menos con cuantización).
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) es suficiente; también A100/H100 si se quiere reproducir el pipeline completo de fase 2.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: `transformers` (el script `adapter.py` carga el modelo base y aplica el adaptador); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AAJ007/bitcut-qwen2.5-0.5b-gsm8k-adapters` | 0,5 B + K coeficientes | No disponible | 46,2 % (base) / 35,6 % (`all_label_K32`) / 1,5 % (BitCut) | MIT (θ y codigo); base Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (modelo base) | 0,5 B | No disponible | 46,2 % (codiciosa, segun este experimento) | Apache-2.0 | Hugging Face |
| Adaptadores LoRA convencionales sobre Qwen2.5-0.5B | Variable | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos comparativos de benchmarks para alternativas en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que no se usen estos adaptadores: todos empeoran el rendimiento del modelo base en GSM8K.
- El adaptador BitCut aprendido (K = 32) colapsa la precisión codiciosa de 46,2 % a 1,5 %; sus coeficientes exactos no se conservaron y no se pueden reproducir sin volver a ejecutar el pipeline en GPU.
- El adaptador `all_label_K32` reduce la precisión codiciosa en 10,6 puntos (de 46,2 % a 35,6 %).
- La puerta de señal pre-registrada falló en las fases 2 y 3: las direcciones aleatorias o construidas a partir de datos no transportan señal de corrección en el rango K = 8 y K = 32.
- Es un preprint no revisado por pares; la model card indica que se escribió con ayuda de un asistente de IA bajo dirección del autor.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: heredado del modelo base Qwen2.5-0.5B-Instruct; no se documenta análisis específico.
- Limitaciones de idioma: solo inglés.
- Restricciones de licencia: los coeficientes θ y el código son MIT; el modelo base Qwen2.5-0.5B-Instruct es Apache-2.0 y no se redistribuye en este repositorio.
- Caveat para producción: artefacto de investigación con etiqueta `not-for-use`; no debe integrarse en sistemas productivos.

## Enlaces

- Hugging Face: https://huggingface.co/AAJ007/bitcut-qwen2.5-0.5b-gsm8k-adapters
- Repositorio GitHub LastAsk & BitCut: https://github.com/AdarshJ173/lastask
- Resultados (RESULTS.md): https://github.com/AdarshJ173/lastask/blob/main/RESULTS.md
- Paper: https://adarshj173.github.io/lastask/paper/
- Pre-registro: https://github.com/AdarshJ173/lastask/blob/main/PREREGISTRATION.md
- Dataset de resultados: https://huggingface.co/datasets/AAJ007/lastask-bitcut-results
- Modelo LastAsk MovieLens: https://huggingface.co/AAJ007/lastask-movielens-1m
- Demo Space: https://huggingface.co/spaces/AAJ007/lastask-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
