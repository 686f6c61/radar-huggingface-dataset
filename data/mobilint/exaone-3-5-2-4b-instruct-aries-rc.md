# mobilint/EXAONE-3.5-2.4B-Instruct-aries-rc

## Resumen

EXAONE-3.5-2.4B-Instruct-aries-rc es un paquete de despliegue publicado por Mobilint que contiene el modelo EXAONE-3.5-2.4B-Instruct de LG AI Research cuantizado y compilado específicamente para la NPU aries-rc de Mobilint. No es un modelo nuevo: es una variante de ejecución (runtime) del checkpoint original, fijada al commit ccce25bd39c141fe053e0bc75818a8f5fe962802 del repositorio upstream, con los artefactos que necesita el runtime qb de Mobilint para cargar los pesos en el acelerador.

El interés de esta ficha es operativo: permite saber que, aunque el repositorio se anuncie en el Hub como un modelo de transformers con 262.144.000 parámetros en los metadatos de pesos, el paquete real se ejecuta únicamente sobre hardware aries-rc. Las proyecciones de atención y de la FFN están cuantizadas a 4 bits de peso (con excepciones a 8 bits en value y router), las activaciones se mantienen a 16 bits en la mayoría de las proyecciones y a 8 bits en query, key, value y head. El objetivo es inferencia conversacional de baja latencia y batch 1 sobre un acelerador dedicado.

La relevancia actual es acotada pero clara: muestra cómo los proveedores de silicio para IA están distribuyendo checkpoints precompilados en lugar de exigir al desarrollador que convierta y valide el modelo. Para quien evalúe despliegues en NPU, conviene saber que el repo pesa 2,5 GB, incluye un fichero propio `decoder.mxq` de ~1,49 GB y mantiene la licencia EXAONE AI Model License Agreement 1.1 - NC sin otorgar derechos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base EXAONE-3.5-2.4B-Instruct de LG AI Research) |
| Parametros totales | 262.144.000 segun metadatos de pesos del Hub; el modelo base se denomina 2.4B |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384; prefill chunk 128/256/512 segun core mode |
| Tipos de cuantizacion | Cuantizacion propia del runtime: pesos de 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output, query; 8 bits en value y router; activaciones de 16 bits (ffn.down, ffn.gate, ffn.up, output) y de 8 bits (head, key, query, router, value) |
| Idiomas soportados | no disponible |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (identificador `other`); en el Hub aparece como `exaone` |
| Formato de pesos | safetensors (model.safetensors, 1.048.576.128 bytes), decoder.mxq (1.489.298.157 bytes) y HF_RUNTIME_MANIFEST.json |

Otros datos de compilacion recogidos en la model card: dispositivo objetivo `aries-rc`, esquema de inferencia `all`, `maxCoreDataLength` 256, batch del runtime igual a 1 y modos de nucleo `single`, `global4` y `global8` compilados, con `global8` como valor por defecto seleccionado en `config.json`.

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento ni arquitectura interna, porque no es un entrenamiento nuevo sino una compilacion y cuantizacion del checkpoint LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct. Lo que sí detalla la model card es el registro de cuantizacion: variante `aries-rc-all-nopair-rk`, sin sobrescritura de bits por capa, con pesos de 4 bits en las proyecciones de atención (query, key), output y las tres proyecciones de la FFN, y pesos de 8 bits en value y router. Las activaciones se mantienen en 16 bits en la FFN y en output, y bajan a 8 bits en query, key, value, router y head.

La innovación técnica relevante no está en el modelo sino en el empaquetado: se distribuyen conjuntamente los pesos en safetensors, el artefacto compilado `decoder.mxq`, el manifiesto de runtime y el fichero `proxy_exaone.py` (1.087 bytes, necesario para la carga con `trust_remote_code=True`). Depende de `transformers-mblt` 0.8.0 y, para vLLM, de `vllm-mblt`. La configuración de ejecución expone tres modos de núcleo y distintos tamaños de chunk de prefill (128 en `single`, 256 en `global4` y 512 en `global8`), lo que indica un diseño pensado para repartir el prefill entre el número de núcleos del acelerador. No hay información sobre datos de entrenamiento, fases de RLHF o DPO en la documentación disponible.

## Capacidades

- Generación de texto conversacional en pipeline `text-generation`, con plantilla y vocabulario propios del tokenizador de EXAONE.
- Está pensado para uso instructivo, según el nombre del checkpoint base, aunque la model card de esta variante no detalla capacidades específicas.
- Razonamiento, código, matemáticas y multilingüismo: no disponible en la información proporcionada para esta ficha.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.
- Ejecución restringida: solo funciona en la NPU Mobilint aries-rc con un runtime y driver qb compatibles.

## Casos de uso

