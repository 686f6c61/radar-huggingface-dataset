# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob` es un modelo de lenguaje de investigación de tipo *conservative language model* desarrollado por el usuario de Hugging Face `dimitarpg13`, dentro de la familia Semantic Simulation (generación 3). A diferencia de los transformers habituales, no usa bloques de atención: modela la generación de texto como un flujo gradiente de primer orden sobre un potencial escalar, con 16 pozos de modos de Poisson (PMX-K16) y dinámica lagrangiana conservativa.

El modelo es una de las piezas de un estudio de ablación pre-registrado («ladder study») que compara, con presupuesto de tokens emparejado, dinámica de segundo orden (con velocidad e inercia) frente a dinámica de primer orden pura. En este caso concreto (FO-b-PMX-K16) el modelo de primer orden supera ligeramente a su gemelo de segundo orden sobre OpenWebText: perplejidad de validación 53,73 frente a 54,24 (−0,9 %). Es relevante ahora porque aporta evidencia empírica sobre si el núcleo conservativo necesita dinámica de segundo orden, y porque muestra que esa ventaja no se mantiene al escalar a 2,13B de tokens, donde el gemelo de segundo orden pasa por delante (45,73 frente a 43,34).

Se trata de un modelo de investigación con 384 dimensiones de modelo (d384) y 2 capas (l2), entrenado sobre 532,5M de tokens de OpenWebText, con licencia CC-BY-4.0 y pesos en formato PyTorch (tamaño de repositorio de 0,3 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo (flujo gradiente de primer orden sobre potencial escalar anisotropo gaussiano, con 16 pozos de modos de Poisson / PMX-K16) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a block length 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (library_name: pytorch; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo pertenece a la línea Semantic Simulation (Gen 3) y sustituye el bloque de atención por una dinámica física: un potencial escalar anisotropo gaussiano con 16 pozos de modos de Poisson (PMX-K16) sobre el que se integra un flujo gradiente de primer orden, sin velocidad ni inercia. Los tags de la model card indican integradores y formalismos como cfc (Coarse Flow Conservative?), BAOAB, Fock space, geometría riemanniana, geodésicas riemannianas y métrica de Jacobi, además de «fully-conservative». En esta variante FO-b-PMX-K16, el muelle congelado de los pozos y los modos rígidos se relajan de forma exacta y no hay variable de velocidad en ningún punto.

El entrenamiento es un estudio de ablación («ladder study») pre-registrado con gradientes vivos y presupuesto de tokens emparejado, sobre el corpus OpenWebText (Skylion007/openwebtext) con 532,5M de tokens y configuración d384 y 2 capas. No se documenta en la información disponible el uso de RLHF, DPO ni número de épocas. El resultado principal es que, con 16 pozos, la dinámica de primer orden queda por delante de su gemelo de segundo orden (−0,9 % de perplejidad, emparejado por paso −0,87 %, dispersión 0,14 %). Al entrenar la misma pareja con 2,13B de tokens, la ventaja se invierte: el modelo de primer orden queda un 5,5 % (0,054 nats) por detrás de su gemelo de segundo orden, con una brecha que se abre en un único episodio alrededor del pico de tasa de aprendizaje (pasos 45.500 a 49.500) y cuya causa no está establecida.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje puro; no se documentan capacidades de razonamiento, código, matemáticas ni visión en esta ficha.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- No se documenta modo de pensamiento (thinking), audio ni otras modalidades.

## Casos de uso

- Investigación sobre dinámica conservativa en modelos de lenguaje: este modelo sirve como punto de comparación emparejado (primer orden frente a segundo orden) en estudios controlados sobre el núcleo conservativo de Semantic Simulation, a igualdad de datos y presupuesto de tokens.
- Ablación de mecanismos de atención frente a modelos físicos: útil para investigadores que quieran reproducir un baseline que sustituye la atención por un flujo gradiente con pozos de modos de Poisson y medir perplejidad en OpenWebText.
- Referencia de escalado de tokens: con 532,5M de tokens este modelo es la referencia de la variante FO-b-PMX-K16; compararlo con su versión de 2,13B de tokens permite estudiar cómo el orden de la dinámica interactúa con el presupuesto de entrenamiento.
- Validación de integradores físicos: el modelo documenta formalismos como BAOAB, cfc y geodésicas riemannianas, por lo que puede usarse para verificar la estabilidad numérica y la calidad de generación de dichos esquemas en texto.
- Prototipado de modelos de lenguaje no-transformer: como baseline de 2 capas y dimensión 384 con pesos ligeros (0,3 GB), es adecuado para probar infraestructura de inferencia alternativa a la atención antes de escalar.
- Análisis de régimen de convergencia: el episodio de divergencia alrededor de los pasos 45.500–49.500 documentado en la versión de 2,13B de tokens lo convierte en un objeto de estudio útil para diagnosticar inestabilidad en flujos gradientes de primer orden.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, `verified: false`), perplejidad de validación en OpenWebText a bloque 512:

| Modelo | Orden | Tokens | Perplejidad | Diferencia |
|---|---|---:|---:|---:|
| SR2 (OpenWebText, sin pozos) | 2.º | 532,5M | 58,32 | — |
| FO-b-OWT (OpenWebText, sin pozos) | 1.º | 532,5M | 61,16 | +4,9 % |
| SO-TS (TinyStories, sin pozos) | 2.º | 315M | 5,16 | — |
| FO-TS (TinyStories, primer orden entre capas) | 1.º | 315M | 5,13 | −0,6 % |
| PMX (64 pozos) | 2.º | 532,5M | 54,63 | — |
| FO-b-PMX (64 pozos) | 1.º | 532,5M | 54,02 | −1,1 % |
| PMX-K16 (16 pozos) | 2.º | 532,5M | 54,24 | — |
| **FO-b-PMX-K16 (este modelo, 16 pozos)** | **1.º** | **532,5M** | **53,73** | **−0,9 %** |
| PM2-PMX16 (2 pozos) | 2.º | 532,5M | 54,71 | — |
| FO-b-PM2-PMX16 (2 pozos) | 1.º | 532,5M | 53,81 | −1,6 % |
| FO-b-TS (TinyStories, sin pozos) | 1.º | 315M | 5,28 | +2,3 % |
| PM2-TS (TinyStories, 2 pozos) | 2.º | 315M | 4,99 | — |
| FO-b-PM2-TS (TinyStories, 2 pozos) | 1.º | 315M | 4,96 | −0,5 % |
| SO-CODE (Python, sin pozos) | 2.º | 315M | 6,00 | — |
| FO-b-CODE (Python, sin pozos) | 1.º | 315M | 6,55 | +9,2 % |
| PM2-CODE (Python, 2 pozos) | 2.º | 315M | 5,71 | — |
| FO-b-PM2-CODE (Python, 2 pozos) | 1.º | 315M | 5,62 | −1,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La métrica declarada en el model-index para este modelo es perplejidad 53,73 (media de las tres últimas evaluaciones de 500 pasos a bloque 512, ya estabilizada).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con dimensión 384, 2 capas y un repositorio de 0,3 GB, se espera que la inferencia quepa con holgura en GPU consumer, aunque el tamaño exacto de parámetros no está publicado.
- GPU recomendadas: no disponible; por tamaño de pesos probablemente cualquier GPU moderna con más de 2 GB de VRAM sirve, pero no se documenta.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del repositorio (0,3 GB), sin lista concreta de GPUs publicada.
- Opciones de despliegue: no se documenta integración con vLLM, llama.cpp, Ollama ni TGI. Al ser una arquitectura no-transformer con pesos PyTorch, el despliegue estándar requeriría el código del autor; no hay formato GGUF documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText) | Licencia | Orden |
|---|---|---|---|---|---|
| FO-b-PMX-K16 (este modelo) | no disponible (d384, 2 capas) | no disponible (evaluado a 512) | 53,73 | CC-BY-4.0 | 1.º |
| PMX-K16 (gemelo de segundo orden) | no disponible | no disponible | 54,24 | CC-BY-4.0 | 2.º |
| FO-b-PMX (64 pozos) | no disponible | no disponible | 54,02 | CC-BY-4.0 | 1.º |
| FO-b-PM2-PMX16 (2 pozos) | no disponible | no disponible | 53,81 | CC-BY-4.0 | 1.º |

