# jiangzhuo9357/PLaMo-3-Translate-2B-tstt-q4

## Resumen

PLaMo-3-Translate-2B-tstt-q4 es una cuantización a 4 bits del modelo de traducción PLaMo 3 Translate 2B de Preferred Networks (PFN), empaquetada en un único archivo `.tstt` de 1,62 GB (1.620.117.440 bytes) pensado para inferencia en el navegador mediante WebGPU con el motor AhaOnAir. El modelo base es `pfnet/plamo-3-translate-2b` en precisión bf16 (revisión `e0a6fc1aa46e5ce72de7ec670a418b189deacd38`), y esta variante ha sido publicada por el usuario `jiangzhuo9357`, sin afiliación ni respaldo de Preferred Networks.

El interés de esta ficha radica en que demuestra un patrón de despliegue alternativo para modelos de traducción: en lugar de servir el modelo en un backend con GPU dedicada, se distribuye un artefacto cuantizado y troceado en 65 partes de 24 MiB (la última más pequeña) con un manifiesto JSON que incluye tamaño y SHA-256 de cada parte, lo que permite descarga progresiva, caché por fragmentos y verificación de integridad en el cliente. La arquitectura subyacente es la del modelo PLaMo 3 Translate 2B (transformer decoder con token embedding y cabeza de salida no atados, según los tensores descritos en la model card), con 2B parámetros en el modelo original.

