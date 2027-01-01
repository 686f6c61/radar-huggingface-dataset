# BVA-descen7/Qwen3.8-Flash-Next-Q8_0-Guillotine-320E-GGUF

## Resumen

Qwen3.8-Flash-Next-Q8_0-Guillotine-320E-GGUF es una version podada del modelo Qwen3.8-Flash-Next (arquitectura `qwen4exp` con 48 capas MoE) publicada por el usuario BVA-descen7. La poda reduce el numero de expertos por capa de 512 a 320 (−37.5 %) mediante la herramienta GGUF Guillotine, que corta fisicamente los tensores de expertos en GGUF v3 y reindexa el router, sin recuantizar los pesos Q8_0 (se copian byte a byte).

El resultado es un GGUF de 140 GB (6 shards) frente a los 188.23 GB del original, con un 90.01 % de masa MRI retenida en los dominios objetivo (codigo, ruso, matematicas/logica, ingles tecnico, HTML/CSS, tool-calling) y un 72.84 % de masa descartada en el dominio antiobjetivo (lenguas CJK). No hay informacion publicada sobre el numero de parametros activos ni la longitud de contexto del modelo base.

Su relevancia radica en que ofrece una alternativa mas ligera para desplegar un modelo MoE de gran tamano en hardware con VRAM limitada usando llama.cpp o PolyStrata, manteniendo los pesos en Q8_0 y sin necesidad de parches en el runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp`, 48 capas MoE) |
| Parametros totales | 131.621.823.360 (metadatos del Hub); el modelo podado conserva 320 de 512 expertos por capa |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica variante publicada; sin recuantizacion tras la poda) |
| Idiomas soportados | no disponible en la model card (el calibrado protege ruso e ingles tecnico y descarta CJK) |
| Licencia | other (heredada del modelo base Qwen; condiciones no detalladas) |
| Formato de pesos | GGUF v3 (6 shards: `Qwen3.8-Flash-Next-Q8_0-320E-0000{1..6}-of-00006.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer MoE con arquitectura `qwen4exp` y 48 capas de mezcla de expertos, con 512 expertos por capa en su version original. Esta publicacion no reentrena el modelo: aplica una poda estructural de expertos mediante GGUF Guillotine, que realiza un corte fisico de los tensores `[ne0, ne1, n_experts]` dentro del contenedor GGUF v3 y reindexa el router para que apunte a los expertos supervivientes. Los pesos Q8_0 se copian sin modificacion, por lo que no hay perdida adicional por recuantizacion.

La seleccion de expertos se guio por un escaneo MRI (con llama.cpp parcheado, `LLAMA_MOE_MRI=1`) sobre un conjunto de calibracion ampliado de 7 dominios (`scanner/calibrate_moe.py`, 58 prompts, 28,939 tokens). Los dominios protegidos fueron codigo, ruso, matematicas/logica, ingles tecnico, HTML/CSS y tool-calling; el dominio de lastre (antiobjetivo) fueron las lenguas CJK. Con 320 expertos por capa se retuvo el 90.01 % de la masa MRI en los dominios objetivo y se descarto el 72.84 % en el antiobjetivo. El autor no documenta datos de preentrenamiento, RLHF/DPO ni innovaciones de decodificacion del modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento matematico y logico (dominio protegido durante el calibrado; se mencionan pruebas de aritmetica superadas).
- Generacion y comprension de codigo en Python y otros lenguajes (dominio protegido; prueba de `assert` en Python superada).
- Soporte de tool calling / function calling (dominio protegido durante el calibrado).
- Generacion de HTML/CSS (dominio protegido).
- Multilinguee parcial: ruso e ingles tecnico protegidos; las lenguas CJK fueron degradadas deliberadamente por el calibrado.
- Compatible con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso.

## Casos de uso

