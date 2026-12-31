# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario `dimitarpg13`, perteneciente a la familia semsimula y etiquetado como "conservative language model". No es un transformer: carece de bloques de atención y modela la generación de texto mediante mecánica lagrangiana y potenciales escalares, con un integrador físico exacto para los modos rígidos (stiff modes) del potencial Vθ. Resuelve, en el contexto de un estudio de ablación mecanística pre-registrado ("ladder study"), la pregunta de si sustituir un paso dividido de deriva-fricción-deriva por una integración exacta de osciladores forzados y amortiguados mejora la convergencia del flujo por capa.

El modelo tiene 2 capas (L=2), una dimensión oculta de 384, se entrenó sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512) y su ventana de contexto evaluada es de 512 tokens en bloques. Su relevancia actual es metodológica: demuestra que el flujo por capa converge al aumentar el número de subpasos en inferencia (`substeps_per_layer`), un resultado pre-registrado que se replicó en datos frescos, a costa de un 34% más de tiempo por paso y sin ganancia de perplejidad frente a la variante con paso dividido (58,32 frente a 57,76). Es un artefacto de investigación reproducible, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana (con integrador BAOAB/CFC y flujo exacto de modos rígidos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloques de evaluación); no se declara ventana máxima adicional |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; repo de 0,6 GB); no se declara GGUF ni safetensors |

## Arquitectura y entrenamiento

La arquitectura es explícitamente no-transformer y carece de bloque de atención. Se etiqueta como "conservative language model" con potencial escalar (anisotropic Gaussian potential), formulación lagrangiana, geometría riemanniana con geodésicas y métrica de Jacobi, espacio de Fock (etiqueta PARFLM) y un integrador exacto de los modos rígidos de Vθ como osciladores forzados y amortiguados (SR2). Consta de L=2 capas y dimensión 384 ("d384"). Cada capa integra la dinámica durante un tiempo Δt = 4, y en inferencia puede fraccionarse en k subpasos de Δt/k, lo que constituye una muestra más fina del flujo por capa; k = 1 reproduce el modelo entrenado bit a bit.

El entrenamiento se realizó sobre el corpus Skylion007/openwebtext con un presupuesto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico en corpus, tokenizador y lotes de validación al de los demás modelos de la tabla comparativa del autor. Se mencionan "live gradients", gradientes vivos (las fuerzas usan autograd también en inferencia, bajo `torch.enable_grad()`). El resultado clave es que el flujo exacto de modos rígidos reduce la penalización de la puerta 3 de N = 3 de 0,89 a 0,405 nats (objetivo: ≤ 0,45 nats, pre-registrado, HIT), manteniendo la perplejidad dentro del +3% de F3.1 (58,32 frente a 57,76, HIT). No se reporta RLHF ni DPO; el entrenamiento parece ser de modelado de lenguaje puro con objetivo de perplejidad.

## Capacidades

- Generación de texto en inglés sobre bloques de 512 tokens.
- Modelado de lenguaje autoregresivo con perplejidad de validación de 58,32 en OpenWebText.
- Control de profundidad en inferencia mediante `substeps_per_layer` (k = 1, 2, 3, 4, 6, 8), que permite refinar el flujo por capa y observar convergencia.
- Integración física exacta de modos rígidos con fuerzas calculadas por autograd en inferencia.
- Capacidad de ablación mecanística reproducible: misma arquitectura y datos que F3.1, Fock-PARFLM, SR2-mix, SR2-NP y SR2-NC para aislar el efecto del integrador.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Idiomas: únicamente inglés.

## Casos de uso

- Investigación en arquitecturas no-transformer: servir como punto de referencia reproducible para estudiar modelos de lenguaje basados en energía y mecánica lagrangiana frente a transformers, gracias a su presupuesto de tokens y corpus idénticos a los de la familia.
- Estudio de convergencia del flujo por capa: usar `substeps_per_layer` para verificar empíricamente que la perplejidad converge al refinar el integrador, un experimento de validez interna del método.
- Ablación de mecanismos: comparar directamente SR2 con F3.1, Fock-PARFLM y gpt2-matched para aislar el efecto del integrador exacto sobre la perplejidad y el coste computacional.
- Docencia y divulgación de física computacional aplicada al NLP: ilustrar cómo un potencial escalar, la métrica de Jacobi y un integrador BAOAB pueden generar texto, con código PyTorch y gradientes bajo demanda.
- Reproducción de resultados pre-registrados: validar las hipótesis E1 y E2 del autor (penalización de puerta y perplejidad asentada) sobre los datos y lotes de validación declarados.
- Prototipado de modelos basados en energía: emplear el flujo exacto de modos rígidos como plantilla para otros sistemas con dinámicas rígidas que requieran integradores estables.
- Evaluación de coste/beneficio de integradores: medir el sobrecoste del 34% por paso (1,72 frente a 1,28 s) y decidir si compensa en experimentos de investigación.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros), perplejidad de validación en OpenWebText (split validation), bloques de 512 tokens:

