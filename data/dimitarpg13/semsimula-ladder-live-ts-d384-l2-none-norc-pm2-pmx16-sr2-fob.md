# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen
`semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. Se trata de un modelo no-transformer, sin bloques de atención, construido sobre un núcleo conservativo de simulación semántica con un potencial escalar anisotrópico gaussiano y dos pozos de modo de Poisson (PM2). La variante fob indica que está entrenada como un flujo de gradiente de verdadero primer orden: la dinámica de segundo orden (velocidad e inercia) se elimina y los modos rígidos se relajan de forma exacta.

El modelo se ha entrenado sobre TinyStories con exactamente 315.392.000 tokens y una dimensión de 384 con dos capas (d384-l2). Su relevancia es metodológica: forma parte de un estudio pre-registrado de ablación por escalera que compara pares de modelos gemelos entrenados con dinámica de segundo orden y de primer orden bajo presupuesto de tokens idéntico, para determinar si el núcleo conservativo necesita realmente inercia. En este par, el modelo de primer orden queda a la par de su gemelo de segundo orden (perplejidad 4,96 frente a 4,99).

La licencia es CC-BY 4.0, los idiomas soportados se limitan al inglés y el repositorio ocupa 0,3 GB con pesos en formato PyTorch. Es un artefacto de investigación, no un modelo orientado a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Semsimula no-transformer, sin bloque de atención; núcleo conservativo con potencial escalar anisotrópico gaussiano y 2 pozos de modo de Poisson (PM2), dinámica de primer orden (FO-b) |
| Parámetros totales | no disponible (dimensión 384, 2 capas; el recuento exacto no se indica en la información disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; las evaluaciones se realizan con bloque de 512 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo pertenece a la tercera generación (Gen 3) de la serie semsimula. Frente a un transformer con bloques de atención, emplea un núcleo conservativo basado en mecánica lagrangiana con un potencial escalar que modela la interacción entre tokens. La variante PM2 incorpora dos pozos de modo de Poisson con parámetro pmx16 y un factor sr2 en la etiqueta. La arquitectura se enmarca en las etiquetas del proyecto relacionadas con geometría riemanniana, geodésicas de Riemann, métrica de Jacobi, espacio de Fock y potencial gaussiano anisotrópico, además de integradores tipo BAOAB o cfc según los tags.

Esta variante concreta (fob) implementa un flujo de gradiente de verdadero primer orden: se congela el muelle de los pozos y se relajan de forma exacta los modos rígidos, eliminando cualquier término de velocidad o inercia. El entrenamiento se realizó en una sola sesión de 19.250 pasos con tamaño de lote 32 y secuencia de 512, lo que suma 315.392.000 tokens sobre el dataset roneneldan/TinyStories. Se usó el calendario de tasa de aprendizaje WSD de la escalera durante 16.250 pasos y después 3.000 pasos a la tasa mínima, idéntico al de los modelos gemelos de segundo orden (SO-TS) y de primer orden entre capas (FO-TS). Ambos gemelos parten del paso 0 con semilla 0, de modo que sus evaluaciones están emparejadas paso a paso. No se menciona RLHF ni DPO.

## Capacidades
- Generación de texto en inglés sobre el dominio de TinyStories (relatos infantiles cortos y sintéticos).
- Modelado de lenguaje autorregresivo evaluado mediante perplejidad en el split de validación.
- Entrenamiento como flujo de gradiente de primer orden conservativo, objeto de estudio de la ablación de mecanismos.
- Capacidad de estudio comparativo frente a su gemelo de segundo orden (SO-TS) y frente a un GPT-2 emparejado en tokens y calendario.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Soporte multilingüe: limitado al inglés.

## Casos de uso
- Investigación en arquitecturas no-transformer: el modelo sirve como punto de comparación controlado para medir el efecto de eliminar la dinámica de segundo orden en el núcleo conservativo, dado el emparejamiento exacto de semilla y calendario con el gemelo SO-TS.
- Reproducción de estudios de ablación pre-registrados: permite replicar la comparación de perplejidad a bloque 512 (4,96 frente a 4,99) con presupuesto de 315 millones de tokens, útil para validar metodologías de estudio tipo escalera.
- Experimentos de modelos basados en energía y física informada: el potencial gaussiano anisotrópico y los pozos de Poisson se pueden inspeccionar en el código de entrenamiento para estudiar cómo el potencial afecta a la generación.
- Generación de texto sintético limitado a dominio infantil en inglés: con perplejidad de 4,96 sobre TinyStories, puede emplearse para producir textos cortos controlados en ese registro, siempre con revisión humana.
- Banco de pruebas de cuantización y despliegue: al ser un modelo pequeño de 0,3 GB, sirve para probar herramientas de inferencia antes de escalar a modelos mayores, aunque no se documentan scripts de despliegue propios.
- Educación y divulgación: por su tamaño reducido y su núcleo físico-matemático heurístico, es un ejemplo didáctico para explicar alternativas al mecanismo de atención.

## Benchmarks y rendimiento
Los resultados que siguen proceden del model-index de la model card del autor. Son valores declarados, no verificados por terceros (`verified: false`).

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | roneneldan/TinyStories (validation) | Perplejidad (media de las últimas tres evaluaciones de 500 pasos a bloque 512, asentada) | 4,963 |

Detalle adicional declarado por el autor:

| Comparación | Referencia | Valor | Diferencia frente al gemelo |
|---|---|---|---|
| TinyStories, 2 pozos de Poisson | SO-TS (segundo orden) | 4,99 | Este modelo 4,96 (−0,5 %) |
| GPT-2 emparejado en tokens y calendario | GPT-2 (d384) | 4,47 | Este modelo +11,0 % por detrás |
| Variante de primer orden sin pozos (FO-b-TS) | SO-TS | 5,28 frente a 5,16 | +2,3 % |
| Variante de primer orden entre capas (FO-TS) | SO-TS | 5,13 frente a 5,16 | −0,6 % |

El autor indica que las evaluaciones en TinyStories varían ±0,06 entre evaluaciones consecutivas, por lo que recomienda leer la media de tres evaluaciones (5,04, 4,92 y 4,93 en los pasos 18.000, 18.500 y 19.000; mejor valor 4,80 en el paso 16.500). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, lo que sugiere un modelo pequeño apto para GPU de consumo, pero el autor no publica cifras.
- GPU recomendadas: no disponible. No se especifican A100, H100 ni RTX 4090.
- Cabe en consumer GPU: previsiblemente sí por el tamaño del repositorio (0,3 GB) y la dimensión 384 con 2 capas, aunque no se confirma en la información disponible.
- Opciones de despliegue: la model card indica la librería PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no se ofrece formato GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (perplejidad TinyStories o OWT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-PM2-TS) | d384, 2 capas (recuento no disponible) | bloque de evaluación 512 | TinyStories: 4,96 | cc-by-4.0 | Hugging Face, 577 descargas |
| SO-TS (gemelo de segundo orden, PM2) | d384, 2 capas | bloque de evaluación 512 | TinyStories: 4,99 | cc-by-4.0 | Hugging Face |
| FO-b-TS (primer orden, sin pozos) | d384, 2 capas | bloque de evaluación 512 | TinyStories: 5,28 | cc-by-4.0 | Hugging Face |
| GPT-2 emparejado (d384) | d384 (recuento no disponible) | bloque de evaluación 512 | TinyStories: 4,47 | no disponible en la información | Hugging Face (repositorio del autor) |

No se dispone de comparación con modelos comerciales o abiertos de uso general en la información proporcionada; los únicos comparables documentados son los gemelos de la serie semsimula y el GPT-2 emparejado del propio autor.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse solo con TinyStories, el dominio queda restringido a narraciones infantiles sintéticas.
- Riesgo de alucinación: no evaluado en la información disponible; la generación libre producto de un modelo de investigación no debería usarse sin verificación humana.
- Limitaciones de contexto e idioma: solo inglés; las evaluaciones usan bloque de 512 y no se publica una longitud de contexto máxima de inferencia.
- Licencia: CC-BY 4.0, permite uso comercial con atribución, pero el modelo está etiquetado como research y no hay garantías de robustez para producción.
- Caveats de producción: es un artefacto de ablación pre-registrada; sube +11,0 % en perplejidad respecto a un GPT-2 emparejado en tokens y calendario, por lo que no compite con transformers convencionales del mismo tamaño. Los benchmarks están declarados por el autor y no verificados.
- No se proporcionan scripts de despliegue, formatos cuantizados ni integración con servidores de inferencia estándar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo de segundo orden (PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden entre capas (FO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Gemelo de primer orden sin pozos (FO-b-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- SO-TS (segundo orden sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Pares de ejemplo en OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2 y https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Repositorio del autor (enlace truncado en la model card): https://github.com/d (no se dispone de la URL completa)
- Paper: no disponible en la información proporcionada.