La relevancia actual es doble: por un lado, muestra cómo llevar traducción de calidad a entornos sin servidor (navegador, dispositivos de usuario final) con un presupuesto de ~1,6 GB de descarga; por otro, ilustra las obligaciones prácticas de la PLaMo Community License, que exige registro previo con PFN para uso comercial y está sujeta a un límite de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (modelo base PLaMo 3 Translate 2B); embedding de tokens y cabeza de salida no atados |
| Parametros totales | 2B (según el nombre del modelo base; no se detalla el desglose exacto en la información disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits: GPTQ simétrico int4 en grupos de 32 con escala float16 (proyecciones lineales del decoder: q/k/v, o, gate/up, down); int4 simétrico con clipping en grupos de 32 con escala float16 (embedding y cabeza de salida); RMSNorm en float32 con offsets de norma de PLaMo 3 plegados |
| Idiomas soportados | No disponible en esta ficha; remite a la model card del modelo base para idiomas, calidad y uso previsto |
| Licencia | PLaMo Community License (gratuita para uso personal y no comercial; uso comercial requiere registro previo con Preferred Networks y está sujeto al límite de ingresos anuales del artículo 3(3)) |
| Formato de pesos | `.tstt` (archivo único de 1.620.117.440 bytes, troceado en 65 partes de 24 MiB + manifiesto JSON con SHA-256); tokenizer estándar de Hugging Face (Unigram) en `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json` y plantilla `chat_template.jinja` |

## Arquitectura y entrenamiento

La información disponible corresponde a la cuantización, no al entrenamiento. El modelo base `pfnet/plamo-3-translate-2b` es un modelo de traducción de 2B parámetros de Preferred Networks; esta variante conserva la configuración del modelo dentro del propio archivo (tensor `mt.cfg`) y aplica cuantización GPTQ simétrica int4 en grupos de 32 sobre las proyecciones lineales del decoder (`q/k/v`, `o`, `gate/up`, `down`) y cuantización int4 simétrica con clipping sobre el embedding de tokens y la cabeza de salida, ambas con escala float16 por grupo. Los gains de RMSNorm se mantienen en float32 con los offsets de norma característicos de PLaMo 3 plegados en ellos.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del modelo base. El archivo `NOTICE` del repositorio enumera todos los cambios introducidos respecto al modelo original, pero su contenido no se detalla en la información disponible. El empaquetado en 65 fragmentos con manifiesto de integridad es una decisión de distribución orientada a la carga progresiva en navegador, no una modificación de la arquitectura.

## Capacidades

- Traducción automática (pipeline `translation`), con el modelo base PLaMo 3 Translate 2B como referencia de calidad e idiomas soportados.
- Inferencia en navegador mediante WebGPU con el motor AhaOnAir, sin backend propio.
- Descarga y caché por fragmentos con verificación individual de SHA-256 contra el manifiesto.
- Tokenización Unigram estándar de Hugging Face, con plantilla de chat (`chat_template.jinja`) incluida.
- Cuantización a 4 bits que reduce el artefacto a ~1,6 GB, apta para presupuestos de descarga y memoria de dispositivo cliente.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Traducción en el navegador para usuarios finales: el modelo se carga por fragmentos de 24 MiB con verificación de integridad, de modo que una extensión o aplicación web puede traducir texto localmente en WebGPU sin enviar contenido a un servidor.
- Traducción de documentos sensibles en el dispositivo: al ejecutarse en el cliente, el texto no sale del equipo, lo que encaja en flujos con requisitos de privacidad (notas internas, correspondencia personal, material clínico o legal).
- Funcionalidad de traducción offline en aplicaciones web progresivas: los 65 fragmentos pueden cachearse y reconstruirse con `cat plamo3-2b.q4.tstt.part{0..64} > plamo3-2b.q4.tstt`, permitiendo uso sin conexión tras la primera descarga.
- Traducción integrada en herramientas de edición o productividad web: al ser un artefacto autocontenido con tokenizer y plantilla de chat, puede incrustarse en un editor para traducir selecciones o párrafos con latencia local.
- Distribución de modelos en CDN con integridad verificable: el manifiesto con SHA-256 por parte permite a un servicio de distribución detectar fragmentos corruptos o manipulados antes de ejecutar el modelo.
- Evaluación y prototipado de traducción on-device: sirve como banco de pruebas para medir latencia y consumo de memoria de un modelo de 2B en 4 bits sobre WebGPU antes de decidir un despliegue en servidor o en dispositivo.
- Base para comparativas de cuantización: al documentarse con precisión el esquema GPTQ int4 en grupos de 32 y el tratamiento de RMSNorm, es un punto de partida reproducible para estudiar la pérdida de calidad frente al bf16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 1.620.117.440 bytes (~1,51 GiB) en disco; la memoria necesaria en ejecución no se detalla en la información disponible, pero debe cubrir los pesos cuantizados más el estado de inferencia (KV cache, buffers de activación), no cuantificado.
- GPU recomendadas: no se especifican modelos concretos. El requisito declarado es compatibilidad con WebGPU en el navegador (motor AhaOnAir).
- Cabe en GPU de consumo: sí, por tamaño del artefacto (~1,6 GB), siempre que el navegador y el dispositivo expongan WebGPU; no se detallan modelos de GPU concretos ni resultados medidos.
- Opciones de despliegue: motor AhaOnAir sobre WebGPU en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.tstt` es específico de este empaquetado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PLaMo-3-Translate-2B-tstt-q4 (esta ficha) | 2B | No disponible | `.tstt`, int4 GPTQ en grupos de 32 | PLaMo Community License (registro para uso comercial) | Hugging Face, 0 descargas, 0 likes en la información disponible |
| pfnet/plamo-3-translate-2b (modelo base) | 2B | No disponible | bf16 (formato de pesos no detallado en la información disponible) | PLaMo Community License | Hugging Face (modelo oficial de PFN) |
| Otras alternativas de traducción de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos verificables en la información proporcionada es frente al modelo base: misma arquitectura y licencia, con la diferencia de la cuantización int4 (GPTQ en grupos de 32) y el empaquetado `.tstt` troceado para WebGPU. No se dispone de datos de benchmarks ni de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de precisión frente al bf16 original; no se publican métricas de calidad (BLEU, COMET u otras) en la información disponible para cuantificar esa degradación.
- Los idiomas soportados no se listan en esta ficha; la model card remite al modelo base para idiomas, calidad y uso previsto, por lo que no debe asumirse cobertura multilingüe sin consultarla.
- La longitud de contexto no está disponible, lo que impide planificar traducción de documentos largos sin verificar el límite en la configuración del modelo base.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al tratarse de un modelo de traducción, conviene validar terminología especializada y nombres propios.
- Restricción de licencia: uso comercial sujeto a registro previo con Preferred Networks, Inc. y al límite de ingresos anuales del artículo 3(3) de la PLaMo Community License; es obligatorio revisar `LICENSE/en`, `LICENSE/ja` y `NOTICE` antes de cualquier despliegue comercial.
- El repositorio no está afiliado ni respaldado por Preferred Networks; la responsabilidad de la cuantización y del empaquetado recae en el publicador `jiangzhuo9357`.
- El formato `.tstt` y el motor AhaOnAir son específicos de este ecosistema: no hay constancia de compatibilidad con runtimes estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad del artefacto.
- El repositorio figura con 0 descargas y 0 likes en la información disponible, por lo que carece de validación comunitaria observable.
- Para reconstruir el archivo único es imprescindible concatenar las 65 partes en orden y verificar el SHA-256 contra el manifiesto; un fragmento corrupto invalida la carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jiangzhuo9357/PLaMo-3-Translate-2B-tstt-q4
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-2b
- PLaMo Community License (inglés): https://plamo.preferredai.jp/info/plamo-community-license-en
