# dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l1-none-norc-sr2` es un modelo de lenguaje de investigación de 76,5 millones de parámetros desarrollado por el autor de Hugging Face `dimitarpg13` dentro de la familia SemSimula. Se trata de un modelo conservativo (energy-based) de una sola capa, sin mecanismo de atención, que sustituye el transformer clásico por una formulación física basada en mecánica lagrangiana, potencial gaussiano anisotrópico e integración exacta de osciladores amortiguados. Forma parte de un estudio escalonado ("ladder") pre-registrado que compara variantes con presupuesto de tokens idéntico.

El modelo se entrenó sobre OpenWebText (532.480.000 tokens, 32.500 pasos con batch 32 y bloque 512) y alcanza una perplejidad de validación asentada de 69,15 en el split de validación, frente a 58,32 del modelo equivalente de dos capas (SR2) y 49,81 del brazo emparejado con GPT-2. Su interés es fundamentalmente científico: mide el valor marginal de la segunda capa en una arquitectura conservativa y el efecto del decaimiento de learning rate. La inferencia es de memoria constante y no requiere atención cuadrática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (energy-based) no transformer, sin atención; potencial escalar con pozo gaussiano anisotrópico e integrador exacto (BAOAB, CFC) |
| Parametros totales | 76.545.484 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un modelo conservativo de una sola capa (L = 1) con integración de tiempo T = 8 (Δt = 8, frente a dos pasos de 4 en la variante de dos capas). El modelo usa un potencial escalar Vθ con un banco de pozos (well bank) de 35.425.160 parámetros, integradores exactos de osciladores amortiguados (CFC/BAOAB), formulación en espacio de Fock y geometría riemanniana con métrica de Jacobi. La inferencia es de memoria constante por construcción, sin atención.

El entrenamiento usó OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × batch 32 × bloque 512), el mismo corpus, tokenizador y lotes de validación que el resto de la escalera. El schedule es WSD (warm-up, fase estable y decay). El run terminó en 5,65 h en una A100 (0,63 s por paso), con pico de memoria de 19,2 GB en entrenamiento y 20,7 GB en evaluación, 0 pasos omitidos y norma de gradiente superior a 1,0 en 5 de 650 pasos registrados (todos en warm-up, máximo 1,34). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Modelado de lenguaje de investigación: el modelo está orientado a estudiar mecanismos (ablación de profundidad, decay de learning rate), no a uso productivo.
- Inferencia de memoria constante y sin atención, lo que permite procesar secuencias largas con coste de memoria fijo.
- Integración exacta de modos rígidos como osciladores amortiguados (innovación técnica del diseño).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: servir como punto de referencia reproducible para estudiar modelos conservativos sin atención con presupuesto de tokens controlado.
- Estudio de ablación de profundidad: comparar directamente con SR2 (L = 2) para medir el valor marginal de una capa adicional en un mismo corpus y semilla.
- Análisis de dinámica de optimización: el modelo y su gemelo de dos capas permiten medir la ganancia del decaimiento de learning rate (0,142 nats frente a 0,193).
- Experimentos de inferencia de memoria constante: validar despliegues donde la memoria no crece con la longitud de contexto en entornos de investigación.
- Reproducción de resultados pre-registrados: las predicciones (L1a, L1b, L1c) están documentadas y puntuadas, lo que permite replicar el protocolo científico.
- Docencia y formación: ejemplo didáctico de modelo de lenguaje formulado como sistema físico (mecánica lagrangiana, potencial escalar) para cursos de machine learning avanzado.

## Benchmarks y rendimiento

| Modelo | Perplejidad asentada (OpenWebText, bloque 512) | Frente a este modelo | Frente a GPT-2 |
|---|---|---|---|
| Este modelo (SR2-L1, L = 1) | 69,15 | — | 1,388× |
| SR2 (mismo modelo, L = 2) | 58,32 | +18,6% | 1,171× |
| Brazo `gpt2-matched` | 49,81 | +38,8% | 1,000× |

La perplejidad asentada es la media de las tres últimas evaluaciones (68,96, 68,71, 69,78); el mejor valor fue 67,77 en el paso 31.000. La ganancia del decaimiento de learning rate es de 0,142 nats (frente a 0,193 en SR2). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repo es de 0,6 GB, lo que sugiere que el modelo cabe holgadamente en GPU de consumo.
- Pico de memoria en entrenamiento: 19,2 GB (A100); en evaluación: 20,7 GB.
- GPU recomendadas para entrenamiento: A100 (usada en el run, 5,65 h para 32.500 pasos).
- GPU de consumo: no disponible; por tamaño (76,5 M de parámetros) es plausible que quepa en GPUs de consumo, pero no se confirma en la información.
- Opciones de despliegue: no disponible (solo se indica librería PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SR2-L1) | 76.545.484 | 1 | 69,15 | CC-BY-4.0 | Hugging Face |
| SR2 (SR2-L2) | ~76,57 M (76.545.484 + 26.626) | 2 | 58,32 | CC-BY-4.0 | Hugging Face |
| `gpt2-matched` | No disponible | No disponible | 49,81 | No disponible | Hugging Face |

Los tres modelos comparten corpus, tokenizador y presupuesto de tokens (532,48 M). No se dispone de comparativas con modelos de la misma categoría fuera de la escalera SemSimula.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para tareas de usuario final.
- Solo inglés.
- Perplejidad notablemente peor que el brazo emparejado con GPT-2 (69,15 frente a 49,81), lo que indica menor calidad de modelado del lenguaje.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos no documentados; al entrenarse con OpenWebText hereda los sesgos del corpus.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se documentan restricciones adicionales.
- El formato de pesos es PyTorch sin cuantizaciones publicadas, lo que limita opciones de despliegue eficiente.
- No se documenta soporte de tool calling, agentes ni capacidades multilingües.
- La model card contiene predicciones pre-registradas marcadas como no confirmadas por el autor antes del decay; deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2
- SR2 (L = 2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Brazo `gpt2-matched`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota SR2-L1 y decay: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR2_L1_and_Decay_Noise.md#sr2-l1-setup
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
