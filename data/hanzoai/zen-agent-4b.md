# hanzoai/zen-agent-4b

## Resumen
Zen Agent 4b (edicion Hanzo AI) es un modelo de lenguaje de pesos abiertos orientado a llamadas a herramientas y flujos de trabajo agenticos. Lo publica hanzoai como distribucion derivada del maestro canonico zenlm/zen-agent-4b, un finetune del modelo base del mismo nombre, desarrollado dentro del proyecto Zen LM por Hanzo AI y Zoo Labs Foundation. El repositorio esta pensado para su uso en Hanzo Cloud, api.hanzo.ai y hanzo-engine.

El modelo tiene 4.022.468.096 parametros (del orden de 4.000 millones) y se distribuye bajo licencia Apache 2.0, con etiquetas que lo vinculan a la familia qwen3, a text-generation y a capacidades de function-calling y tool-use. El repositorio ocupa 22.5 GB e incluye pesos en safetensors y conversiones GGUF, lo que permite tanto el despliegue con transformers y text-generation-inference como la ejecucion cuantizada en hardware de consumo.

Su relevancia radica en cubrir el tramo de 4.000 millones de parametros con un objetivo especifico de agente: el modelo no busca ser un generalista de gran escala, sino un componente compacto para orquestacion de herramientas, agentes multi-paso e integracion en pipelines. La model card no aporta datos de entrenamiento detallados ni resultados de benchmarks, por lo que las cifras de rendimiento no estan disponibles en la informacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de la familia qwen3 (segun etiquetas del Hub); no se detalla en la model card |
| Parametros totales | 4.022.468.096 (aproximadamente 4.000 millones) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (incluye imatrix); no se enumeran niveles concretos en la informacion disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento
La informacion disponible describe el modelo como un transformer de generacion de texto con 4.022.468.096 parametros, derivado mediante finetune del modelo zenlm/zen-agent-4b y asociado a la familia qwen3 por las etiquetas del Hub. No se especifican en la model card detalles sobre el numero de capas, dimensiones de atencion, tipo de atencion, ni si se aplican variantes como decodificacion especulativa o atencion lineal.

Tampoco se publican datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre la metodologia del finetune que da lugar a la variante agentica. La unica informacion tecnica adicional disponible es que el repositorio incluye GGUF con imatrix, lo que indica que se ha realizado una calibracion de cuantizacion orientada a preservar el rendimiento en pesos comprimidos. Cualquier afirmacion adicional sobre el proceso de entrenamiento seria especulativa y no esta respaldada por la informacion proporcionada.

