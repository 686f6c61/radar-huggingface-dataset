# ggufvault/gemma-4-E4B-GGUF

## Resumen

`ggufvault/gemma-4-E4B-GGUF` es una coleccion de cuantizaciones GGUF en formato estatico (K-quants) del modelo multimodal `google/gemma-4-E4B`, publicada por el usuario ggufvault el 14 de diciembre de 2026. El modelo base pertenece a la familia Gemma 4 de Google y la arquitectura declarada es `Gemma4ForConditionalGeneration`, con tarea `image-text-to-text` y etiqueta adicional `any-to-any`, lo que indica soporte combinado de texto, imagenes y salida multimodal.

El repositorio ofrece cuatro niveles de cuantizacion —Q8_0, Q6_K, Q5_K_M y Q4_K_M— generados con llama.cpp, junto con el proyector multimodal (`mmproj`) necesario para el procesamiento de imagenes. El proposito es permitir el despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de infraestructura de GPU de centro de datos.

La relevancia actual radica en que permite ejecutar un modelo multimodal de aproximadamente 8B parametros en equipos de consumo: la variante Q4_K_M ocupa 6,18 GB y requiere unos 7,6 GB de VRAM/RAM, lo que la situa al alcance de GPUs de gama alta de consumo. El repositorio acumula 2.291 descargas y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal, vision + texto) |
| Parametros totales | 7.518.069.290 segun metadatos del Hub; la model card declara 8,00B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; la configuracion de ejemplo de Ollama usa num_ctx 8192 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); las variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M se distribuyen en un repositorio aparte |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF + mmproj para el proyector multimodal |

Tabla de ficheros publicados:

| Cuantizacion | Tamano del fichero | RAM/VRAM minima | Notas |
|---|---:|---:|---|
| Q8_0 | 8,00 GB | ~9,8 GB | Maxima fidelidad, practicamente indistinguible de BF16 |
| Q6_K | 7,05 GB | ~8,7 GB | Retencion casi perfecta de razonamiento y codigo; recomendada |
| Q5_K_M | 6,60 GB | ~8,1 GB | Equilibrio calidad/memoria; recomendada |
| Q4_K_M | 6,18 GB | ~7,6 GB | ~4,85 bpw; la mas popular y descargada |

El tamano total del repositorio es de 27,8 GB.

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos y en la model card es `Gemma4ForConditionalGeneration`, una arquitectura condicional multimodal que combina un tronco de lenguaje con un proyector multimodal (`mmproj`) para procesar imagenes junto a texto. La tarea del pipeline es `image-text-to-text`, y el tag `any-to-any` sugiere capacidad de conversiones multimodales adicionales, aunque no se detallan en la documentacion disponible. No se han publicado en este repositorio datos sobre el numero de tokens de entrenamiento, la composicion del dataset original, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion.

La unica informacion de entrenamiento disponible se refiere al proceso de cuantizacion, no al entrenamiento del modelo base. La calibracion se realizo con el corpus `bartowski_v6` en su version GGUFVault v6 Hybrid, compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Es decir, una mezcla estratificada de chat multiturno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, lo que equivale a aproximadamente 20.480 tokens de calibracion.

El formato de prompt es el formato de turnos de Gemma 4, con tokens de parada `<turn|>` y `<eos>`, y plantilla del tipo `<bos><|turn>system ... <turn|><|turn>user ... <turn|><|turn>model`. Los valores por defecto de muestreo declarados en `generation_config.json` son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Generacion de texto en un formato de conversacion por turnos con roles system, user y model.
- Procesamiento de imagenes y texto combinados (`image-text-to-text`) mediante el proyector multimodal `mmproj`, con soporte en llama.cpp a traves de `llama-mtmd-cli`.
- Tool calling / function calling nativo mediante la opcion `--jinja` en `llama-server`, y compatibilidad con clientes OpenAI a traves del endpoint `/v1`.
- Uso en pipelines de agentes y razonamiento multi-paso, reforzado por la inclusion de datos de tool calling y cadena de pensamiento en el corpus de calibracion.
- Capacidades matematicas basicas y de razonamiento aritmetico, dado que `openai/gsm8k` forma parte del corpus de calibracion.
- Generacion de codigo, con `python_code_instructions_18k_alpaca` en el corpus de calibracion.
- Integracion con interfaz OpenAI-compatible en llama-server, LM Studio y Open WebUI.
- El modelo base esta marcado como `any-to-any` en las etiquetas, aunque la model card de la cuantizacion no detalla que tareas adicionales abarca.

## Casos de uso