- Asistente de programacion en local: el modelo conserva los expertos asociados a codigo y HTML/CSS, por lo que puede usarse como copiloto de autocompletado y generacion de scripts ejecutado con llama-server en estaciones de trabajo con 64-128 GB de VRAM o con offload parcial a CPU.
- Automatizacion con tool calling: al ser un dominio protegido en el calibrado, es adecuado para pipelines que requieren function calling (consulta de APIs, ejecucion de comandos) mediante el servidor HTTP de llama.cpp.
- Atencion al cliente en ruso o ingles tecnico: los dominios linguisticos protegidos permiten conversaciones multi-turno en esos idiomas; la longitud de contexto debe fijarse segun la configuracion del servidor (el ejemplo de la model card usa 8192 tokens).
- Procesamiento de documentacion tecnica en ingles: el dominio de ingles tecnico se mantiene al 90 % de masa MRI, util para resumenes y extraccion de informacion de manuales y referencias de API.
- Razonamiento matematico y logico en entornos educativos o de analisis: las pruebas de aritmetica superadas y la proteccion del dominio matematico/logico lo hacen apto para resolucion de problemas paso a paso.
- Despliegue en infraestructura con VRAM mixta: la configuracion de ejemplo de la model card reparte expertos entre dos GPU de 32 GB y CPU (`-ot` por bloques y `--tensor-split 1,1`), lo que permite servir el modelo en nodos con 64 GB de VRAM mas RAM del sistema.
- Investigacion sobre poda de MoE: los ficheros `.guillotine.json` (plan de poda por capa), `.prof` (perfil para PolyStrata) y `calib_ru_code_math_flash.json` (mapa MRI de 512 expertos) permiten reproducir el recorte o generar variantes con otro presupuesto (`--keep 384`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas del proceso de poda:

| Metrica | Valor |
|---|---|
| Expertos por capa | 512 → 320 (−37.5 %) |
| Tamano del modelo | 188.23 GB → 140.00 GB (Q8_0, 6 shards) |
| Masa MRI retenida en dominios objetivo | 90.01 % |
| Masa MRI descartada en dominio antiobjetivo | 72.84 % |
| Pruebas de humo (aritmetica, gramatica rusa, `assert` en Python) | superadas |

## Requisitos de hardware

- VRAM estimada: el modelo Q8_0 ocupa 140 GB en disco; la inferencia completa en GPU requiere al menos ~140 GB de VRAM, por lo que es necesario offload de expertos a CPU o reparto entre varias GPU.
- GPU recomendadas: configuracion de ejemplo del autor con 2 GPU de 32 GB (por ejemplo, 2x V100 32 GB o 2x A100 40 GB) mas CPU para los expertos; tambien encaja en H100 80 GB en pares.
- Consumer GPU: no cabe completo en una RTX 4090 (24 GB); solo es viable con una fraccion de capas en GPU y el resto en CPU/RAM, con rendimiento muy reducido.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99`, `-ot` y `--tensor-split`) y PolyStrata (usando el fichero `.prof` incluido y con `--tail-skip` desactivado). No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Q8_0-Guillotine-320E (este) | 131.6 B (metadatos), 320/512 expertos | no disponible | sin benchmarks; 90.01 % masa MRI retenida | other (heredada de Qwen) | GGUF, 140 GB, 157 descargas |
| Qwen3.8-Flash-Next Q8_0 original (512 expertos) | 131.6 B (metadatos) | no disponible | referencia del podado | other (Qwen) | GGUF, 188.23 GB |
| Qwen4-35B-A3B-Guillotine-160E-GGUF (shpongleholic) | 35 B totales, 3 B activos, 160 expertos | no disponible | no disponible | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- La poda elimina el 27.16 % de la masa MRI en dominios objetivo: se espera degradacion de calidad respecto al modelo original de 512 expertos, aunque no se han publicado benchmarks que la cuantifiquen.
- Las lenguas CJK (chino, japones, coreano) fueron el dominio antiobjetivo del calibrado, con un 72.84 % de masa descartada: el rendimiento en esos idiomas sera notablemente inferior al original.
- Riesgo de alucinacion no evaluado; solo se documentan tres pruebas de humo (aritmetica, gramatica rusa y `assert` en Python).
- La licencia es `other` heredada de Qwen sin condiciones detalladas en la model card: hay que consultar la licencia del modelo base antes de usarlo comercialmente.
- El proyecto es una publicacion de un tercero (BVA-descen7) con 157 descargas y 1 like, creada el 28 de diciembre de 2026: no hay garantia de mantenimiento ni de soporte.
- Para PolyStrata es obligatorio usar el fichero `.prof` incluido y no el del modelo original de 512 expertos, y mantener `--tail-skip` desactivado; incumplirlo puede provocar fallos de carga.
- El modelo no incluye weights safetensors ni otra cuantizacion distinta de Q8_0: no se puede reducir el tamano salvo recortando mas expertos con el script de Guillotine.
- No se documentan numero de parametros activos ni longitud de contexto: en produccion hay que validar ambos datos contra el modelo base antes de dimensionar el servidor.

## Enlaces

- Hugging Face: https://huggingface.co/BVA-descen7/Qwen3.8-Flash-Next-Q8_0-Guillotine-320E-GGUF
- Repositorio de la herramienta GGUF Guillotine: https://github.com/disneyyensid6-cmyk/gguf-guillotine
- PR del calibrador y mapa MRI ampliados: https://github.com/disneyyensid6-cmyk/gguf-guillotine/pull/4
- Modelo relacionado del autor de la herramienta: https://huggingface.co/shpongleholic/Qwen4-35B-A3B-Guillotine-160E-GGUF
