# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi` (identificador interno VF0) es un modelo de lenguaje de investigación de 76.434.307 parámetros desarrollado por el usuario dimitarpg13 dentro del programa "semsimula", una línea de trabajo que sustituye el bloque de atención transformer por una dinámica conservativa derivada de un potencial escalar y formulada con mecánica lagrangiana sobre geometría riemanniana (métrica de Jacobi). El modelo se entrena sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens y una longitud de bloque de 512, y no utiliza red de puntuación (score network), enrutado top-k ni potencial de pares: la única interacción entre tokens se produce a través de cinco canales de contexto enrutados por contenido (ξ).

Su relevancia es metodológica más que de producto. Forma parte de un estudio factorial pre-registrado ("ladder study") de generación 3 que aísla dos mecanismos: el paso de modo rígido (split frente a flujo amortiguado exacto) y la fuerza de pares enrutada. Esta celda concreta (VF0) mide el coste de entrenar sin fuerza de pares, y reporta una perplejidad de validación asentada de 61,06 en el bloque 512, un 5,7 % peor que F3.1 (57,76) pero un 22,6 % peor que el brazo transformer GPT-2 emparejado en parámetros (49,81).

El modelo es experimental, solo en inglés, con licencia CC-BY-4.0 y librería PyTorch, y no está pensado para despliegue en producción sino para ablaciones reproducibles de mecanismos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion: modelo de lenguaje conservativo (campo de potencial escalar) con formulacion lagrangiana y metricas riemannianas (jacobi metric), integracion mediante cfc y BAOAB, potencial gaussiano anisotropo, espacio de Fock; 76.434.307 parametros |
| Parametros totales | 76.434.307 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de bloque usada en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (repo de 0,9 GB; safetensors no confirmado) |

## Arquitectura y entrenamiento

La arquitectura pertenece a la familia "conservative language model": en lugar de capas de autoatención, el modelo define un potencial escalar anisotrópico y gaussiano sobre el espacio de estados de los tokens y evoluciona la representación mediante dinámica lagrangiana sobre una variedad riemanniana con la métrica de Jacobi. La integración se hace con esquemas de splitting cfc y BAOAB, y el entrenamiento emplea "live gradients" (diferenciación a través del integrador). Esta variante concreta, etiquetada como `none-norc-nophi`, elimina el término de fuerza de pares (potencial V_φ), la cabeza de score asociada y su escala por capa: los tokens solo se influyen mutuamente mediante cinco canales de contexto con enrutado por contenido (ξ). El paso de modo rígido es de tipo "split", y el modelo se describe como totalmente conservativo.

El entrenamiento se realizó desde cero sobre `Skylion007/openwebtext` con exactamente 532.480.000 tokens (32.500 pasos × 32 de lote × 512 de bloque), el mismo corpus, tokenizador, calendario, lotes y semilla que F3.1. El run se entrenó en una GPU de 102 GB con un pico de 14,8 GB (18,9 GB incluyendo evaluación) y 0,81 s por paso con evaluaciones; la norma global del gradiente superó 1,0 en 5 de las 650 mediciones registradas, todas entre los pasos 20.500 y 22.650 cerca del inicio del decaimiento (máximo 1,36), sin disparadores de watchdog ni de picos. No se documenta uso de RLHF, DPO ni instrucción; es un modelo de preentrenamiento base.

## Capacidades

- Generacion de texto autorregresiva sobre contextos de hasta 512 tokens en ingles.
- Modelado de lenguaje puro: el uso previsto es la evaluacion de perplejidad y las ablaciones de mecanismo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes, planificacion multi-paso ni modo de razonamiento extendido (etiquetas think no presentes).
- No se documenta capacidad multilingue: solo ingles.
- No se documenta vision, audio ni multimodalidad.
- Capacidad especial: mecanismo de ablacion reproducible, con entrenamiento pre-registrado y comparativa factorial controlada (paso de modo rigido × fuerza de pares).

## Casos de uso

- Investigacion sobre arquitecturas sin atencion: el modelo sirve como celda VF0 en un diseno factorial 2×2 (paso split o flujo exacto × con o sin fuerza de pares) para medir la contribucion aislada de cada mecanismo con presupuesto de tokens identico.
- Reproduccion de estudios pre-registrados: las predicciones VF-a, VN1 y VN2 se registraron antes del entrenamiento, de modo que el modelo permite verificar hipotesis declaradas a priori sobre el valor de la fuerza de pares.
- Evaluacion de modelos conservativos de lenguaje: se puede comparar su perplejidad de validacion en OpenWebText (bloque 512) frente a variantes como F3.1, SR2, SR2-NP y un GPT-2 emparejado en parametros.
- Estudio de la relacion entre "reliance" y valor entrenado: al desactivar la fuerza de pares en entrenamiento se mide cuanto del 0,282 nats de dependencia observado en F3.1 se recupera (aqui 0,056 nats, aproximadamente una quinta parte).
- Analisis de estabilidad del entrenamiento: los registros de norma de gradiente, pico de memoria (14,8 GB) y tiempo por paso (0,81 s) sirven de referencia para estimar costes de otras variantes de la escalera.
- Experimentos academicos de incorporacion de fisica en modelos de lenguaje: el uso de metricas de Jacobi, geodesicas riemannianas y espacio de Fock puede servir de base para TFM, tesis o articulos sobre alternativas al transformer.
- Generacion de texto cualitativa en ingles: al ser un pipeline `text-generation`, puede usarse para inspeccionar cualitativamente el comportamiento del mecanismo conservativo, sin expectativas de calidad de producto.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados):

