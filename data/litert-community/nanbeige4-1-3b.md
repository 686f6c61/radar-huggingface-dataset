# litert-community/Nanbeige4.1-3B

## Resumen

Nanbeige4.1-3B es un modelo de lenguaje denso de 3.000 millones de parametros desarrollado por Nanbeige, publicado bajo licencia Apache-2.0 y disenado para tareas de razonamiento en dispositivos con recursos limitados. Esta ficha corresponde a la conversion realizada por la comunidad litert-community al formato LiteRT-LM (`.litertlm`), el runtime de inferencia en dispositivo de Google AI Edge, lo que permite ejecutarlo en telefonos moviles, Raspberry Pi y navegadores mediante WebGPU.

El modelo emplea una arquitectura Llama densa convencional y funciona como modelo de razonamiento: genera una cadena de pensamiento en etiquetas think antes de emitir la respuesta final. La relevancia de esta version radica en la cuantizacion: pesos en int4 por bloques de 32 con recorte optimo OCTAV simetrico y embedding en INT8, lo que reduce el paquete `model.litertlm` a 2,41 GB y permite decodificar a 10,6 tokens/s en la CPU de un Galaxy S26 o a 21,9 tokens/s en su GPU.

La ventana de contexto de la cache KV es de 4096 tokens. El repo de Hugging Face ocupa 19,3 GB e incluye varios artefactos de conversion; el archivo principal pesa 2,41 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama |
| Parametros totales | 3.000 millones (modelo base Nanbeige4.1-3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (cache KV) |
| Tipos de cuantizacion | int4 por bloques (bloque 32) con recorte optimo OCTAV simetrico; embedding INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); el modelo base esta en el repo Nanbeige/Nanbeige4.1-3B |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer denso de tipo Llama con 3.000 millones de parametros, sin mezcla de expertos. La model card de esta conversion no detalla el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al repositorio original de Nanbeige y no esta disponible en la informacion proporcionada.

La innovacion tecnica de esta version es la conversion a LiteRT-LM: cuantizacion int4 con bloques de 32 y recorte optimo OCTAV simetrico, embedding en INT8 y externalizacion del embedding para que cada seccion del fichero quede por debajo de 2 GiB (limite de seccion unica en iOS). El 16 de noviembre de 2026 el archivo fue sustituido por una version cuyo grafo de prefill y decode esta reescrito para GPU, sin cambios en los pesos; respecto al archivo anterior, decodifica 1,246-1,249 veces mas rapido y hace prefill 1,459-1,477 veces mas rapido en GPU de Galaxy S26. El paquete incluye tokenizer y plantilla de chat ChatML, por lo que no se necesitan ficheros adicionales.

## Capacidades

