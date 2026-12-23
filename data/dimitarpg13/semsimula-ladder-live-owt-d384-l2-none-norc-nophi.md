# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi` es un modelo de lenguaje experimental de investigación desarrollado por el usuario `dimitarpg13`, etiquetado como "conservative-language-model" y encuadrado en una línea de trabajo denominada semsimula (semantic simulation). No es un transformer: la model card lo describe explícitamente como "non-transformer" y "no-attention-block", basado en un potencial escalar conservativo, mecánica lagrangiana, geometría riemanniana (geodésicas de Jacobi) y un integrador BAOAB con gradientes en vivo. El modelo pertenece a la "generación 3" de una escalera de ablaciones (ladder study) pre-registrada.

Concretamente, esta ficha corresponde a la celda VF0 del factorial "entrenado sin fuerza de pares": se entrenó desde cero sin la fuerza de pares enrutada V_φ (sin red de score, sin enrutamiento top-k y sin potencial de pares), de modo que los tokens solo interactúan entre sí a través de cinco canales de contexto ξ enrutados por contenido. El objetivo del experimento es medir cuánto vale la fuerza de pares cuando nada más compite con ella.

El modelo tiene 76.434.307 parámetros, ventana de contexto de bloque de 512 tokens, está entrenado sobre OpenWebText con un presupuesto de 532.480.000 tokens y alcanza una perplejidad de validación de 61,06 (frente a 49,81 de su brazo de control emparejado con GPT-2). Es relevante ahora porque forma parte de un dos-por-dos que aísla el efecto del paso de modo rígido (stiff-mode step) y de la fuerza de pares, con predicciones pre-registradas y resultados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; modelo de lenguaje conservativo con potencial escalar, formulación lagrangiana, geometría riemanniana (métrica de Jacobi) e integrador BAOAB (cfc) |
| Parametros totales | 76.434.307 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Bloque de 512 tokens (evaluación a block 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería pytorch); tamaño del repo 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura es no-transformer y carece de bloque de atención. Según las etiquetas y la model card, el modelo se construye sobre un potencial escalar conservativo (fully-conservative), con mecánica lagrangiana, potencial gaussiano anisotrópico, espacio de Fock y geometría riemanniana mediante geodésicas de Jacobi. La integración temporal usa el esquema BAOAB (etiqueta `baoab`, `cfc`) con gradientes en vivo (`live-gradients`). En esta variante concreta (VF0) no hay fuerza de pares V_φ: no existe red de score, ni enrutamiento top-k, ni potencial de pares; la única interacción entre tokens se produce a través de cinco canales de contexto ξ enrutados por contenido (`multi-channel-xi`, `no-pair-force`).

El entrenamiento se realizó desde cero sobre el dataset Skylion007/openwebtext con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico al de los demás modelos de la tabla comparativa en corpus, tokenizador y lotes de validación. El paso de modo rígido empleado es el "split" (split stiff-mode step). La ejecución se describe como saludable: sin disparadores de watchdog ni de picos; la norma global del gradiente superó 1,0 en 5 de 650 pasos registrados, todos entre los pasos 20.500 y 22.650, en torno al inicio del decaimiento (máximo 1,36). El coste fue de 0,81 s por paso incluyendo evaluaciones sobre una GPU de 102 GB, con pico de memoria de entrenamiento de 14,8 GB (18,9 GB con evaluación). No se menciona RLHF ni DPO; el paradigma es de modelado de lenguaje por simulación física, no de ajuste por preferencias.

## Capacidades

