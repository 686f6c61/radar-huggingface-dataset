# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-2b

## Resumen

PMX-K16-2B es un modelo de lenguaje de investigación de 76,5 millones de parámetros, desarrollado por el autor de Hugging Face `dimitarpg13` dentro de la familia "semsimula". No es un transformer: es un modelo generativo conservativo basado en mecánica lagrangiana, con un potencial escalar y pozos de modo Poisson (dieciséis pozos) integrados de forma exacta mediante un integrador simpléctico (BAOAB, con formulación cFC). Se entrenó exclusivamente sobre OpenWebText en inglés.

El modelo es un eslabón de un estudio de escalado en profundidad ("ladder study") preinscrito: compara, paso a paso, el efecto de añadir los pozos Poisson sobre una línea base idéntica sin pozos (SR2-2B), ambos con 2,13 mil millones de tokens de entrenamiento. El resultado principal es que los pozos mejoran la perplejidad de validación un 10,8 % frente a SR2-2B (43,34 frente a 48,59), ampliando la ventaja observada a 0,53B tokens.

Su relevancia es metodológica: sirve para estudiar arquitecturas no-transformer con dinámica conservativa, geometría de Riemann (métrica de Jacobi), espacio de Fock y register de modos, no como base de producción. No incluye bloque de atención ni componentes de tipo Transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, basado en mecánica lagrangiana con potencial escalar anisotrópico gaussiano y 16 pozos de modo Poisson; integrador exacto cFC/BAOAB; geometría de Riemann con métrica de Jacobi |
| Parametros totales | 76.578.318 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluación); contexto máximo no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`library_name: pytorch`); repositorio de 3,1 GB |

## Arquitectura y entrenamiento

La arquitectura sustituye la pila de bloques Transformer con atención por un sistema dinámico conservativo: dos capas (`l2`) que operan como un flujo amortiguado sobre un potencial escalar, con un banco de pozos de modo Poisson de dieciséis pozos (de ahí `pm16-pmx16`) y un par de fuerzas (`sr2`) integrado mediante un integrador exacto (BAOAB/cFC). La mitad de la parametrización reside en el banco de pozos Vθ (35.427.080 parámetros), 6.208 parámetros más que la línea base SR2-2B. La formulación es completamente conservativa y se apoya en geometría de Riemann con métrica de Jacobi.

El entrenamiento se realizó sobre ventanas aleatorias del pool de 2,0B tokens de OpenWebText de la propia escalera, exactamente 2.129.920.000 tokens (130.000 pasos × 32 × 512). Se mantuvieron idénticos respecto a SR2-2B el dataset, los lotes, las ventanas de evaluación, el calendario de learning rate y la semilla, para comparación emparejada por paso. El modelo forma parte de la generación 3 ("Gen 3") de la escalera y su estudio fue preinscrito (predicciones WT1–WT4 publicadas antes del lanzamiento).

## Capacidades

- Generación de texto autoregresiva en inglés.
- Modelado probabilístico de lenguaje (perplejidad); es su métrica principal de evaluación.
- Dinámica conservativa estudiable a nivel de mecanismo: ablaciones de pozos, par de fuerza, orden de la dinámica (versión de primer orden FO-b-PMX-K16-2B derivada del mismo).
- Investigación de ablaciones controladas ("matched token budget") y reproducción de escalado en profundidad.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio, tool calling ni agentes.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Estudio de arquitecturas no-transformer: utilizable como referencia controlada para comparar dinámicas conservativas, pozos de modo y formulaciones de primer o segundo orden en tareas de modelado de lenguaje sobre OpenWebText.
- Reproducción de resultados de la escalera semsimula: sirve para verificar la comparación emparejada por paso con SR2-2B (mismo seed, mismos lotes y calendario), útil en trabajos experimentales de ablación.
- Ablación de mecanismos ("mechanism ablation"): la versión FO-b y las líneas base permiten aislar el efecto de los pozos Poisson o del par de fuerza apagándolos en inferencia.
- Investigación académica sobre modelos basados en energía: referencia para validar si un potencial escalar aprendido puede sustituir a la atención en modelos pequeños.
- Educación sobre teoría de dinámica lagrangiana aplicada a ML: ejemplo reproducible de integrador BAOAB/cFC y métrica de Jacobi en un LM entrenado.
- Benchmark interno de pipelines de investigación: modelo con perplejidad de validación declarada (43,34) para pruebas de entrenamiento/inferencia de modelos de ~76M parámetros en PyTorch.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Capas | Tokens | Perplejidad de validación (bloque 512) | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|
| PMX-K16-2B (este modelo) | 2 | 2,13B | 43,34 | — |
| SR2-2B (mismo modelo sin pozos) | 2 | 2,13B | 48,59 | −10,8 % |
| PMX-K16 (0,53B tokens) | 2 | 0,53B | 54,24 | −20,1 % |
| SR2 (0,53B tokens) | 2 | 0,53B | 58,32 | −25,7 % |
| GPT-2 emparejado (G2B) | 8 | 2,13B | 42,69 | +1,5 % |
| SR2-NP-L8-2B (8 capas, sin par de fuerza) | 8 | 2,13B | 38,90 | +11,4 % |