## Capacidades
- Generacion de texto en ingles, con orientacion declarada a conversacion.
- Llamada a funciones y uso de herramientas (function-calling y tool-use, segun las etiquetas del modelo).
- Flujos de trabajo agenticos: el modelo se presenta explicitamente como "agentic workflow language model", orientado a agentes y razonamiento multi-paso.
- Soporte de integracion con transformers y text-generation-inference, asi como compatibilidad declarada con endpoints.
- Distribucion en GGUF con imatrix para inferencia cuantizada.
- No se declaran capacidades de vision, audio, matemáticas avanzadas ni modos de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y delegar en APIs externas mediante function-calling; su tamano de 4.000 millones permite desplegarlo en infraestructura modesta siempre que la ventana de contexto disponible resulte suficiente para el caso (la longitud exacta no esta publicada).
- Orquestacion de herramientas en asistentes internos: con soporte de tool-use, se puede integrar en un router que decida que API invocar, parametrizar la llamada y resumir la respuesta, reduciendo coste frente a modelos de mayor tamano.
- Agentes multi-paso para automatizacion de tareas: el modelo esta disenado para encadenar pasos y mantener estado conversacional en flujos como recogida de datos o validacion de formularios, con la cautela de que el contexto disponible no esta documentado.
- Generacion de codigo asistida en entornos IDE: etiquetado para text-generation y function-calling, puede usarse como modelo local para autocompletado de llamadas a API o generacion de funciones sencillas en ingles, aunque no hay datos de HumanEval que respalden su calidad en codigo.
- Despliegue en edge o entornos con GPU limitada: los 4.000 millones de parametros y la disponibilidad de GGUF permiten ejecucion local en tarjetas de consumo, util cuando la privacidad impide enviar datos a la nube.
- Backend de agentes para hanzo-engine y api.hanzo.ai: el repositorio se distribuye explicitamente para estos entornos, por lo que puede actuar como modelo por defecto de bajo coste en pipelines ya integrados con la plataforma.
- Evaluacion y experimentacion academica sobre tool-use en modelos compactos: la licencia Apache 2.0 y los pesos abiertos permiten reproducir y comparar el comportamiento agentico sin restricciones de licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16/bf16: en torno a 8-9 GB solo para pesos (4.022 millones de parametros a 2 bytes), mas la memoria de activaciones y cache KV, cuyo tamano depende de una longitud de contexto no publicada.
- VRAM estimada en cuantizacion GGUF de 8 bits: aproximadamente 4-5 GB; en cuantizaciones de 4 bits, del orden de 2,5-3,5 GB, siempre sin contar activaciones ni cache.
- GPU recomendadas: para fp16, H100, A100, L40S o RTX 4090 (24 GB); para cuantizacion 4 bits, tarjetas de consumo con 6-8 GB como RTX 3060, RTX 4060 Ti o RTX 4070.
- Cabe en GPU de consumo: si, en 4 bits (y en 8 bits con tarjetas de 8 GB o mas), aunque las cifras dependen del contexto y del backend.
- Opciones de despliegue: transformers (ejemplo de la model card), text-generation-inference (etiqueta tgi y endpoints compatibles), llama.cpp/Ollama mediante los GGUF publicados, y vLLM como opcion previsible para la familia qwen3 aunque no se menciona de forma explicita.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen-agent-4b | 4.022 millones | No disponible | Sin benchmarks publicados | Apache 2.0 | Pesos abiertos, safetensors y GGUF |
| zenlm/zen-agent-4b (maestro canonico) | No disponible en el manifiesto de esta edicion | No disponible | Sin benchmarks publicados | Apache 2.0 (segun model card) | Pesos abiertos en el Hub |
| Alternativas de la familia qwen3 de ~4.000 millones | Aproximadamente 4.000 millones | No disponible | No disponible | Variable | Pesos abiertos |

La model card no identifica modelos comparables de forma explicita, por lo que la comparativa se limita a lo anterior y a la relacion con el maestro canonico del que deriva.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion disponible; el modelo solo declara ingles, lo que implica limitaciones de cobertura y sesgo potencial en otros idiomas.
- Riesgo de alucinacion: propio de modelos de 4.000 millones; en contextos de tool-use conviene validar los argumentos de las llamadas a funciones antes de ejecutarlas.
- Limitaciones de contexto: la longitud de ventana no se publica, lo que impide planificar despliegues con requisitos de contexto largo sin medirla previamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, aunque la model card remite a LICENSE y NOTICE del repositorio, que conviene revisar para atribuciones.
- Uso en produccion: el repositorio figura con 0 descargas y 0 me gusta en el momento de la consulta, sin benchmarks publicados; cualquier decision de produccion deberia respaldarse en evaluaciones propias para la tarea de tool-calling concreta.
- Es una redistribucion de Hanzo AI derivada de zenlm/zen-agent-4b: para cambios o correcciones conviene contrastar con el repositorio maestro, que puede estar mas actualizado.

## Enlaces
- Repositorio Hugging Face (edicion Hanzo AI): https://huggingface.co/hanzoai/zen-agent-4b
- Repositorio maestro: https://huggingface.co/zenlm/zen-agent-4b
- Coleccion Zen Agent: https://huggingface.co/collections/zenlm/zen-agent-tool-use-at-4b
- Proyecto Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
