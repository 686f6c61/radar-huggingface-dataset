# hsilvosa/Alza-1B-A300M-Chat

## Resumen

Alza-1B-A300M-Chat es un modelo conversacional en español desarrollado por el autor independiente hsilvosa, obtenido mediante post-entrenamiento (SFT y una ronda de honestidad anti-sicofancia) del modelo base hsilvosa/Alza-1B-A300M. Se trata de un Mixture of Experts de grano fino con 996,13 millones de parámetros totales en el backbone y 269,47 millones activos por token, entrenado desde cero con un presupuesto aproximado de 50 euros en una única GPU NVIDIA H100 Spot (más destilación local en una RTX 3060 de 12 GB).

El modelo emplea una arquitectura MoE propia (alza_moe) con 32 expertos enrutados de los que se activan 4 por token en 22 capas MoE, un tokenizador SuperBPE de español de 32.768 tokens y un entrenamiento previo de 13.500 millones de tokens sobre fuentes Apache-2.0, CC-BY-4.0 y ODC-BY sin datos derivados de Llama. Su relevancia radica en ser un modelo nativo en español entrenado íntegramente from-scratch con licencia Apache-2.0, un caso poco frecuente en el ecosistema open source, y con un foco explícito en honestidad y resistencia a la adulación.

La versión Chat añade 63.702 conversaciones de SFT con máscara de asistente, 1.300 trazas verificadas destiladas localmente en español y una ronda adicional de 6.611 conversaciones con replay para reducir la sicofancia. El modelo soporta chat mediante plantilla ChatML e incluye scripts autocontenidos de configuración y modelado (custom_code).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de grano fino (alza_moe), 22 capas MoE con 32 expertos y top-4 activos por token |
| Parametros totales | 996,13 millones (backbone) |
| Parametros activos | 269,47 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 1,99 GB); requiere trust_remote_code |

## Arquitectura y entrenamiento

Alza-1B-A300M-Chat es un Mixture of Experts de grano fino con 996,13 millones de parámetros totales y 269,47 millones activos. El enrutamiento selecciona 4 de 32 expertos en cada una de las 22 capas MoE (capas 2 a 23), y la implementación permite inspeccionar los logits del router y los índices top-k por token con `output_router_logits=True`. El tokenizador es un SuperBPE de español de 32.768 tokens, entrenado también desde cero.

El modelo base se preentrenó con 13.500 millones de tokens (val_bpb = 0,6814). El post-entrenamiento consistió en dos épocas de Chat SFT con máscara de asistente sobre 63.702 conversaciones más 1.300 trazas destiladas localmente y verificadas en español, seguidas de una época de ronda de honestidad anti-sicofancia con 6.611 conversaciones y replay. Los datasets empleados incluyen smoltalk, tulu-3-sft-mixture, OpenCodeInstruct, RAG_Multilingual, oasst2 y aya_dataset. El proyecto reserva especial atención a la honestidad y a la evitación de la adulación. La paridad entre el modelo exportado a transformers y el modelo nativo de entrenamiento se verificó con `max_abs_diff = 0.0`, coincidencia de argmax y coincidencia exacta en decodificación con caché KV de 6 pasos.

## Capacidades

- Generación de texto conversacional multi-turno en español e inglés mediante plantilla ChatML.
- Conversación instructiva tras SFT sobre datos diversos (tulu-3, smoltalk, oasst2, aya).
- Honestidad reforzada y resistencia a la sicofancia gracias a la ronda de honestidad con replay.
- Capacidad básica de razonamiento y conocimiento general evaluada en tareas de XNLI-ES, HellaSwag-ES, ARC-ES, PAWS-ES, Belebele-ES y XStoryCloze-ES.
- Instrucciones de código incluidas en el dataset de SFT (OpenCodeInstruct), aunque no se han publicado resultados en benchmarks de código.
- Inspección del enrutamiento MoE por token mediante `output_router_logits=True`.
- No se documentan tool calling, function calling, modo de razonamiento explícito, visión ni audio en la información disponible.

## Casos de uso

