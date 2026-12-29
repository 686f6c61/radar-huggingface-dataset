# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2` (abreviado L8-PMX-K16-NP) es un modelo de lenguaje de investigación de 76,6 millones de parámetros desarrollado por el usuario dimitarpg13 dentro de la familia semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo (energy-based) con formulación lagrangiana, integrador exacto de modos rígidos amortiguados y 16 pozos de modo de Poisson (PMX-K16), sin bloque de atención ni fuerza de pares enrutada.

Resuelve un problema de investigación concreto: medir, de forma pre-registrada y emparejada por paso, cuánto aportan los pozos de potencial y la profundidad en una arquitectura conservativa entrenada con presupuesto de tokens idéntico al de sus pares. Con 532.480.000 tokens de OpenWebText alcanza una perplejidad validada de 48,55 en bloques de 512, un 1,46 % mejor que su gemelo sin pozos (SR2-NP-L8, 49,27) y un 17,02 % mejor que la variante de dos capas sin pozos (58,51); sin embargo, queda un 10,17 % por detrás de un GPT-2 emparejado en ancho, profundidad y parámetros (44,07).

Su relevancia es metodológica y académica: documenta ablaciones mecánicas limpias (profundidad × pozos), publica curvas por paso y sirve como referencia reproducible para quien investigue alternativas no-transformer a la atención. La ventana de contexto práctica es la del bloque de entrenamiento (512 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; modelo de lenguaje conservativo (energy-based) con potencial escalar anisótropo gaussiano, mecánica lagrangiana de segundo orden, integrador exacto tipo BAOAB/CFC y 16 pozos de modo de Poisson (PMX-K16); sin bloque de atención |
| Parametros totales | 76.600.361 |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible (repo de 1,2 GB en pesos PyTorch) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (biblioteca `pytorch`); safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atención por una dinámica física: un potencial escalar anisótropo gaussiano define fuerzas conservativas, la evolución se integra con un esquema de segundo orden (BAOAB/CFC, "fully conservative") con flujo exacto para modos rígidos amortiguados, y se añaden 16 pozos de modo de Poisson compartidos entre las 8 capas (solo la profundidad de cada pozo se fija por capa, 128 parámetros en total). Los 6.304 parámetros extra frente a SR2-NP-L8 corresponden a los centros de los 16 modos (6.144), las profundidades por modo y capa (128) y ancho y vida media por modo (32). El modelo se etiqueta como Fock-space, con registros de modo de Poisson y geometría riemanniana (geodésicas, métrica de Jacobi).

El entrenamiento emplea OpenWebText (split de validación para evaluación), 32.500 pasos × 32 × 512 = 532.480.000 tokens vistos, con el mismo corpus, tokenizador, horario, lotes, tasa de aprendizaje y semilla que el resto de la escalera de ablación (comparación emparejada por paso). Salud del run: ningún paso saltado ni disparo de watchdog o de picos; la norma global de gradiente superó 1,0 en 4 de 662 pasos registrados (máximo 1,81 en el paso 18.800, recuperado de inmediato); dos reanudaciones (paso 13.160 desde checkpoint de seguridad y 25.625 manual) restaurando estado del optimizador y muestreador de lotes. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés a nivel de investigación (perplejidad 48,55 en OpenWebText, bloque 512).
- Modelado de lenguaje con dinámica conservativa y potencial escalar; sin mecanismo de atención clásico.
- Ablación mecánica reproducible: arquitectura pensada para estudios controlados con presupuesto de tokens emparejado.
- Entrenamiento con gradientes en vivo (live-gradients) y segunda generación de integrador; generación 3 con pozos integrados exactamente en el flujo amortiguado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Soporte multilingüe: únicamente inglés.

## Casos de uso

- Investigación en arquitecturas no-transformer: servir como punto de referencia cuantitativo (48,55 PPL) para comparar mecanismos de dinámica conservativa frente a variantes sin pozos (SR2-NP-L8, 49,27) o de menor profundidad, replicando el protocolo emparejado por paso.
- Estudios de ablación pre-registrados: el modelo viene con tabla paso a paso y dos reanudaciones documentadas, útil para validar pipelines de experimentación con checkpointing y restauración de estado del optimizador.
- Benchmark de modelos de lenguaje físicos: evaluar cómo escalan los pozos de modo de Poisson (2 capas vs. 8 capas; −7,35 % vs. −1,46 % de PPL) y si compensan en profundidad, reproduciendo la matriz factorial publicada.
- Docencia e ilustración técnica: ejemplo funcional de modelo lagrangiano con integrador BAOAB/CFC y potencial anisótropo, útil para explicar dinámica de energías y flujos de modos rígidos frente a la atención.
- Evaluación de perplejidad con GPT-2 emparejado: usar el dataset de validación de OpenWebText para medir brechas de un 10,17 % frente a un transformer de parámetros equivalentes y derivar conclusiones de diseño.
- Prototipos de generación de texto de bajo presupuesto: con 76,6 M de parámetros y pesos en PyTorch, permite ejecutar inferencia en entornos modestos para pruebas de concepto (bloques de hasta 512 tokens).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Capas | Pozos | Parametros | PPL settled (OpenWebText val., bloque 512) | Delta frente a este modelo |
|---|---:|---:|---:|---:|---:|
| Este modelo (L8-PMX-K16-NP) | 8 | 16 | 76.600.361 | 48,55 | — |
| SR2-NP-L8 | 8 | 0 | 76.594.057 | 49,27 | −1,46 % |
| PMX-K16-NP | 2 | 16 | 76.440.514 | 54,21 | −10,44 % |
| SR2-NP | 2 | 0 | 76.434.307 | 58,51 | −17,02 % |
| GPT-2 FF14 emparejado (mismo ancho y profundidad) | 8 | — | 76.614.144 | 44,07 | +10,17 % |
| GPT-2 W2 emparejado (horario de la escalera) | 8 | — | 33.691.776 | 48,37 | +0,37 % |
| GPT-2 emparejado (coseno a 6e-4) | 8 | — | 33.691.776 | 49,81 | −2,53 % |

PPL "settled" = media de las tres últimas evaluaciones (48,57; 48,69; 48,39). Mejor valor puntual: 46,75 en el paso 31.000 (SR2-NP-L8 cae 47,43 en el mismo paso, atribuido al lote de evaluación). Factores de ablación: los pozos bajan la PPL un 7,35 % a 2 capas y un 1,46 % a 8; la profundidad la baja un 15,8 % sin pozos y un 10,4 % con ellos. En el horario de 2,13B tokens, L8-PMX-K16-NP-2B quedó un 1,5 % por detrás de SR2-NP-L8-2B en el paso 25.000 y se detuvo en su cribado; retirar sus pozos allí cuesta un +47 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para cuantizaciones (solo pesos PyTorch en repo de 1,2 GB; los 76,6 M de parámetros sugieren un rango de unos 1,5 GB en fp32 y menos en bf16/fp16, si bien los pesos del repo no se detallan).
- GPU recomendadas: no disponible (el autor no publica requisitos; por tamaño, cualquier GPU con 4–8 GB de VRAM sería suficiente en fp32/bf16, incluidas RTX 3060/4060/4090).
- ¿Cabe en GPU de consumo? Sí, por tamaño de parámetros (76,6 M) cabe en casi cualquier GPU de consumo; no hay datos oficiales de latencia.
- Opciones de despliegue: `pytorch` (biblioteca declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser no-transformer y con integrador propio, requiere código específico del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OWT val. 512) | Licencia | Formato / disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (L8-PMX-K16-NP) | 76.600.361 | 512 | 48,55 | CC-BY-4.0 | PyTorch, Hugging Face |
| SR2-NP-L8 | 76.594.057 | 512 | 49,27 | CC-BY-4.0 | PyTorch, Hugging Face |
| PMX-K16-NP (2 capas) | 76.440.514 | 512 | 54,21 | CC-BY-4.0 | PyTorch, Hugging Face |
| GPT-2 FF14 emparejado | 76.614.144 | 512 (evaluación) | 44,07 | no disponible en la información | Hugging Face |
| GPT-2 W2 emparejado | 33.691.776 | 512 (evaluación) | 48,37 | no disponible en la información | Hugging Face |

Dentro de su escalera, este modelo es el mejor conservativo a 0,53B tokens, pero un GPT-2 de parámetros equivalentes rinde un 10,17 % mejor en perplejidad.

## Limitaciones y advertencias

- Modelo de investigación con un único dato de rendimiento (perplejidad en OpenWebText); no hay benchmarks de MMLU, HumanEval, GSM8K ni tareas downstream.
- Métrica declarada por el autor con `verified: false`; los resultados no están verificados de forma independiente.
- Solo inglés y contexto efectivo de 512 tokens; sin memoria larga ni extensión de contexto documentada.
- Riesgo de alucinación y baja calidad de generación esperables en un modelo de 76,6 M de parámetros entrenado con 0,53B tokens; no apto para producción sin evaluación adicional.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un artefacto académico y no incluye garantías.
- Arquitectura no-transformer con integrador específico: puede no ser compatible con ecosistemas estándar (vLLM, llama.cpp, TGI) y requiere el código del autor.
- Ausencia de bloque de atención implica límites en captura de dependencias de largo alcance no cuantificados en la model card.
- En el horario más largo (2,13B tokens), la variante PMX quedó un 1,5 % por detrás de su pares sin pozos y fue detenida en su cribado.
- Sesgos conocidos: no disponibles (no se documenta análisis de sesgo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2
- SR2-NP-L8 (8 capas, sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- PMX-K16-NP (2 capas, 16 pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- SR2-NP (2 capas, sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- L8-PMX-K16-NP-2B (horario de 2,13B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2-2b
- SR2-NP-L8-2B (8 capas, 2,13B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Arm gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (CFC BAOAB live-gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
