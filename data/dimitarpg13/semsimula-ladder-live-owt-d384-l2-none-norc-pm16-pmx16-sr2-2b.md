# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-2b

## Resumen

PMX-K16-2B es un modelo de lenguaje de investigación de 76,6 millones de parámetros entrenado por dimitarpg13 sobre OpenWebText. No es un transformer: pertenece a la familia "semsimula" de modelos conservativos, en los que la dinámica de estados se formula como un sistema lagrangiano con potencial escalar e integrada exactamente mediante un integrador BAOAB. Este checkpoint concreto añade dieciséis pozos de Poisson ("poisson-mode wells") integrados en el flujo amortiguado, sobre una base de dos capas con fuerza de pares, y se entrena durante 2,13 mil millones de tokens.

Su relevancia es metodológica: forma parte de un estudio en escalera (ladder study) con predicciones pre-registradas. Con los mismos datos, lotes, ventanas de evaluación, calendario de learning rate y semilla que su gemelo sin pozos (SR2-2B), el modelo alcanza una perplejidad asentada de 43,34 en OpenWebText (bloque 512) frente a 48,59 de SR2-2B, una diferencia de 0,114 nats (−10,8 % en perplejidad). El resultado contradice una de las predicciones pre-registradas (la ganancia crece en vez de reducirse al cuadruplicar los tokens).

El modelo es de sólo texto, en inglés, con licencia CC-BY-4.0, y su propósito es la ablación de mecanismos, no el despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje conservativo basado en mecánica lagrangiana, sin bloque de atención, con integrador exacto BAOAB y potencial gaussiano anisótropo con dieciséis pozos de Poisson (árbol de etiquetas: *conservative-language-model*, *non-transformer*, *no-attention-block*, *fock-space*, *riemannian-geometry*) |
| Parámetros totales | 76.578.318 (35.427.080 en el banco Vθ de ocho pozos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; las evaluaciones se realizan con bloque de 512 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería: pytorch); tamaño del repo: 3,1 GB |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atención por una dinámica de partículas conservativa: el potencial escalar anisótropo define fuerzas (incluida una fuerza de pares entre componentes) y la evolución temporal se integra con el esquema BAOAB, un integrador exacto para el flujo amortiguado. Los registros de modo de Poisson ("poisson-mode registers") aportan dieciséis pozos cuyo conocimiento se integra de forma exacta en la dinámica; estos pozos añaden 6.208 parámetros respecto a SR2-2B, pero concentran 35,4 millones en el banco Vθ de ocho pozos. Las etiquetas de la model card mencionan además geometría de Riemann, geodésicas y métrica de Jacobi como marco formal.

El entrenamiento usa 2.129.920.000 tokens exactos (130.000 pasos × 32 × 512), con ventanas aleatorias de un pool de 2.000 millones de tokens de OpenWebText, idéntico al de SR2-2B y al GPT-2 emparejado. No se reporta RLHF, DPO ni ajuste por preferencias. Se trata de un experimento pre-registrado con cuatro umbrales sobre la perplejidad asentada y la ganancia de decaimiento: WT1, WT3 y WT4 se cumplen, y WT2 falla porque la ventaja de los pozos crece (0,114 nats frente a 0,073 nats con 0,53 mil millones de tokens).

## Capacidades

- Generación de texto autorregresiva en inglés, evaluada por perplejidad sobre OpenWebText.
- Modelado de lenguaje a nivel de token con ventanas de 512 tokens en la evaluación publicada.
- Investigación en ablación de mecanismos: comparación emparejada por paso frente a SR2-2B.
- Sin capacidad reportada de tool calling ni function calling.
- Sin modo de razonamiento (thinking) ni capacidades de visión o audio.
- Sin capacidades multilingües: sólo inglés.
- Sin soporte de agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Estudio de ablación arquitectónica: usar el checkpoint como brazo experimental de PMX-K16 frente a SR2-2B manteniendo constantes datos, lotes, semilla y calendario; su valor está precisamente en el control experimental.
- Reproducción de resultados pre-registrados: comparar la perplejidad asentada (43,34) con los umbrales WT1-WT4 publicados en las notas del repositorio semsimula-paper.
- Línea base para experimentos de dinámica conservativa: punto de partida para añadir o retirar pozos de Poisson y medir el efecto en la pérdida de validación.
- Investigación de integradores: validar el esquema BAOAB como integrador exacto en un modelo de 76,6 millones de parámetros con datos de tamaño medio.
- Benchmark de referencia en estudios de escalado en tokens: sirve como punto de 2,13 mil millones de tokens en la serie de la escalera, comparable con PMX-K16 (0,53 mil millones) y GPT-2 emparejado.
- Docencia e investigación sobre modelos de energía: ejemplo ejecutable de modelo de lenguaje con energía basada en potencial escalar, útil para ilustrar formulaciones no transformer.

