# Jbed/json-schema-repair-1.5b

## Resumen

`Jbed/json-schema-repair-1.5b` es un micro-modelo de 1.543.714.304 parametros (aproximadamente 1,5B) especializado en una unica tarea: reparar JSON malformado y corregir desviaciones de esquema (tipos, claves y enumerados) segun JSON Schema Draft 2020-12. Lo desarrolla el usuario Jbed y parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct`, sobre el que se aplica un ajuste completo en `bf16` (SFT) seguido de un refinamiento RPO-DPO guiado por verificador. La salida es JSON puro, sin vallas Markdown ni valores inventados.

Su relevancia actual radica en que los pipelines de agentes y de tool calling generan con frecuencia trazas JSON rotas (comillas sin escapar, flujos truncados, tipos incorrectos). En lugar de recurrir a un modelo grande, este modelo compacto resuelve la reparacion con una tasa de exito muy alta en benchmarks publicados por el autor, y ademas se distribuye en GGUF para ejecucion en CPU con `llama.cpp` u Ollama. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aprox. 1,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `n_ctx=4096`) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M; pesos en safetensors (`bf16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only denso de unos 1,54B de parametros. El ajuste se realizo con SFT de parametros completos en `bf16` sobre el dataset `Jbed/json-schema-repair-bench`, seguido de una fase de RPO-DPO (preferencia directa con verificador) cuyo objetivo es penalizar valores alucinados y forzar la conformidad con el esquema. La model card indica que la variante M1 (solo SFT) y la M2 (SFT + RPO-DPO) obtienen resultados identicos en los benchmarks publicados.

La innovacion principal es la especializacion extrema: en lugar de un asistente general, el modelo se entrena exclusivamente para tareas de reparacion de JSON, manejo de comillas interiores sin escapar, streams truncados, trazas de tool calling y deriva de tipos/claves/enumerados segun Draft 2020-12. El numero de tokens de entrenamiento y la composicion detallada del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Reparacion de JSON malformado (sintaxis rota, comillas sin escapar, delimitadores truncados).
- Correccion de deriva de esquema: renombrado de claves, conversion de tipos (por ejemplo, cadenas monetarias a numeros), normalizacion de enumerados y conversion de escalares a listas.
- Reparacion de trazas de tool calling y wrappers de agentes.
- Salida en JSON crudo sin vallas Markdown.
- Modo de cero alucinacion: no inventa valores ausentes en la entrada.
- Generacion de texto y modo conversacional (pipeline `text-generation`).
- Soporte de cuantizacion GGUF para inferencia local en CPU.
- No dispone de capacidades de vision, audio ni de razonamiento generalista; su alcance es la reparacion de JSON.

## Casos de uso

- Reparacion de trazas de tool calling en agentes: cuando un LLM emite una llamada a funcion con JSON invalido o con tipos incorrectos, este modelo la reconstruye antes de ejecutarla, evitando fallos en el orquestador.
- Validacion previa a la escritura en bases de datos: en un pipeline ETL, el modelo normaliza registros (por ejemplo, `"$43,392.70"` a `43392.7`, `"yes"` a `true`) para que cumplan el esquema antes de insertarlos.
- Integracion en gateways de API: como paso intermedio en un proxy que recibe respuestas de modelos generativos y las sanea contra un JSON Schema Draft 2020-12 antes de devolverlas al cliente.
- Reparacion de streams truncados: cuando una respuesta se corta por limite de tokens, el modelo cierra la estructura y corrige los campos incompletos sin inventar contenido.
- Procesamiento de documentos financieros y tickets: normalizacion de campos como `tx_type`, `settlement_rail` o `feeBps` a los tipos y enumerados esperados por el esquema de destino.
- Ejecucion en entornos con recursos limitados: al caber en GGUF Q4_K_M y ejecutarse en CPU con `llama.cpp` u Ollama, es adecuado para edge computing o servicios sin GPU.
- Limpieza de datos de entrenamiento: saneamiento masivo de registros JSON procedentes de scrapers o logs antes de alimentar un dataset.

## Benchmarks y rendimiento

Resultados publicados por el autor en el benchmark held-out de esquemas no vistos (`test`):