- Asistentes conversacionales en español de bajo coste: el modelo puede atender conversaciones multi-turno con plantilla ChatML en entornos con menos de 2 GB de pesos BF16, adecuado para prototipos y despliegues donde el presupuesto de VRAM es reducido.
- Mitigación de alucinaciones en preguntas factuales con corrección explícita: la ronda de honestidad anti-sicofancia está orientada a que el modelo no dé la razón al usuario cuando este sostiene una afirmación errónea (el ejemplo de la model card sobre la capital de Australia lo ilustra), útil en asistentes educativos o de verificación.
- Destilación y experimentación académica con MoE: al ser un MoE de grano fino entrenado from-scratch con código propio, sirve como banco de pruebas para estudiar enrutamiento de expertos y técnicas de post-entrenamiento en español sin dependencias de Llama.
- Investigación sobre alineación y honestidad: la ronda de honestidad con replay y el código de inspección del router permiten analizar cómo afectan las rondas anti-sicofancia al enrutamiento y al comportamiento del modelo.
- Chat en español para aplicaciones con requisitos de licencia permisiva: al ser Apache-2.0 y no contener datos derivados de Llama, es adecuado para productos que exigen trazabilidad de licencias de datos.
- Entrenamiento de modelos derivados: su licencia Apache-2.0 y su base publicada permiten continuar el preentrenamiento o el SFT sobre dominios específicos (legal, sanitario o RAG multilingüe) sin restricciones de uso comercial.

## Benchmarks y rendimiento

La model card publica resultados de la suite `lm-eval` en español (0-shot, 500 muestras por tarea, BF16). EsCoLA se reporta con su MCC porque todos los modelos por debajo de 2,3B colapsan hacia una sola clase; Avg6 promedia las seis tareas restantes. Los valores de Salamandra-2B-Instruct están truncados en la información disponible.

| Modelo | Activo / Total | Tokens preentrenamiento | XNLI-ES | HellaSwag-ES | XStoryCloze-ES | ARC-ES | PAWS-ES | Belebele-ES | EsCoLA (MCC) | Avg6 ↑ |
|---|---|---|---|---|---|---|---|---|---|---|
| Alza-1B-A300M-Chat | 269M / 996M | 13,5B + SFT | 45,6% | 40,2% | 59,0% | 28,8% | 50,6% | 23,6% | 68,4% (0,00) | 41,30% |
| Alza-1B-A300M (Base) | 269M / 996M | 13,5B | 43,4% | 38,8% | 57,6% | 27,8% | 51,8% | 25,6% | 63,6% (-0,01) | 40,83% |
| Llama-Nova-1B-Chat (EN indie) | 969M / 969M | 34B | 33,4% | 28,6% | 53,4% | 26,0% | 56,0% | 26,0% | 31,6% (0,00) | 37,23% |
| SmolLM2-360M-Instruct | 362M / 362M | 4T | 36,4% | 29,4% | 53,4% | 29,2% | 55,2% | 23,8% | 31,6% (0,00) | 37,90% |
| SmolLM2-1.7B-Instruct | 1,71B / 1,71B | 11T | 38,2% | 37,2% | 61,2% | 30,6% | 57,6% | 35,0% | 32,0% (+0,04) | 43,30% |
| Qwen2.5-0.5B-Instruct | 494M / 494M | 18T | 41,0% | 38,0% | 60,0% | 26,8% | 53,8% | 41,8% | 31,8% (-0,06) | 43,57% |
| Qwen3-0.6B | 752M / 752M | 36T | 38,2% | 37,0% | 55,6% | 30,6% | 60,4% | 51,6% | 66,8% (+0,03) | 45,57% |
| Salamandra-2B (BSC) | 2,25B / 2,25B | 12,875T | 46,8% | 50,0% | 69,2% | 32,4% | 57,2% | 25,2% | 60,0% (-0,10) | 46,80% |
| Salamandra-2B-Instruct (BSC) | 2,25B / 2,25B | 12,875T + SFT | 45,4% | 52,8% | 71,0% | no disponible | no disponible | no disponible | no disponible | no disponible |

