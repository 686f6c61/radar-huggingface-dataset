# AqeelShah/schema-native-smollm2-1.7b-lora

## Resumen

Schema-Native SmolLM2-1.7B-Instruct es un adaptador LoRA sobre el modelo base HuggingFaceTB/SmolLM2-1.7B-Instruct, desarrollado por Aqeel Abbas Shah (AqeelShah), orientado a la generacion de JSON estrictamente conforme a esquemas JSON Schema. El modelo aborda un problema concreto: que un modelo pequeno de 1,7 mil millones de parametros produzca salidas estructuradas validas sin depender exclusivamente de decodificacion restringida por gramatica en tiempo de inferencia.

La propuesta tecnica combina dos fases: una destilacion de gramatica a pesos (Grammar-to-Weights Self-Distillation) mediante SFT con QLoRA de 4 bits, seguida de un ajuste con GRPO sobre esquemas donde el modelo fallaba (Failure-Mined GRPO). El adaptador se entrena sobre el conjunto epfl-dlab/JSONSchemaBench con deduplicacion por SHA-256 y sin fuga del split de test.

Su relevancia radica en que demuestra que un modelo pequeno, ajustado de forma dirigida, puede casi duplicar su cumplimiento de esquemas en modo no restringido (38,67% a 76,33%) y mejorar tambien cuando se combina con XGrammar (85,67% a 91,67%), reduciendo ademas la latencia. El adaptador ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-1.7B-Instruct) con adaptador LoRA |
| Parametros totales | 1,7 mil millones (modelo base); el adaptador LoRA es un subconjunto adicional |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base SmolLM2-1.7B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 QLoRA; el adaptador se distribuye en safetensors y se aplica sobre el base en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre SmolLM2-1.7B-Instruct, un transformer decoder-only de 1,7 mil millones de parametros. La innovacion no esta en la arquitectura del base, sino en el procedimiento de ajuste en dos etapas. La primera etapa es una destilacion de gramatica a pesos: se parte de 1.307 instancias JSON verificadas y sin fuga, y se entrena con QLoRA de 4 bits NF4 durante 2 epocas con rango r=32 y alpha=64, en 27,7 minutos sobre una unica NVIDIA L4. La segunda etapa aplica GRPO (Group Relative Policy Optimization) sobre 334 esquemas en los que el modelo fallaba, con G=8, temperatura tau=1,05, learning rate 3e-5 y beta=0,01, durante 150 pasos y 96,6 minutos en la misma GPU L4.

El dataset de entrenamiento es epfl-dlab/JSONSchemaBench, con deduplicacion SHA-256 y sin contaminacion del split de test. El enfoque busca internalizar las restricciones del esquema en los pesos del modelo, de modo que la generacion no restringida ya sea mucho mas fiable, y que la combinacion con decodificacion restringida (XGrammar) alcance niveles de cumplimiento superiores a los del base con la misma tecnica.

## Capacidades

- Generacion de JSON valido conforme a esquemas JSON Schema, incluyendo tipos, cotas (minimum/maximum), patrones regex, referencias `$ref` y combinadores.
- Generacion de texto conversacional heredada del modelo base SmolLM2-1.7B-Instruct.
- Cumplimiento de esquemas en modo no restringido (sin decodificacion por gramatica) con un 76,33% global en el test estratificado de 300 esquemas.
- Combinacion con decodificacion restringida XGrammar para alcanzar un 91,67% global de cumplimiento.
- Reduccion de bucles de generacion (3 bucles en modo no restringido frente a 10 del base).
- Capacidad multilingue limitada al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de payloads JSON para APIs: el modelo produce instancias que respetan el esquema de la API (tipos, campos requeridos, patrones), lo que reduce errores de validacion en el backend antes de procesar la peticion.
- Extraccion de datos estructurados de texto libre: dado un esquema de salida, el modelo rellena los campos correspondientes, util para pipelines de ingestion de documentos donde se necesita JSON validado.
- Relleno de formularios y objetos de configuracion: con esquemas que incluyen cotas numericas y regex, el modelo genera valores conformes sin necesidad de post-procesado intensivo.
- Generacion sintetica de datos de prueba: crear instancias JSON validas contra un esquema para alimentar tests de integracion o fixtures, aprovechando el 91,67% de cumplimiento en modo hibrido con XGrammar.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1,7B, cabe en GPUs de consumo y en CPU con cuantizacion, adecuado para servicios de validacion estructurada de bajo coste.
- Sustitucion de decodificacion restringida en produccion: en escenarios donde XGrammar no esta disponible o se quiere evitar su coste, el modelo no restringido ofrece un 76,33% de cumplimiento y una latencia media de 3,97 s, frente a los 9,95 s del base.
- Generacion de respuestas con formato fijo en asistentes conversacionales: cuando el asistente debe devolver un objeto JSON con campos concretos (intent, entidades, parametros), el adaptador mantiene el formato sin instrucciones extensas.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test estratificado de 300 esquemas de JSONSchemaBench, medidos en una NVIDIA L4 identica para todas las variantes:

