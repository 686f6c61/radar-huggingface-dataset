# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF

## Resumen

`abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF` es una exportación GGUF cuantizada en formato Q8_0, en 8 shards, de un checkpoint de Qwen 3.8 de 27,36 mil millones de parámetros con edición de rechazo aplicada mediante ablación direccional (proyecto Heretic de Umranz). El modelo original acepta texto e imagen como entrada y declara una ventana de contexto de 262.144 tokens. El autor, abliter8-ai, publica este repositorio como artefacto de despliegue específico para el motor snapFIT sobre máquinas Snapdragon X con Linux ARM64.

La relevancia práctica de esta ficha no está en el modelo base, sino en el empaquetado: se parte de un trazado FITQ 2.0 a 2,5 bits por peso (PPL 5,5481 frente a 5,3747 en BF16 de referencia, KLD medio 0,1057 sobre 400 matrices) y se deriva una exportación de texto en Q8_0 de 29,05 GB repartida en 8 ficheros. El objetivo declarado es ejecutar un modelo de 27B con 262K de contexto dentro de una GPU de 16 GB y, como caso extremo, sobre memoria unificada de 32 GB en un SoC Snapdragon X.

El repositorio tiene 934 descargas y 0 likes, se actualizó el 26 de diciembre de 2026 y la licencia declarada es Apache-2.0. La verificación publicada se reduce a una carga correcta de los 8 shards en CPU x86-64 y una comprobación greedy aritmética (`37 + 25 → 62`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención, identificada en GGUF como `qwen35`; el pipeline del Hub es `image-text-to-text` |
| Parametros totales | 27.320.697.856 (27,36B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (declarada en la model card); 24.576 tokens en la ejecución registrada |
| Tipos de cuantizacion | Exportación derivada en Q8_0 (360 tensores F32 y 410 tensores Q8_0); padre FITQ 2.0 a 2,5 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF en 8 shards (29,05 GB / 27,05 GiB en total; 18 ficheros en el repo) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida Gated DeltaNet más atención, según la propia model card, con 27,36B de parámetros y entrada multimodal de texto e imagen. Antes de esta exportación se aplicó una edición de rechazo por ablación direccional («Heretic») realizada por Umranz, que modifica los pesos para reducir los rechazos del modelo; no es un reentrenamiento, sino una edición posterior sobre el checkpoint.

Sobre ese checkpoint se aplicó una cuantización FITQ 2.0 a 2,5 bits por peso, cuyos datos de calidad son los únicos publicados: perplejidad 5,5481 frente a 5,3747 de la referencia BF16 y divergencia KL media de 0,1057 (mediana 0,0538, p90 0,2564) evaluada sobre 400 matrices. Este repositorio no sirve los pesos a 2,5 bpw, sino una exportación derivada en Q8_0 de la variante textual, con 360 tensores en F32 y 410 en Q8_0, enlazada por hash al trazado del padre FITQ 2.0. No se ofrece información sobre volumen o composición de los datos de entrenamiento, ni sobre si hubo RLHF o DPO.

## Capacidades

- Conversación multimodal de entrada: texto e imagen, con salida solo de texto (pipeline `image-text-to-text`).
- Ventana de contexto declarada de 262.144 tokens, adecuada para documentos largos y sesiones extensas; en la única ejecución medida se usó un contexto de 24.576 tokens.
- Conformidad de exportación verificada en CPU x86-64: carga de los 8 shards y respuesta greedy correcta a una pregunta aritmética.
- Su comportamiento sin rechazos se debe a la edición Heretic aplicada al modelo base.
- Soporte de tool calling, function calling, agentes, razonamiento multietapa, capacidades multilingües o modo thinking: no disponible (la model card no documenta estas capacidades para esta exportación).
- Ejecución en `llama.cpp` sobre ARM64 Linux con aceleración Vulkan; el autor remite a `AGENTS.md` para la configuración.

## Casos de uso

- Ejecución local en portátiles Snapdragon X: el repositorio está construido para `llama.cpp` en ARM64 Linux con memoria unificada de 32 GB y la ejecución registrada alcanzó 21,92 GB de pico con contexto de 24.576, por lo que modelos de 27B pueden servir sin GPU dedicada.
- Asistente de imagen a texto en el borde: la entrada multimodal permite transcribir o describir capturas y documentos escaneados y generar texto de seguimiento sin salir del dispositivo.
- Procesamiento de documentos extensos: la ventana declarada de 262K reduce la necesidad de trocear manualmente contratos, informes o registros, siempre que la memoria disponible permita el KV cache correspondiente.
- Despliegue sin censura para pruebas de red teaming: la edición de rechazo por ablación direccional hace de esta variante un candidato para evaluar la robustez de salvaguardas y estudiar sesgos residuales en modelos abiertos.
- Integración en pipelines de llama.cpp: el GGUF de 8 shards con `SHA256SUMS` permite verificación offline de integridad antes de servir y sustituir un checkpoint en producción sin cambiar la capa de inferencia.
- Experimentación académica con arquitecturas híbridas Gated DeltaNet + atención: disponible como peso abierto a 29 GB para comparar el rendimiento de un híbrido de 27B frente a transformers puros bajo cuantizaciones agresivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos métricos publicados son de cuantización y verificación:

| Metrica | Valor |
|---|---|
| Perplejidad del padre FITQ 2.0 | 5,5481 (BF16 de referencia: 5,3747) |
| KLD media / mediana / p90 | 0,1057 / 0,0538 / 0,2564 (400 matrices) |
| Comprobación greedy (x86-64) | «37 + 25» → «62» |
| Memoria pico registrada | 21,92 GB (Snapdragon X X1-26-100 Oryon, 32 GB unificados) |

## Requisitos de hardware

- Descarga: 29,05 GB (27,05 GiB) repartidos en 8 shards; la memoria necesaria es superior por el KV cache (contexto de 262.144 tokens) y los búferes del motor.
- Inferencia en memoria unificada: registrada con 21,92 GB de pico en Snapdragon X X1-26-100 Oryon con 32 GB y contexto de 24.576 tokens.
- Configuración prevista por el autor: una única GPU de 16 GB o menos para el padre a 2,5 bpw; esta exportación Q8_0, al estar en 8 bits, consume más memoria que el padre y no cabe en una GPU de 16 GB sin cuantizar de nuevo.
- CPU x86-64: verificada la carga de los 8 shards en CPU y la respuesta greedy; no se ha publicado rendimiento ni latencia por token.
- Despliegue: `llama.cpp` (arquitectura `qwen35`) bajo el motor snapFIT; la model card solo documenta la combinación Snapdragon X + `snapfit-build12-vk (llama.cpp 1.2.0-dev, Vulkan)`, y no trata otro hardware como no soportado, sino como «no probado».
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamanio | Licencia | Observaciones |
|---|---|---|---|---|---|
| `abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF` (esta ficha) | 27,36B | 262.144 | GGUF Q8_0, 29,05 GB en 8 shards | Apache-2.0 | Exportación para snapFIT y Snapdragon X; cifras de benchmark no disponibles |
| `abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw` | 27,36B | 262.144 | FITQ 2.0 a 2,5 bpw | Apache-2.0 | Modelo padre, pensado para caber en 16 GB de GPU; brinda las cifras de PPL y KLD |
| `Umranz/Qwen3.8-27B-heretic` | 27,36B | 262.144 | Peso completo (según card) | no disponible | Modelo de partida con edición Heretic; licencia y formato no detallados en la información disponible |
| Qwen 3.8 27B original (según card) | 27,36B | 262.144 | BF16 de referencia | no disponible | Referencia con PPL 5,3747 |

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos evaluados ni sobre el efecto de la ablación direccional en sesgos o seguridad.
- Alucinación: los datos de PPL y KLD del padre indican degradación respecto a BF16 (KLD medio 0,1057, p90 0,2564), pero no se ha medido comportamiento de alucinación específicamente.
- Efecto Heretic: el modelo está editado para reducir rechazos, por lo que puede generar contenido sensible; conviene evaluar su comportamiento en cada despliegue.
- Licencia: apache-2.0 en este repositorio; la licencia del modelo base de Qwen no se detalla en la información disponible y debería comprobarse antes de uso comercial.
- Idiomas y capacidades no declarados: no hay datos de idiomas soportados ni de tool calling, agentes o razonamiento multietapa.
- Memoria: el repositorio es Q8_0 (29,05 GB) derivado de un padre de 2,5 bpw, por lo que no cumple la promesa de caber en 16 GB si no se re-cuantiza; además, el contexto de 262K exige memoria adicional muy superior a la de los pesos.
- Verificación: solo una ejecución registrada, en un único dispositivo y motor; la compatibilidad con GPU dedicada, vLLM, TGI o Ollama no está documentada.
- Contexto efectivo: solo se ha probado a 24.576 tokens, no a la longitud máxima declarada.
- Pipeline: el Hub declara `image-text-to-text`, pero este repositorio es una exportación de texto; las capacidades de visión en esta variante GGUF no están verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF
- Ficheros y revisión: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF/tree/d26e25b96aea733fdcb35cde5e27c6ea99a59c02
- Modelo padre FITQ 2.0: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw
- Modelo de partida (Heretic): https://huggingface.co/Umranz/Qwen3.8-27B-heretic
- Motor snapFIT: https://github.com/abliter8-ai/snapFIT
- Colección FITQ2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Documentación de agentes del repositorio: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF/blob/main/AGENTS.md