| Modelo | Perplejidad asentada | Diferencia frente a este modelo | Frente a GPT-2 |
|---|---:|---:|---:|
| **Este modelo (SR2)** | **58,32** | — | 1,171× |
| F3.1 (mismo modelo con paso dividido) | 57,76 | +1,0% | 1,160× |
| Fock-PARFLM, L=2, live gradients | 53,12 | +9,8% | 1,066× |
| gpt2-matched | 49,81 | +17,1% | 1,000× |

Notas del autor: la perplejidad asentada es la media de las tres últimas evaluaciones (58,28; 58,36; 58,32); la mejor fue 56,49 en el paso 31.000. La diferencia con F3.1 (+1,0%) está dentro del ruido de evaluación de ±2%; entre los pasos 8.000 y 18.000 la media de la diferencia fue +0,0% (desviación típica 2,0%). El flujo exacto cuesta un 34% más de tiempo por paso (1,72 frente a 1,28 s) sin mejora de perplejidad. Salud del entrenamiento: 0 watchdog, 0 picos; la norma global del gradiente superó 1,0 en 1 de 650 pasos registrados (máximo 1,16), frente a 4 de 650 en F3.1. Las pruebas pre-registradas de invarianza al refinamiento: E1 HIT (0,405 nats, objetivo ≤ 0,45), E2 HIT (58,32, objetivo ≤ 59,5).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB, lo que sugiere que los pesos caben holgadamente en GPUs de consumo, pero el uso de autograd en inferencia y los subpasos adicionales incrementan el consumo de memoria.
- GPU recomendadas: no se especifican; por tamaño del repo (0,6 GB) es probable que cualquier GPU con ≥ 8 GB de VRAM sea suficiente, pero el autor no lo confirma.
- Cabe en GPU de consumo: probablemente sí, aunque no declarado; el requisito de `torch.enable_grad()` en inferencia puede limitar el despliegue en entornos sin autograd.
- Opciones de despliegue: librería PyTorch (`pytorch`), con el código de inferencia de la model card (`model.eval()`, `model.cfg.substeps_per_layer`). No se declara soporte para vLLM, llama.cpp, Ollama ni TGI; el formato de pesos es PyTorch, no GGUF.
- Latencia y throughput: 1,72 s por paso frente a 1,28 s de F3.1 (34% más lento), datos del autor durante el entrenamiento; no se reporta latencia de inferencia ni throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Perplejidad OpenWebText | Licencia | Disponibilidad |
|---|---|---:|---|---|
| semsimula SR2 (este modelo) | Conservativo, integrador exacto, L=2, d384 | 58,32 | CC-BY-4.0 | Hugging Face (`dimitarpg13`) |
| semsimula F3.1 | Conservativo, paso dividido, L=2, d384 | 57,76 | CC-BY-4.0 | Hugging Face (`dimitarpg13`) |
| Fock-PARFLM (L=2, live gradients) | No conservativo, espacio de Fock, L=2 | 53,12 | CC-BY-4.0 (según familia) | Hugging Face (`dimitarpg13`) |
| gpt2-matched | Transformer emparejado en tokens | 49,81 | según familia del autor | Hugging Face (`dimitarpg13`) |

El modelo se sitúa ligeramente por detrás de su variante F3.1 en perplejidad (+1,0%, dentro del ruido de evaluación), pero delante de Fock-PARFLM (+9,8%) y de gpt2-matched (+17,1%). No se dispone de comparación con modelos de terceros.

## Limitaciones y advertencias

- Modelo de investigación con dos capas y dimensión 384: la calidad de generación es limitada y la perplejidad es superior a la de un transformer emparejado en tokens (58,32 frente a 49,81).
- Solo inglés; no hay soporte multilingüe declarado.
- Contexto efectivo de 512 tokens; los textos más largos en inferencia quedan fuera de la ventana evaluada.
- Requiere autograd en inferencia (`torch.enable_grad()`) porque las fuerzas se calculan por diferenciación; esto complica el despliegue en servidores de producción con modos sin gradiente.
- El sobrecoste del integrador exacto es del 34% por paso sin ganancia de perplejidad frente a F3.1.
- La perplejidad declarada (`verified: false`) no ha sido verificada de forma independiente.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se ofrecen garantías; al ser un artefacto de investigación, no se recomienda su uso en producción sin validación propia.
- No se declara intención de uso fuera de la investigación en mecánica de modelos de lenguaje; los casos de uso son experimentales.
- Se desconoce el riesgo de alucinación y los sesgos del modelo, dado que no hay evaluación de seguridad ni de sesgo en la información disponible.
- El etiquetado como pre-registrado y las pruebas HIT provienen del propio autor; las cifras no han pasado revisión por pares según lo disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Variante F3.1 (paso dividido): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Fock-PARFLM, L=2, live gradients: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- SR2-mix: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix
- SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2-NC: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 mean-field pair force: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Colección Gen 3 channels without content term: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-channels-without-content-term-6b333f885bd22c6b4909f619
- Repositorio del paper (semsimula-paper): https://github.com/dimitarpg13/semsimula-paper
- Nota sobre el flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Pruebas de invarianza al refinamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Refinement_Invariance_Tests.md
- Experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