- Asistente local multimodal para escritorio: el modelo puede recibir una captura de pantalla o una foto junto con una pregunta en texto y responder mediante `llama-mtmd-cli` o el servidor con `mmproj`. Es adecuado porque el paquete completo cabe en 7,6 GB con Q4_K_M y no requiere dependencia de servicios externos.
- Atencion al cliente automatizada: la plantilla de turnos system/user/model con hasta 8.192 tokens de contexto por defecto permite mantener conversaciones multiturno con historial de sistema, y el servidor OpenAI-compatible se integra detras de frameworks de mensajeria.
- Generacion de codigo asistida en el editor: usando la variante Q5_K_M o Q6_K, el modelo puede atender autocompletado y explicacion de codigo en local mediante una conexion OpenAI-compatible desde extensiones de editor, sin enviar codigo propiedad de la empresa a la nube.
- Agentes con llamada a herramientas: el soporte de `--jinja` en `llama-server` habilita un esquema de function calling compatible con clientes que esperan la interfaz de OpenAI, lo que permite construir agentes que consulten APIs internas y encadenen varias llamadas.
- Analisis de documentos escaneados o capturas: la combinacion de vision y texto permite extraer informacion estructurada de facturas, tickets o formularios en flujos de oficina, ejecutando el modelo en un portatil con GPU de consumo.
- Entorno de desarrollo sin conexion y pruebas de modelos: al publicarse en cuatro niveles de cuantizacion, el repo sirve para comparar degradacion de calidad frente a memoria entre Q8_0 y Q4_K_M antes de decidir el despliegue definitivo.
- Base para prototipos academicos de investigacion en multimodalidad: la licencia Apache 2.0 permite usar y redistribuir los pesos derivados en proyectos de investigacion y productos, siempre que se respete la atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta las cuantizaciones y sus tamanos, sin metricas de MMLU, HumanEval, GSM8K ni comparativas de calidad frente a BF16.

## Requisitos de hardware

- VRAM/RAM minima por cuantizacion segun la model card: Q4_K_M ~7,6 GB; Q5_K_M ~8,1 GB; Q6_K ~8,7 GB; Q8_0 ~9,8 GB.
- Cabe en GPUs de consumo de 16 GB o mas con Q6_K o Q8_0; con 8 GB o 12 GB conviene Q4_K_M o Q5_K_M, dejando margen para el contexto y el proyector multimodal.
- Para cargar el modelo completo en GPU se recomienda `-ngl 99` en llama.cpp, como sugiere la propia model card.
- Opciones de despliegue documentadas: llama.cpp (`llama-mtmd-cli` y `llama-server`), Ollama mediante Modelfile, LM Studio, Jan y Open WebUI. Tambien existe configuracion de ejemplo para llama-swap.
- Latencia y throughput: no disponibles en la documentacion del repositorio.
- El repositorio incluye un ajuste de ejemplo de Ollama con `num_ctx 8192`, `temperature 0.7` y tokens de parada `<turn|>` y `<eos>`.
- Advertencia: los ficheros pueden estar partidos en shards `00001-of-0000N.gguf`; la model card indica pasar solo el primer shard al runtime.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos comparables ni datos de rendimiento de `google/gemma-4-E4B` frente a alternativas de la misma familia o de terceros.

## Limitaciones y advertencias

- La model card del repositorio no documenta sesgos conocidos del modelo base; al tratarse de un derivado cuantizado, hereda los sesgos y los limites del modelo original `google/gemma-4-E4B`.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fiabilidad ni de tasas de error en la model card.
- Longitud de contexto: no esta declarada en la tabla del repositorio; el ejemplo de Ollama limita a 8.192 tokens y el formato de prompt no documenta la ventana maxima del modelo base.
- Idiomas soportados: no disponibles. No se puede asumir soporte multilingue sin documentacion explicita.
- Impacto de la cuantizacion: los K-quants degradan calidad respecto a BF16 de forma creciente segun nivel (Q8_0 > Q6_K > Q5_K_M > Q4_K_M); la model card no acompaña estas afirmaciones de benchmarks.
- La calibracion con `--chunks 40 --chunk 512` cubre unos 20.480 tokens, un volumen reducido; conviene verificar la calidad en dominios alejados de la mezcla chat/codigo/matematicas usada.
- La variante iMatrix (IQ4_NL, IQ4_XS, IQ3_M) esta en otro repositorio (`ggufvault/gemma-4-E4B-i1-GGUF`), por lo que no deben confundirse los ficheros de ambos.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion con atribucion y avisos de licencia; aun asi, conviene revisar los terminos del modelo original `google/gemma-4-E4B` antes de desplegar en produccion.
- La etiqueta `any-to-any` no viene acompañada de detalle de tareas soportadas; no debe asumirse soporte de audio o video sin confirmarlo en el modelo base.
- La cuantizacion no es compatible con el pipeline estandar de transformers en modo nativo; el formato GGUF requiere llama.cpp u otro runtime compatible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de iMatrix iQuants: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero Q4_K_M: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF/resolve/main/gemma-4-E4B-Q4_K_M.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF/resolve/main/gemma-4-E4B-Q5_K_M.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF/resolve/main/gemma-4-E4B-Q6_K.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF/resolve/main/gemma-4-E4B-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