| Variante | Cumplimiento global | Simple | Bounds | `$ref` / Comb | Regex | Bucles | Latencia media | Latencia p95 |
|---|---|---|---|---|---|---|---|---|
| Base sin restricciones | 38,67% | 34,67% | 56,00% | 34,67% | 29,33% | 10 | 9,95 s | 24,90 s |
| Base + XGrammar | 85,67% | 92,00% | 92,00% | 72,00% | 86,67% | 8 | 6,30 s | 25,24 s |
| Ajustado (SFT + GRPO) sin restricciones | 76,33% | 89,33% | 86,67% | 65,33% | 64,00% | 3 | 3,97 s | 13,36 s |
| Ajustado + XGrammar hibrido | 91,67% | 96,00% | 98,67% | 74,67% | 97,33% | 5 | 4,28 s | 13,86 s |

Ganancias declaradas: +37,66 puntos porcentuales en cumplimiento sin restricciones (38,67% a 76,33%) con una velocidad media 2,5 veces mayor (9,95 s a 3,97 s); +6,00 puntos porcentuales en modo hibrido con XGrammar (85,67% a 91,67%) y reduccion del p95 de latencia del 45% (25,24 s a 13,86 s).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,7B en bfloat16 requiere aproximadamente 3,4 GB solo para pesos; en cuantizacion de 4 bits baja a unos 1 GB, mas overhead de contexto y activaciones.
- GPU recomendadas: NVIDIA L4 (usada en los benchmarks), A100, H100 para despliegues de mayor throughput; RTX 4090 y RTX 3090 sobradas para inferencia individual.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 y superiores, e incluso en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: transformers con PEFT (como en el quickstart), vLLM, TGI y llama.cpp/Ollama tras convertir el adaptador a GGUF; XGrammar como capa opcional de decodificacion restringida.
- Latencia y throughput: latencia media de 3,97 s y p95 de 13,36 s en modo no restringido sobre L4; 4,28 s de media y 13,86 s de p95 en modo hibrido con XGrammar. No se proporcionan cifras de throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cumplimiento JSONSchemaBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schema-Native SmolLM2-1.7B (este) | 1,7B + LoRA | no disponible | 76,33% sin restricciones / 91,67% hibrido | apache-2.0 | Hugging Face (adaptador) |
| SmolLM2-1.7B-Instruct (base) | 1,7B | no disponible | 38,67% sin restricciones / 85,67% con XGrammar | apache-2.0 | Hugging Face |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar contra el modelo base y sus variantes con XGrammar. No se aportan datos de otros modelos pequenos especializados en generacion estructurada.

## Limitaciones y advertencias

- El adaptador esta entrenado y evaluado unicamente en ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- El cumplimiento no es del 100%: incluso en modo hibrido con XGrammar queda en 91,67%, por lo que en produccion es imprescindible validar la salida contra el esquema antes de usarla.
- Los esquemas con `$ref` y combinadores son el punto debil (65,33% sin restricciones, 74,67% hibrido), muy por debajo de las categorias simple y bounds.
- Riesgo de alucinacion y de generar valores sintacticamente validos pero semanticamente incorrectos: el modelo garantiza forma, no veracidad del contenido.
- El entrenamiento se hizo sobre JSONSchemaBench con deduplicacion, pero no se detalla la diversidad de dominios; puede generalizar peor a esquemas muy alejados de la distribucion del dataset.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base SmolLM2-1.7B-Instruct, que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- El adaptador requiere cargar el modelo base por separado; no es un modelo autonomo y anade complejidad al pipeline de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/AqeelShah/schema-native-smollm2-1.7b-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/epfl-dlab/JSONSchemaBench
- XGrammar (decodificacion restringida): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
