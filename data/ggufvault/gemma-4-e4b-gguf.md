# ggufvault/gemma-4-E4B-GGUF

## Resumen

`ggufvault/gemma-4-E4B-GGUF` es la version cuantizada en formato GGUF del modelo multimodal `google/gemma-4-E4B`, publicada por el usuario ggufvault. Se trata de una conversion estatica mediante `llama.cpp` pensada para ejecucion local en entornos como Ollama, LM Studio, Jan, llama.cpp y Open WebUI. El modelo base pertenece a la familia Gemma 4 de Google, con arquitectura `Gemma4ForConditionalGeneration` y capacidad de procesar imagen y texto (pipeline `image-text-to-text`).

El repositorio ofrece cuatro niveles de cuantizacion K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), con tamanos que van de 8,00 GB a 6,18 GB, lo que permite desplegar un modelo de aproximadamente 7.500 millones de parametros en GPUs de consumo. La relevancia actual radica en que facilita el uso offline de un modelo multimodal conversacional con soporte de tool calling y vision, sin depender de APIs externas.

Los metadatos del Hub indican 7.518.069.290 parametros de pesos completos y un tamano de repositorio de 27,8 GB (sumando todas las cuantizaciones). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, imagen+texto) |
| Parametros totales | 7.518.069.290 (~7,5B; la model card indica 8,00B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el Modelfile de ejemplo usa `num_ctx 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); I-quants en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` para vision) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B`, de arquitectura `Gemma4ForConditionalGeneration`, orientada a tareas `image-text-to-text` y `any-to-any`. Esta publicacion es una cuantizacion estatica generada con `llama.cpp` y un proyector multimodal (`mmproj`) que habilita la entrada de imagenes. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La calibracion de las cuantizaciones usa el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se ejecuta con `--chunks 40` y `--chunk 512`, lo que supone unos 20.480 tokens de calibracion. Esta mezcla busca preservar calidad en conversacion multi-turno, tool calling, razonamiento matematico y codigo. Los parametros de generacion por defecto del modelo base son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Generacion de texto y conversacion multi-turno con formato de turnos Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`), con tokens de parada `<turn|>` y `<eos>`.
- Procesamiento de imagen y texto (vision multimodal) mediante `mmproj` y el binario `llama-mtmd-cli` o `llama-server`.
- Razonamiento y matematicas: la calibracion incluye GSM8K, lo que sugiere soporte de chain-of-thought.
- Generacion de codigo: la calibracion incorpora instrucciones de codigo Python.
- Tool calling / function calling: la calibracion incluye datos de herramientas y el repo recomienda `--jinja` para tool calling nativo.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles (los idiomas no se declaran).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con el formato de turnos Gemma 4 y tokens de parada definidos, ejecutandose en Ollama o llama.cpp sin conexion a Internet.
- Analisis de imagenes en escritorio: gracias al proyector `mmproj` y a `llama-mtmd-cli`, se pueden enviar imagenes junto a una pregunta para descripcion, extraccion de texto o interpretacion visual en local.
- Generacion de codigo en pipelines de desarrollo: la calibracion con instrucciones Python y el soporte de tool calling via `--jinja` permiten integrarlo en flujos de autocompletado o generacion de scripts.
- Automatizacion de atencion al cliente con herramientas: el soporte de function calling y el formato de system prompt permiten construir agentes que invocan APIs internas.
- Razonamiento matematico asistido: la inclusion de GSM8K en la calibracion hace que el modelo sea adecuado para resolver problemas aritmeticos paso a paso en entornos educativos o de analisis.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion Q4_K_M (6,18 GB) cabe en GPUs de 8-12 GB de VRAM, lo que permite servir el modelo en portatiles o equipos de sobremesa.
- Integracion en Open WebUI o LM Studio: mediante una conexion compatible con OpenAI en `http://127.0.0.1:8080/v1` con `llama-server`, se puede exponer el modelo a interfaces de chat existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card:
  - Q8_0: 8,00 GB de pesos, ~9,8 GB de VRAM/RAM.
  - Q6_K: 7,05 GB de pesos, ~8,7 GB de VRAM/RAM.
  - Q5_K_M: 6,60 GB de pesos, ~8,1 GB de VRAM/RAM.
  - Q4_K_M: 6,18 GB de pesos, ~7,6 GB de VRAM/RAM.
- GPU recomendadas: no se especifican modelos concretos; por el rango de memoria, encajan GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090, asi como A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, con Q4_K_M o Q5_K_M en GPUs de 8-12 GB; Q8_0 requiere ~10 GB.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama, LM Studio, Jan, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo compite con otros modelos multimodales cuantizados en GGUF de rango 7-8B (por ejemplo, variantes GGUF de modelos de vision de la misma familia de tamano), pero no se aportan cifras verificables para una comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| gemma-4-E4B-GGUF (este) | ~7,5B | no disponible | apache-2.0 | GGUF | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al tratarse de un modelo derivado de un base de Google, pueden persistir sesgos del modelo original.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de vision o matematicas.
- Limitaciones de contexto o idioma: no se declara la longitud de contexto oficial ni los idiomas soportados; el ejemplo de Modelfile usa `num_ctx 8192`, que es una configuracion de ejemplo, no necesariamente el maximo.
- Restricciones de licencia: la licencia declarada es Apache 2.0, lo que permite uso comercial, pero conviene verificar la licencia del modelo base `google/gemma-4-E4B` en su repositorio original.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision respecto a BF16; para tareas sensibles se recomienda Q6_K o Q8_0. El soporte de vision requiere el archivo `mmproj` y un runtime compatible (`llama-mtmd-cli` o `llama-server`). El repo incluye tambien I-quants en un repositorio separado (`ggufvault/gemma-4-E4B-i1-GGUF`), por lo que hay que elegir el repositorio correcto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de I-quants: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF/resolve/main/gemma-4-E4B-Q4_K_M.gguf
- Descarga directa Q8_0: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF/resolve/main/gemma-4-E4B-Q8_0.gguf
