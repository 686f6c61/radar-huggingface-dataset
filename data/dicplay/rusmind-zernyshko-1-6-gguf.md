# DICPlay/RusMind-Zernyshko-1.6-GGUF

## Resumen

RusMind Zernyshko 1.6 es un modelo de lenguaje de generacion de texto desarrollado por DICPlay dentro de la familia RusMind, una linea de modelos entrenados desde cero sobre un corpus propio en ruso. Se distribuye en formato GGUF y cuenta con 83.083.008 parametros totales (10 capas de 768 dimensiones), un tokenizador BPE propio de 16.000 tokens y una ventana de contexto de 1024 tokens. Su formato de dialogo es ChatML y su unico idioma soportado es el ruso.

El modelo se posiciona como una alternativa extremadamente ligera para inferencia totalmente offline en hardware muy limitado: el autor afirma haberlo ejecutado en dispositivos como un Nokia N95, un frigorifico inteligente o una tetera, lo que da idea de su huella (unos 167 MB en F16). Su relevancia actual reside en el enfasis en conocimiento cultural y linguistico ruso especifico (refranes, personajes, cultura) medido en el leaderboard MERA 2.0, donde declara puntuaciones comparables o superiores a modelos decenas de veces mas grandes en ciertas subtareas.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor; los datos de rendimiento proceden de dicha model card y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (10 capas x 768), entrenado desde cero |
| Parametros totales | 83.083.008 (83 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | F16 (unico archivo publicado en el repo GGUF) |
| Idiomas soportados | ruso (ru) |
| Licencia | RusMind License (DICPlay), licencia propia |
| Formato de pesos | GGUF (F16); safetensors en el repo DICPlay/RusMind-Zernyshko-1.6 |
| Tokenizador | BPE propio, 16.000 tokens |
| Formato de dialogo | ChatML |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 10 capas y 768 dimensiones de representacion, con 83 M de parametros, entrenado completamente desde cero sobre un corpus ruso propio segun indica el autor. No emplea pesos de un modelo base existente ni destilacion de otro modelo, y dispone de un tokenizador BPE entrenado especificamente para ruso con un vocabulario de 16.000 tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o arquitecturas hibridas. El diseno prioriza el tamano minimo y el funcionamiento offline, con un contexto de 1024 tokens y un formato conversacional ChatML. La model card menciona que la version safetensors para Transformers esta en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ruso con formato ChatML.
- Conocimiento cultural ruso especifico: refranes y sabiduria popular (subtarea RUBIN), personajes (Characters) y cultura general (Culture Specific) segun las metricas declaradas en MERA 2.0.
- Razonamiento basico medido en la subtarea Reasoning de MERA 2.0.
- Puntuacion y ortografia en ruso evaluadas mediante SAGE (PUNCT_F1).
- Inferencia totalmente offline en hardware muy limitado (CPU y dispositivos de bajos recursos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ruso.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistentes conversacionales en ruso para entornos sin conectividad: el modelo puede ejecutarse en local con llama.cpp u Ollama y mantener dialogos de hasta 1024 tokens de contexto, adecuado para dispositivos aislados o con recursos minimos.
- Procesamiento de texto en dispositivos embebidos: por su tamano (167 MB en F16) encaja en placas de bajo consumo o sistemas con poca memoria, donde un modelo de miles de millones de parametros no cabria.
- Normalizacion de puntuacion y ortografia en ruso: la model card reporta un PUNCT_F1 de 0,267 en SAGE, lo que permite usarlo como corrector ligero en pipelines de preprocesado de texto ruso.
- Enriquecimiento de conocimiento cultural ruso: puede emplearse para tareas de catalogacion o respuesta sobre refranes, personajes y cultura popular, area donde el autor declara resultados por encima de modelos mucho mayores.
- Prototipado rapido y experimentacion educativa: sirve para probar pipelines de inferencia GGUF, integracion con LM Studio o llama.cpp y evaluacion de modelos desde cero sin coste de GPU.
- Filtrado o clasificacion textual ligera en ruso: dado su bajo coste de inferencia, puede procesar grandes volumenes de texto corto en CPU para tareas auxiliares.
- Base para fine-tuning de bajo coste en dominio ruso: al ser un modelo pequeno entrenado desde cero, es viable ajustarlo en hardware modesto, aunque la licencia restringe el uso comercial sin contrato.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor (leaderboard publico MERA 2.0, Exact match). No han sido verificados de forma independiente.

| Benchmark / subtarea | Zernyshko 1.6 (83 M) | SmolLM-3B (3 B) |
|---|---|---|
| MERA 2.0 (general) | 0,049 | 0,049 |
| Reasoning | 0,119 | 0,063 |
| Culture Specific | 0,103 | 0,090 |
| RUBIN (refranes) | 0,282 | 0,042 |
| LIMUR | 0,222 | 0,102 |
| Characters | 0,186 | 0,116 |

Comparaciones adicionales citadas por el autor:

| Subtarea | Zernyshko 1.6 | Modelo comparado |
|---|---|---|
| RUBIN | 0,282 | Qwen3.5-4B: 0,259; gemma-4-E2B: 0,249; GFusion-10B-A1.8B: 0,183 |
| Characters | 0,186 | GFusion-10B-A1.8B: 0,166 |
| LIMUR | 0,222 | GFusion-10B-A1.8B: 0,217 |
| Culture Specific | 0,103 | Qwen3.5-4B: 0,057 |
| SAGE PUNCT_F1 | 0,267 | Qwen3.5-4B: 0,032; gemma-4-E2B: 0,159 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en F16 (167 MB de pesos mas overhead de contexto y runtime); en la practica funciona en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer: si, incluida memoria muy limitada y sistemas embebidos.
- Opciones de despliegue: llama.cpp (`llama-cli -hf DICPlay/RusMind-Zernyshko-1.6-GGUF -cnv`), Ollama (`ollama run hf.co/DICPlay/RusMind-Zernyshko-1.6-GGUF`), LM Studio (busqueda "RusMind Zernyshko"), y Transformers con los pesos safetensors del repo DICPlay/RusMind-Zernyshko-1.6.
- Latencia y throughput: no disponibles de forma cuantificada; por el tamano del modelo se espera baja latencia en CPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA 2.0 (general) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Zernyshko 1.6 | 83 M | 1024 | 0,049 | RusMind License (uso comercial solo con contrato) | GGUF + safetensors en HF |
| SmolLM-3B | 3 B | no disponible en la informacion | 0,049 | no disponible en la informacion | HF |
| Qwen3.5-4B | 4 B | no disponible en la informacion | no disponible | no disponible en la informacion | HF |
| gemma-4-E2B | no disponible | no disponible en la informacion | no disponible | no disponible en la informacion | HF |
| GFusion-10B-A1.8B | 10 B (1,8 B activos) | no disponible en la informacion | no disponible | no disponible en la informacion | HF |

La comparativa se limita a los datos citados en la model card; no se dispone de especificaciones completas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 83 M de parametros: capacidad de razonamiento y generacion muy limitada en terminos absolutos; los resultados de MERA 2.0 son bajos en la metrica general (0,049).
- Contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Unicamente soporta ruso; no hay capacidades multilingues documentadas.
- Riesgo elevado de alucinacion y de respuestas incoherentes fuera de los dominios evaluados.
- Sesgos potenciales derivados del corpus ruso propio de entrenamiento; no se documenta composicion ni mitigaciones.
- Licencia RusMind License: uso gratuito solo para fines personales, no comerciales, de investigacion y evaluacion; el uso comercial, la reventa, la distribucion de versiones modificadas y la integracion en productos requieren contrato escrito con DICPlay. La licencia no es de codigo abierto.
- Los benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente.
- No se documentan capacidades de tool calling, agentes ni modo thinking, por lo que no es adecuado para pipelines agenticos.
- El unico archivo GGUF publicado es F16; no hay cuantizaciones menores disponibles en el repo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.6-GGUF
- Repositorio safetensors: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.6
- Archivo F16 GGUF: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.6-GGUF/blob/main/RusMind-Zernyshko-1.6-F16.gguf
- Licencia: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.6-GGUF/blob/main/LICENSE
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
- Modelo siguiente en la familia (Zernyshko 2.0.1): https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
