# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula (modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares). No es un transformer: se trata de un modelo sin atención (attention-free) y con memoria constante en inferencia, entrenado sobre OpenWebText con un presupuesto de 532.480.000 tokens.

Esta variante concreta (denominada SR2, "stiff-mode flow") es la Generación 3 del modelo escalera con L=2 capas, profundidad d384 y configuración "none-norc". Su cambio respecto a la versión F3.1 es la integración exacta de los modos rígidos de Vθ como osciladores forzados y amortiguados, en lugar de un paso dividido drift–friction–drift. El resultado es un modelo con perplejidad de validación de 58,32 en OpenWebText a bloque 512, dentro de la dispersión de evaluación de su predecesor (±2 %).

Su relevancia es fundamentalmente metodológica: forma parte de un estudio pre-registrado sobre flujos por capa y convergencia de profundidad en inferencia, y demuestra que un modelo de lenguaje no-transformer, sin atención y con memoria constante, puede igualar a variantes transformer-equiparables en presupuesto de tokens (la referencia gpt2-matched obtiene 49,81). Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, attention-free, modelo de lenguaje conservativo (parflm, potencial gaussiano anisotrópico, mecánica lagrangiana, integrador exacto BAOAB/CFC) |
| Parametros totales | no disponible (profundidad d384, L=2 capas; el repo pesa 0,6 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; evaluado a bloque 512 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un "conservative language model" de la familia SemSimula: en lugar de atención, cada capa integra una dinámica definida por un potencial escalar Vθ con fuerzas obtenidas por autograd, siguiendo mecánica lagrangiana en espacio de Fock (parflm). La arquitectura es explícitamente no-transformer y attention-free, con inferencia de memoria constante. La innovación de esta versión SR2 (Gen 3) es que los modos rígidos de Vθ se integran como osciladores forzados y amortiguados exactos (integrador CFC/BAOAB), en lugar del paso dividido drift–friction–drift de F3.1. Además, el modelo admite un parámetro `substeps_per_layer` (k) que subdivide cada capa en k subpasos de Δt/k, aproximando un flujo por capa convergente; k=1 reproduce el modelo entrenado bit a bit.

El entrenamiento usa exactamente 532.480.000 tokens (32.500 pasos × 32 × 512) sobre OpenWebText (`Skylion007/openwebtext`), con el mismo corpus, tokenizador y lotes de validación que el resto de la escalera. No se menciona RLHF, DPO ni ajuste por preferencias. El estudio está pre-registrado: el Test 2 de `Refinement_Invariance_Tests.md` fijó dos criterios (E1: reducción de la penalización de Gate 3 a N=3 al menos a la mitad, de 0,89 a ≤0,45 nats; E2: perplejidad asentada dentro de +3 % de F3.1, ≤59,5). Ambos se cumplieron (0,405 nats y 58,32). El coste del integrador exacto es un 34 % más de tiempo por paso (1,72 s frente a 1,28 s) sin coste en perplejidad.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelo de lenguaje de investigación con dinámica conservativa; no se documentan capacidades de razonamiento, código o matemáticas más allá de la generación de texto.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (etiqueta `en`).
- Capacidad especial: profundidad de inferencia ajustable mediante `substeps_per_layer` (k), que aproxima un flujo por capa convergente; requiere `torch.enable_grad()` en inferencia porque las fuerzas usan autograd.
- Sin visión, audio ni modo "thinking" documentados.

## Casos de uso

- Investigación en arquitecturas no-transformer: sirve como punto de comparación controlado frente a transformers con el mismo presupuesto de tokens (532,48 M) y el mismo corpus (OpenWebText), para medir si las dinámicas conservativas igualan a la atención.
- Estudio de convergencia de profundidad en inferencia: el parámetro `substeps_per_layer` permite evaluar cómo varía la perplejidad al refinar la integración de cada capa (k=1 a 8), útil para validar integradores numéricos en modelos de lenguaje.
- Ablación de mecanismos: la escalera SemSimula (F3.1, SR2, SR2-mix, SR2-NP, Fock-PARFLM) permite aislar el efecto del potencial par, del enrutado y del integrador exacto con datos y semillas controlados.
- Reproducción de estudios pre-registrados: los criterios E1/E2 y los resultados están documentados, lo que permite replicar el experimento y auditar la metodología.
- Prototipado de inferencia con memoria constante: al ser attention-free, es adecuado para experimentos donde el coste de memoria no debe crecer con la longitud de secuencia (aunque la ventana evaluada es de 512 tokens).
- Docencia y formación en modelos basados en energía: ilustra cómo un potencial escalar con fuerzas por autograd puede sustituir a la atención en un LM.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Perplejidad asentada (OpenWebText, bloque 512) | Frente a este modelo | vs GPT-2 |
|---|---:|---:|---:|
| **SR2 (este modelo)** | **58,32** | — | 1,171× |
| F3.1 (mismo modelo con paso dividido) | 57,76 | +1,0 % | 1,160× |
| Fock-PARFLM, L=2, live gradients | 53,12 | +9,8 % | 1,066× |
| gpt2-matched (referencia) | 49,81 | +17,1 % | 1,000× |

- "Asentada" es la media de las tres últimas evaluaciones (58,28; 58,36; 58,32); mejor valor 56,49 en el paso 31.000.
- Frente a F3.1: +1,0 % asentada, dentro de la dispersión de evaluación de ±2 %; la diferencia en evaluaciones emparejadas entre los pasos 8.000 y 18.000 promedió +0,0 % (sd 2,0 %).
- Salud del entrenamiento: 0 watchdog, 0 picos; la norma global del gradiente superó 1,0 en 1 de 650 pasos registrados (máx. 1,16), frente a 4 de 650 en F3.1.
- Perplejidad de validación frente a `substeps_per_layer` k (12 × 4 × 512 tokens por fila; k=1 es el modelo entrenado): en lotes frescos (FLOW-R), 55,04 (k=1), 67,64 (k=2), 59,83 (k=3), 61,00 (k=4), 61,08 (k=6), 61,09 (k=8).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repo pesa 0,6 GB, lo que sugiere que el modelo en precisión de entrenamiento cabe en una GPU consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superior), pero no hay cifras confirmadas.
- GPU recomendadas: no disponible; por tamaño de repo, cualquier GPU con ≥8 GB probablemente sea suficiente, aunque el requisito de autograd en inferencia (`torch.enable_grad()`) aumenta el consumo de memoria respecto a una inferencia estándar.
- Cabe en GPU consumer: probablemente sí, dado el peso de 0,6 GB, pero sin confirmación del autor.
- Opciones de despliegue: solo PyTorch (librería `pytorch`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el uso de autograd en inferencia complica la integración con servidores de inferencia estándar.
- Latencia y throughput: no disponible; solo se indica el coste de entrenamiento (1,72 s por paso frente a 1,28 s de F3.1, +34 %).

## Comparativa con modelos similares

| Modelo | Arquitectura | Capas / profundidad | Perplejidad (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SR2 (este modelo) | Conservativo, no-transformer, attention-free | L=2, d384 | 58,32 | CC-BY-4.0 | Hugging Face (`dimitarpg13`) |
| F3.1 (`semsimula-ladder-live-owt-d384-l2-none-norc`) | Conservativo, paso dividido | L=2, d384 | 57,76 | CC-BY-4.0 | Hugging Face (`dimitarpg13`) |
| Fock-PARFLM L=2 (`semsimula-ladder-live-owt-d384-l2-none`) | No conservativo, parflm | L=2, d384 | 53,12 | no disponible | Hugging Face (`dimitarpg13`) |
| gpt2-matched (`semsimula-ladder-owt-d384-l2-gpt2-matched`) | Transformer de referencia con presupuesto igualado | L=2, d384 | 49,81 | no disponible | Hugging Face (`dimitarpg13`) |

No hay comparación con modelos externos a la familia SemSimula en la información disponible; la referencia gpt2-matched es el propio control del autor con el mismo presupuesto de tokens.

## Limitaciones y advertencias

- Modelo de investigación: no está orientado a producción ni se documentan evaluaciones de seguridad, sesgos o robustez.
- Riesgo de alucinación: no evaluado; al ser un LM entrenado sobre OpenWebText con 532,48 M de tokens, su calidad de generación es limitada y comparable a la de un modelo pequeño.
- Solo inglés; no hay soporte multilingüe.
- Ventana de contexto: evaluado a bloque 512; no se documenta una longitud de contexto mayor.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación no hay garantías de idoneidad para producción.
- Requiere `torch.enable_grad()` en inferencia porque las fuerzas se calculan por autograd, lo que impide usar motores de inferencia estándar optimizados (vLLM, llama.cpp, TGI) sin adaptaciones.
- El modo de entrenamiento rechaza `substeps_per_layer > 1`; la profundidad ajustable es solo de inferencia.
- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El integrador exacto cuesta un 34 % más de tiempo por paso que F3.1 sin mejora de perplejidad, por lo que su interés es metodológico, no de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- F3.1 (predecesor): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- SR2-mix: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix
- SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Fock-PARFLM L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 mean-field pair force: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Nota sobre el flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Tests de invarianza por refinamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Refinement_Invariance_Tests.md
- Experimentos de refinamiento y paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Flujo por capa en lotes frescos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test_on_Fresh_Batches.md
- Celdas de diagnóstico del cuaderno de la escalera: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
