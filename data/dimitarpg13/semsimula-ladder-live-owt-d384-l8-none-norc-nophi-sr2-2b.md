# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b

## Resumen

SR2-NP-L8-2B es un modelo de lenguaje de investigación de 76,6 millones de parámetros desarrollado por dimitarpg13 dentro de la línea "semsimula" (simulación semántica). No es un transformer: se trata de un modelo conservativo basado en un potencial escalar y mecánica lagrangiana, con integración exacta (esquemas cfc/BAOAB) y geometría riemanniana mediante métrica de Jacobi. El modelo tiene ocho capas, anchura 384, no usa bloque de atención ni fuerza de pares ("no-pair-force"), y opera en espacio de Fock con potencial gaussiano anisotrópico.

El problema que aborda es de investigación fundamental: comprobar si un núcleo conservativo de ocho capas puede igualar o superar a un GPT-2 de arquitectura y presupuesto de tokens comparables en modelado de lenguaje. Entrenado sobre 2,13 mil millones de tokens de OpenWebText (130.000 pasos × 32 × 512), el modelo alcanza una perplejidad de validación asentada de 38,90 a bloque 512, un 8,9 % por debajo del GPT-2 emparejado en capas, anchura y tokens (42,69) y un 4,5 % por encima del GPT-2 emparejado en parámetros (37,22). Es relevante como evidencia experimental de que las arquitecturas no-transformer conservativas pueden escalar con tokens y acercarse a la paridad con transformers a igualdad de cómputo, aunque sin alcanzarla todavía a igualdad de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer (potencial escalar lagrangiano, espacio de Fock, integrador exacto cfc/BAOAB, métrica de Jacobi); 8 capas, anchura 384; sin bloque de atención |
| Parametros totales | 76.594.057 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluación y entrenamiento a bloque 512) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch; sin versiones GGUF publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; repositorio de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atención por un núcleo conservativo: un potencial escalar compartido entre capas, canales de contexto y embeddings también compartidos, de modo que las ocho capas solo difieren en sus códigos de profundidad y puertas de registro (que no tienen camino hacia los tokens con el canal inverso desactivado). La dinámica se integra con un esquema exacto (cfc/BAOAB) y geometría riemanniana con métrica de Jacobi, con potencial gaussiano anisotrópico. El modelo es "fully conservative" (sin fuerza de pares) y se entrenó con gradientes vivos ("live gradients").