Las alternativas más cercanas son los propios gemelos de la colección del autor; no se dispone de comparativas frente a transformers de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Modelo estrictamente de investigación: la model card lo etiqueta como estudio pre-registrado de ablación, no como modelo para producción.
- Solo inglés; no se documenta soporte multilingüe.
- La ventaja frente al gemelo de segundo orden solo se sostiene con 532,5M de tokens; a 2,13B de tokens este mismo modelo queda un 5,5 % por detrás de su gemelo de segundo orden, según la propia model card.
- La brecha en la versión de 2,13B de tokens se abre en un episodio de pasos 45.500 a 49.500 alrededor del pico de tasa de aprendizaje cuya causa no está establecida: riesgo conocida de inestabilidad en el entrenamiento.
- Perplejidad de validación elevada (53,73 en OpenWebText a bloque 512) en comparación con modelos de lenguaje de producción; no hay datos de generación cualitativa, tool calling ni seguimiento de instrucciones.
- Riesgo de alucinación: no evaluado, pero es esperable en un modelo de 2 capas entrenado con 532,5M de tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no hay declaración de garantías ni evaluación de sesgos.
- No se documenta contexto máximo, cuantizaciones compatibles ni soporte en frameworks de inferencia estándar (vLLM, llama.cpp, Ollama); desplegarlo fuera del código del autor no está garantizado.
- Los resultados del model-index están marcados como `verified: false`.

## Enlaces

- Página en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Gemelo de segundo orden PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Versión con 2,13B de tokens (FO-b-PMX-K16-2B): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob-2b
- Versión de segundo orden con 2,13B de tokens (PMX-K16-2B): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-2b
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (ladder OpenWebText): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
