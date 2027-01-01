# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2

## Resumen
semsimula-ladder-live-code-d384-l2-none-norc-sr2 (SO-CODE) es un modelo de lenguaje para generación de texto desarrollado por dimitarpg13 dentro de la línea de investigación SemSimula (Generation 3). No es un transformer: pertenece a la familia de "conservative language models", modelos físicamente informados con un potencial escalar y dinámica lagrangiana de segundo orden, sin bloque de atención. El modelo se entrena sobre código Python del corpus CodeParrot clean con un presupuesto de cómputo de 315 millones de tokens.

Forma parte de un estudio pre-registrado ("ladder study") que compara, par a par, un modelo de segundo orden (con velocidad e inercia) frente a un gemelo de primer orden (FO-b-CODE) con todo lo demás idéntico. En este corpus de código, el segundo orden obtiene su mayor ventaja: perplexity de validación de 6,00 frente a 6,55 del primer orden, una mejora del 9,2 %. Además, este modelo actúa como línea base de dos colecciones adicionales: la de "pozos muertos" en el banco conjunto de V_theta y la de profundidad sobre código (variantes de 4 y 8 capas).

Su relevancia es principalmente investigadora: permite evaluar si la dinámica de segundo orden aporta ventajas reales en modelado de lenguaje conservativo frente a alternativas de primer orden, en un contexto de ablación controlada y con resultados pre-registrados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer (sin bloque de atención); dinámica de segundo orden con potencial escalar y formulación lagrangiana |
| Parámetros totales | No disponible (dimensión de modelo d384; recuento exacto no publicado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluación a bloque 512 en validación) |
| Tipos de cuantización | No disponible (pesos publicados en formato PyTorch) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (tamaño de repo 0,3 GB) |

## Arquitectura y entrenamiento
SO-CODE implementa el núcleo conservativo de Semantic Simulation con dinámica de segundo orden: el modelo dispone de estado de velocidad e inercia y se integra mediante un esquema de tipo BAOAB, con un potencial gaussiano anisotrópico (V_theta) y métrica jacobi/riemanniana para geodésicas. No hay bloque de atención; el modelo se etiqueta explícitamente como "non-transformer" y "no-attention-block", usando un espacio de Fock y mecánica lagrangiana en el diseño. La variante corresponde a la configuración l2 (dos capas), d384, "none" (sin pozos) y "norc".

El entrenamiento se realizó sobre `codeparrot/codeparrot-clean-train` (Python) con un presupuesto de 315 millones de tokens, comparable al de los modelos emparejados del estudio de escalera. La evaluación se realiza en `codeparrot/codeparrot-clean-valid` a bloque de 512 tokens, promediando las tres últimas evaluaciones de 500 pasos una vez estabilizado. No se reportan detalles sobre RLHF, DPO ni composición exhaustiva del dataset en la información disponible.

## Capacidades
- Generación de texto sobre código Python (modelo de lenguaje autorregresivo a nivel de tokens).
- Modelado de lenguaje con métrica de perplexity sobre código; el autor reporta que el segundo orden mejora especialmente en identificadores, y más cuanto más lejana está su ocurrencia previa.
- Inferencia mediante PyTorch (librería declarada: pytorch); no se documentan integraciones con vLLM, llama.cpp u Ollama.
- Capacidades de razonamiento avanzado, matemáticas, visión, audio, tool calling o agentes no disponibles en la documentación: el modelo está orientado a investigación y ablación de mecanismos.
- Multilingüe: declarado solo inglés.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso
- Investigación de modelos conservativos: evaluar el efecto de la dinámica de segundo orden frente a un gemelo de primer orden con idéntico presupuesto de tokens, usando el modelo como punto de referencia reproducible (perplexity 6,00 frente a 6,55).
- Ablaciones de mecanismo pre-registradas: servir de línea base para experimentos de pozos (Poisson-mode wells, dead-wells) y de profundidad (variantes L4/L8), donde el autor ya reporta resultados comparables (5,48 y 5,35).
- Estudio de sesgo de identificadores en código: analizar cómo la memoria de apariciones previas de identificadores afecta a la probabilidad de tokens, dado que el autor reporta que el primer orden falla más con identificadores lejanos.
- Prototipado en entornos de investigación en PyTorch: cargar pesos con tamaño de repo de 0,3 GB y reproducir evaluaciones de perplexity a bloque 512 sobre CodeParrot clean (validación).
- Generación de código experimental: explorar la calidad de generación de Python en tareas de modelado de lenguaje, sin expectativa de producción (licencia CC-BY-4.0 permite uso comercial con atribución).
- Reproducibilidad de papers: comparar resultados con los modelos emparejados publicados en las colecciones del autor (first-vs-second-order, dead-wells, depth-on-code) para validar conclusiones del estudio de escalera.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Dataset | Métrica | Valor |
|---|---|---|
| CodeParrot clean (Python), validation | Perplexity a bloque 512, estabilizado (media de las últimas tres evaluaciones de 500 pasos) | 5,9951 |