El entrenamiento cubrió exactamente 2.129.920.000 tokens (130.000 pasos × 32 × 512) sobre OpenWebText, unos 28 tokens por parámetro, con el mismo calendario de learning rate del modelo de 0,53 mil millones de tokens estirado a la ejecución larga. Se ejecutó en cinco sesiones de Colab (cuatro en A100 80 GB y una en G4), reanudando desde el autosave con estado del optimizador y muestreador de lotes. Hubo un paso omitido (59.034) por gradiente no finito debido a un underflow en la lectura de registro (sin camino hacia los tokens); la lectura se corrigió desde la sesión 4 sin cambiar los logits. Se realizaron 26 auditorías de fuga (SCAF) cada 5.000 pasos: 25 resultaron limpias y la única marcada como LEAK (paso 85.000) se atribuyó a redondeo en TF32, confirmándose no-fuga al repetirla en CPU (τ = +4,8e-7 en float32 y −8,9e-16 en float64).

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`), evaluada a nivel de perplejidad sobre OpenWebText.
- Modelado de lenguaje puro: no se documentan capacidades de razonamiento, código o matemáticas más allá de la perplejidad de validación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (etiqueta `language: en`).
- Sin capacidades especiales documentadas (no hay modo thinking, visión ni audio).
- Modelo claramente orientado a investigación: mecanismo de ablación dentro de un estudio escalonado ("ladder study") pre-registrado.

## Casos de uso

- Investigación en arquitecturas no-transformer: comparar su perplejidad asentada (38,90 a 2,13B tokens) con GPT-2 emparejados para estudiar si los núcleos conservativos escalan con tokens. Es su propósito principal.
- Estudio de ablaciones controladas: al compartir presupuesto exacto de tokens, capas (8) y anchura (384) con modelos de referencia, sirve para aislar el efecto de mecanismos concretos (fuerza de pares, canal inverso, número de capas).
- Reproducción de experimentos pre-registrados: la documentación de salud de ejecución, auditorías de fuga y checkpoints intermedios facilita reproducir o auditar el entrenamiento.
- Análisis de estabilidad numérica en integradores exactos (cfc/BAOAB) y geometría riemanniana: los incidentes documentados (underflow en registro, redondeo TF32) son material de estudio para implementaciones de física en modelos de lenguaje.
- Base para experimentos de escalado a mayor presupuesto de tokens: con 28 tokens por parámetro, el modelo invita a extender el entrenamiento y medir la convergencia hacia la paridad con GPT-2 emparejado en parámetros.
- Benchmark de referencia en estudios de modelado de lenguaje de baja escala (sub-100M parámetros): útil en entornos académicos con recursos limitados (entrenado en A100 80 GB y sesiones gratuitas de Colab).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Tokens | Parámetros | PPL asentada (bloque 512) | Relación con este modelo |
|---|---:|---:|---:|---:|
| **SR2-NP-L8-2B (este modelo)** | 2,13B | 76,6M | **38,90** | — |
| SR2-NP-L8 (mismo modelo a 0,53B) | 0,53B | 76,6M | 49,27 | −21,0 % |
| SR2-2B (2 capas con fuerza de pares) | 2,13B | 76,6M | 48,58 | −19,9 % |
| GPT-2 emparejado en capas (G2B, 8 capas) | 2,13B | 33,7M | 42,69 | −8,9 % |
| FF14-2B (GPT-2 emparejado en parámetros) | 2,13B | 76,6M | 37,22 | +4,5 % |
| GPT-2 emparejado a 0,53B (W2) | 0,53B | 33,7M | 48,37 | −19,6 % |
| FF14 (parámetros emparejados a 0,53B) | 0,53B | 76,6M | 44,07 | −11,7 % |

La puntuación asentada (38,90) es la media de las tres últimas evaluaciones (38,81; 39,36; 38,53); la mejor fue 37,91 en el paso 126.500 y la final 38,53. No hay otros benchmarks (MMLU, HumanEval, GSM8K) publicados: solo perplejidad en validación de OpenWebText a bloque 512.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; con 76,6M parámetros en fp32 (unos 306 MB de pesos) más estados de integración, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se realizó en A100 80 GB (cuatro sesiones) y Google Colab G4 (una sesión); para inferencia basta una GPU consumer moderna.
- Cabe en RTX 4090, RTX 3090 y GPUs de gama media (8 GB o menos).
- Opciones de despliegue: pesos PyTorch con código específico del autor (integrador cfc/BAOAB, no es un modelo estándar de transformers); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-NP-L8-2B (este modelo) | 76,6M | No disponible | 38,90 (2,13B tokens) | CC-BY-4.0 | Hugging Face, PyTorch |
| GPT-2 emparejado en capas (G2B) | 33,7M | No disponible | 42,69 (2,13B tokens) | No disponible | Hugging Face (collection del autor) |
| FF14-2B (GPT-2 emparejado en parámetros) | 76,6M | No disponible | 37,22 (2,13B tokens) | No disponible | Hugging Face (collection del autor) |
| SR2-2B (2 capas con fuerza de pares) | 76,6M | No disponible | 48,58 (2,13B tokens) | CC-BY-4.0 | Hugging Face (collection del autor) |

La comparativa se restringe a los modelos de la misma familia experimental; no hay datos de modelos externos comparables en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación experimental: no es un modelo de producción, no tiene ajuste por instrucciones ni RLHF documentado.
- Solo inglés y solo modelado de lenguaje; no se documentan capacidades de código, matemáticas o razonamiento.
- Perplejidad declarada por el autor con `verified: false`; evaluada en el fichero de validación propio de la "ladder", no en un banco estándar externo.
- No alcanza la paridad con el GPT-2 emparejado en parámetros (ratio 1,045, con CP14 y CP15 fuera de objetivo): a igual tamaño, el transformer conserva ventaja.
- Riesgo de alucinación no evaluado en la información disponible.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; no obstante, el propósito declarado es investigación.
- La implementación requiere el código específico (integrador exacto, geometría riemanniana); la compatibilidad con ecosistemas estándar no está documentada.
- Incidentes de entrenamiento documentados (un paso omitido por underflow, redondeo TF32 en auditoría) sugieren sensibilidad numérica del integrador.
- Ventana de contexto: los experimentos se hicieron a bloque 512; la longitud de contexto máxima no está declarada.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- Colección 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Colección Gen 3 (ladder 0,53B): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- SR2-NP-L8 (0,53B): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- GPT-2 emparejado en capas (2B): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- GPT-2 emparejado en parámetros FF14 (2B): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-2b
- GPT-2 emparejado en parámetros FF14 (0,53B): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
