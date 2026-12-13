# mensaprodigy/Qwen4-35B-A3B-oQ6e-BF16-PLE-BF16-MTP

## Resumen

MensaProdigy Qwen4-35B-A3B-oQ6e-BF16-PLE-BF16-MTP es una cuantizacion mixta del modelo Qwen4-35B-A3B de Qwen, orientada al runtime oMLX. El autor, mensaprodigy, ha aplicado una cuantizacion oQe de 6 bits con grupo de 64 sobre los pesos del nucleo, manteniendo en BF16 los tensores PLE, el predictor MTP y los tensores de vision en shards sidecar dedicados. El resultado es un payload indexado de aproximadamente 72,8 GB que conserva los componentes sensibles a la precision en su formato original.

El modelo base es un MoE multimodal de Qwen con pipeline image-text-to-text, lo que implica capacidades de vision ademas de generacion de texto. El repositorio safetensors declara 56.823.261.843 parametros totales, aunque la nomenclatura "35B-A3B" del modelo base sugiere 35 mil millones de parametros con aproximadamente 3 mil millones activos por token, un desajuste que conviene tener en cuenta al planificar el despliegue.

La relevancia de esta publicacion es practica: ofrece una version cuantizada a 6 bits de un MoE multimodal de gran tamano con licencia Apache-2.0, pensada para ejecutarse en oMLX 0.8.5 o superior. No incluye benchmarks de inferencia propios, por lo que el rendimiento debe evaluarse directamente sobre el hardware objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE multimodal, segun tags) |
| Parametros totales | 56.823.261.843 (safetensors); nomenclatura del base: 35B-A3B |
| Parametros activos | aproximadamente 3B (inferido del nombre del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQe 6 bits, group size 64, calibracion enhanced; PLE, MTP y vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (indexado, con sidecar shards para PLE, MTP y vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) y capacidad multimodal image-text-to-text, segun los tags del repositorio. Esta publicacion no entrena el modelo: parte de la revision e45bb9529f2e6c3f4c2c91984926a3e1619f296d del repositorio upstream y aplica una cuantizacion post-entrenamiento.

La innovacion tecnica de esta version reside en el esquema de precision mixta. Los pesos del nucleo se cuantizan a 6 bits con oQe (group size 64, calibracion enhanced), mientras que los tensores PLE, el predictor MTP (multi-token prediction) y los tensores de vision se conservan en BF16 en sidecars separados. Este diseno busca preservar la calidad de los componentes mas sensibles a la cuantizacion mientras se reduce el peso del cuerpo principal. El repositorio incluye un BUILD-MANIFEST.txt con los detalles de construccion y validacion de tensores, aunque sin rutas locales del sistema de ficheros. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4.
- Procesamiento multimodal image-text-to-text: entrada de imagenes junto con texto, segun el pipeline declarado.
- Prediccion multi-token (MTP) mediante el predictor conservado en BF16, orientada a acelerar la decodificacion.
- Capacidades PLE (tensores conservados en BF16), cuyo proposito concreto no se detalla en la model card.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no confirmado en la informacion disponible.

## Casos de uso

- Procesamiento de documentos con imagenes: el modelo puede recibir capturas, escaneos o diagramas junto con texto y generar descripciones o extracciones, aprovechando su pipeline image-text-to-text.
- Asistentes multimodales en local: sobre hardware Apple con oMLX 0.8.5 o superior, permite desplegar un MoE multimodal cuantizado a 6 bits sin depender de servicios en la nube.
- Generacion de codigo asistida: al heredar las capacidades del modelo base Qwen4, puede emplearse en autocompletado y explicacion de codigo, aunque la ausencia de benchmarks propios obliga a validar la calidad tras la cuantizacion.
- Investigacion sobre cuantizacion mixta: el esquema oQe 6 bits con sidecars BF16 para PLE, MTP y vision sirve como caso de estudio para medir el impacto de preservar ciertos tensores en alta precision.
- Prototipado de pipelines multimodales: util para experimentar con entrada de imagen y texto en entornos de desarrollo antes de escalar a infraestructura mayor.
- Evaluacion comparativa de decodificacion especulativa: el predictor MTP en BF16 permite estudiar el efecto del multi-token prediction sobre la latencia en el runtime oMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que esta release no incluye benchmark de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload indexado ocupa aproximadamente 72,8 GB, por lo que se necesita memoria unificada o VRAM en ese orden de magnitud para cargar los pesos completos.
- GPU recomendadas: no disponibles en la informacion proporcionada; el runtime objetivo es oMLX, lo que apunta a hardware Apple Silicon con memoria unificada amplia (no confirmado por el autor).
- Cabe en GPU consumer: improbable con 72,8 GB de pesos; requeriria GPUs con 80 GB o mas de VRAM (A100 80GB, H100) o sistemas Apple con memoria unificada de 96 GB o superior.
- Opciones de despliegue: oMLX 0.8.5 o superior (runtime declarado); otros runtimes como vLLM, llama.cpp o TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MensaProdigy Qwen4-35B-A3B-oQ6e-BF16-PLE-BF16-MTP | 56,8B (safetensors) | no disponible | Apache-2.0 | safetensors (6 bits + BF16 sidecars) | Cuantizacion para oMLX |
| Qwen/Qwen4-35B-A3B | 35B-A3B (segun nombre) | no disponible | Apache-2.0 | safetensors | Modelo base sin cuantizar |
| Otras cuantizaciones del mismo base | no disponible | no disponible | Apache-2.0 | no disponible | No se dispone de datos |

## Limitaciones y advertencias

- La cuantizacion a 6 bits puede degradar la calidad respecto al modelo base; no hay benchmarks que cuantifiquen esa perdida.
- El repositorio registra 0 descargas y 0 likes, sin validacion de la comunidad.
- Existe un desajuste entre la nomenclatura del base (35B-A3B) y los 56,8B parametros declarados en safetensors; conviene verificar la configuracion antes de desplegar.
- El runtime esta restringido a oMLX 0.8.5 o superior; no se garantiza compatibilidad con vLLM, llama.cpp u otros.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base upstream.
- El BUILD-MANIFEST.txt omite rutas locales, lo que limita la reproducibilidad exacta del build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mensaprodigy/Qwen4-35B-A3B-oQ6e-BF16-PLE-BF16-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