Comparativa reportada en la model card frente al gemelo de primer orden FO-b-CODE:

| Par/Corpus | Tokens | Segundo orden | Primer orden | Diferencia |
|---|---:|---:|---:|---:|
| Python code, sin pozos | 315M | SO-CODE **6,00** | FO-b-CODE **6,55** | **+9,2 %** |
| Python code, con 2 pozos Poisson | 315M | PM2-CODE **5,71** | FO-b-PM2-CODE **5,62** | **−1,6 %** |

Otros pares del estudio (referencia contextual): OpenWebText sin pozos 532,5M tokens: 58,32 frente a 61,16 (+4,9 %); TinyStories 315M: 5,16 frente a 5,28 (+2,3 %); OpenWebText 2,13B: 48,59 frente a 49,84 (+2,6 %). No hay resultados de MMLU, HumanEval o GSM8K disponibles.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación; el tamaño del repositorio es de 0,3 GB, lo que sugiere que los pesos caben en tarjetas de consumo, pero el coste de integración (múltiples pasos BAOAB, métricas riemannianas) puede incrementar el cómputo en tiempo de ejecución.
- GPU recomendadas: no disponibles; el modelo usa PyTorch sin integración declarada con vLLM, llama.cpp u Ollama.
- Opciones de despliegue: PyTorch (librería declarada). No hay soporte documentado para vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponibles. La ausencia de bloques de atención y el uso de integración numérica de segundo orden implican un perfil de cálculo distinto al de un transformer, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (perplexity Code) | Licencia |
|---|---|---|---|---|---|
| SO-CODE (este) | Conservativo, segundo orden, d384, l2 | No disponible | No disponible (eval. bloque 512) | 6,00 | CC-BY-4.0 |
| FO-b-CODE (gemelo) | Conservativo, primer orden, d384, l2 | No disponible | No disponible (eval. bloque 512) | 6,55 | CC-BY-4.0 |
| L4-CODE (misma línea) | Conservativo, segundo orden, 4 capas | No disponible | No disponible | 5,48 | CC-BY-4.0 |
| L8-CODE (misma línea) | Conservativo, segundo orden, 8 capas | No disponible | No disponible | 5,35 | CC-BY-4.0 |

No se dispone de modelos comparables fuera de la línea SemSimula con datos de perplexity verificados en la información proporcionada.

## Limitaciones y advertencias
- Los resultados de benchmarks están declarados por el autor y no verificados (`verified: false`).
- Modelo de investigación: no está diseñado para producción, asistencia en tiempo real ni tareas de razonamiento general.
- Solo inglés y exclusivamente código Python en los datos de entrenamiento; no hay garantías de generalización a otros lenguajes o dominios.
- No dispone de bloques de atención, por lo que su comportamiento con dependencias de largo alcance depende del diseño físico conservativo y no está cuantificado fuera de los experimentos del autor.
- Sesgos conocidos: no reportados formalmente; el autor documenta un sesgo específico de identificadores en el gemelo de primer orden, no en este modelo.
- Riesgo de alucinación: no evaluado; al ser un modelo pequeño (d384) y sin datos de generación humana, la calidad textual en producción no está garantizada.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no implica soporte ni estabilidad.
- La métrica de perplexity depende del protocolo de integración (BAOAB, métricas riemannianas); cualquier comparación con transformers requiere cautela.

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Gemelo de primer orden (FO-b-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Variante L4-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Variante L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Variante PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección dead-wells: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Colección depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Nota compañera (Dead Wells): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
