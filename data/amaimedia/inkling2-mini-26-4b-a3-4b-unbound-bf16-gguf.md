# AMAImedia/Inkling2-Mini-26.4B-A3.4B-Unbound-BF16-GGUF

## Resumen

Inkling2-Mini-26.4B-A3.4B-Unbound-BF16-GGUF es una cuantizacion en GGUF del modelo Inkling-2-Mini-Unbound, un derivado "abliterated" y sin censura del Inkling-2-Mini original desarrollado por Thinking Machines Lab. El modelo base es un transformer autoregresivo multimodal con arquitectura MoE dispersa que acepta entradas de texto e imagen y genera texto, disenado para uso conversacional, agentico y de generacion de codigo. La variante Unbound elimina los mecanismos de rechazo del modelo original, y AMAImedia la distribuye empaquetada en formato GGUF para facilitar su despliegue en entornos de inferencia local.

El modelo cuenta con 26.388.646.440 parametros totales y aproximadamente 3.400 millones de parametros activos por token (de ahi la denominacion A3.4B), lo que lo situa en la categoria de MoE de gran capacidad pero bajo coste computacional por inferencia. Su ventana de contexto y composicion exacta del dataset de entrenamiento no estan detalladas en la informacion disponible. Se libera bajo licencia Apache 2.0, lo que permite uso comercial y modificacion.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un MoE multimodal de gran tamano con licencia permisiva, una variante sin censura y un empaquetado GGUF listo para llama.cpp y Ollama. Esto lo hace atractivo para investigadores que necesitan evaluar comportamiento sin restricciones de alineamiento y para desarrolladores que quieren desplegar un modelo multimodal en hardware de consumo o estaciones de trabajo con VRAM moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y capas "looped" (24 capas, las 12 centrales se ejecutan 3 veces con pesos compartidos, 48 aplicaciones por token) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | ~3.400 millones por token (8 de 128 expertos por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16 en esta variante); el modelo base se distribuye en NVFP4 y MXFP8; existen versiones cuantizadas adicionales via Unsloth y llama.cpp |
| Idiomas soportados | Ingles y soporte multilingue general (la model card lista "en" y "multilingual") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con safetensors y transformers como libreria declarada) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con capas de feed-forward MoE dispersas. La innovacion estructural principal es el esquema "looped": las 12 capas centrales se aplican tres veces reutilizando los mismos pesos, de modo que cada token atraviesa 48 aplicaciones de capa efectivas a partir de solo 24 conjuntos de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atencion combina capas locales y globales (hibrido local/global), lo que sugiere un diseno orientado a eficiencia en contextos largos, aunque la longitud exacta de contexto no se especifica en la informacion disponible.

El modelo base Inkling-2-Mini fue publicado por Thinking Machines Lab el 20 de noviembre de 2026 y se distribuye como un unico checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante Unbound (nokeepai/Inkling-2-Mini-Unbound) es un derivado "abliterated" que elimina el comportamiento de rechazo, y la version de AMAImedia es una conversion a GGUF BF16 de esa variante.

## Capacidades

- Generacion de texto conversacional multi-turno con instrucciones.
- Procesamiento multimodal de entrada: acepta texto e imagenes y genera texto (pipeline image-text-to-text).
- Generacion de codigo en multiples lenguajes de programacion, segun la model card del modelo base.
- Razonamiento y soporte para sistemas agenticos y de uso de herramientas (tool calling / function calling), mencionado explicitamente como caso de uso previsto.
- Soporte para RAG (retrieval-augmented generation) en aplicaciones de desarrollador.
- Capacidades multilingues generales, con ingles como idioma principal.
- Comportamiento sin censura en la variante Unbound: ausencia de rechazos por contenido.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema transformers.

## Casos de uso

- Asistentes conversacionales sin filtros: la variante Unbound elimina los rechazos del modelo base, lo que la hace adecuada para investigacion sobre alineamiento, estudios de seguridad y evaluacion de comportamiento sin restricciones en entornos controlados.
- Generacion de codigo en pipelines de desarrollo: el modelo base esta disenado para asistentes de codigo y soporta multiples lenguajes; puede integrarse en flujos de autocompletado o revision siempre que se valide la salida.
- Sistemas agenticos con tool calling: la model card del modelo base indica soporte para agentes y uso de herramientas, lo que permite construir flujos multi-paso que invocan APIs externas.
- Procesamiento de documentos con imagenes: al aceptar entradas image-text-to-text, puede emplearse para extraer y resumir informacion de capturas, diagramas o formularios combinados con texto.
- RAG sobre corpus propios: el modelo base esta pensado para sistemas de recuperacion aumentada; la variante GGUF permite desplegarlo en local para consultar bases de conocimiento internas sin enviar datos a terceros.
- Evaluacion comparativa de cuantizaciones: al estar disponible en BF16 GGUF y existir variantes cuantizadas adicionales, sirve para medir el impacto de la cuantizacion en calidad y latencia sobre el mismo modelo.
- Despliegue en hardware de consumo o estacion de trabajo: con ~20 GB en el checkpoint original y soporte para llama.cpp y Ollama, es viable en equipos con 32 GB o mas de memoria unificada o VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint original en NVFP4/MXFP8 ocupa aproximadamente 20 GB; la variante BF16 GGUF es sustancialmente mayor (el repo completo pesa 59 GB, aunque la descarga de un unico archivo depende de la cuantizacion elegida).
- El modelo base recomienda 32 GB o mas de VRAM para inferencia.
- Hardware soportado oficialmente por el modelo base: 1x NVIDIA DGX Spark; dispositivos Apple Silicon con 32 GB o mas de memoria unificada (MacBook, Mac mini, Mac Studio).
- En GPU consumer: cabe en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) usando cuantizaciones agresivas; en BF16 requiere 32 GB o mas.
- Opciones de despliegue: Hugging Face transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs (estos dos ultimos en Apple Silicon).
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling2-Mini-Unbound (esta ficha) | 26,4B | ~3,4B | no disponible | Apache 2.0 | GGUF, safetensors |
| Inkling-2-Mini (original) | 26,4B | ~3,4B | no disponible | Apache 2.0 | NVFP4/MXFP8 |
| Inkling-2-Mini-Ora-GGUF | 26,4B | ~3,4B | no disponible | Apache 2.0 | GGUF |
| Inkling-2-Mini-Unbound (nokeepai) | 26,4B | ~3,4B | no disponible | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La variante Unbound elimina los rechazos de seguridad del modelo original; puede generar contenido sensible, ofensivo o danino sin filtro. No es apta para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para esta variante.
- El idioma principal es el ingles; el soporte multilingue es generico y no esta cuantificado.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- La cuantizacion GGUF puede degradar la calidad respecto al checkpoint original en NVFP4/MXFP8; no hay benchmarks publicados que cuantifiquen esa perdida.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base incluye terminos propios de Thinking Machines Lab que conviene revisar antes de desplegar.
- El repo tiene muy pocas descargas y likes (10.458 descargas, 1 like en el momento de la consulta), lo que sugiere poca validacion comunitaria.
- La model card del autor incluye llamadas a donaciones y datos de hardware personal; no constituyen garantia tecnica del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Inkling2-Mini-26.4B-A3.4B-Unbound-BF16-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- GGUF de oracomputing: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Repositorio GGUF adicional: https://huggingface.co/AMAImedia/Inkling-2-Mini-Uncensored-BF16-GGUF
- GitHub Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Documentacion Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Playground Tinker: https://tinker.thinkingmachines.ai/playground
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Web del autor: https://www.amaimedia.com