| Modelo | Paso de modo rigido | Fuerza de pares | Parametros | PPL asentada | Diferencia vs este modelo | vs GPT-2 (1,000×) |
|---|---|---:|---:|---:|---:|---:|
| este modelo (VF0) | split | ninguna | 76.434.307 | 61,06 | — | 1,226× |
| F3.1 | split | entrenada | 76.572.110 | 57,76 | +5,7 % | 1,160× |
| SR2 | flujo amortiguado exacto | entrenada | 76.572.110 | 58,32 | +4,7 % | 1,171× |
| SR2-NP | flujo amortiguado exacto | ninguna | 76.434.307 | 58,51 | +4,4 % | 1,175× |
| gpt2-matched | — | — | no disponible | 49,81 | +22,6 % | 1,000× |

Detalles de evaluacion en OpenWebText, split `validation`, bloque 512:

- La PPL asentada es la media de las tres ultimas evaluaciones de 500 pasos en el bloque 512 (61,01; 61,10; 61,08).
- Mejor valor observado: 59,23 en el paso 31.000, descrito por el autor como una evaluacion baja aislada; las tres siguientes leen en torno a 61.
- Las predicciones pre-registradas dan VF-a HIT (v₀ = 0,056 frente a umbral ≥ 0,03), VN1 HIT (v₀ = 0,056 frente a umbral ≤ 0,141) y VN2 MISS (se esperaba 58,51 o menos).
- El margen de VF-a es de aproximadamente dos errores estandar (dispersión de evaluaciones ~0,015 nats; error estandar de la diferencia de medias ~0,012 nats).
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 0,9 GB en PyTorch, lo que sugiere que la inferencia en precision de entrenamiento cabe holgadamente en GPUs consumer de 8-16 GB, aunque el dato no esta confirmado en la informacion proporcionada.
- Memoria de entrenamiento documentada: pico de 14,8 GB (18,9 GB con evaluacion) sobre una GPU de 102 GB, con 0,81 s por paso incluyendo evaluaciones.
- GPU recomendadas: el autor entrenó en una GPU de 102 GB (clase H100/H200 o A100 de 80 GB no especificado); para inferencia no se indica modelo concreto.
- Cable en GPU consumer: probable por tamano (76,4 M de parametros, repo de 0,9 GB), pero no confirmado explicitamente.
- Opciones de despliegue: no se documentan; el `library_name` es PyTorch y el pipeline es `text-generation`. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en inferencia; en entrenamiento, 0,81 s por paso con evaluaciones en la GPU citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| este modelo (VF0) | 76.434.307 | 512 | 61,06 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| F3.1 | 76.572.110 | 512 | 57,76 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| SR2 | 76.572.110 | 512 | 58,32 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| SR2-NP | 76.434.307 | 512 | 58,51 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| gpt2-matched | no disponible (emparejado en parametros) | no disponible | 49,81 | no disponible | Hugging Face (dimitarpg13) |

La familia semsimula de generacion 3 comparte corpus, tokenizador, presupuesto de tokens y lotes de validacion, por lo que las diferencias de PPL son atribuibles a los mecanismos ablacionados. El brazo transformer emparejado en parametros queda un 22,6 % por debajo en PPL (mejor) que esta variante.

## Limitaciones y advertencias

- Modelo puro de investigacion: el autor lo etiqueta como `research`, sin fine-tuning de instrucciones ni de seguridad; no es apto para uso en produccion sin evaluacion adicional.
- Sesgos: hereda los sesgos de OpenWebText, sin filtrado ni mitigacion documentados.
- Riesgo de alucinacion: alto por ser un LM base sin alineamiento; no hay datos de evaluacion de factualidad.
- Contexto muy corto: 512 tokens, insuficiente para casos de uso que requieran ventanas largas.
- Idioma: solo ingles; no hay evaluacion multilingue.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero al ser resultados no verificados y de investigacion conviene revisar terminos del dataset OpenWebText y del codigo asociado.
- Rendimiento inferior al transformer emparejado: 61,06 frente a 49,81 de PPL (22,6 % peor), por lo que no compite en calidad de generacion con GPT-2 de tamano similar.
- Datos de benchmark no verificados (`verified: false`) y declarados por el autor; las cifras de PPL provienen de una unica ejecucion.
- Requiere codigo personalizado para cargar el modelo: no es un `transformers` estandar ni hay formato GGUF documentado.
- Sin datos de cuantizacion, tool calling, agentes ni despliegue en servidores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi
- F3.1 (con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- F3.1-mix: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-vfmix
- Arm GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3 (escalera de gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Coleccion Gen 3 mean-field pair force: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Nota VF0 (configuracion y puntuacion): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/VF0_F31_Without_Pair_Force.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
