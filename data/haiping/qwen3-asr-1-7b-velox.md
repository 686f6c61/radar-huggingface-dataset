# haiping/Qwen3-ASR-1.7B-velox

## Resumen

Qwen3-ASR-1.7B-velox no es un modelo de lenguaje en sentido estricto, sino un artefacto auxiliar de tokenizacion publicado por el usuario haiping para el modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B de Alibaba Qwen. El repositorio contiene un unico fichero, `qwen3-asr-tokenizer.json`, que es la version *fast* del tokenizador del modelo ASR original, construida a partir de los ficheros de tokenizador lento (`vocab.json`, `merges.txt`, `tokenizer_config.json`) que el modelo base distribuye.

El problema que resuelve es concreto: el decodificador Qwen3-ASR de la herramienta velox-inferer espera un tokenizador en formato fast JSON junto a los pesos GGUF de ggml-org/Qwen3-ASR-1.7B-GGUF, y el modelo original no lo proporciona. Este repositorio rellena ese hueco sin modificar vocabulario ni fusiones, reincorporando cada token añadido (`<|im_start|>`, `<asr_text>`, etc.) en su id original y validandolo contra el tokenizador lento.

Por tanto, la relevancia es de infraestructura: quien quiera ejecutar Qwen3-ASR-1.7B con velox-inferer en lugar de con la pila de Hugging Face necesita este fichero. El modelo subyacente es un ASR de 1.700 millones de parametros con licencia Apache-2.0; el repositorio en si no contiene pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio solo contiene un tokenizador; el modelo base es un ASR Qwen3) |
| Parametros totales | no disponible en este repositorio (el modelo base se denomina 1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos GGUF se distribuyen en ggml-org/Qwen3-ASR-1.7B-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no aplica: el repositorio contiene `qwen3-asr-tokenizer.json` (tokenizador fast); los pesos estan en formato GGUF en el repo de ggml-org |

## Arquitectura y entrenamiento

Este repositorio no entrena ni modifica ningun modelo. Su contenido es el resultado de convertir el tokenizador lento del Qwen3-ASR-1.7B original a formato fast de Hugging Face, partiendo de `vocab.json`, `merges.txt` y `tokenizer_config.json`. El proceso reañade cada token especial en su id original y se verifica contra el tokenizador lento de referencia; el autor declara explicitamente que no se altero ningun token del vocabulario ni ninguna fusion.

El fichero incluye una suma de verificacion sha256 (`bd2a97b55c8f7f9c328c73ee9b9178771037e9f566dfca8e238a063d41cbac92`) para validar integridad. La arquitectura, los datos de entrenamiento y las tecnicas de alineacion del modelo ASR subyacente no se describen en la informacion disponible; habria que consultar la model card de Qwen/Qwen3-ASR-1.7B.

## Capacidades

- Proporciona un tokenizador *fast* compatible con la API de tokenizadores de Hugging Face para Qwen3-ASR-1.7B.
- Permite que el decodificador Qwen3-ASR de velox-inferer cargue el tokenizador mediante `velox serve --asr-tokenizer` y `velox serve-asr --tokenizer`.
- Preserva los tokens especiales del modelo original (`<|im_start|>`, `<asr_text>`, etc.) en sus ids correctos.
- No aporta capacidades de generacion, razonamiento, codigo, vision ni tool calling por si mismo; estas dependen del modelo base.
- No incluye pesos, por lo que no es ejecutable de forma autonoma.

## Casos de uso

- Despliegue de Qwen3-ASR-1.7B con velox-inferer: colocar este `qwen3-asr-tokenizer.json` junto a los pesos GGUF de ggml-org y arrancar el servidor ASR con `velox serve-asr --tokenizer`; sin este fichero el decodificador no encuentra el tokenizador en formato esperado.
- Transcripcion de audio en local: combinado con los pesos GGUF cuantizados, permite montar un servicio de ASR en maquina propia usando velox como runtime, evitando depender de la pila de Hugging Face.
- Integracion en pipelines propios de tokenizacion: si se necesita tokenizar texto de referencia o transcripciones con el mismo vocabulario que el ASR, este fichero fast es reutilizable con la libreria `tokenizers`.
- Verificacion de integridad en produccion: la sha256 publicada permite comprobar que el tokenizador desplegado coincide con el validado por el autor.
- Reproduccion de entornos: util para fijar la version exacta del tokenizador en imagenes de contenedor o entornos reproducibles donde el modelo base solo ofrece tokenizador lento.
- Base para conversiones adicionales: sirve como punto de partida documentado para quien necesite derivar otros formatos de tokenizador del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un tokenizador sin pesos, no procede evaluacion de calidad del modelo; para metricas del ASR subyacente hay que consultar la model card de Qwen/Qwen3-ASR-1.7B.

## Requisitos de hardware

- VRAM: no aplica a este repositorio (0,0 GB, solo un fichero JSON de tokenizador).
- GPU: no aplica para el tokenizador; para ejecutar el modelo ASR con velox-inferer y pesos GGUF, los requisitos dependen de la cuantizacion elegida y no se detallan en la informacion disponible.
- GPU de consumo: no disponible; el modelo base de 1.7B en GGUF suele ser viable en GPUs de consumo, pero no hay datos confirmados en la informacion proporcionada.
- Despliegue: velox-inferer (`velox serve --asr-tokenizer`, `velox serve-asr --tokenizer`) junto a ggml-org/Qwen3-ASR-1.7B-GGUF. Otros runtimes (llama.cpp, vLLM, TGI, Ollama) no se mencionan para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| haiping/Qwen3-ASR-1.7B-velox | Tokenizador fast | no aplica | no disponible | Apache-2.0 | Solo `qwen3-asr-tokenizer.json`; pensado para velox-inferer |
| Qwen/Qwen3-ASR-1.7B | Modelo ASR | 1.7B (segun nombre) | no disponible | Apache-2.0 | Modelo base; solo tokenizador lento |
| ggml-org/Qwen3-ASR-1.7B-GGUF | Pesos cuantizados | 1.7B (segun nombre) | no disponible | no disponible en la informacion | Pesos GGUF para runtime local |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa entre alternativas.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni transcribe audio por si solo; requiere los pesos del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- Depende de un runtime concreto (velox-inferer) y de un repo de pesos concreto (ggml-org/Qwen3-ASR-1.7B-GGUF); cambios en cualquiera de los dos pueden romper la compatibilidad.
- Aunque el autor declara que no se modifico el vocabulario ni las fusiones, conviene verificar la sha256 antes de usarlo en produccion.
- Idiomas soportados no documentados en este repositorio; dependen del modelo base.
- Licencia Apache-2.0 heredada del modelo original; permite uso comercial, pero debe revisarse la licencia de los pesos GGUF de terceros.
- Riesgo de alucinacion y sesgos: no evaluables a partir de este artefacto; aplican los del modelo ASR subyacente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/haiping/Qwen3-ASR-1.7B-velox
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Pesos GGUF: https://huggingface.co/ggml-org/Qwen3-ASR-1.7B-GGUF