- Generación de texto en inglés (`pipeline: text-generation`).
- Modelado de lenguaje autorregresivo evaluado por perplejidad sobre OpenWebText (split de validación).
- Interacción entre tokens mediante cinco canales de contexto ξ enrutados por contenido, sin mecanismo de atención clásico.
- Integración física con gradientes en vivo mediante el esquema BAOAB y potencial escalar conservativo.
- Capacidad de ablación controlada: sirve como celda VF0 del factorial de fuerza de pares.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).
- Multilingüismo: no disponible; la model card declara únicamente inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si los mecanismos de atención pueden sustituirse por dinámicas conservativas con canales de contexto enrutados, manteniendo el mismo presupuesto de tokens y tokenizador.
- Estudios de ablación reproducibles: al compartir datos, semilla, horario y lotes con F3.1, SR2 y SR2-NP, permite aislar el efecto de la fuerza de pares y del paso de modo rígido en un diseño factorial dos-por-dos.
- Validación de hipótesis pre-registradas: el modelo está asociado a predicciones registradas antes del entrenamiento (VF-a, VN1, VN2), por lo que es útil como caso de estudio de metodología científica en machine learning.
- Benchmarking de perplejidad en lenguaje: con 61,06 de perplejidad en bloque 512 sobre OpenWebText, sirve como referencia para medir cuánto rendimiento se pierde al eliminar la fuerza de pares en modelos conservativos.
- Experimentos de física computacional aplicada a NLP: la formulación lagrangiana con integrador BAOAB y métrica de Jacobi puede reutilizarse para probar otros potenciales (gaussianos anisotrópicos, espacio de Fock) en tareas de generación.
- Docencia y divulgación: como ejemplo didáctico de modelo no-transformer con dinámica conservativa, es útil para explicar alternativas a la atención y el papel de los potenciales de interacción.
- Reproducción de bajo coste: el entrenamiento cabe en una GPU de 102 GB con pico de 14,8 GB, lo que facilita replicar el experimento en entornos académicos con recursos moderados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Perplejidad de validación (OpenWebText, block 512, settled) | 61,06 |
| Definicion de "settled" | Media de las tres últimas evaluaciones cada 500 pasos en block 512 (61,01; 61,10; 61,08) |
| Mejor perplejidad observada | 59,23 en el paso 31.000 (una evaluación baja; las tres siguientes rondan 61) |
| Relacion frente a GPT-2 emparejado | 1,226× |

Comparativa interna del autor (mismos datos, tokenizador y presupuesto de 532.480.000 tokens):

| Modelo | Paso de modo rigido | Fuerza de pares | Parametros | PPL settled | Diferencia frente a este modelo | vs GPT-2 |
|---|---|---:|---:|---:|---:|---:|
| Este modelo (VF0) | split | ninguna | 76.434.307 | 61,06 | — | 1,226× |
| F3.1 | split | entrenada | 76.572.110 | 57,76 | +5,7% | 1,160× |
| SR2 | flujo amortiguado exacto | entrenada | 76.572.110 | 58,32 | +4,7% | 1,171× |
| SR2-NP | flujo amortiguado exacto | ninguna | 76.434.307 | 58,51 | +4,4% | 1,175× |
| Brazo gpt2-matched | no disponible | no disponible | no disponible | 49,81 | +22,6% | 1,000× |

Resultados de las predicciones pre-registradas:

| ID | Prediccion | Probabilidad asignada | Resultado |
|---|---|---:|---|
| VF-a | La fuerza de pares vale algo cuando nada más compite: v₀ ≥ 0,03 (settled ≥ 59,52) | 70% | ACIERTO (61,06; v₀ = 0,056) |
| VN1 | El entrenamiento recupera al menos la mitad de la dependencia: v₀ ≤ 0,141 (settled ≤ 66,5) | 75% | ACIERTO (v₀ = 0,056, un quinto de la dependencia de 0,282 nats) |
| VN2 | Settled igual o por debajo de SR2-NP (58,51) | 20% | FALLO (61,06; +4,4%) |

