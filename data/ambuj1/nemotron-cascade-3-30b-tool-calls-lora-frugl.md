# ambuj1/nemotron-cascade-3-30b-tool-calls-lora-frugl

## Resumen

Nemotron Cascade 3 30B Tool Calls LoRA es un adaptador LoRA de rango 16 publicado por el usuario ambuj1 sobre el modelo base NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un Mixture-of-Experts de 30.000 millones de parametros con arquitectura Mamba-2. El adaptador ensena al modelo a emitir llamadas a herramientas (tool calling) en un formato que un programa puede ejecutar directamente, como `kill_process {"process_id": 4532, "signal": "SIGTERM"}`, en lugar de responder con texto conversacional.

La relevancia de esta publicacion es metodologica: el adaptador se entreno en una unica GPU Tesla T4 de 16 GB con el framework frugl, que descarga por etapas los pesos del modelo (18 GB en cuantizacion de 4 bits) desde la memoria del sistema y planifica las copias antes del primer paso de entrenamiento. El resultado es un fichero `lora.safetensors` de 27 MB que, segun el autor, mejora la tasa de acierto exacta en llamadas a herramientas de 36/60 (60 %) a 45/60 (75 %) en un conjunto de 60 peticiones con herramientas no vistas durante el entrenamiento.

El modelo esta limitado a ingles, licenciado bajo OpenMDW 1.1 (la misma del modelo base) y distribuido exclusivamente como adaptador; no incluye pesos base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 16 sobre modelo base Mixture-of-Experts con Mamba-2 (NVIDIA Nemotron-Labs-Cascade-3-30B-A3B) |
| Parametros totales | 30.000 millones (modelo base; el adaptador pesa 27 MB) |
| Parametros activos | No disponible (etiquetado A3B en el nombre del modelo base, sin cifra detallada en la informacion disponible) |
| Longitud de contexto | 1.280 tokens en la configuracion de inferencia documentada (`--context 1280`) |
| Tipos de cuantizacion | q4 (4 bits) soportado por frugl en el flujo documentado |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW 1.1 (`license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (`lora.safetensors`) para el adaptador |

## Arquitectura y entrenamiento

El adaptador se aplica sobre NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un modelo MoE con Mamba-2. El adaptador es un LoRA de rango 16 entrenado durante 300 pasos de 1.024 tokens sobre 345 peticiones del dataset NousResearch/hermes-function-calling-v1. El entrenamiento se ejecuto en una Tesla T4 con frugl 0.5.17 el 30 de diciembre de 2026 y segun el autor una segunda ejecucion produjo un fichero identico byte a byte.

La innovacion tecnica documentada esta en el sistema de entrenamiento, no en el modelo: frugl mantiene 18 GB de pesos cuantizados a 4 bits, deja 8 GB de pesos de expertos en memoria del sistema, copia 16 GB a la GPU en cada paso y planifica cada copia antes del primer paso mediante el compilador. Un paso de 1.024 tokens tarda 5,5 segundos y consume 12,8 GiB de GPU. El modelo base fue entrenado por NVIDIA; el adaptador no ha sido generado ni verificado por NVIDIA. No se documenta en la informacion disponible si el entrenamiento incluyo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generacion de texto con orientacion a llamadas a herramientas y function calling.
- Emision de llamadas en formato ejecutable directamente por programa (`nombre_herramienta {"argumento": "valor"}`).
- Seleccion de herramienta a partir de un listado JSON de herramientas, una por linea, en el system prompt.
- Argumentos con tipos y valores correctos, evaluados con coincidencia exacta en la prueba del autor.
- Funcionamiento con herramientas no vistas durante el entrenamiento (generalizacion evaluada en 60 peticiones).
- Uso en modo agente para agentes de programacion (el system prompt documentado es el de un agente de codigo).
- Servidor compatible con la API de chat de OpenAI en `http://127.0.0.1:8080/v1`.
- Temperatura 0 recomendada para obtener salidas deterministas.
- Idiomas: solo ingles.

## Casos de uso

- **Agente de codigo con ejecucion de acciones del sistema**: el adaptador fue entrenado y evaluado con un system prompt de agente de codigo; permite que un agente emita llamadas como `kill_process {"process_id": 4532, "signal": "SIGTERM"}` que el orquestador ejecuta sin postprocesado del texto.
- **Automatizacion de operaciones y administracion de sistemas**: el modelo puede elegir la herramienta adecuada entre un catalogo JSON de acciones (procesos, ficheros, servicios) y rellenar sus argumentos, reduciendo el codigo de parsing necesario en el pipeline.
- **Routing de peticiones a APIs internas**: el adaptador selecciona entre funciones descritas en el prompt y genera la llamada con los parametros extraidos de la solicitud del usuario, integrable detras de un gateway HTTP compatible con la API de OpenAI.
- **Prototipado en hardware de gama baja**: con una Tesla T4 de 16 GB, 24 GiB de memoria libre y 40 GB de disco se puede servir el modelo cuantizado a 4 bits con `frugl serve`, util para entornos sin GPU de datacenter.
- **Investigacion sobre adaptadores de bajo coste**: el repositorio incluye `test.jsonl` (60 prompts) y `answers.jsonl` (etiquetas) para reproducir la evaluacion y comparar variantes del adaptador o del dataset.
- **Fine-tuning propio de herramientas en notebook gratuito**: el script `one_t4.py` permite entrenar un adaptador equivalente en Kaggle con GPU T4 x2 (en torno a 75 minutos con la descarga) modificando `ROWS` y `data` para adaptar el dominio de herramientas.
- **Evaluacion de fiabilidad de argumentos**: la metrica de coincidencia exacta entre herramienta y argumentos sirve para decidir si un adaptador de este tipo alcanza el umbral necesario para ejecucion automatica en produccion; el autor reporta 75 % en su conjunto de prueba.

## Benchmarks y rendimiento

Resultados publicados por el autor en 60 peticiones con herramientas no vistas en el entrenamiento, a temperatura 0; se exige coincidencia exacta de herramienta y argumentos, salvo mayusculas y espacios alrededor de un texto:

| Modelo | Herramienta y todos los argumentos correctos |
|---|---|
| Modelo base con formato en el prompt | 36 de 60 (60 %) |
| Modelo base con este adaptador | 45 de 60 (75 %) |

Datos de entrenamiento reportados: LoRA de rango 16, 300 pasos de 1.024 tokens, 345 peticiones, 5,5 s por paso y 12,8 GiB de GPU en una Tesla T4. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- **Entrenamiento del adaptador**: una GPU NVIDIA de 16 GB (Tesla T4), 24 GiB de memoria de sistema libre y 40 GB de disco; Linux con compilador de C++.
- **Inferencia**: el flujo documentado usa `--weights q4` y `--budget 13GiB` en GPU CUDA, con 24 GiB de memoria de sistema y 40 GB de disco; los pesos cuantizados ocupan 18 GB y 8 GB de pesos de expertos residen en memoria del sistema.
- **GPU recomendadas**: no se especifican recomendaciones para A100, H100 o RTX 4090; la unica configuracion documentada es Tesla T4 de 16 GB.
- **Despliegue**: `frugl serve` con backend CUDA y tokenizer separado; el servidor expone la API de chat de OpenAI en el puerto 8080. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: 5,5 segundos por paso de 1.024 tokens en entrenamiento sobre Tesla T4; no se publican latencias ni throughput de inferencia.
- **Instalacion**: `pip install -U frugl nvidia-cublas-cu12` en un entorno virtual de Python; descarga de pesos con `frugl download nvidia/Nemotron-Labs-Cascade-3-30B-A3B --weights q4`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros adaptadores de tool calling ni con modelos de la misma categoria; unicamente se compara el modelo base con y sin el adaptador (60 % frente a 75 % en la prueba del autor).

## Limitaciones y advertencias

- **Sesgos**: no disponible; no se documenta ninguna evaluacion de sesgos.
- **Alucinacion**: la tasa de acierto exacto en herramientas no vistas es del 75 %, lo que implica un 25 % de llamadas con herramienta o argumentos incorrectos; las salidas no deben ejecutarse sin validacion en entornos de produccion.
- **Idioma**: el modelo esta etiquetado solo para ingles (`language: en`); no hay datos de comportamiento en castellano.
- **Contexto**: la configuracion documentada limita el contexto a 1.280 tokens, insuficiente para catalogos grandes de herramientas o conversaciones largas.
- **Licencia**: el adaptador usa OpenMDW 1.1, la misma del modelo base; los terminos completos estan en el fichero `LICENSE` del repositorio, cuya compatibilidad con uso comercial debe verificarse antes de desplegar.
- **Dependencia del modelo base**: el repositorio contiene solo el adaptador (27 MB, tamano de repo 0.0 GB); requiere descargar aparte los pesos de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` y su tokenizer.
- **Sistema de ejecucion especifico**: las instrucciones de uso se apoyan en frugl 0.5.17, un framework propio del autor; no se documenta compatibilidad con otros motores de inferencia.
- **Fecha y reproducibilidad**: el adaptador se creo el 31 de diciembre de 2026; el autor afirma reproducibilidad byte a byte en una segunda ejecucion, pero no se aportan resultados de terceros independientes.
- **Advertencia de autoria**: NVIDIA no ha generado ni revisado este adaptador, segun indica la propia model card.
- **Traza de datos**: `test.jsonl` contiene 60 peticiones del dataset hermes-function-calling-v1 con herramientas anadidas a cada prompt; esas peticiones no aparecen en las filas de entrenamiento segun el autor, pero proceden del mismo dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambuj1/nemotron-cascade-3-30b-tool-calls-lora-frugl
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Framework frugl (GitHub): https://github.com/ambujone/frugl
- Script de entrenamiento en una T4: https://github.com/ambujone/frugl/blob/main/examples/nemotron/one_t4.py
- Guia de frugl: https://ambujone.github.io/frugl/more-than-your-card-holds.html#teach-a-30b-model-on-one-free-gpu
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Kaggle: https://www.kaggle.com/code
