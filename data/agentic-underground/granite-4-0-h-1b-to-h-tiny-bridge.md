# agentic-underground/granite-4.0-h-1b-to-h-tiny-bridge

## Resumen

El modelo `agentic-underground/granite-4.0-h-1b-to-h-tiny-bridge` no es un modelo de lenguaje al uso, sino un puente de estado (*state bridge*) entrenado para conectar dos modelos de IBM Granite: Granite 4.0 H 1B y Granite 4.0 H Tiny. Lo desarrolla el colectivo agentic-underground aplicando el método LatentPort de Simon Villani (arXiv:2609.25053). El puente permite que el modelo pequeño (H Tiny, un MoE de 7B con 64 expertos) responda a partir de la memoria interna que construye el modelo grande (H 1B) al leer el prompt, sin que H Tiny tenga que procesar el historial completo de la conversación.

La relevancia técnica reside en que ambos modelos comparten arquitectura híbrida (36 capas Mamba-2 y 4 capas de atención), pero el estado recurrente de Mamba-2 no es transferible entre modelos entrenados por separado: según la model card, el estado nativo del 1B entregado a H Tiny produce una pérdida de 12,57 por token frente a 1,84 sin memoria alguna. El puente resuelve esto traduciendo la entrada de cada capa Mamba-2 y las claves/valores de las capas de atención, de modo que H Tiny construye su propio estado a partir de esas proyecciones.

