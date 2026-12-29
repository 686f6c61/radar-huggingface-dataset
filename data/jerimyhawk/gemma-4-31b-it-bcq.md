# Jerimyhawk/gemma-4-31B-it-BCQ

## Resumen

gemma-4-31B-it-BCQ es una cuantizacion no oficial del modelo google/gemma-4-31B-it, realizada por el usuario Jerimyhawk para su ejecucion en la APU AMD BC-250. El modelo base es un transformer instruido de 31B parametros desarrollado por Google, orientado a generacion de texto y conversacion, y esta ficha describe exclusivamente la conversion BCQ.

La ficha es relevante porque demuestra un flujo de cuantizacion con el formato BCQ (desarrollado por Trecto) que reduce los pesos a 11,60 GiB de memoria GBU, permitiendo cargar un modelo de 31B en hardware con menos de 12 GiB de VRAM. La conversion fue automatica, el autor no la ha probado en una BC-250 ni ha medido velocidad, y el formato no es GGUF: solo se ejecuta en PreonStar mediante un parche no oficial de Gemma 4.

No se dispone de informacion sobre arquitectura interna, parametros activos, longitud de contexto del modelo base ni idiomas, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it; detalles internos no disponibles) |
| Parametros totales | 31B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en el ejemplo de ejecucion (`--ctx 16384`); no disponible para el modelo base |
| Tipos de cuantizacion | BCQ (formato propio de bcq-quant; no es GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (segun metadatos del repo); el modelo base enlaza a Gemma 4 License |
| Formato de pesos | BCQ (PreonStar); 15,3 GB de tamano total del repo |
| Memoria de pesos residentes en GPU | 11,60 GiB |
| Modelo base | google/gemma-4-31B-it (commit `842da3794e`) |
| Fecha de publicacion | 29 de diciembre de 2026 |

## Arquitectura y entrenamiento

La arquitectura, el proceso de entrenamiento (tokens, composicion del corpus, RLHF/DPO) y las innovaciones tecnicas del modelo base no estan documentados en la informacion disponible; hay que consultar la model card de google/gemma-4-31B-it. Esta ficha solo cubre la transformacion de cuantizacion.

La conversion BCQ se realizo con bcq-quant (commit `9eed3f58f5` mas un parche no oficial de Gemma 4) y se ejecuta con PreonStar (commit `b815e18707` mas otro parche no oficial). La calidad declarada por el autor es una divergencia KL de 0,8638 frente al modelo BF16 sobre los 64 tokens mas probables en texto reservado, medida en PyTorch inmediatamente despues de GPTQ y antes de empaquetar la cabeza de salida. La calibracion se hizo con el corpus de `bcq-quant` re-tokenizado para Gemma 4, no con el conjunto `cal4a` usado por los releases de Trecto, por lo que las cifras no son comparables con esas cards. El benchmark se genero automaticamente y no se ha testeado velocidad.

## Capacidades

- Generacion de texto y modo conversacional (pipeline `text-generation`), heredadas del modelo base.
- Capacidades concretas (razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues) no estan documentadas en la model card de esta cuantizacion.
- Vision: no soportada. PreonStar no ejecuta el codigo del encoder de vision, por lo que ese componente no se incluye en el repo y el modelo es solo de texto.
- Modo de pensamiento: no disponible (sin informacion).

## Casos de uso

- Inferencia local en una AMD BC-250: el modelo se puede cargar en la APU gracias a los 11,60 GiB de pesos residentes, lanzando PreonStar con `./p36-server --vulkan -m <ruta> --ctx 16384 --port 8080`.
- Pruebas de laboratorio con drivers Vulkan en software: el parche de Gemma 4 se probo solo sobre un driver Vulkan por software, por lo que el caso realista es investigar la validez del pipeline de cuantizacion en entornos de desarrollo sin GPU dedicada.
- Servidor HTTP de texto de larga longitud: PreonStar expone un servidor en el puerto 8080 con ventana de 16.384 tokens, adecuado para pruebas de chats multi-turno extensos.
- Backend de generacion para experimentacion con el formato BCQ: util para comparar KLD y acuerdo top-1 frente a otras cuantizaciones de Gemma 4 en el mismo formato.
- Analisis de reduccion de memoria y calidad: el repo permite reproducir el informe de KLD (0,8638) y evaluar la perdida de calidad de una conversion automatica sin calibrar en conjuntos propietarios.
- Uso educativo sobre cuantizacion no estándar: sirve como ejemplo de formato BCQ y de como se aplican parches comunitarios a PreonStar y bcq-quant.

## Benchmarks y rendimiento

| Metrica | BCQ | Referencia |
|---|---:|---|
| Divergencia KL (top 64 tokens, BF16) | 0,8638 | — |
| Acuerdo top-1 | 76,4% | — |
| Velocidad en BC-250 | No medida | — |

El autor advierte que los datos no son directamente comparables con las releases de Trecto (que usan el conjunto `cal4a`), y que no se ha realizado prueba de velocidad ni verificacion en una BC-250. No hay benchmarks de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: 11,60 GiB de pesos residentes en GPU segun la model card; el repo ocupa 15,3 GB.
- GPU objetivo: AMD BC-250 (APU con memoria compartida).
- GPU consumer: no confirmado en una BC-250, pero el tamano (11,6 GiB) encaja con tarjetas de 12 GiB o mas, como RTX 3060 12GB o RTX 4070 12GB, siempre que PreonStar las soporte.
- Software: PreonStar (commit `b815e18707`) con driver Vulkan; no funciona en llama.cpp, Ollama, vLLM ni TGI, por usar un formato BCQ propietario.
- La ejecucion requiere aplicar `PreonStar-gemma4.patch` al repositorio de PreonStar antes de compilar con `make`.
- Latencia y throughput: no disponibles; el autor no ha medido velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31B-it-BCQ | 31B | 16.384 (ejecucion) | BCQ | Apache 2.0 (repo) | Hugging Face, 0 descargas |
| google/gemma-4-31B-it | 31B | no disponible | BF16 | Gemma 4 License | Hugging Face, oficial |
| Otras cuantizaciones de Gemma 4 | no disponible | no disponible | GGUF / etc. | segun autor | no disponible |

No se dispone de alternativas comparables con datos verificados en la informacion proporcionada. La principal diferencia frente al modelo base es el formato (BCQ no estandar) y la perdida de calidad declarada (KLD 0,8638, acuerdo top-1 76,4%). Frente a grabaciones oficiales de Trecto, sus cards usan otro conjunto de calibracion, por lo que no son comparables.

## Limitaciones y advertencias

- Conversion no oficial: no esta realizada ni respaldada por Google; el autor recomienda consultar la model card del modelo base para usos previstos y seguridad.
- Solo texto: el encoder de vision no se incluye ni se ejecuta.
- Requiere parches no oficiales de Gemma 4 en PreonStar y bcq-quant, lo que puede romper el flujo con actualizaciones de estas herramientas.
- No se ha probado en una AMD BC-250 real; solo se ejecuto contra un driver Vulkan por software.
- No se ha medido la velocidad; rendimiento en produccion desconocido.
- Riesgo de alucinacion y sesgos: no documentado en esta ficha; aplican las limitaciones del modelo base.
- Licencia: el repo declara Apache 2.0, pero el modelo base enlaza a la Gemma 4 License; conviene revisar ambas antes de uso comercial.
- En el momento de la consulta, 0 descargas y 0 likes, sin ecosistema de validacion.
- Calidad de cuantizacion moderada para un 31B (acuerdo top-1 del 76,4 % frente a BF16), lo que puede degradar respuestas en tareas sensibles.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Jerimyhawk/gemma-4-31B-it-BCQ
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- PreonStar: https://github.com/Trecto34/PreonStar
- bcq-quant: https://github.com/Trecto34/bcq-quant
- Commit bcq-quant: https://github.com/Trecto34/bcq-quant/commit/9eed3f58f57fe48bc2ca0760c78f077324cc222e
- Commit PreonStar: https://github.com/Trecto34/PreonStar/commit/b815e18707a99e4b4c11139a0cf3ed6c3cd06dbb
