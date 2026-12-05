# luluw/K2-Horizon-3.7B-eng-code-80k-trimmed

## Resumen

K2-Horizon-3.7B-eng-code-80k-trimmed es una variante con vocabulario recortado del modelo base IFM/K2-Horizon-3.7B, publicada por el usuario luluw en Hugging Face. El modelo conserva la arquitectura y los pesos del modelo original, pero sustituye el tokenizador de 250.624 entradas por uno de 81.920 entradas, eliminando los tokens correspondientes a idiomas distintos del ingles y conservando los de codigo, matematicas, simbolos y emoji. El resultado es un modelo de 4.194.490.880 parametros (frente a los 5.058.255.360 del original) y un repositorio de 8,4 GB en safetensors.

La relevancia de esta variante es practica: reduce el tamano del modelo en aproximadamente 860 millones de parametros ligados a la matriz de embeddings y al lm_head, lo que disminuye el uso de VRAM y el coste de inferencia para cargas de trabajo exclusivamente en ingles y codigo. No se ha reentrenado ningun peso: las filas de embedding de los tokens conservados se copian tal cual del modelo base, y el tokenizador es un BPE byte-level realmente podado, de modo que los tokens eliminados se descomponen en piezas menores conservadas en lugar de mapearse a un token desconocido.

El modelo esta pensado para generacion de texto conversacional, razonamiento y codigo en ingles, con soporte de plantilla de chat, modo de razonamiento y tool calling heredados del modelo base. La licencia es Apache 2.0 y requiere `trust_remote_code=True` por el uso de codigo personalizado de la arquitectura k2_horizon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | k2_horizon (transformers, codigo personalizado, `trust_remote_code=True`) |
| Parametros totales | 4.194.490.880 (modelo base: 5.058.255.360) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el nombre del repo sugiere 80k, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | ingles (principal); codigo y matematicas; otros idiomas tokenizan a bytes crudos y responden peor |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 81.920 tokens (original: 250.624) |
| Modelo base | IFM/K2-Horizon-3.7B |
| Tamano del repositorio | 8,4 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base K2-Horizon, implementada con codigo personalizado dentro de la libreria transformers (etiqueta `k2_horizon`). No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre el proceso de entrenamiento original (tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada.

La innovacion de esta variante es el recorte de vocabulario sin reentrenamiento. El tokenizador original de 250.624 entradas se reduce a 81.920 mediante una poda real de vocabulario y merges BPE byte-level: los tokens descartados se reemplazan por secuencias de piezas mas pequenas que si se conservan, sin introducir tokens desconocidos. Las filas de embedding (y de lm_head si no estan atadas) de los tokens conservados se copian directamente del modelo base. La seleccion de tokens conservados sigue una mezcla ponderada: ingles (0,4), codigo Python (0,1), codigo multilingue (0,1), instrucciones de codigo (0,05), razonamiento sobre codigo (0,1), stack de lenguajes (0,05), codigo local (0,07), matematicas MetaMath (0,04), matematicas OpenR1 (0,06) y chat (0,05). Se conservan todos los tokens especiales, de chat, de razonamiento y de tool calling, y la plantilla de chat no cambia.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat heredada del modelo base.
- Generacion y razonamiento sobre codigo en Python, JavaScript/TypeScript, C/C++, Java, Go, Rust, shell, SQL, HTML/CSS, JSON, YAML y Markdown.
- Razonamiento matematico y manejo de LaTeX, operadores ASCII, simbolos griegos, flechas y caracteres de dibujo de cajas.
- Modo de razonamiento configurable mediante `reasoning_effort="high"`, segun las recomendaciones del modelo base.
- Soporte de tool calling / function calling mediante los tokens especiales conservados.
- Soporte de emoji.
- Capacidad multilingue limitada al ingles: otros idiomas se tokenizan byte a byte y el rendimiento cae de forma notable.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede autocompletar y explicar fragmentos en los lenguajes del stack conservado (Python, JS/TS, Go, Rust, SQL, etc.) con un vocabulario optimizado para esos lenguajes, lo que reduce el numero de tokens por linea de codigo frente al modelo original.
- Generacion de tests unitarios y refactorizacion: al conservar tokens de razonamiento sobre codigo (OpenCodeReasoning) y de instrucciones (CodeFeedback), es adecuado para tareas de transformacion de codigo guiadas por prompt.
- Atencion al cliente en ingles: la plantilla de chat y los tokens especiales se mantienen intactos, de modo que puede gestionar conversaciones multi-turno en ingles con el mismo comportamiento conversacional del modelo base.
- Razonamiento matematico asistido: util para resolver problemas paso a paso y generar LaTeX, gracias a la conservacion de tokens de MetaMathQA y OpenR1-Math.
- Agentes con tool calling: los tokens de llamada a herramientas se conservan, por lo que puede integrarse en pipelines de agentes que invoquen APIs o ejecuten acciones estructuradas.
- Despliegue en hardware con VRAM limitada: al eliminar cerca de 860 millones de parametros de embeddings, es una opcion para servir en una sola GPU cuando la carga es exclusivamente en ingles y codigo.
- Fine-tune ligero sobre datos propios en ingles: el autor indica que un ajuste corto en ingles y codigo puede recuperar las pequenas perdidas introducidas por el recorte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 10 y 14 GB segun longitud de contexto y batch.
- Cuantizacion a 8 bits: alrededor de 4,2 GB de pesos; a 4 bits: alrededor de 2,1 GB (estimaciones teoricas, no se publican checkpoints cuantizados).
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) o L40S para inferencia en bfloat16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bfloat16, y en tarjetas de 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers con `trust_remote_code=True`; vLLM y TGI requieren soporte para la arquitectura k2_horizon y para el tokenizador recortado; llama.cpp/Ollama solo si se generan pesos GGUF, que no se publican.
- Latencia y throughput: no disponibles. Los checkpoints de decodificacion especulativa (drafters, UNO, DSpark) del modelo original no son compatibles con este vocabulario, por lo que no se puede reutilizar esa aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| K2-Horizon-3.7B-eng-code-80k-trimmed | 4,19 B | no disponible | Apache 2.0 | Vocabulario de 81.920; solo ingles, codigo y matematicas |
| IFM/K2-Horizon-3.7B (base) | 5,06 B | no disponible | no disponible en la informacion | Vocabulario de 250.624; multilingue; compatible con drafters especulativos |
| Alternativas de ~3-4 B en ingles y codigo | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks para comparar rendimiento |

