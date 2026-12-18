# iamrahulinc/Qwen3.5-4B-Mobile-GGUF

## Resumen

Qwen3.5-4B-Mobile-GGUF es una coleccion de cuantizaciones GGUF del modelo base Qwen/Qwen3.5-4B, publicada por el usuario iamrahulinc y optimizada para velocidad de decodificacion en telefonos Arm (Snapdragon 8 Elite y 8 Elite Gen 5). El modelo base tiene 4.326.350.848 parametros y una ventana de contexto de 248K tokens segun la model card. La aportacion principal de esta ficha es que todas las cuantizaciones conservan la cabeza de multi-token prediction (MTP) de Qwen, lo que permite decodificacion especulativa propia en llama.cpp mediante `--spec-type draft-mtp`, con una aceleracion declarada de 1,6 a 2,2 veces y sin modelo draft separado.

El modelo resuelve el cuello de botella de ancho de banda de memoria en inferencia movil: la decodificacion en un telefono esta limitada por la lectura repetida de pesos, y la cabeza MTP permite extraer mas de un token por pasada sobre los pesos. Se publican tres variantes con distintos compromisos de tamano y perplejidad en Wikitext-2, todas con matriz de importancia (imatrix) generada con `calibration_datav3` de bartowski e incluyendo las capas MTP (`llama-imatrix --nextn`). La licencia es Apache-2.0, identica a la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Gated DeltaNet (hibrida, segun rutas de estado mencionadas en la model card) y cabeza MTP |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 248K tokens (vocabulario del modelo base); ejemplo de ejecucion con `-c 8192` |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q6_K, Q8_0 (mezclas por capa); imatrix con capas MTP |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura transformer con rutas de estado Gated DeltaNet, segun se desprende de la descripcion de las mezclas de cuantizacion ("Gated-DeltaNet state paths"). La model card indica que el vocabulario de 248K tokens hace que la cabeza LM con embeddings atados represente aproximadamente el 16% de todos los pesos y que se lea completa en cada token, por lo que su precision es la principal palanca de velocidad y calidad entre las variantes A y B. La cabeza MTP tiene 636 millones de parametros y esta atada al embedding/LM head.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La innovacion tecnica destacable de esta publicacion es la conservacion de la cabeza MTP en todas las cuantizaciones, lo que habilita decodificacion especulativa propia en llama.cpp (`--spec-type draft-mtp --spec-draft-n-max 3`) con salida identica y sin modelo draft adicional. Las cuantizaciones se generaron con matriz de importancia de bartowski (`calibration_datav3`) incluyendo las capas MTP.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, tag `conversational`).
- Decodificacion especulativa con la cabeza MTP integrada, con aceleracion declarada de 1,6 a 2,2 veces y salida identica.
- Modo de razonamiento desactivable mediante `--reasoning off` en llama-server (etiquetas think del modelo base).
- Compatible con llama.cpp y con endpoints compatibles (`endpoints_compatible`).
- Soporte de plantilla Jinja (`--jinja`) para chat.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Android: el modelo se ejecuta con llama-server o la app QWENMOBILE en Snapdragon 8 Elite, con cuantizacion Q4_0 de 2,3-2,7 GB y decodificacion especulativa MTP para reducir la latencia percibida en respuestas multi-turno.
- Generacion de texto en el dispositivo sin conexion: la variante recomendada (`qwen3.5-4b-B-mobile-mix.gguf`, 2,7 GB) cabe en la memoria de un telefono de gama alta y permite resumen y redaccion sin enviar datos a la nube.
- Prototipado rapido en portatiles con GPU consumer: los GGUF se cargan en llama.cpp con `-fa on` y cache KV cuantizada (`-ctk q8_0 -ctv q8_0`), util para pruebas de prompts y evaluacion de calidad frente a bf16.
- Evaluacion comparativa de cuantizaciones: las tres variantes publicadas (A, B, C) permiten medir el compromiso entre perplejidad (+0,9% a +3,4% frente a bf16) y tamano (2,3-2,7 GB) en un mismo entorno.
- Integracion en pipelines de CI/CD para pruebas de regresion de calidad: la perplejidad en Wikitext-2 (9,467 / 9,511 / 9,704 frente a 9,384 en bf16) sirve como metrica objetiva al cambiar de cuantizacion.
- Despliegue en entornos con memoria limitada: la variante A (`qwen3.5-4b-A-q4_0-speed.gguf`, 2,3 GB) minimiza bytes por token a costa de +3,4% de perplejidad, adecuada para dispositivos con menos RAM.

