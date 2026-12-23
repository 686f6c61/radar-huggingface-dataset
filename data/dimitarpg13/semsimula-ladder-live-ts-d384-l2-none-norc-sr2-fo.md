# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el autor de Hugging Face `dimitarpg13` dentro de su línea de investigación SemSimula. No es un transformer: la arquitectura se basa en un potencial escalar y mecánica lagrangiana (modelo basado en energía, con dinámica de primer orden y reset de velocidad en cada frontera de capa), y se enmarca en un estudio pre-registrado de ablación de mecanismos que compara variantes de primer y segundo orden con presupuesto de tokens emparejado.

El modelo concreto tiene 384 dimensiones de estado oculto, 2 capas y entrena sobre TinyStories con 315,4 millones de tokens, alcanzando una perplejidad de validación de 5,13 en bloques de 512 tokens. Su relevancia es metodológica: sirve como evidencia empírica de que, en este diseño conservativo, la dinámica de primer orden con reset de velocidad por capa iguala a su gemelo de segundo orden (5,13 frente a 5,16), lo que cuestiona la necesidad de inercia y velocidad en el núcleo conservativo.

Es un artefacto de investigación, no un modelo de producción: su licencia es CC-BY-4.0, solo soporta inglés y su entrenamiento se limita a un corpus sintético de cuentos infantiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model no transformer (sin bloques de atención), basado en potencial escalar y mecánica lagrangiana; dinámica de primer orden con reset de velocidad en cada frontera de capa |
| Parametros totales | no disponible (dimensión oculta 384, 2 capas; el repo ocupa 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch`), repo de 0,6 GB; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula, una propuesta de "conservative language model" que sustituye el bloque de atención por un sistema físico: un potencial escalar anisótropo gaussiano, formulación lagrangiana, geometría riemanniana con geodésicas y métrica de Jacobi, y un integrador BAOAB (dinámica molecular) con gradientes en vivo. La variante `-fo` es la de primer orden, donde la velocidad se reinicia en cada frontera de capa en lugar de propagarse entre capas; conserva la rotación de los modos rígidos dentro de cada capa, a diferencia de la variante `-fob`, que elimina también esa rotación.

El entrenamiento usa exactamente 315.392.000 tokens de TinyStories (19.250 pasos × 32 × 512), los primeros 16.250 con el schedule WSD de la escalera y los últimos 3.000 al learning rate mínimo, tras fallar el chequeo de asentamiento y extenderse ambas ramas del par por igual. El estudio es pre-registrado y de presupuesto de tokens emparejado; la hipótesis Delta_TS dentro de ±3% se declaró HIT con −0,6%.

## Capacidades

- Generación de texto en inglés, entrenada específicamente sobre TinyStories (narrativa infantil sintética).
- Modelado de lenguaje autorregresivo con perplejidad de validación de 5,13 en bloques de 512.
- Investigación de ablación de mecanismos: comparación controlada de primer frente a segundo orden.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de razonamiento multi-paso, matemáticas avanzadas ni capacidades de visión o audio.
- Capacidad multilingüe: no disponible (solo inglés).
- Capacidad especial: dinámica conservativa con reset de velocidad por capa (variante FO-a).

## Casos de uso

- Estudio de ablación arquitectónica: usar el modelo como rama de primer orden en un par controlado con su gemelo de segundo orden (`...-sr2`) para medir el efecto de la inercia en el núcleo conservativo con presupuesto de tokens idéntico.
- Reproducción de investigación pre-registrada: validar los resultados declarados (perplejidad 5,13, Delta_TS −0,6%) ejecutando el mismo protocolo de entrenamiento y evaluación sobre TinyStories.
- Generación de cuentos infantiles sintéticos: el modelo produce narrativa simple en inglés coherente con el dominio de TinyStories, útil para generar datos sintéticos de baja complejidad.
- Benchmark de modelos basados en energía: servir como referencia de perplejidad para comparar integradores (BAOAB), potenciales (gaussiano anisótropo) y formulaciones geométricas.
- Docencia e ilustración de mecánica lagrangiana aplicada a ML: el modelo ejemplifica cómo un sistema físico conservativo puede modelar lenguaje sin atención.
- Exploración de eficiencia sin atención: evaluar coste y calidad de un modelo sin bloques de atención en un dominio acotado frente a transformers pequeños equivalentes.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validación (bloque 512, asentado, media de las tres últimas evaluaciones cada 500 pasos) | TinyStories (validation) | 5,13 |

Comparativa interna del estudio (perplejidad de validación, bloques de 512):

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText | 532,5M | SR2 58,32 | FO-b-OWT 61,16 | +4,9% |
| TinyStories, FO-a | 315M | SO-TS 5,16 | FO-TS 5,13 | −0,6% |
| OpenWebText, 64 pozos Poisson | 532,5M | PMX 54,63 | FO-b-PMX 54,02 | −1,1% |
| OpenWebText, 16 pozos Poisson | 532,5M | PMX-K16 54,24 | FO-b-PMX-K16 53,73 | −0,9% |
| OpenWebText, 2 pozos Poisson | 532,5M | PM2-PMX16 54,71 | FO-b-PM2-PMX16 53,81 | −1,6% |
| TinyStories, FO-b | 315M | SO-TS 5,16 | FO-b-TS 5,28 | +2,3% |
| TinyStories, 2 pozos Poisson | 315M | PM2-TS 4,99 | FO-b-PM2-TS 4,96 | −0,5% |
| Python code, FO-b | 315M | SO-CODE 6,00 | FO-b-CODE 6,55 | +9,2% |
| Python code, 2 pozos Poisson | 315M | PM2-CODE 5,71 | FO-b-PM2-CODE 5,62 | −1,6% |

Mejor perplejidad del modelo: 5,10 en el paso 18.000; valor asentado 5,13 (evaluaciones 5,10, 5,13, 5,17).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 0,6 GB en precisión de entrenamiento, por lo que la inferencia en fp32 rondaría ese orden y en fp16/bf16 aproximadamente la mitad.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repo (0,6 GB), aunque el autor no publica requisitos.
- Opciones de despliegue: no disponible; el modelo es PyTorch puro y no se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI (al no ser transformer, estos runners probablemente no lo soporten sin adaptación).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (TinyStories, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-TS) | no disponible (d384, L2) | no disponible | 5,13 | CC-BY-4.0 | Hugging Face |
| SO-TS (`...-sr2`) | no disponible (d384, L2) | no disponible | 5,16 | CC-BY-4.0 | Hugging Face |
| FO-b-TS (`...-sr2-fob`) | no disponible (d384, L2) | no disponible | 5,28 | CC-BY-4.0 | Hugging Face |
| PM2-TS (`...-pm2-pmx16-sr2`) | no disponible (d384, L2) | no disponible | 4,99 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con transformers pequeños estándar en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre TinyStories: el dominio es narrativa infantil sintética; no generaliza a texto general, código ni razonamiento.
- Solo inglés; sin capacidades multilingües.
- Arquitectura no transformer sin atención: no es compatible de forma directa con ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI) y requiere código propio del autor.
- Métricas no verificadas (`verified: false` en el model-index); los resultados son declarados por el autor.
- Riesgo de alucinación no evaluado; el modelo no tiene mecanismos de seguridad ni alineación (sin RLHF/DPO documentados).
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad en producción.
- Longitud de contexto no documentada; la evaluación se limita a bloques de 512 tokens.
- Sesgos: no documentados; el corpus TinyStories es sintético y de dominio muy acotado.
- No soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Gemelo de segundo orden (SO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Variante FO-b-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Colección first-vs-second-order (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (CFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del estudio pre-registrado: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