Notas del autor sobre la solidez de VF-a: las evaluaciones oscilan unos 0,015 nats alrededor de su tendencia, por lo que la diferencia de dos medias settled tiene un error estándar cercano a 0,012 y el margen es de aproximadamente dos errores estándar. Un ajuste lineal de las últimas doce evaluaciones de ambas ejecuciones da 0,053, y mejor contra mejor da 0,032. Apagar la fuerza de pares en F3.1 ya entrenado cuesta 0,282 nats; entrenar sin ella cuesta 0,056, una quinta parte.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 0,9 GB, lo que sugiere que los pesos en precisión de entrenamiento caben holgadamente en GPUs de consumo, pero el autor no publica cifras de inferencia.
- Pico de memoria de entrenamiento: 14,8 GB (18,9 GB incluyendo evaluación) sobre una GPU de 102 GB.
- GPU utilizada en el entrenamiento: una GPU de 102 GB (el autor no especifica el modelo exacto).
- Cabe en GPU de consumo: no confirmado, pero el tamaño de pesos (0,9 GB de repo) y el pico de entrenamiento de 14,8 GB apuntan a que sí en tarjetas de 16-24 GB para inferencia; no hay datos oficiales.
- Opciones de despliegue: no disponible. La model card solo declara `library_name: pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no-transformer es improbable que funcionen sin adaptación.
- Latencia y throughput: no disponible para inferencia. En entrenamiento, 0,81 s por paso incluyendo evaluaciones.

## Comparativa con modelos similares

No hay modelos externos directamente comparables en la información proporcionada, ya que se trata de una arquitectura propietaria de investigación sin equivalente público conocido. La comparación disponible es interna, dentro de la propia escalera de ablaciones del autor:

| Modelo | Parametros | Contexto | PPL (OpenWebText, block 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (VF0) | 76.434.307 | 512 | 61,06 | CC-BY-4.0 | Hugging Face |
| F3.1 | 76.572.110 | 512 | 57,76 | no disponible en esta ficha | Hugging Face |
| SR2 | 76.572.110 | 512 | 58,32 | no disponible en esta ficha | Hugging Face |
| SR2-NP | 76.434.307 | 512 | 58,51 | no disponible en esta ficha | Hugging Face |
| gpt2-matched | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

Frente a un transformer emparejado en presupuesto de tokens (el brazo gpt2-matched), este modelo queda un 22,6% por detrás en perplejidad. Frente a sus hermanos de la misma familia, la ausencia de fuerza de pares cuesta entre un 4,4% y un 5,7% de perplejidad.

## Limitaciones y advertencias

- Arquitectura no estándar: al no ser transformer y carecer de bloque de atención, no es compatible con el ecosistema habitual de inferencia (vLLM, TGI, llama.cpp) sin trabajo de adaptación; la model card no documenta ningún camino de despliegue.
- Solo inglés: la model card declara únicamente `en`; no hay evidencia de capacidades multilingües.
- Contexto corto: la evaluación se realiza con bloques de 512 tokens; no se documenta soporte para contextos más largos.
- Riesgo de alucinación: no evaluado ni documentado; al ser un modelo de investigación con perplejidad alta (61,06 frente a 49,81 del control GPT-2 emparejado), no es adecuado para producción sin validación adicional.
- Sesgos: no documentados. El corpus es OpenWebText, con los sesgos propios de texto web en inglés.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es de investigación y no se han publicado evaluaciones de seguridad, robustez ni alineación.
- Resultados no verificados: el model-index marca `verified: false`; los números proceden del propio autor.
- Solidez estadística limitada de la conclusión principal: el margen de VF-a es de aproximadamente dos errores estándar según el propio autor, y la mejor perplejidad observada (59,23) es una evaluación aislada que no se sostiene en las tres siguientes.
- Predicción fallida: VN2 (settled ≤ 58,51) no se cumplió, con un 20% de probabilidad asignada de antemano.
- Sin datos de cuantización, latencia de inferencia ni throughput: no apto para planificación de capacidad en producción sin mediciones propias.
- Naturaleza experimental: forma parte de una escalera de ablaciones pre-registrada; su valor es científico (medir el efecto de la fuerza de pares), no como modelo de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi
- F3.1 (con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 mean-field pair force: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Nota VF0 en GitHub: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/VF0_F31_Without_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