## Benchmarks y rendimiento

Resultados declarados por el autor (metadatos `model-index`, no verificados):

| Modelo | Capas | Tokens | PPL asentada (OpenWebText val, bloque 512) | Diferencia frente a PMX-K16-2B |
|---|---:|---:|---:|---:|
| PMX-K16-2B (este modelo) | 2 | 2,13B | 43,34 | — |
| SR2-2B | 2 | 2,13B | 48,59 | −10,8 % |
| PMX-K16 | 2 | 0,53B | 54,24 | −20,1 % |
| SR2 | 2 | 0,53B | 58,32 | −25,7 % |
| GPT-2 emparejado (G2B) | 8 | 2,13B | 42,69 | +1,5 % |
| SR2-NP-L8-2B | 8 | 2,13B | 38,90 | +11,4 % |

Detalles: la PPL asentada de 43,34 es la media de las tres últimas evaluaciones (43,18; 43,83; 43,02); la mejor fue 42,27 en el paso 126.500 y la final 43,02. La ganancia frente a SR2-2B es de 0,114 nats; con 0,53B tokens era de 0,0726 nats. La ganancia de decaimiento es de 0,186 nats (por debajo de los 0,220 de SR2-2B). No se publican MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 76,6 millones de parámetros en FP32 (unos 306 MB de pesos) y el repo de 3,1 GB, la inferencia cabe holgadamente en GPUs de consumo, pero no se documentan cifras medidas.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con 4-8 GB de VRAM debería ser suficiente, si bien no se especifica.
- GPU de consumo: presumiblemente sí (cualquier RTX), aunque no está confirmado en la información proporcionada.
- Opciones de despliegue: librería PyTorch es la única referencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL OpenWebText | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|
| PMX-K16-2B | 76,6M | bloque 512 en eval | 43,34 | CC-BY-4.0 | HF (0 descargas) |
| SR2-2B | 76,57M | bloque 512 en eval | 48,59 | CC-BY-4.0 (según repo) | HF |
| GPT-2 emparejado (G2B) | 33,7M | no disponible | 42,69 | CC-BY-4.0 (según repo) | HF |
| SR2-NP-L8-2B | no disponible | no disponible | 38,90 | CC-BY-4.0 (según repo) | HF |

## Limitaciones y advertencias

- Es un artefacto de investigación con 0 descargas y 0 likes; no hay batería de evaluación más allá de la perplejidad en OpenWebText.
- Sólo inglés y sin datos sobre robustez multilingüe o de dominio general.
- Riesgo de alucinación no evaluado; no se han publicado pruebas de generación cualitativa.
- El resultado WT2 falló: la predicción de que la ventaja se reduciría con más tokens no se cumplió, y el propio autor señala que parte del crecimiento puede deberse a que SR2-2B se ralentiza en el pico de learning rate, algo que una sola ejecución no puede separar.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo no está diseñado ni validado para producción.
- No se especifican requisitos de hardware ni soporte para motores de inferencia optimizados; la dependencia de PyTorch y de un integrador personalizado complica el despliegue estándar.
- La etiqueta de verificación de los benchmarks es `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-2b
- SR2-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- PMX-K16 (0,53B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- SR2 (0,53B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 emparejado a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- SR2-NP-L8-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- Colección de la serie de 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Nota de predicciones pre-registradas: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/PMX_K16_at_2B_Two_Layers.md
- Notas de la serie de 2B tokens: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Two_Billion_Token_Runs.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