El resultado medido es un cierre del 92,4 % de la brecha entre "leer nada" y "leer todo" (ratio de cierre nativo, NCR), y una aceleración de aproximadamente 2× en la generación cuando ambos modelos se ejecutan en una sola RTX 3090 en bf16. El repositorio ocupa 0,4 GB y contiene únicamente los tensores del puente, no los pesos de ninguno de los dos modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Puente de estado entre dos modelos híbridos Mamba-2/atención (36 capas Mamba-2 + 4 de atención en cada uno) |
| Parámetros totales | No disponible (el puente en sí no es un modelo generativo; los modelos base son H 1B y H Tiny de 7B con 64 expertos) |
| Parámetros activos | No disponible (H Tiny enruta cada token a 6 de sus 64 expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (tensores en f16 para mapas y f32 para correcciones; modelos base en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (366 MB, sin `__metadata__`) |

## Arquitectura y entrenamiento

El puente se compone de mapas lineales que traducen el flujo residual del modelo donante (H 1B) a las entradas normalizadas de cada capa Mamba-2 del modelo receptor (H Tiny), más mapas de claves y valores para las cuatro capas de atención (capas 5, 15, 25 y 35). Para cada capa Mamba-2 se almacena un tensor `k.<l>` de forma 3073 × 1536 en f16; para cada capa de atención, tensores `k.<l>` y `v.<l>` de 3073 × 512, junto con correcciones aprendidas `ck.<l>` y `cv.<l>` de 128 × 128 en f32, una por anchura de cabeza. Un tensor `layer_of` indica qué capa del 1B alimenta cada capa de H Tiny, y `meta` contiene las constantes de forma.

Ambos modelos base tienen anchura oculta 1536, 12 cabezas de consulta y 4 cabezas KV de anchura 128, y comparten la forma del estado Mamba-2 (48 cabezas, estado 128). El entrenamiento se realizó con el método LatentPort y herramientas propias no publicadas del colectivo. No se especifica el volumen de datos de ajuste, la composición del dataset ni si hubo RLHF o DPO. La innovación principal es precisamente evitar la copia directa del estado recurrente: en lugar de transferir el estado del 1B, el puente predice las entradas de cada capa para que H Tiny ejecute su propia proyección, convolución y escaneo.

## Capacidades

- Generación de texto delegada: H Tiny responde usando la memoria construida por el 1B, leyendo un único token del prompt.
- Transferencia de contexto entre modelos de distinto tamaño dentro de la misma familia Granite 4.0 H.
- Aceleración de inferencia: evita que el modelo pequeño procese el historial completo, con una mejora de aproximadamente 2× en los experimentos publicados.
- Compatibilidad con arquitecturas híbridas Mamba-2 + atención, incluyendo traducción de claves y valores en las capas de atención.
- No soporta tool calling, function calling ni razonamiento multi-paso por sí mismo; esas capacidades dependerían de los modelos base.
- No se documentan capacidades multilingües, de visión ni de audio.
- No dispone de modo de razonamiento (thinking) propio.

## Casos de uso

- Aceleración de asistentes conversacionales: en un chatbot con prompts largos, el 1B procesa el historial y el puente transfiere la memoria a H Tiny, que genera la respuesta con menor coste computacional por turno.
- Despliegue en hardware limitado: al reducir el trabajo del modelo pequeño sobre el contexto, permite servir respuestas con una sola GPU de consumo (RTX 3090) manteniendo ambos modelos en bf16.
- Investigación sobre transferencia de estado entre modelos: sirve como referencia reproducible para estudiar puentes LatentPort en arquitecturas Mamba-2, con métricas de cierre nativo publicadas.
- Prototipado de pipelines de inferencia híbrida: útil para evaluar arquitecturas donde un modelo grande actúa como codificador de contexto y uno pequeño como decodificador.
- Evaluación de robustez de guardarraíles: permite medir cómo se degradan las instrucciones de sistema cuando el modelo receptor no lee el prompt, un escenario relevante para auditorías de seguridad.
- Reproducción académica: el comando de `prattle_not` documentado permite replicar las mediciones de velocidad y pérdida en un checkout público.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| NCR con mapas solos | 0,916 |
| NCR con corrección aprendida | 0,924 |
| NCR desde un donante incorrecto | −0,175 |
| Preguntas correctas (de 7) | 7 (igual que cada modelo por separado) |
| Pérdida por token, H Tiny leyendo todo | 0,184 |
| Pérdida por token, H Tiny puenteado | 0,310 |
| Pérdida por token, H Tiny sin memoria | 1,837 |
| Pérdida por token, memoria de pregunta incorrecta | 2,126 |
| Aceleración, una RTX 3090 (run 1) | 1,98× (1,87–2,10) sobre techo de 3,68× |
| Aceleración, una RTX 3090 (run 2) | 2,06× (1,95–2,18) sobre techo de 3,95× |
| Aceleración, dos RTX 3090 (run 1) | 1,79× (1,61–1,98) sobre techo de 3,93× |
| Aceleración, dos RTX 3090 (run 2) | 1,78× (1,72–1,85) sobre techo de 3,99× |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El puente ocupa 366 MB en disco y se carga junto a los dos modelos base; la VRAM total depende de H 1B y H Tiny en bf16.
- Configuración probada: una RTX 3090 con ambos modelos en bf16, o dos RTX 3090 con un modelo en cada una.
- Cabe en GPU de consumo de 24 GB si se dispone de suficiente memoria para ambos modelos; no se documentan configuraciones con cuantización.
- El enrutamiento de expertos de H Tiny se ejecuta en la CPU del host, por lo que el rendimiento depende críticamente de la carga de CPU: una ejecución con todos los núcleos ocupados midió 1,38× sobre un techo de 2,69×.
- Despliegue mediante `prattle_not` (Rust, `prattle_core::bridge`); no es compatible con `transformers`, vLLM, llama.cpp ni Ollama de forma nativa.
- La aceleración se queda por debajo del techo teórico porque en el traspaso H Tiny debe ejecutar su propia proyección, convolución y escaneo sobre 36 capas de entrada traducida.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.0-h-1b-to-h-tiny-bridge | Puente de estado | No aplica (366 MB) | No disponible | Apache-2.0 | Hugging Face |
| ibm-granite/granite-4.0-h-1b | Modelo híbrido Mamba-2/atención | 1B | No disponible | Apache-2.0 | Hugging Face |
| ibm-granite/granite-4.0-h-tiny | MoE híbrido Mamba-2/atención | 7B (64 expertos, 6 activos) | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros puentes de estado en la información proporcionada.

## Limitaciones y advertencias

- El modelo receptor puenteado no lee el prompt ni el system prompt; el puente no transporta de forma fiable las instrucciones del sistema.
- Según la model card, en seis pares medidos las reglas de un system prompt se incumplen más a menudo con el puente que cuando el modelo grande lee el prompt directamente. No deben usarse instrucciones de sistema como guardarraíles.
- El estado Mamba-2 del 1B no es transferible directamente: entregarlo a H Tiny produce una pérdida peor que no dar memoria alguna (12,57 frente a 1,84).
- La memoria de una pregunta incorrecta empeora el resultado respecto a no tener memoria (2,126 frente a 1,837 de pérdida por token).
- La aceleración es sensible a la carga de CPU del host, con variaciones documentadas entre 1,38× y 2,06×.
- El puente no es un modelo `transformers` y requiere el runtime propietario `prattle_not`; las herramientas de ajuste no están publicadas.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación específicas.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la atribución a LatentPort y a los modelos base de IBM.

## Enlaces

- Hugging Face: https://huggingface.co/agentic-underground/granite-4.0-h-1b-to-h-tiny-bridge
- Modelo base H 1B: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- Modelo base H Tiny: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- Paper LatentPort: https://huggingface.co/papers/2609.25053
- LatentPort: https://latentport.com/
- Repositorio LatentPort: https://github.com/LatentPort/late
- Reproducción prattle_not: https://github.com/agentic-underground/prattle_not
