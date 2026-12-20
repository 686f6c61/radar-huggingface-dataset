# ggufvault/code-any-shape-4b-GGUF

## Resumen

`ggufvault/code-any-shape-4b-GGUF` es la version cuantizada en formato GGUF del modelo multimodal `Dyfcalid/code-any-shape-4b`, un modelo de 4.205.751.296 parametros (4,54B segun la model card) construido sobre la arquitectura `Qwen3_5ForConditionalGeneration` y derivado de la linea `Qwen/Qwen3.5-4B`. El modelo esta especializado en generacion de codigo para formas y geometria, con aplicaciones declaradas en image-to-3D, CAD y sintesis de programas a partir de entradas imagen-texto.

La relevancia de esta publicacion es practica: el repositorio original no ofrece pesos GGUF, y ggufvault proporciona conversiones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, ademas de un archivo `mmproj` para el componente de vision. Todo ello bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

El modelo se entreno sobre el dataset `Dyfcalid/CAS-600K` y esta orientado a un publico tecnico que necesita inferencia local de un modelo multimodal pequeno capaz de razonar sobre imagenes y producir codigo estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 4.205.751.296 (4,54B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3_5ForConditionalGeneration`, una variante multimodal de la familia Qwen 3.5 que combina un decoder de lenguaje con un encoder de vision, tal como se deduce del pipeline `image-text-to-text` y de la presencia de tokens especiales `<|vision_start|>`, `<|video_pad|>` y `<|vision_end|>` en la plantilla Jinja2. La plantilla de chat es ChatML con soporte de razonamiento ("Thinking-Ready") y de tool calling mediante bloques `<tool_call>`, con tokens de parada `<|im_end|>` y `<|im_start|>`.

El modelo base se entreno sobre el dataset `Dyfcalid/CAS-600K`, orientado a generacion de codigo para formas y geometria. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se realizo con llama.cpp mediante conversion K-Quant estatica, usando como corpus de calibracion `bartowski_v6` (mezcla de chat multi-turno, tool calling, matematicas CoT y codigo, combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`).

## Capacidades

- Generacion de codigo especializada en geometria, CAD y sintesis de programas a partir de descripciones o imagenes.
- Procesamiento de entradas multimodal image-text-to-text, con soporte de imagenes y videos en la plantilla de chat.
- Razonamiento con modo thinking habilitado por la plantilla ChatML (etiquetas think).
- Tool calling y function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Capacidad de agente multi-paso derivada del soporte de tool calling y del modo thinking.
- Generacion de codigo en el dominio de image-to-3D y formas geometricas.
- Soporte multilingue limitado al ingles (`en`).

## Casos de uso

- Generacion de codigo CAD desde imagenes: el modelo recibe una imagen de una pieza o forma y produce codigo de modelado (por ejemplo, scripts de CAD o descripciones programaticas) aprovechando su entrenamiento en CAS-600K.
- Asistente de diseno parametrico en local: integrado en Ollama o LM Studio, permite a disenadores generar y refinar scripts de geometria sin enviar datos a la nube, gracias a la licencia Apache 2.0 y a la cuantizacion Q4_K_M que reduce el peso a unos pocos GB.
- Pipeline de conversion image-to-3D: usado como componente de generacion de codigo en un flujo que transforma bocetos o imagenes en representaciones 3D programaticas.
- Automatizacion de tareas de programacion con tool calling: el modelo puede invocar funciones externas (por ejemplo, un motor CAD o un validador de geometria) mediante el formato `<tool_call>` para verificar el codigo generado.
- Asistente de codigo en IDE con LM Studio o llama.cpp: al ser un modelo de 4,5B cuantizado, cabe en GPU de consumo y ofrece respuestas de codigo con latencia baja para autocompletado y generacion de funciones.
- Prototipado de agentes multimodales: la combinacion de vision, thinking y tool calling permite construir agentes que analizan una imagen, razonan sobre la geometria y ejecutan herramientas de validacion en varios pasos.
- Educacion tecnica en geometria y programacion: el modelo puede explicar y generar codigo a partir de figuras, util en entornos docentes con infraestructura local.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks copiada de `Qwen/Qwen3.5-4B` como referencia pre-cuantizacion, pero no se proporcionan cifras numericas en texto. No se han publicado resultados de benchmarks en la informacion disponible para el modelo cuantizado ni para el modelo base `Dyfcalid/code-any-shape-4b`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en Q4_K_M, 5-6 GB en Q5_K_M, 6-7 GB en Q6_K y 8-9 GB en Q8_0, considerando los 4,54B de parametros y el overhead del encoder de vision (`mmproj`).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100. Cualquier GPU consumer con 8 GB o mas puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M; para Q8_0 se recomienda 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF y `mmproj`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| code-any-shape-4b-GGUF | 4,54B | no disponible | apache-2.0 | GGUF en HF | Especializado en codigo para formas, CAD e image-to-3D |
| Qwen/Qwen3.5-4B | ~4B | no disponible | no disponible | HF | Modelo base de la linea; capacidades generales |
| Dyfcalid/code-any-shape-4b | 4,54B | no disponible | apache-2.0 | HF | Modelo original sin cuantizar |
| ggufvault/code-any-shape-4b-i1-GGUF | 4,54B | no disponible | apache-2.0 | GGUF en HF | Variante con cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`en`); el rendimiento en castellano no esta garantizado.
- No se han publicado benchmarks especificos del modelo afinado ni de las cuantizaciones, por lo que el rendimiento real en tareas de codigo geometrico no esta verificado de forma independiente.
- Riesgo de alucinacion en la generacion de codigo CAD y geometria: el modelo puede producir scripts sintacticamente validos pero geometricamente incorrectos.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision que puede afectar a tareas de razonamiento y generacion de codigo complejo.
- El contexto maximo no esta documentado, lo que limita la planificacion de cargas con entradas largas o multiples imagenes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento (`Dyfcalid/CAS-600K`) deberian revisarse por si imponen restricciones adicionales no reflejadas en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del funcionamiento de los archivos GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/code-any-shape-4b-GGUF
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Variante iMatrix: https://huggingface.co/ggufvault/code-any-shape-4b-i1-GGUF
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/Dyfcalid/CAS-600K
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
