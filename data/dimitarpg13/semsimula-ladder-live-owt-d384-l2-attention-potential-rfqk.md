# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk

## Resumen

semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario dimitarpg13, entrenado sobre OpenWebText y publicado bajo licencia CC-BY-4.0. Se enmarca en una línea de investigación denominada "semsimula", que explora arquitecturas no-transformer y libres de atención (attention-free) basadas en mecánica lagrangiana, campos de potencial escalar y un mecanismo de "Fock space" con registros virtuales y un canal inverso (reverse channel). El modelo tiene 77,4 millones de parámetros, una dimensión oculta de 384 y L=2 capas, y está entrenado con un presupuesto exacto de 532.480.000 tokens sobre OpenWebText, compartido con el resto de la escalera experimental (ladder study) para permitir comparaciones controladas.

La relevancia de este modelo es metodológica más que de rendimiento: forma parte de un estudio pre-registrado de ablación de mecanismos en el que cada variante aísla un componente concreto (campo de intercambio, ruta de registros, normalización QK del routing, clipping de gradientes). La variante concreta de esta ficha aplica una "hardening" del campo de intercambio mediante routing con similitudes coseno normalizadas (QK-normalised routing) y un clip de gradiente propio de 0,3 para los parámetros del campo. El resultado principal es que esta modificación recupera el 2,4% de perplejidad perdido por el campo sin hardening, pero el campo endurecido sigue sin aportar mejora medible frente al modelo sin campo (0,4%, dentro del ruido de evaluación).

El modelo es de investigación, no está pensado para producción, y su perplejidad de validación asentada es 52,90 en el bloque 512 de OpenWebText, aproximadamente 1,062× la de GPT-2 en el mismo régimen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (conservative language model, no-transformer, attention-free) con campo de intercambio y routing QK-normalizado; L=2 capas, dimensión oculta 384 |
| Parametros totales | 77,4 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el bloque de evaluación es 512; la longitud máxima de entrenamiento no se especifica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería pytorch; tamaño del repo 0,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Fock-PARFLM ("Fock-space conservative language model"), una arquitectura no-transformer y attention-free que sustituye la atención estándar por un campo de potencial escalar de inspiración lagrangiana y por un mecanismo de registros virtuales con un canal inverso (reverse channel). La variante de esta ficha corresponde a la generación 3 del estudio ("everything live"), en la que todas las rutas de gradiente aplicables están activas. Sobre el modelo base `attention_potential` de L=2 se aplican dos cambios: (1) routing con similitudes coseno entre queries y keys L2-normalizadas, multiplicadas por una escala por cabeza σ = min(exp λ, 100) inicializada en 1/0,07, lo que añade 8 parámetros nuevos (uno por cabeza); y (2) un clip de gradiente específico de 0,3 para los parámetros del campo de intercambio. Ambos interruptores están desactivados por defecto y verificados como bit-idénticos al código comprometido cuando están apagados.

El entrenamiento usa exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo presupuesto, corpus (OpenWebText), tokenizador y lotes de validación que el resto de modelos de la escalera, con el objetivo de que ningún modelo se entrene más que otro. La ejecución se realizó en una única sesión de Colab a 1,67 s/paso, con 0 watchdog, 0 spikes y un 1,4% de clip-hit (9 de 650 pasos registrados, norma máxima 1,08, todos entre los pasos 19.700 y 26.000). La norma global de gradiente subió de 0,44 a 0,87 durante la fase de learning rate constante y bajó a 0,71 en la fase de decaimiento. El estudio incluía dos predicciones pre-registradas, ambas falladas: se predijo una perplejidad asentada ≤ 52,1 (obtenida 52,90) y que el gradiente del campo de intercambio se mantuviera plano dentro de ±25% de su valor en el paso 5.000 (subió ~90%, de 0,43 a 0,82, impulsado por la proyección de valor W_v, que la normalización QK no toca).

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelo de investigación para ablación de mecanismos y estudios controlados de arquitectura.
- Arquitectura attention-free con mecanismo Fock y registros virtuales; no usa atención estándar.
- Monitor de causalidad (SCAF leak monitor) limpio en las siete auditorías (5k a 30k, 32,5k): perturbación futura exactamente 0 y leak tax ≤ 1,9e-4 nats.
- Verificación independiente sobre los pesos finales: perturbación futura exactamente 0 en cinco puntos de corte, independencia de lote exactamente 0, leak tax solo-prefijo de −1,4e-4 nats.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado (mismo presupuesto de tokens, corpus y tokenizador) para medir el efecto de componentes concretos como el campo de intercambio o la ruta de registros.
- Estudios de ablación reproducibles: al estar pre-registrado y con interruptores bit-idénticos cuando están apagados, permite replicar experimentos de mecanismo con trazabilidad.
- Evaluación de modelos energy-based y physics-informed: útil para investigadores que comparan modelos conservativos frente a modelos autorregresivos estándar en perplejidad de validación.
- Análisis de causalidad y fuga de información futura: el monitor SCAF y las auditorías de perturbación futura lo hacen adecuado como banco de pruebas para metodologías de verificación de causalidad en modelos de lenguaje.
- Docencia y formación en mecánica lagrangiana aplicada a NLP: el modelo ilustra cómo se traduce un formalismo físico (potencial escalar, espacio de Fock) en una arquitectura de generación de texto.
- Benchmarking de routing normalizado: la variante QK-normalizada permite estudiar el efecto de normalizar queries y keys en un campo de intercambio aprendido, con y sin clip de gradiente dedicado.
- No se recomienda su uso en aplicaciones de producción, atención al cliente, generación de código ni tareas que requieran instrucciones o diálogo, dada su naturaleza experimental y su perplejidad elevada.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Perplejidad asentada (OpenWebText, bloque 512) | vs este modelo | vs GPT-2 | Parámetros |
|---|---:|---:|---:|---:|
| **este modelo** (L=2) | **52,90** | — | 1,062× | 77,4 M |
| no-exchange, Fock on, live, L=4 (Gen 3) | 50,10 | +5,6% | 1,006× | 76,8 M |
| no-exchange, Fock on, live, L=2 (Gen 3) | 53,12 | −0,4% | 1,066× | 76,8 M |
| attention_potential sin hardening, L=2 (Gen 3) | 54,21 | −2,4% | 1,088× | 77,4 M |
| conservative-only, live, L=2 (Gen 3) | 57,76 | −8,4% | 1,160× | 76,6 M |
| gpt2-matched (L=8) | 49,81 | +6,2% | 1,000× | 33,7 M |

