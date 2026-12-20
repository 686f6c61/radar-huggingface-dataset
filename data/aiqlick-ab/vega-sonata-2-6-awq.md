# aiqlick-ab/vega-sonata-2.6-awq

## Resumen

Vega Sonata 2.6 AWQ es la variante cuantizada en INT4 del modelo Sonata 2.6 de AIQLick, el asistente multimodal que impulsa el producto Vega. Se trata de un modelo de tipo image-text-to-text (lee texto e imagenes) derivado de Sonata 2.5, que a su vez parte de la base Qwen3.5-9B bajo licencia Apache-2.0. El modelo se distribuye en formato `compressed-tensors` con pesos de 4 bits (AWQ, W4A16, grupo 128), lo que reduce el espacio en disco y la memoria necesaria para servirlo en produccion.

La novedad principal de esta version es la incorporacion de una cabeza de prediccion multi-token (MTP) para decodificacion especulativa, que segun el autor acepta 0,42 tokens de borrador adicionales por paso respecto a la cabeza anterior, lo que se traduce en aproximadamente un 18% mas de tokens por segundo. El modelo esta pensado para despliegue en vLLM (probado con la version 0.28) y se sirve en produccion desde el 20 de diciembre de 2026.

La ficha se basa unicamente en la informacion disponible en Hugging Face; varios datos tecnicos (idiomas, parametros exactos, benchmarks) no estan publicados y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabeza MTP; base Qwen3.5-9B |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | AWQ INT4, W4A16, grupo 128 (formato compressed-tensors) |
| Idiomas soportados | no disponible (la model card menciona pruebas en sueco e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de Sonata 2.5, reconstruido en BF16, al que se le aplico una ronda de ajuste supervisado mediante LoRA de rango 256 durante 187 pasos (posteriormente fusionada) y se le anadio una cabeza MTP entrenada desde cero. Despues se cuantizo con AWQ de `llm-compressor` usando 256 conversaciones de calibracion renderizadas del mismo modo que en el entrenamiento. La torre de vision, el `lm_head`, los embeddings y la cabeza MTP permanecen en BF16; el `config.json` declara las capas MTP (`re:.*mtp.*`) como no cuantizadas, requisito para que vLLM no trate la cabeza BF16 como INT4 y rechace la carga.

La innovacion tecnica destacable es la cabeza MTP para decodificacion especulativa: el autor reporta una ganancia de 0,42 tokens de borrador aceptados por paso frente a la cabeza anterior, equivalente a un 18% mas de throughput. El examen de regresion del fine-tune (medido sobre el modelo BF16 antes de cuantizar) indica que ninguna familia empeoro: las familias entrenadas mejoraron +0,21, los prompts nunca resueltos +0,11 y el conjunto de guarda +0,09. La version INT4 no fue reexaminada; solo se sometio a pruebas de carga (texto en sueco e ingles, JSON, llamadas a herramientas, modo thinking activado y desactivado, e imagen de documento).

## Capacidades

- Generacion de texto conversacional en modo chat.
- Comprension de imagenes (image-text-to-text), con limite de 2 imagenes por prompt en el ejemplo de despliegue.
- Razonamiento con modo thinking (activado y desactivado, segun las pruebas de carga).
- Llamadas a herramientas (tool calling), verificado en las pruebas de carga.
- Salida estructurada en JSON.
- Decodificacion especulativa mediante cabeza MTP.
- Capacidades multilingues: la model card menciona pruebas en sueco e ingles; no se detalla la lista completa de idiomas.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con texto e imagenes (por ejemplo, capturas o fotos de producto) dentro de una ventana de 32.768 tokens, adecuada para historiales largos.
- Extraccion de datos de documentos: con soporte de imagen y salida JSON, puede procesar imagenes de documentos y devolver campos estructurados, como se verifico en las pruebas de carga con una imagen de documento.
- Agentes con llamadas a herramientas: el soporte de tool calling y el modo thinking permiten integrarlo en flujos agenteicos multi-paso.
- Generacion de codigo asistida: aunque no se publican benchmarks de codigo, el modelo hereda la base Qwen3.5-9B y admite JSON y tool calling, lo que facilita su integracion en pipelines de desarrollo.
- Servicio de inferencia de alto throughput: gracias a la cabeza MTP y a la cuantizacion INT4, es adecuado para despliegues en vLLM donde se prioriza el rendimiento por GPU.
- Asistente en sueco e ingles: la model card menciona pruebas especificas en ambos idiomas, por lo que encaja en productos dirigidos a esos mercados.
- Despliegue con requisitos de memoria reducidos: la cuantizacion W4A16 permite servir el modelo en GPUs con menos VRAM que la version BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas: +0,42 tokens de borrador aceptados por paso con la nueva cabeza MTP (aproximadamente 18% mas de tokens por segundo), y mejoras del fine-tune sobre el modelo BF16 (+0,21 en familias entrenadas, +0,11 en prompts nunca resueltos, +0,09 en el conjunto de guarda).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 8,8 GB, pero el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM 0.28 con `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`, `--limit-mm-per-prompt '{"image":2,"video":0}'` y `--max-model-len 32768`. El formato compressed-tensors AWQ es compatible con vLLM; no se mencionan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; el autor indica aproximadamente un 18% mas de tokens por segundo con la nueva cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Vega Sonata 2.6 AWQ | no disponible | 32.768 | AWQ INT4 W4A16 | Apache-2.0 | Cabeza MTP, vision, vLLM |
| Qwen3.5-9B (base) | 9B (segun nombre) | no disponible | BF16 y otras | Apache-2.0 | Modelo base del que deriva |
| Sonata 2.5 NVFP4 (base model) | no disponible | no disponible | NVFP4 | Apache-2.0 | Version previa del mismo autor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La version INT4 no fue reexaminada tras la cuantizacion; solo se realizaron pruebas de carga, por lo que puede haber degradaciones no medidas frente al modelo BF16.
- Riesgo de alucinacion: no se documenta; es un riesgo general de los modelos de lenguaje y no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas: solo se mencionan pruebas en sueco e ingles; no se detalla la cobertura del resto de idiomas.
- Restricciones de licencia: el modelo es Apache-2.0, pero parte de las respuestas de entrenamiento fueron escritas por otros modelos bajo sus propios terminos, lo que puede afectar al uso comercial; el autor indica que no es asesoramiento legal.
- Requisito de configuracion: el `config.json` debe listar las capas MTP (`re:.*mtp.*`) como no cuantizadas; sin esa entrada, vLLM trata la cabeza BF16 como INT4 y rechaza la carga.
- Limite multimodal: en el ejemplo de despliegue se restringe a 2 imagenes por prompt y 0 videos.
- Recuento de parametros no verificado: no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/aiqlick-ab/vega-sonata-2.6-awq
- Modelo base: https://huggingface.co/aiqlick-ab/vega-sonata-2.5-nvfp4
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