- Generacion de texto y razonamiento paso a paso: emite una cadena de pensamiento en etiquetas think antes de la respuesta final.
- Razonamiento aritmetico basico: el ejemplo oficial resuelve un problema de suma de fracciones correctamente.
- Ejecucion local en dispositivo: disenado para telefonos, placas como Raspberry Pi 5 y navegadores via WebGPU.
- Plantilla de chat ChatML integrada en el bundle (`<|im_start|>role\n ... <|im_end|>`), con parada limpia en `<|im_end|>`.
- Soporte de la forma de partes de contenido 0.18 en la plantilla de chat (desde el 21 de septiembre de 2026); los pesos, tokenizer y metadatos son identicos a la version anterior.
- Tool calling, function calling, capacidades de agente, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento offline en movil: el modelo corre en un Galaxy S26 a 10,6 tokens/s en CPU o 21,9 tokens/s en GPU, por lo que puede resolver problemas de logica y aritmetica sin conexion ni coste de API.
- Chat web sin servidor: la demo oficial de LiteRT-LM Web carga el archivo desde la rama `web` y lo ejecuta con WebGPU en el navegador, apto para demos publicas o entornos sin despliegue backend.
- Prototipado en Raspberry Pi 5: a 2,5 tokens/s de decode (CPU, 4 hilos), sirve para pruebas de concepto de generacion de texto en hardware de bajo coste y para validar flujos antes de pasar a GPU.
- Evaluacion de modelos de razonamiento en dispositivo: util para investigadores que comparan la calidad de la cadena de pensamiento de un 3B cuantizado frente a sus versiones en float16 o frente a modelos mayores.
- Aplicaciones de privacidad estricta: al ejecutarse en el propio dispositivo, los prompts no salen del terminal; adecuado para procesar texto sensible con requisitos de soberania de datos.
- Pruebas de integracion en pipelines de Google AI Edge: sirve como referencia para validar la conversion de modelos a `.litertlm` y medir latencias de prefill y decode en distintos backends (CPU y GPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento medidos son de inferencia en dispositivo:

| Dispositivo | Runtime y backend | Prefill | Decode | TTFT | Fecha |
|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0, CPU | 39 tok/s | 10,6 tok/s | 5,77 s | 2026-09-05 |
| Galaxy S26 | LiteRT-LM 0.19.0, GPU | 242 tok/s (1024 tokens) | 21,9 tok/s | no disponible | no disponible |
| Raspberry Pi 5 | LiteRT-LM 0.16.1, CPU 4 hilos | 16 tok/s | 2,5 tok/s | 18,14 s | 2026-09-02 |

Pico de memoria medido en CPU de Galaxy S26 con el archivo actual: 3,90 GB (`VmHWM`), frente a 3,22 GB con el archivo anterior.

## Requisitos de hardware

- VRAM/RAM: aproximadamente 2,41 GB para el fichero `model.litertlm`; el pico de memoria medido en CPU de Galaxy S26 es de 3,90 GB.
- GPU recomendadas: no hay cuantificacion para datacenter (A100, H100); el modelo esta orientado a GPU integradas de movil (se midio en GPU de Galaxy S26) y a ejecucion en CPU para Raspberry Pi 5 y Mac.
- Cabe en GPU de consumo y en moviles: si, al ser un modelo de 3B en int4; el fichero esta dimensionado con secciones de menos de 2 GiB para respetar el limite de seccion unica de iOS (aunque el archivo no se probo en iOS).
- Opciones de despliegue: LiteRT-LM CLI (`litert-lm run --from-huggingface-repo litert-community/Nanbeige4.1-3B model.litertlm`), binario `litert_lm_main`, y demo web con WebGPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks; en Raspberry Pi 5 el TTFT es de 18,14 s y en Galaxy S26 CPU de 5,77 s.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables de la misma categoria (3B en dispositivo) ni metricas de calidad que permitan una comparacion rigurosa. Lo unico contrastable son versiones del mismo modelo: el archivo actual frente al anterior en el repo (mismo peso, grafo reescrito para GPU, decodificacion 1,246-1,249 veces mas rapida y prefill 1,459-1,477 veces mas rapido en GPU de Galaxy S26).

## Limitaciones y advertencias

- Sesgos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a un modelo de razonamiento de 3B; la cadena de pensamiento puede extenderse y agotar el presupuesto de tokens.
- El pensamiento no se puede desactivar: con litert-lm 0.19.2, `--thinking false` no lo desactiva; hay que dar un limite de tokens alto o la respuesta se corta antes de la cifra final (observado con un limite de 400 tokens).
- Problema potencial en GPU: con la configuracion por defecto, el archivo puede copiar mal numeros largos o entrar en repeticion sin error cuando el prompt supera unos 2048 tokens (contando texto de sistema y turnos previos). Si los prompts pueden ser largos, se recomienda CPU.
- Contexto limitado a 4096 tokens de cache KV.
- Compatibilidad de runtime: el archivo actual solo se probo con LiteRT-LM 0.19.0 (telefonos y Mac) y 0.19.1-0.19.2 (Mac); no se probo en iOS.
- En Android, la ruta GPU exige LiteRT-LM 0.19.0 o posterior.
- La CLI de litert-lm (0.14.0 a 0.19.2) reutiliza un `model.litertlm` descargado previamente sin verificarlo contra el repo; un fichero anterior al 16 de noviembre de 2026 (08:18 UTC) o una descarga incompleta sigue en uso y hay que borrarlo manualmente.
- Licencia Apache-2.0: permite uso comercial, pero la informacion no incluye terminos adicionales ni restricciones especificas de la conversion.
- El repositorio ocupa 19,3 GB por la acumulacion de artefactos; la descarga del archivo principal son 2,41 GB (2,2 GiB segun la CLI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Nanbeige4.1-3B
- Modelo base original: https://huggingface.co/Nanbeige/Nanbeige4.1-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat (WebGPU): https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Nanbeige4.1-3B
- Ficha de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/nanbeige4.1-3b/CARD.md