| Sistema | JSON valido | Esquema valido | AST exacto | Leaf Path F1 | Cero alucinacion | Compuesto |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| B0: entrada malformada cruda | 30,8% | 7,6% | 7,6% | 14,7% | 7,6% | 16,6% |
| B1: fixer regex + AST Python | 60,0% | 30,8% | 28,0% | 35,2% | 28,0% | 40,1% |
| B2: libreria `json-repair` | 100,0% | 57,6% | 47,2% | 63,0% | 47,2% | 66,2% |
| B3: Qwen2.5-Coder-1.5B-Instruct zero-shot | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| M1: micro-modelo (SFT bf16) | 100,0% | 99,6% | 99,6% | 100,0% | 99,6% | 99,8% |
| M2: micro-modelo (SFT + RPO-DPO) | 100,0% | 99,6% | 99,6% | 100,0% | 99,6% | 99,8% |

Resultados en el benchmark out-of-distribution (`test_ood`, esquemas IAM Policy y MCP Agent Trace):

| Sistema | JSON valido | Esquema valido | AST exacto | Leaf Path F1 | Cero alucinacion | Compuesto |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| B0: entrada malformada cruda | 30,0% | 5,3% | 5,3% | 12,4% | 5,3% | 14,6% |
| B1: fixer regex + AST Python | 65,3% | 33,3% | 33,3% | 42,5% | 33,3% | 44,9% |
| B2: libreria `json-repair` | 100,0% | 60,0% | 54,7% | 69,4% | 54,7% | 70,3% |
| B3: Qwen2.5-Coder-1.5B-Instruct zero-shot | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| M1: micro-modelo (SFT bf16) | 100,0% | 100,0% | 87,3% | 98,7% | 87,3% | 95,9% |
| M2: micro-modelo (SFT + RPO-DPO) | 100,0% | 100,0% | 87,3% | 98,7% | 87,3% | 95,9% |

La mejora sobre `json-repair` en `test` es de +33,61 puntos en la puntuacion compuesta (IC bootstrap pareado al 95%: [+29,53, +37,57]).

## Requisitos de hardware

- VRAM estimada: unos 3,1 GB en `bf16` (1,54B parametros a 2 bytes por parametro), aproximadamente 1,7 GB en Q8_0 y en torno a 1,0 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) para ejecucion comoda en `bf16`; A100 y H100 sobran para esta carga.
- Cabe en GPU consumer: si, incluida la mayoria de tarjetas de gama media y baja con al menos 4 GB de VRAM.
- Opciones de despliegue: `llama.cpp` (GGUF), Ollama, vLLM, TGI y Hugging Face Inference Endpoints (la etiqueta `endpoints_compatible` aparece en los metadatos del Hub).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
| :--- | ---: | ---: | :--- | :--- |
| `Jbed/json-schema-repair-1.5b` | 1,54B | No disponible | Reparacion de JSON y esquema | Apache 2.0 |
| `Qwen/Qwen2.5-Coder-1.5B-Instruct` | 1,54B | No disponible | Asistente de codigo general | Apache 2.0 |
| Libreria `json-repair` | No aplica | No aplica | Reparacion sintactica de JSON | No disponible en la informacion |

Frente al modelo base sin ajustar, el micro-modelo pasa de 0% a 99,8% en puntuacion compuesta; frente a la libreria `json-repair`, gana 33,61 puntos en `test` y 25,6 puntos en `test_ood`. La ventaja del micro-modelo es la correccion semantica segun esquema, no solo la sintactica.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el autor reporta 99,6% de cero alucinacion en `test` y 87,3% en `test_ood`, por lo que existe un margen residual de valores inventados en esquemas muy fuera de distribucion.
- Idioma: solo ingles; el modelo no esta disenado para texto en castellano ni para otros idiomas.
- Contexto: la longitud de contexto no esta documentada; el ejemplo de `llama.cpp` fija `n_ctx=4096`, por lo que entradas muy largas pueden truncarse.
- Licencia: Apache 2.0, sin restricciones conocidas para uso comercial.
- Caveats para produccion: es un modelo de proposito unico; no debe usarse como asistente general. Las metricas provienen de benchmarks publicados por el propio autor, por lo que conviene validar en el dominio concreto antes de desplegarlo. La variante M1 (solo SFT) obtiene los mismos resultados que M2, lo que sugiere que la fase RPO-DPO no aporta mejora medible en estos benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jbed/json-schema-repair-1.5b
- Dataset de benchmark: https://huggingface.co/datasets/Jbed/json-schema-repair-bench
- Demo interactiva en CPU (Space): https://huggingface.co/spaces/Jbed/json-schema-repair
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