Notas del autor: perplejidad "settled" 43,34 = media de las tres últimas evaluaciones (43,18; 43,83; 43,02). Mejor 42,27 en el paso 126.500; final 43,02. Dataset de evaluación: OpenWebText `validation` (bloque 512). La ganancia sobre SR2-2B es de 0,114 nats frente a 0,073 nats a 0,53B tokens.

Versión de primer orden (FO-b-PMX-K16-2B): 45,73, 0,054 nats (5,5 %) por detrás de este modelo; con el par de fuerza apagado en inferencia pierde 0,89 nats/token frente a 0,02 de este modelo.

No hay MMLU, HumanEval, GSM8K ni otras métricas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por tamaño (76,6M parámetros), en FP32 ocuparía aproximadamente 0,31 GB de pesos, y en FP16/BF16 unos 0,15 GB, siempre más overhead de activaciones e integrador; cifras estimadas, no declaradas.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (RTX 30xx/40xx o superiores) puede alojarlo; lo limitante es la latencia del integrador, no la memoria.
- Cabe en GPU consumer: sí, por tamaño de parámetros; no hay requisitos publicados.
- Opciones de despliegue: solo PyTorch (`library_name: pytorch`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al no ser Transformer, estos motores no son aplicables sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | PPL (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| PMX-K16-2B (este modelo) | 76,6M | 2 | 512 (evaluación) | 43,34 | CC-BY-4.0 | Hugging Face |
| SR2-2B (línea base sin pozos) | 76,6M − 6.208 | 2 | 512 (evaluación) | 48,59 | No disponible en la información | Hugging Face |
| GPT-2 emparejado (G2B) | No disponible (~33,7M según el autor) | 8 | No disponible | 42,69 | No disponible | Hugging Face |
| SR2-NP-L8-2B | No disponible | 8 | 512 (evaluación) | 38,90 | No disponible | Hugging Face |

Nota del autor: las ratios de parámetros frente a GPT-2 son "for orientation, not a like-for-like efficiency claim".

## Limitaciones y advertencias

- Modelo de investigación: no está validado para uso en producción ni se documentan pruebas más allá de la perplejidad en OpenWebText.
- Solo inglés; sin capacidades multilingües declaradas.
- Contexto de evaluación de 512 tokens; contexto máximo real no disponible.
- Riesgo de alucinación: no se documenta evaluación de calidad de generación, veracidad ni seguridad más allá de la perplejidad.
- El propio autor reconoce que una parte de la mejora sobre SR2-2B puede deberse a que SR2-2B se ralentiza en el pico de learning rate, y que "una sola ejecución no puede decir cuánto"; la causa de un episodio de divergencia con la versión de primer orden "no está establecida".
- Sin datos de sesgos más allá de los propios de OpenWebText.
- Licencia CC-BY-4.0: permite uso comercial con atribución; sin embargo, el carácter de modelo de investigación experimental desaconseja su uso en aplicaciones productivas.
- Sin soporte documentado de cuantización ni motores de inferencia estándar; requiere PyTorch y el código del autor.
- Métricas declaradas por el autor no verificadas (`verified: false`).

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-2b
- Colección Gen 3 (2B tokens): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Línea base SR2-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- Modelo PMX-K16 (0,53B): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Modelo SR2 (0,53B): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 emparejado (G2B): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- SR2-NP-L8-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- Versión de primer orden FO-b-PMX-K16-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob-2b
- Notas de preinscripción (GitHub): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/PMX_K16_at_2B_Two_Layers.md
- Papel: https://github.com/dimitarpg13/semsimula-paper
