# hspatel/vantage-loyal-6gb

## Resumen

`hspatel/vantage-loyal-6gb` es un espejo de descarga (mirror) del modelo `LoyalAI/loyal-6gb`, publicado por el usuario hspatel en formato GGUF y con licencia Apache-2.0. No se trata de un modelo original: la model card indica explicitamente que es una copia sin modificar del repositorio upstream fijada al commit `5a1e0aadca6e25468146e0ef18e1f191102de693`, e incluye solo parte de los ficheros del repositorio original. Su interes practico es servir como punto de descarga alternativo para un modelo de aproximadamente 26.900 millones de parametros.

Segun la documentacion del espejo, el modelo upstream `LoyalAI/loyal-6gb` esta construido sobre `Qwen3.8-27B` bajo licencia Apache-2.0, lo que situa la arquitectura en la familia Qwen de transformers densos de ~27B. El repositorio ocupa 6,2 GB, coherente con una cuantizacion agresiva (del orden de 4 bits o inferior) de un modelo de ese tamano, aunque la model card no detalla el esquema de cuantizacion exacto.

Es relevante ahora porque permite ejecutar un modelo conversacional de ~27B en hardware con 6 GB de VRAM o memoria unificada, un umbral que cubre buena parte de las GPU de consumo actuales. La contrapartida es la ausencia casi total de documentacion tecnica en este repositorio: no hay ficha de benchmarks, ni lista de idiomas, ni detalle de metodos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B, segun la model card del espejo) |
| Parametros totales | 26.895.998.464 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (esquema concreto no disponible; repo de 6,2 GB para ~26,9B parametros) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base declarado es `LoyalAI/loyal-6gb`, que a su vez se presenta como construido sobre `Qwen3.8-27B` con licencia Apache-2.0. Por la nomenclatura y el numero de parametros (26.895.998.464), se trata de un transformer denso de la familia Qwen de ~27B, sin mezcla de expertos. El repositorio `hspatel/vantage-loyal-6gb` no anade entrenamiento propio: es una copia del upstream en GGUF, por lo que cualquier ajuste fino, destilacion o cuantizacion procede de `LoyalAI/loyal-6gb`.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, attention lineal, etc.). Tampoco se documenta que metodo de cuantizacion GGUF se aplico (Q4_K_M, Q4_0, IQ4_XS u otro), dato relevante porque el repo de 6,2 GB implica una compresion de aproximadamente 4,3 bits por parametro, lo que sugiere una cuantizacion de 4 bits con posible recorte de tensores no esenciales.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del Hub indica ajuste para dialogos multi-turno.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.8-27B, aunque no documentadas en este repositorio.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el formato GGUF es consumible por servidores de inferencia compatibles con la API de Hugging Face.
- Soporte multilingue: no disponible (el campo de idiomas del Hub esta vacio).
- Tool calling / function calling: no disponible en la documentacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la documentacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la documentacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos de consumo: con 6,2 GB de pesos en GGUF, el modelo puede cargarse en GPU de 8 GB (RTX 3060 Ti, RTX 4060) o en Mac con memoria unificada de 16 GB, gestionando dialogos multi-turno sin depender de la nube.
- Prototipado de aplicaciones de chat con endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo detras de servidores tipo llama.cpp server o vLLM con adaptador GGUF y consumirlo mediante la API estandar de Hugging Face.
- Evaluacion comparativa de cuantizaciones: al ser un espejo de un modelo de ~27B en 4 bits, sirve para medir la perdida de calidad frente al modelo original en tareas de generacion y razonamiento.
- Generacion de codigo en entornos con recursos limitados: un modelo de ~27B cuantizado ofrece mejor calidad que alternativas de 7B-8B en tareas de programacion, manteniendo un footprint de 6 GB.
- Resumen y reescritura de documentos en pipelines offline: util en entornos sin acceso a internet o con requisitos de privacidad, donde el modelo se ejecuta integramente en local.
- Base para ajuste fino ligero (LoRA/QLoRA): al estar bajo Apache-2.0, puede adaptarse a dominios concretos y redistribuirse, siempre que se respete la atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,2 GB solo para pesos en el fichero GGUF; con cache KV y overhead de runtime, entre 7 y 9 GB para contextos moderados (2K-8K tokens). Contextos largos requieren mas memoria.
- GPU recomendadas: RTX 3060 Ti / RTX 4060 (8 GB) para carga ajustada; RTX 4070 / RTX 4080 (12-16 GB) para contextos mas largos; A100 40 GB o H100 para despliegue en servidor con alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con cuantizacion de 4 bits y contextos moderados; en 6 GB exactos el margen es muy estrecho.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), llama-cpp-python, servidores compatibles con la API de Hugging Face (el tag `endpoints_compatible` lo indica). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hspatel/vantage-loyal-6gb | ~26,9B | No disponible | Apache-2.0 | GGUF | Espejo de LoyalAI/loyal-6gb |
| LoyalAI/loyal-6gb (upstream) | ~26,9B | No disponible | Apache-2.0 | No disponible | Repositorio original; documentacion completa |
| Qwen3.8-27B (base declarado) | ~27B | No disponible | Apache-2.0 | Safetensors (tipico) | Modelo base sin cuantizar |
| Gemma 2 27B | ~27B | 8K | Gemma Terms | Safetensors, GGUF | Alternativa densa de tamano similar |
| Mistral Large / Mixtral 8x7B | ~47B / ~47B MoE | 32K | Apache-2.0 (Mixtral) | Safetensors, GGUF | Alternativas de la misma categoria |

La comparativa se limita a parametros y licencia porque no hay datos de rendimiento publicados para este espejo. La ventaja diferencial del modelo es el tamano reducido del artefacto (6,2 GB) para un modelo de ~27B, a costa de la perdida de precision inherente a la cuantizacion de 4 bits.

## Limitaciones y advertencias

- Es un espejo parcial: la model card advierte de que solo se incluyen algunos ficheros del repositorio upstream, por lo que puede faltar documentacion, tokenizer o configuraciones necesarias para un uso completo.
- Sin documentacion tecnica: no hay datos de contexto, idiomas, benchmarks ni metodo de cuantizacion, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de ~27B, agravado por la cuantizacion de 4 bits, que puede degradar tareas de razonamiento y matematicas.
- Sesgos: no documentados; al heredar el entrenamiento del modelo base Qwen, es previsible que presente sesgos similares a los de esa familia.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion, pero exige mantener el aviso de copyright y la atribucion; al ser un derivado de Qwen3.8-27B, conviene revisar tambien las condiciones del modelo base.
- Caveat de produccion: al no haber sido validado por el autor del espejo, no se recomienda su uso en sistemas criticos sin una evaluacion propia de calidad y seguridad.
- Fecha de creacion futura en los metadatos (2026-12-21): conviene verificar la integridad del repositorio antes de desplegarlo.

## Enlaces

- Repositorio del espejo: https://huggingface.co/hspatel/vantage-loyal-6gb
- Modelo upstream: https://huggingface.co/LoyalAI/loyal-6gb
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Commit fijado del upstream: `5a1e0aadca6e25468146e0ef18e1f191102de693`
