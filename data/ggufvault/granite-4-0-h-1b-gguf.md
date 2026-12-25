# ggufvault/granite-4.0-h-1b-GGUF

## Resumen

`ggufvault/granite-4.0-h-1b-GGUF` es la version cuantizada en formato GGUF del modelo `ibm-granite/granite-4.0-h-1b` de IBM, publicada por el usuario ggufvault el 21 de diciembre de 2026. Se trata de un modelo conversacional de 1.461.538.368 parametros (1,46 mil millones) con arquitectura `GraniteMoeHybridForCausalLM`, derivado de la familia Granite 4.0 de IBM y pensado para generacion de texto en local.

El modelo resuelve el problema de desplegar un LLM de pequeno tamano con ventana de contexto larga (131.072 tokens) en hardware modesto: al distribuirse como archivos GGUF con cuantizacion estatica K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`), puede ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter. Su relevancia actual radica en la combinacion de licencia Apache 2.0, plantilla de chat con soporte de herramientas y documentos, y un peso que cabe en memoria de consumo.

Nota importante: esta ficha describe el repositorio de cuantizaciones de ggufvault, no el modelo original de IBM. Los datos tecnicos de arquitectura y entrenamiento se limitan a lo declarado en la model card del cuantizador; el resto figura como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (hibrida MoE, segun la etiqueta `granitemoehybrid` de la model card) |
| Parametros totales | 1.461.538.368 (1,46B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Estaticas K-Quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M (variantes IQ4_NL, IQ4_XS, IQ3_M en repositorio separado `ggufvault/granite-4.0-h-1b-i1-GGUF`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `tokenizer.chat_template` Jinja2 embebido, compatible con `--jinja`) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado identifica la arquitectura como `GraniteMoeHybridForCausalLM`, etiquetada como `granitemoehybrid` y `granite-4.0`. El modelo base es `ibm-granite/granite-4.0-h-1b`, cuya ascendencia se traza a `ibm-granite/granite-4.0-h-1b-base`. El repositorio no detalla el numero de capas, la dimension oculta, el numero de expertos ni la proporcion de parametros activos; toda esa informacion figura como no disponible en esta ficha. El contexto maximo declarado es de 131.072 tokens.

Los datos de entrenamiento del modelo base no se documentan en esta model card (numero de tokens, composicion del corpus, uso de RLHF o DPO: no disponible). Lo que si se documenta es el corpus de calibracion empleado para generar las cuantizaciones: `bartowski_v6`, una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientada a cubrir chat multi-turno, tool calling, razonamiento matematico con cadena de pensamiento y codigo. La cuantizacion se realiza mediante conversion estatica K-Quant con llama.cpp. La plantilla de chat (6.418 caracteres) se copia literalmente de `ibm-granite/granite-4.0-h-1b` y define bloques XML para `<tools>`, `<tool_call>` y `<documents>`; el token de parada es `<|end_of_text|>`.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat especifica de Granite 4.0.
- Soporte de tool calling / function calling: la plantilla define un bloque `<tools>` con firmas JSON de funciones y espera llamadas en `<tool_call>` con `name` y `arguments` en JSON.
- Uso de documentos aportados en el prompt: la plantilla incorpora un bloque `<documents>` y exige respuestas alineadas estrictamente con los hechos de esos documentos.
- Razonamiento con cadena de pensamiento y matematicas: el corpus de calibracion incluye `openai/gsm8k`, lo que sugiere cobertura de ese dominio, aunque no se aportan resultados de evaluacion.
- Generacion y manejo de codigo: el corpus de calibracion incluye `python_code_instructions_18k_alpaca`.
- Contexto largo de 131.072 tokens, adecuado para resumir o consultar documentos extensos.
- Capacidades multilingues: no disponible (la model card no lista idiomas).
- Vision o audio: no disponible; el tag de pipeline es `text-generation`.
- Etiquetas think: la model card no las menciona; no se documenta un modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada: con 131.072 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y, mediante el bloque `<tools>`, invocar funciones de consulta de pedidos o estado de cuenta en lugar de improvisar respuestas.
- Asistente RAG en local: la plantilla `<documents>` obliga a responder ceñido a los documentos proporcionados, lo que permite montar un sistema de preguntas sobre base documental sin que los datos salgan de la maquina, reduciendo costes de API.
- Resumen de documentos largos en portatil: un modelo de 1,46B en Q4_K_M ocupa una fraccion de VRAM y puede procesar contratos, informes o transcripciones de decenas de miles de tokens en hardware de consumo.
- Agente de herramienta para automatizacion de tareas: integrado en llama.cpp o Ollama, el modelo puede emitir llamadas a funciones JSON para consultar APIs internas o lanzar acciones estructuradas, como crear tickets o consultar inventario.
- Generacion asistida de codigo en entornos sin red: el corpus de calibracion incluye instrucciones de codigo Python, y el formato GGUF lo hace utilizable en estaciones de trabajo aisladas con LM Studio o Jan.
- Chatbot integrado en aplicacion de escritorio: gracias a la licencia Apache 2.0 y a la disponibilidad de GGUF en formato Ollama y Open WebUI, puede distribuirse dentro de un producto sin coste de licencia ni necesidad de llamadas a servidores externos.
- Prototipado de asistentes con razonamiento matematico: con Q8_0 y el corpus GSM8K de calibracion, sirve para prototipar cadenas de resolucion de problemas aritmeticos de forma local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente describe el corpus de calibracion (`bartowski_v6`), sin cifras de evaluacion comparativas (MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM estimada para inferencia: para 1,46B parametros la carga en memoria es aproximadamente 1,46 GB en FP16. En GGUF, Q8_0 ronda 1,6 GB, Q6_K en torno a 1,2-1,3 GB, Q5_K_M aproximadamente 1,0-1,1 GB y Q4_K_M entre 850 y 900 MB, sin contar el cache KV.
- Cache KV: con 131.072 tokens de contexto el cache KV puede dominar el consumo de memoria; para contexto completo suele requerir decenas de GB segun la configuracion de cabezas y tipo de cache, por lo que es recomendable limitar `n_ctx` en equipos modestos.
- GPU recomendadas: cualquier GPU de consumo reciente es suficiente para inferencia con contexto moderado. RTX 3060 12 GB, RTX 4060, RTX 4090, A100/H100 no son necesarias para este tamano salvo que se quiera contexto muy largo o alto throughput.
- Cabe en consumer GPU: si, previsiblemente en la mayoria de GPU de 4 GB o mas en cuantizaciones Q4_K_M o Q5_K_M con contexto acotado; tambien puede correr solo en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, tal como indica la propia model card; tambien es compatible con la libreria `transformers` por metadatos del Hub.
- Latencia y throughput estimados: no disponibles. La model card no reporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.0-h-1b-GGUF (este) | 1,46B | 131.072 | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) | Cuantizacion estatica de Granite 4.0 H 1B; plantilla con tools y documents |
| ibm-granite/granite-4.0-h-1b | 1,46B | 131.072 (segun model card) | Apache 2.0 | safetensors | Modelo base original del que deriva esta cuantizacion |
| ggufvault/granite-4.0-h-1b-i1-GGUF | 1,46B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Mismo modelo base con cuantizaciones iMatrix iQuants |
| Perezosotros modelos de ~1,5B en GGUF | no disponible | no disponible | no disponible | no disponible | No hay datos de comparativas publicados en la informacion proporcionada |

No se dispone de datos de rendimiento de modelos alternativos en la informacion suministrada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card del cuantizador no los documenta.
- Riesgo de alucinacion: inherente a cualquier LLM de 1,46B; la ventana de contexto larga y la plantilla de documentos ayudan a mitigarlo en tareas RAG, pero no lo eliminan.
- Limitacion de contexto: aunque el modelo declara 131.072 tokens, el uso efectivo a esa longitud exige gran cantidad de memoria para el cache KV y puede degradar la calidad en tareas complejas.
- Idiomas: no se especifican los idiomas soportados; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Licencia: Apache 2.0, permisiva para uso comercial; no obstante, el repositorio es una cuantizacion de terceros, por lo que conviene verificar la procedencia de los pesos base con `ibm-granite/granite-4.0-h-1b` antes de distribuirlos.
- Caveats de produccion: la plantilla de chat se copia literalmente del modelo base y depende de que el runtime use `--jinja`; ejecutar sin la plantilla puede provocar formatos de tool calling incorrectos. Las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision frente a Q8_0, lo que puede afectar al formato JSON de las llamadas a herramientas.
- El repositorio tiene 0 likes y se publico hace pocos dias (21 de diciembre de 2026), por lo que el soporte comunitario e historial de validacion son reducidos.
- No figura informacion sobre entrenamiento posterior del modelo base (RLHF/DPO), por lo que no se puede evaluar su alineacion ni su seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.0-h-1b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- Modelo base pre-entrenamiento: https://huggingface.co/ibm-granite/granite-4.0-h-1b-base
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/granite-4.0-h-1b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibracion bartowski (referencia): no disponible como enlace directo en la model card; se cita `bartowski_v6` y `teknium/OpenHermes-2.5` (https://huggingface.co/teknium/OpenHermes-2.5), `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`