## Benchmarks y rendimiento

| Metrica | bf16 (base) | A (Q4_0) | B (mobile-mix, recomendada) | C (Q4_K_M ref.) |
|---|---|---|---|---|
| Tamano | no disponible | 2,3 GB | 2,7 GB | 2,7 GB |
| Wikitext-2 PPL | 9,384 | 9,704 (+3,4%) | 9,467 (+0,9%) | 9,511 (+1,4%) |

La perplejidad se midio sobre 64 chunks de 512 tokens. La model card declara una aceleracion de 1,6 a 2,2 veces con decodificacion especulativa MTP, pero indica explicitamente que las velocidades en telefonos concretos no se han publicado todavia. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 2,3 GB (variante A) a 2,7 GB (variantes B y C) para los pesos, mas cache KV; con `-c 8192` y cache KV q8_0 el consumo adicional es moderado pero no se cuantifica en la model card.
- GPU recomendadas: no se indican GPU de escritorio; el objetivo declarado son telefonos Arm con Snapdragon 8 Elite y 8 Elite Gen 5.
- Cabe en GPU consumer: si, por tamano (2,3-2,7 GB) cabe en cualquier GPU con 4 GB o mas de VRAM, aunque no se publican mediciones.
- Opciones de despliegue: llama.cpp (`llama-server`), app Android QWENMOBILE; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no publicados; la model card promete anadirlos cuando se midan. La aceleracion relativa esperada con MTP es de 1,6 a 2,2 veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Mobile-GGUF (esta ficha) | 4,33B | 248K tokens (vocabulario) | Apache-2.0 | GGUF | Conserva cabeza MTP; 3 cuantizaciones; PPL 9,467 en B |
| Qwen/Qwen3.5-4B (base) | 4,33B | 248K tokens (vocabulario) | Apache-2.0 | safetensors (bf16) | PPL 9,384; sin cuantizar; no optimizado para movil |
| Otras cuantizaciones GGUF de Qwen3.5-4B | 4,33B | igual | Apache-2.0 | GGUF | No disponibles en la informacion proporcionada |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se documenta multilingue.
- Riesgo de alucinacion no evaluado en la model card; el modelo base no incluye datos de seguridad o alineacion en esta ficha.
- Las cuantizaciones introducen perdida de calidad medible: hasta +3,4% de perplejidad en la variante A.
- Las velocidades reales en dispositivos no estan publicadas; la aceleracion de 1,6-2,2 veces es una declaracion del autor sin mediciones adjuntas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (creada el 2026-12-18) sin validacion comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas aqui.
- El contexto de 248K tokens corresponde al vocabulario del modelo base; el ejemplo de ejecucion usa `-c 8192`, por lo que el contexto efectivo en movil puede estar limitado por RAM.
- La arquitectura hibrida con Gated DeltaNet puede no estar soportada en todas las versiones de llama.cpp; se requiere una version con soporte de `--spec-type draft-mtp` y `--nextn`.

## Enlaces

- Hugging Face: https://huggingface.co/iamrahulinc/Qwen3.5-4B-Mobile-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- App Android QWENMOBILE: https://github.com/dantecomedia/QWENMOBILE
- Dataset de calibracion imatrix (bartowski `calibration_datav3`): no disponible como enlace directo en la informacion proporcionada.