- Inferencia en el borde con NPU dedicada: el paquete está compilado para aries-rc con batch 1 y una ventana de 1024 tokens, lo que encaja en asistentes conversacionales locales sobre dispositivos con acelerador Mobilint, donde no se quiere depender de GPU.
- Chat de baja concurrencia en dispositivos empotrados: con batch 1 y distinción entre modo `single`, `global4` y `global8`, es adecuado para un único usuario interactivo y permite elegir el modo que ajuste mejor la latencia y el consumo del equipo.
- Evaluación de rendimiento de NPU frente a GPU: sirve como punto de comparación reproducible porque la cuantización y el plan de compilación están documentados capa por capa y el checkpoint base está fijado a un commit concreto.
- Prototipos de asistentes de texto en entornos aislados: la licencia NC permite uso no comercial, por lo que es válido para investigación, demos y validaciones internas antes de buscar un modelo con licencia permisiva.
- Integración vía vLLM sobre backend Mobilint: el repo documenta `vllm-mblt`, de modo que se puede montar un endpoint de generación de texto con la API de vLLM para pruebas de integración con clientes existentes.
- Clasificación y resumen de textos cortos generados localmente: aunque no hay benchmark, el límite de 1024 tokens de secuencia lo hace apto para turnos breves (resúmenes de titulares, extracción de campos de un párrafo) siempre que se valide la calidad con datos propios.
- Replicación de entornos de evaluación: al incluir tamaños y SHA-256 de cada fichero, permite verificar integridad en pipelines de despliegue automático y auditorías de cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante no incluye MMLU, HumanEval, GSM8K ni latencias medidas; tampoco aporta throughput ni TTFT.

## Requisitos de hardware

- GPU: no aplica para este paquete. La model card indica explícitamente que el modelo solo se ejecuta en la NPU mobilint aries-rc con runtime y driver qb compatibles.
- VRAM: no disponible; no se ejecuta sobre GPU. El repositorio ocupa 2,5 GB en disco, con `decoder.mxq` de ~1,49 GB y `model.safetensors` de ~1,05 GB.
- Tamaño de memoria del acelerador: no disponible, aunque `maxCacheLength` de 16384 y `maxCoreDataLength` de 256 acotan la memoria de caché que el runtime reserva.
- Opciones de despliegue: `transformers` con `transformers-mblt` 0.8.0 y carga con `trust_remote_code=True`; o `vllm` con `vllm-mblt`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Concurrencia: batch del runtime igual a 1, por lo que no admite batching concurrente en esta compilación.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/EXAONE-3.5-2.4B-Instruct-aries-rc | 262.144.000 (metadatos de pesos del Hub) | 1024 de secuencia; caché hasta 16384 | NPU Mobilint aries-rc exclusivamente | EXAONE 1.1 - NC | Hub de Hugging Face, 0 descargas y 0 likes en la fecha de consulta |
| LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct (upstream) | El modelo base se denomina 2.4B; el conteo exacto no está en la información disponible | No disponible en la información proporcionada | GPU y CPU mediante transformers | EXAONE AI Model License Agreement 1.1 - NC | Checkpoint original en Hugging Face, commit ccce25bd39c141fe053e0bc75818a8f5fe962802 |
| Otras compilaciones para NPU de proveedor | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia práctica frente al upstream es de portabilidad: este paquete intercambia compatibilidad general por ejecución sobre aries-rc. No se han encontrado alternativas directamente comparables en la información disponible.

## Limitaciones y advertencias

- Ejecución exclusiva en hardware Mobilint aries-rc: no funciona en GPU comercial ni en CPU; exige runtime y driver qb compatibles.
- Contexto efectivo limitado a 1024 tokens de secuencia, muy por debajo de otros modelos de 2.4B actuales; las tareas que necesiten contexto largo no son viables.
- Licencia NC (EXAONE AI Model License Agreement 1.1 - NC): restringe el uso comercial; el repositorio no otorga derechos adicionales sobre el acuerdo upstream.
- El repositorio declara 0 descargas y 0 likes y fue creado el 2026-12-26, por lo que no hay validación comunitaria ni informes de fallos.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad. La cuantización a 4 y 8 bits (con activaciones de 8 bits en query, key, value y head) puede degradar la fidelidad respecto al modelo de precisión completa, y no hay datos públicos que midan cuánto.
- Idiomas soportados: no disponible; hay que verificarlo antes de usar el modelo en producción en castellano.
- No se documentan capacidades de tool calling ni de agentes; la ausencia de datos no implica que no existan, pero no deben asumirse.
- Dependencia de `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `proxy_exaone.py` y el manifiesto antes de desplegarlo.
- Batch fijo a 1: no sirve para escenarios de alta concurrencia sin montar varias instancias o recompilar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/EXAONE-3.5-2.4B-Instruct-aries-rc
- Modelo base upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct
- Commit fijado del upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct/tree/ccce25bd39c141fe053e0bc75818a8f5fe962802
- Licencia EXAONE 1.1: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct/blob/ccce25bd39c141fe053e0bc75818a8f5fe962802/LICENSE
- Documentación de mobilint no disponible; papers, blogs y demos no encontrados en la búsqueda web.
