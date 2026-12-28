# ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF

## Resumen

`ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo `mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated`, una variante "abliterated" (sin los mecanismos de rechazo de contenido eliminados mediante la técnica de abliteration) de Meta Llama 3.1 8B Instruct. Lo publica el usuario `ggufvault` y su valor anadido es la cuantizacion con iMatrix (perfiles de importancia por tensor calculados sobre un corpus de calibracion) en formatos `IQ4_NL` e `IQ4_XS`, pensados para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base es un transformer causal de 8.030.261.312 parametros (~8.03B) con ventana de contexto de 131.072 tokens y arquitectura `LlamaForCausalLM`. La licencia es `llama3.1`, la misma que impone Meta a la familia Llama 3.1, por lo que las cuantizaciones heredan sus restricciones. El repositorio ocupa 10,0 GB e incluye dos ficheros GGUF (IQ4_NL de 5,10 GB e IQ4_XS de 4,89 GB).

Es relevante ahora porque permite desplegar en hardware de consumo un modelo de chat de 8B con contexto de 128K y sin los filtros de rechazo del modelo original, con una calidad de cuantizacion 4 bits no lineal superior a los K-quants estaticos equivalentes segun el autor, y con un chat template Llama 3 ya embebido en el GGUF listo para `--jinja`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, `LlamaForCausalLM` |
| Parametros totales | 8.030.261.312 (~8,03B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | GGUF: `IQ4_NL` (~4,50 bpw), `IQ4_XS` (~4,25 bpw), con proteccion de tensores de salida/embedding en `Q8_0` |
| Idiomas soportados | No disponible en la model card (el modelo upstream Llama 3.1 es oficialmente multilingue) |
| Licencia | `llama3.1` |
| Formato de pesos | GGUF (calibracion iMatrix sobre corpus `bartowski_v6`); el modelo base es safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es `LlamaForCausalLM`, un transformer denso de decodificacion con 8,03B de parametros y contexto extendido de 131.072 tokens, heredado de Meta Llama 3.1 8B Instruct. Sobre el modelo Instruct original se aplico abliteration para eliminar direcciones de activacion asociadas al rechazo, lo que produce la variante de `mlabonne`. No se detallan en la informacion disponible el numero de tokens de preentrenamiento ni el proceso de RLHF/DPO del upstream.

La parte especifica de este repositorio es la cuantizacion. Se usa el metodo `i1-GGUF` de ggufvault con calibracion iMatrix: el corpus `bartowski_v6` combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5` (chat multi-turno), `openai/gsm8k` (razonamiento matematico) e `iamtarun/python_code_instructions_18k_alpaca` (codigo), con los parametros `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibracion. El perfil de proteccion de tensores es `sota_protect` y los tensores de embedding y salida se mantienen en `Q8_0`. El chat template Llama 3 (348 caracteres) esta embebido en `tokenizer.chat_template`, con tokens de parada `<|eot_id|>` y `<|eom_id|>`, y los valores por defecto de muestreo del modelo base son `temperature=0.6` y `top_p=0.9`.

## Capacidades

- Generacion de texto conversacional multi-turno con formato de chat Llama 3.
- Razonamiento y resolucion de problemas matematicos (el corpus de calibracion incluye GSM8K, orientado a cadenas de razonamiento).
- Generacion y asistencia en codigo (corpus de calibracion con instrucciones de codigo Python).
- Uso en modo agente y function/tool calling: el template y el formato de tokens Llama 3.1 permiten la convencion de llamada a herramientas; la calibracion incluye datos de tool use.
- Ventana de contexto larga de 131.072 tokens para documentos extensos y conversaciones con historial amplio.
- Ausencia de rechazos por contenido sensible derivada de la abliteration (casos que el Instruct original filtraba o rechazaba).
- Idiomas: no disponible de forma explicita en la model card; el modelo upstream Llama 3.1 soporta oficialmente 8 idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con `IQ4_XS` (4,89 GB) y entorno de ~6 GB de VRAM/RAM se puede servir un chat multi-turno con 128K de contexto en un portatil con GPU de 8 GB, usando Ollama o LM Studio.
- Evaluacion de seguridad y "red teaming": la variante abliterated sirve para medir el comportamiento de modelos sin filtros de rechazo en un entorno controlado, sin depender de APIs cerradas.
- Generacion de codigo en pipelines locales: el modelo puede recibir instrucciones y contexto de repositorio (hasta 128K tokens) y devolver parches o funciones en Python, integrable via llama.cpp u Ollama en servidores de CI sin salir de la red interna.
- Investigacion sobre efectos de la abliteration y de la cuantizacion: permite comparar la salida de `IQ4_NL` frente a `IQ4_XS` y frente a los K-quants estaticos (`Q4_K_M`, `Q5_K_M`) del repositorio hermano para estudiar degradacion de calidad.
- Procesamiento de documentos largos offline: resumen, extraccion y preguntas sobre contratos, informes o articulos de decenas de miles de tokens en un equipo sin conexion a internet.
- Prototipado de agentes con tool calling: el template Llama 3 con etiquetas de turno y el soporte de function calling permiten enganchar herramientas locales mediante el servidor de Ollama o el API compatible de llama.cpp.
- Chat de atencion tecnica interna sin filtros: sucursales de soporte que prefieren respuestas directas sobre temas sensibles (seguridad, medicina, legal) sin rechazos, con supervision humana posterior.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los reportados para el modelo base `mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated` y copiados en la model card. No hay benchmarks especificos del GGUF cuantizado.

| Benchmark | Puntuacion |
| :--- | ---: |
| IFEval (0-shot, strict accuracy) | 73,29 |
| BBH (3-shot, normalized accuracy) | 27,13 |
| MATH Level 5 (4-shot, exact match) | 6,42 |
| GPQA (0-shot, acc_norm) | 0,89 |
| MuSR (0-shot, acc_norm) | 3,21 |
| MMLU-PRO (5-shot, accuracy) | 27,81 |

## Requisitos de hardware

- Memoria minima segun fichero: `IQ4_XS` 4,89 GB necesita ~6,0 GB de RAM/VRAM; `IQ4_NL` 5,10 GB necesita ~6,2 GB de RAM/VRAM (cifras del autor).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3070, RTX 4060 Ti 8 GB, RTX 4070, RTX 3080, RTX 4080, RTX 4090), y tambien en Apple Silicon con memoria unificada de 8-16 GB via llama.cpp.
- GPU de datacenter: A100, H100 y L40S ejecutan el modelo de forma holgada, aunque el tamano de 8B y 4 bits infrautiliza esa capacidad; son mas relevantes para servir muchas peticiones concurrentes.
- Despliegue: llama.cpp (`llama-cli`, `llama-server` con `--jinja`), Ollama (importando el GGUF), LM Studio, Jan, Open WebUI y cualquier cliente compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa; para ellos hay que partir del modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con el modelo en GPU consumer de gama media y cuantizacion 4 bits, es esperable un throughput de decenas de tokens por segundo, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (`ggufvault/...-i1-GGUF`) | 8,03B | 128K | GGUF `IQ4_NL`, `IQ4_XS` con iMatrix | llama3.1 | Variante abliterated, sin filtros de rechazo |
| `ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF` | 8,03B | 128K | GGUF estatico `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` | llama3.1 | Mismo modelo base, cuantizacion K-quant clasica; referencia para comparar calidad |
| `meta-llama/Meta-Llama-3.1-8B-Instruct` | 8,03B | 128K | safetensors (BF16/FP16) | llama3.1 | Modelo original de Meta con filtros de rechazo activos |
| `mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated` | 8,03B | 128K | safetensors | llama3.1 | Modelo base sin cuantizar de este repositorio |

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo no aplica los filtros de rechazo del Instruct original: puede generar contenido sensible, ilegal o danino si se le solicita. No debe exponerse sin moderacion ni supervision a usuarios finales.
- La cuantizacion de 4 bits introduce degradacion respecto al modelo en BF16; con 4,25-4,50 bpw es esperable perdida en tareas complejas de matematicas y razonamiento. No hay evaluacion cuantizada publicada.
- Riesgo de alucinacion propio de un modelo 8B, acentuado por la cuantizacion y por el contexto largo (hasta 128K tokens), donde la atencion se dispersa.
- Idioma: la model card no lista idiomas soportados; aunque el upstream cubre 8 idiomas, el rendimiento en espanol y otros idiomas distintos del ingles puede ser inferior al del modelo completo. No hay datos verificados.
- Licencia `llama3.1`: restringe el uso comercial por encima de 700 millones de usuarios mensuales, exige atribucion ("Built with Llama") y cumplimiento de la politica de uso aceptable de Llama 3.1; hereda ademas la obligacion de propagar la licencia a las cuantizaciones.
- El rendimiento del modelo base en benchmarks como BBH (27,13), MATH (6,42) y GPQA (0,89) es muy bajo, lo que sugiere que la abliteration ha degradado capacidades de razonamiento; no es adecuado para tareas que requieran precision matematica o cientifica.
- Los GGUF no son compatibles con vLLM ni TGI de forma nativa, lo que limita el despliegue en pilas de inferencia de alta concurrencia sin reconvertir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF
- Fichero `IQ4_XS`: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-abliterated.i1-IQ4_XS.gguf
- Fichero `IQ4_NL`: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-abliterated.i1-IQ4_NL.gguf
- Repositorio K-quants hermano: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF
- Modelo base cuantizado: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Modelo original upstream: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