La comparacion directa con otras familias de tamano similar no puede establecerse con rigor porque no hay resultados de benchmarks publicados para esta variante ni para el modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: cualquier texto en CJK, cirilico, arabe, indic, tailandes o hebreo se tokeniza como bytes crudos, con muchos tokens por caracter y peor calidad de respuesta.
- Los checkpoints de decodificacion especulativa, UNO y DSpark construidos para el vocabulario original no son compatibles con este modelo.
- Los parsers de servicio de razonamiento y tool calling operan sobre cadenas de tokens; es necesario verificar su funcionamiento con el stack de serving concreto antes de usarlo en produccion.
- El recorte de vocabulario puede introducir pequenas perdidas de calidad; el autor recomienda un fine-tune corto en ingles y codigo para recuperarlas.
- No se publican datos de benchmarks, por lo que el rendimiento real frente al modelo base no esta cuantificado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base, que tampoco se detallan.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar la implementacion antes de desplegarlo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la licencia de IFM/K2-Horizon-3.7B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luluw/K2-Horizon-3.7B-eng-code-80k-trimmed
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Dataset de referencia para ingles: lbourdois/fineweb-2-trimming
- Dataset de codigo Python: codeparrot/codeparrot-clean
- Dataset de codigo multilingue: ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset de instrucciones de codigo: m-a-p/CodeFeedback-Filtered-Instruction
- Dataset de razonamiento sobre codigo: nvidia/OpenCodeReasoning
- Dataset de matematicas: meta-math/MetaMathQA
- Dataset de matematicas: open-r1/OpenR1-Math-220k