El post-entrenamiento mejora el modelo base en 5 de 7 benchmarks españoles; el modelo final queda por delante de Llama-Nova-1B-Chat y SmolLM2 en Avg6 y por detrás de los modelos con entre 10 y 1.000 veces más tokens de preentrenamiento (SmolLM2-1.7B, Qwen2.5-0.5B, Qwen3-0.6B y Salamandra-2B). No se publican resultados en benchmarks de código, matemáticas ni tool calling.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 2 GB de pesos más la caché KV y activaciones; no se especifica la longitud de contexto, por lo que la cifra exacta de caché KV no está disponible.
- GPU recomendadas: el autor entrenó en una NVIDIA H100 Spot y realizó destilación y pruebas en una RTX 3060 de 12 GB. Para inferencia, cualquier GPU con al menos 4 GB de VRAM en BF16 es suficiente según el tamaño del repositorio (2,0 GB).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 y superiores; la model card no publica mediciones específicas de consumo de VRAM más allá del ejemplo de la RTX 3060 12 GB para destilación.
- Opciones de despliegue: la model card solo documenta `transformers` con `trust_remote_code=True` (scripts `modeling_alza.py` y `configuration_alza.py`). No se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF; su compatibilidad no está verificada en la información disponible.
- Latencia y throughput: no disponibles. Los scripts permiten decodificación con caché KV (verificada en 6 pasos).

## Comparativa con modelos similares

| Aspecto | Alza-1B-A300M-Chat | Qwen3-0.6B | SmolLM2-1.7B-Instruct | Salamandra-2B |
|---|---|---|---|---|
| Parametros activos / totales | 269M / 996M (MoE) | 752M / 752M | 1,71B / 1,71B | 2,25B / 2,25B |
| Tokens de preentrenamiento | 13,5B | 36T | 11T | 12,875T |
| Contexto | no disponible | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha |
| Avg6 en español | 41,30% | 45,57% | 43,30% | 46,80% |
| Licencia | Apache-2.0 | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha |
| Enfoque de idioma | español-first (es/en) | multilingüe | inglés | español/inglés |

El modelo se sitúa en el rango de los modelos pequeños (sub-1B activos) de Qwen y SmolLM2, con un Avg6 español inferior a Qwen3-0.6B pese a su mayor número de parámetros totales, aunque con más activos que SmolLM2-360M y con un enfoque nativo en español que lo diferencia de ambos.

## Limitaciones y advertencias

- EsCoLA 0-shot: todos los modelos por debajo de 2,3B del entorno de evaluación colapsan hacia una clase (MCC entre -0,10 y +0,06); no debe usarse ese resultado como medida fiable de corrección gramatical en modelos pequeños.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al ser un entrenamiento de 13,5B tokens, es mucho menor que modelos comparables entrenados con billones de tokens.
- Alucinación: no hay cuantificación de tasas de alucinación; la ronda de honestidad se orienta a reducir la sicofancia, pero no garantiza veracidad factual.
- Idiomas: limitado a español e inglés; el rendimiento en otros idiomas no está documentado.
- Licencia: Apache-2.0 permite uso comercial, pero debe verificarse la licencia de los datasets de entrenamiento citados (smoltalk, tulu-3, OpenCodeInstruct, RAG_Multilingual, oasst2 y aya_dataset) y las restricciones de la plantilla ChatML.
- Producción: requiere `trust_remote_code=True` por el código de modelado propio; la longitud de contexto y los requisitos de memoria no están documentados, lo que dificulta el dimensionado de despliegues.
- El modelo es el resultado de un proyecto con 50 euros de presupuesto; el ejemplo de la model card sobre la capital de Australia debe interpretarse como ilustración de comportamiento diseñado, no como garantía de corrección en todas las preguntas factuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/Alza-1B-A300M-Chat
- Modelo base: https://huggingface.co/hsilvosa/Alza-1B-A300M
- Informe del proyecto: https://hsilvosa.com/projects/alza-1b-a300m/