Notas del autor: "asentada" es la media de las tres últimas evaluaciones (52,83; 53,05; 52,81); mejor 50,97 en el paso 31.000; final 52,81. Las evaluaciones consecutivas cerca del final difieren en torno a ±2 PPL. En el paso 3.000: 113,52, frente a 118,14 del modelo sin hardening (−3,9%) y 123,59 del modelo L=2 no-exchange live en el mismo paso. El campo endurecido sin ruta de registros (`rfqk-norc`) se asienta en 54,27, un 6,0% por debajo del modelo conservative-only.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 77,4 M de parámetros y pesos en PyTorch (repo de 0,6 GB), la inferencia en fp32 rondaría ~310 MB de pesos, más activaciones y overhead del runtime.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería poder cargarlo; el entrenamiento se realizó en una sesión de Colab a 1,67 s/paso.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con ≥ 2 GB de VRAM en fp32, aunque no hay datos oficiales de requisitos.
- Opciones de despliegue: el modelo se distribuye como pesos PyTorch (`library_name: pytorch`); no hay conversiones documentadas a GGUF, ni soporte declarado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles para inferencia; solo se conoce el tiempo de entrenamiento de 1,67 s/paso en Colab.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk | 77,4 M | no disponible | 52,90 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-attention-potential | 77,4 M | no disponible | 54,21 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none | 76,8 M | no disponible | 53,12 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l4-none | 76,8 M | no disponible | 50,10 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | 33,7 M | no disponible | 49,81 | CC-BY-4.0 | Hugging Face |

Las alternativas más directas son las otras variantes de la misma escalera experimental del autor, que comparten corpus, tokenizador y presupuesto de tokens. No se dispone de comparativas con modelos de la misma categoría fuera de esta familia en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción.
- Perplejidad elevada (52,90 en OpenWebText, bloque 512) y aproximadamente 1,062× la de GPT-2 en el mismo régimen; la calidad de generación es limitada.
- Solo inglés; no hay soporte multilingüe documentado.
- Sin soporte documentado de instrucciones, chat, tool calling ni agentes.
- Las dos predicciones pre-registradas del estudio fallaron (perplejidad asentada y estabilidad del gradiente del campo de intercambio), lo que indica que el comportamiento del mecanismo no se comprendía completamente antes del entrenamiento.
- El campo de intercambio endurecido no aporta mejora medible frente al modelo sin campo (0,4%, dentro del ruido de evaluación); el autor lo reconoce explícitamente.
- La longitud máxima de contexto no está documentada; las evaluaciones usan bloques de 512 tokens.
- El modelo se entrenó en una única sesión de Colab, lo que limita la reproducibilidad del entorno de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación sin garantías, su uso comercial no está respaldado por validación.
- Riesgo de alucinación: no evaluado en la información disponible; por su tamaño y perplejidad, es esperable un riesgo alto en generación abierta.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Modelo base sin hardening: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Variante sin campo de intercambio (L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Variante sin campo de intercambio (L=4): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Variante conservative-only: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante con campo endurecido sin registros: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
