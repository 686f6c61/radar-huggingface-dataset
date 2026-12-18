# jiangzhuo9357/PLaMo-3-Translate-0.8B-tstt-q4

## Resumen

PLaMo-3-Translate-0.8B-tstt-q4 es una cuantizacion en 4 bits del modelo de traduccion PLaMo 3 Translate 0.8B de Preferred Networks (PFN), empaquetada en un unico archivo `.tstt` de 501.198.464 bytes (aproximadamente 0,5 GB) para ejecucion en el navegador mediante WebGPU con el motor AhaOnAir. El modelo base pertenece a la familia PLaMo 3 de PFN, orientada a traduccion automatica, y este derivado no oficial lo adapta para inferencia on-device en cliente web.

La relevancia de esta ficha radica en dos factores: por un lado, el modelo base de 0,8B parametros ofrece traduccion de bajo coste computacional; por otro, el formato `.tstt` particionado en 20 fragmentos de 24 MiB permite descarga progresiva y verificacion por SHA-256 en navegador, lo que habilita casos de uso con privacidad total (la traduccion ocurre en el dispositivo del usuario, sin enviar texto a servidores). El autor de esta cuantizacion es jiangzhuo9357, sin afiliacion ni respaldo de Preferred Networks.

Hay que advertir que la informacion disponible sobre el modelo base es escasa en esta ficha: no se publican idiomas soportados, benchmarks ni datos de entrenamiento en los materiales proporcionados, y la model card remite a la ficha original de PFN para esos detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (PLaMo 3), con proyecciones lineales cuantizadas; detalles completos no disponibles |
| Parametros totales | 0,8B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit: GPTQ simetrico int4 en grupos de 32 (proyecciones lineales del decoder q/k/v, o, gate/up, down) con escala float16 por grupo; embedding y cabeza de salida int4 simetrico con clipping, grupos de 32, escala float16; RMSNorm en float32 con offsets de norma de PLaMo 3 plegados |
| Idiomas soportados | No disponible (la model card remite a la ficha del modelo original) |
| Licencia | PLaMo Community License Agreement (uso personal y no comercial gratuito; uso comercial requiere registro previo con Preferred Networks y esta sujeto al limite de ingresos anuales del articulo 3(3)) |
| Formato de pesos | `.tstt` particionado en 20 partes (`plamo3-0.8b.q4.tstt.part0` a `part19`) mas manifiesto JSON con tamanos y SHA-256; tokenizer en formato Hugging Face Unigram (`tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`, `chat_template.jinja`) |

## Arquitectura y entrenamiento

El modelo base es `pfnet/plamo-3-translate-0.8b` en bf16, revision `81cf269eda669a128657aae7337fe6518eda772a`. La arquitectura es un transformer decoder-only de la familia PLaMo 3 orientado a traduccion, con embedding de tokens y cabeza de salida no atados (untied). La configuracion del modelo se almacena dentro del propio archivo `.tstt` en el tensor `mt.cfg`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion aplicada es GPTQ simetrico int4 con grupos de 32 a lo largo de la dimension de entrada y escala float16 por grupo para las proyecciones lineales del decoder; el embedding y la cabeza de salida usan int4 simetrico con clipping en grupos de 32. Las ganancias de RMSNorm se mantienen en float32 con los offsets de norma caracteristicos de PLaMo 3 plegados, lo que evita perdida de precision en las normalizaciones. El tokenizer es un Unigram estandar de Hugging Face construido directamente desde el `tokenizer.jsonl` de PFN. El archivo `NOTICE` documenta todos los cambios respecto al modelo original.

## Capacidades

- Traduccion automatica: el pipeline declarado es `translation`, con el modelo base disenado especificamente para tareas de traduccion.
- Inferencia en navegador via WebGPU: el formato `.tstt` y el motor AhaOnAir permiten ejecutar el modelo en el cliente sin backend servidor.
- Descarga progresiva y verificable: los 20 fragmentos de 24 MiB con manifiesto SHA-256 permiten cacheo por piezas y comprobacion de integridad en navegador.
- Tokenizer Unigram compatible con Hugging Face y plantilla de chat (`chat_template.jinja`), lo que facilita integracion con ecosistemas estandar.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la model card remite a la ficha del modelo original).
- Tool calling, agentes, vision, audio y modo de razonamiento: no disponibles segun la informacion proporcionada.

## Casos de uso

