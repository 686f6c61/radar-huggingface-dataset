# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b` (SR2-2B) es un modelo de lenguaje experimental de 76,6 millones de parámetros desarrollado por dimitarpg13 dentro del proyecto SemSimula, una línea de investigación sobre modelos de lenguaje "conservativos" basados en mecánica lagrangiana y potenciales escalares en lugar de la atención estándar de los transformers. Se trata de un modelo no-transformer y sin atención, con dos capas y dimensión oculta 384, entrenado sobre OpenWebText.

El modelo resuelve un problema puramente de investigación: medir cómo escala un núcleo conservativo cuando se multiplica por cuatro el presupuesto de datos (de 0,53B a 2,13B tokens). El autor declara una perplejidad de validación de 48,58 en bloques de 512 tokens, frente a 42,69 de un GPT-2 emparejado de 33,7M de parámetros y ocho capas entrenado con el mismo presupuesto. Es relevante ahora porque documenta un estudio de ablación pre-registrado con predicciones y resultados públicos, y porque explora inferencia con memoria constante sin mecanismo de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no-transformer, sin atención (núcleo lagrangiano con potencial escalar Vθ, integrador exacto de osciladores amortiguados, métrica de Jacobi / geometría riemanniana, espacio de Fock, BAOAB) |
| Parametros totales | 76.572.110 (35.427.080 en el banco Vθ de ocho pozos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos PyTorch (repositorio de 3,1 GB, `library_name: pytorch`) |

## Arquitectura y entrenamiento

La arquitectura abandona el bloque transformer y la atención. El núcleo es un modelo de lenguaje conservativo: la dinámica se define mediante un potencial escalar Vθ y mecánica lagrangiana, con los modos rígidos integrados como osciladores amortiguados exactos. El modelo tiene dos capas (`l2`), dimensión 384 (`d384`), sin conexiones residuales (`none`), sin normalización de capas (`norc`) y etiqueta de variante `sr2`. Incorpora geometría riemanniana con geodésicas y métrica de Jacobi, espacio de Fock y un integrador BAOAB con gradientes en vivo. La propiedad destacada es la inferencia con memoria constante, al no requerir una caché KV de atención.

El entrenamiento se realizó sobre OpenWebText con exactamente 2.129.920.000 tokens (130.000 pasos × 32 × 512, unas 28 tokens por parámetro), muestreando ventanas aleatorias con reemplazo de un pool de 2,0B tokens (aproximadamente 1,07 pasadas). Se usó el mismo calendario de tasa de aprendizaje estirado que la versión de 0,53B. El entrenamiento se ejecutó en dos sesiones de Colab sobre una A100 de 80 GB a ~1,1 s por paso, con reanudación desde el autoguardado del paso 76.993 y 0 pasos omitidos. El autor registra además predicciones pre-registradas (RT3, DG1, DG2, OC1 a OC3) con resultados de acierto y fallo publicados.

## Capacidades

- Generación de texto en inglés.
- Modelado de lenguaje autorregresivo evaluado por perplejidad en bloques de 512 tokens.
- Inferencia con memoria constante (sin caché de atención), por su naturaleza sin atención.
- Investigación de mecanismos: ablación de pozos del potencial, estudio de escalado en profundidad y presupuesto de tokens.
- Integración numérica exacta de modos rígidos mediante osciladores amortiguados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponible (solo inglés declarado).

## Casos de uso

- Investigación de arquitecturas alternativas al transformer: el modelo sirve como punto de datos en estudios de escalado y ablación, comparando su perplejidad con GPT-2 emparejado en el mismo presupuesto de tokens.
- Experimentos de modelos basados en energía y física: permite reproducir y extender el protocolo pre-registrado (RT3, DG1, DG2, OC1-OC3) para validar hipótesis sobre dinámica conservativa.
- Evaluación de inferencia con memoria constante: útil para caracterizar el coste de memoria en secuencias largas sin caché KV, en entornos de investigación con recursos limitados.
- Estudio de integradores numéricos (BAOAB, osciladores amortiguados): el modelo facilita comparar la fidelidad del paso por capa frente a un flujo continuo.
- Reproducción de resultados de perplejidad sobre OpenWebText: el archivo de validación del ladder permite comparar directamente con el resto de modelos de la colección.
- Docencia y divulgación sobre mecánica lagrangiana aplicada a modelado de lenguaje: el código y las notas complementarias del proyecto sirven como material didáctico reproducible.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Tokens | Perplejidad asentada (bloque 512) | Ratio frente a GPT-2 emparejado |
|---|---:|---:|---:|
| SR2-2B (este modelo) | 2,13B | 48,58 | 1,138× |
| SR2 (0,53B) | 0,53B | 58,32 | 1,206× |
| GPT-2 emparejado a 2B (G2B) | 2,13B | 42,69 | 1,000× |
| GPT-2 emparejado a 0,53B (W2) | 0,53B | 48,37 | 1,000× |

- Perplejidad asentada 48,58: media de las tres últimas evaluaciones (48,36; 49,19; 48,21). Mejor valor 47,56 en el paso 126.500; final 48,21.
- Ganancia por datos: −16,7 % frente a SR2 a 0,53B, mientras GPT-2 gana −11,7 % en el mismo presupuesto cuádruple; la brecha frente a GPT-2 se reduce de 20,6 % a 13,8 %.
- Resultados pre-registrados: DG2 y OC3 acertados; RT3, DG1, OC1 y OC2 fallados.
- No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,6M de parámetros en precisión completa (fp32) rondaría ~0,3 GB de pesos, y en fp16/bf16 ~0,15 GB, más el estado del integrador. El repositorio ocupa 3,1 GB.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A100 de 80 GB (dos sesiones de Colab). Para inferencia, cualquier GPU consumer moderna es suficiente por tamaño de pesos.
- Cabe en GPU consumer: sí, por el tamaño del modelo (76,6M de parámetros), aunque no se documentan pruebas concretas en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es PyTorch y el modelo es no-transformer, por lo que los motores estándar basados en atención no aplican.
- Latencia y throughput: no disponible. Solo se conoce el coste de entrenamiento (~1,1 s por paso en A100 80 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| SR2-2B (este modelo) | 76,6M | 2 | no disponible | 48,58 | CC-BY-4.0 | Hugging Face |
| SR2 (0,53B) | 76,6M | 2 | no disponible | 58,32 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado a 2B (G2B) | 33,7M | 8 | no disponible | 42,69 | no disponible | Hugging Face |
| GPT-2 emparejado a 0,53B (W2) | 33,7M | 8 | no disponible | 48,37 | no disponible | Hugging Face |

El autor advierte que las ratios de parámetros y capas son orientativas y no constituyen una comparación de eficiencia equivalente. No se dispone de comparativas con otros modelos conservativos o basados en energía fuera del ladder.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para tareas de usuario final.
- Solo inglés; no se declara soporte multilingüe.
- Perplejidad 13,8 % peor que el GPT-2 emparejado a 2B, pese a tener más del doble de parámetros.
- Riesgo de alucinación y coherencia limitada esperables en un modelo de 76,6M de parámetros entrenado con 2,13B tokens; no se han publicado evaluaciones cualitativas.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es experimental y no se ofrecen garantías.
- Inferencia no compatible con motores estándar (vLLM, llama.cpp, Ollama, TGI) al ser no-transformer y sin atención; requiere el código del proyecto.
- Métricas de benchmarks declaradas por el autor y no verificadas (`verified: false`).
- El estudio pre-registrado muestra varios fallos de predicción (RT3, DG1, OC1, OC2), lo que indica que el comportamiento del núcleo conservativo no sigue las leyes continuas esperadas.
- Longitud de contexto no documentada; las evaluaciones se limitan a bloques de 512 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- SR2 (0,53B): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 emparejado a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- Colección Gen 3 (2B tokens): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Colección Gen 3 (ladder 0,53B): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del paper (Two_Billion_Token_Runs): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Two_Billion_Token_Runs.md
- Test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Experimentos de refinamiento y paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