- Traduccion en navegador con privacidad total: el modelo se ejecuta en el dispositivo del usuario via WebGPU, de modo que el texto a traducir nunca sale del cliente; adecuado para documentos sensibles, formularios o comunicaciones personales.
- Extension de navegador para traduccion de paginas web: los fragmentos de 24 MiB permiten descarga progresiva y cacheo persistente, con verificacion SHA-256 por pieza antes de usar el modelo.
- Traduccion offline en aplicaciones web progresivas (PWA): al ser un unico archivo de 0,5 GB, puede almacenarse en Cache API o IndexedDB y funcionar sin conexion tras la primera descarga.
- Traduccion de contenido generado por usuarios en foros o chats: el modelo de 0,8B en 4 bits reduce el coste de inferencia en cliente y evita enviar mensajes a servidores de terceros.
- Prototipado de pipelines de traduccion multilingue en entornos de investigacion: el tokenizer Unigram y la plantilla de chat permiten integrar el modelo en flujos de evaluacion con frameworks de Hugging Face, aunque la inferencia use el motor AhaOnAir.
- Traduccion de subtitulos o transcripciones en tiempo casi real en el navegador: el tamano reducido (0,5 GB) y la cuantizacion int4 facilitan latencias bajas en GPU integradas o dedicadas de gama media, siempre que WebGPU este disponible.
- Distribucion de un modelo de traduccion como artefacto verificable: el manifiesto JSON con SHA-256 por parte permite auditar la integridad del binario en despliegues corporativos o educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantizacion no incluye metricas (BLEU, COMET, MMLU u otras) y remite a la ficha del modelo original `pfnet/plamo-3-translate-0.8b` para calidad y uso previsto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para los pesos en 4 bits (el archivo `.tstt` mide 501.198.464 bytes), mas overhead de activaciones, KV cache y buffers de WebGPU; el total depende de la longitud de contexto, que no esta disponible.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion proporcionada; al ejecutarse via WebGPU, requiere un navegador con soporte WebGPU (Chrome, Edge, navegadores basados en Chromium) y una GPU compatible con esa API.
- Cabe en GPU consumer: si, por el tamano de 0,5 GB en 4 bits es viable en GPU integradas y dedicadas de gama media con WebGPU; no se especifican modelos concretos.
- Opciones de despliegue: motor AhaOnAir en navegador via WebGPU (diseno previsto por el autor); el archivo `.tstt` no es directamente compatible con vLLM, llama.cpp, Ollama o TGI, que esperan formatos como safetensors o GGUF. El tokenizer si es estandar de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de esta cuantizacion, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| PLaMo-3-Translate-0.8B-tstt-q4 (esta ficha) | 0,8B | No disponible | `.tstt` 4-bit particionado | PLaMo Community License | Si, via WebGPU (AhaOnAir) |
| pfnet/plamo-3-translate-0.8b (base) | 0,8B | No disponible | bf16 (safetensors, presumiblemente) | PLaMo Community License | No directamente; requiere backend |
| Modelos de traduccion de ~1B en GGUF Q4 | ~1B | Variable | GGUF | Variable | No de forma nativa en WebGPU sin adaptacion |

La ventaja diferencial de esta ficha frente al modelo base es la ejecucion en navegador con descarga progresiva; la desventaja es la perdida de precision por la cuantizacion int4 y la dependencia del motor AhaOnAir, no estandar en el ecosistema.

## Limitaciones y advertencias

- Licencia restrictiva para uso comercial: la PLaMo Community License permite uso personal y no comercial gratuito, pero el uso comercial exige registro previo con Preferred Networks y esta sujeto al limite de ingresos anuales del articulo 3(3). Verificar los terminos en `LICENSE/en` y `LICENSE/ja`.
- Cuantizacion no oficial: el autor (jiangzhuo9357) no esta afiliado ni respaldado por Preferred Networks; la calidad de traduccion puede degradarse respecto al modelo bf16 original por la cuantizacion int4, especialmente en idiomas de baja representacion.
- Idiomas soportados no documentados en esta ficha: la model card remite a la ficha del modelo original; no asumir cobertura multilingue sin consultarla.
- Riesgo de alucinacion y errores de traduccion: no hay benchmarks publicados para esta cuantizacion, por lo que no se puede cuantificar la fidelidad de traduccion.
- Dependencia de WebGPU y del motor AhaOnAir: el formato `.tstt` no es compatible con runtimes estandar (vLLM, llama.cpp, Ollama, TGI); la portabilidad fuera del navegador requiere conversion.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en documentos largos.
- Integridad del binario: es imprescindible verificar el SHA-256 del archivo reconstruido contra el manifiesto `plamo3-0.8b.q4.tstt.json` tras concatenar las 20 partes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/jiangzhuo9357/PLaMo-3-Translate-0.8B-tstt-q4
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Licencia PLaMo Community (ingles): https://plamo.preferredai.jp/info/plamo-community-license-en
- Repositorio y archivos de licencia incluidos en el repo: `LICENSE/en`, `LICENSE/ja`, `NOTICE`
