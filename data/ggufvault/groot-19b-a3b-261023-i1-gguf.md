# ggufvault/Groot-19B-A3B-261023-i1-GGUF

## Resumen

Groot-19B-A3B-261023-i1-GGUF es una cuantizacion en formato GGUF del modelo Groot-19B-A3B-261023, publicada por ggufvault el 23 de diciembre de 2026. El modelo base lo desarrolla el equipo GrootTeam y emplea la arquitectura `Qwen3_5MoeForConditionalGeneration` (`qwen3_5_moe`), un transformer de mezcla de expertos (MoE) con 18.985.723.008 parametros totales segun los metadatos del Hub (la model card indica 19,43B). Se distribuye bajo licencia Apache 2.0.

Esta variante `i1-GGUF` aplica cuantizacion ponderada con matriz de importancia (imatrix) y ofrece ficheros `IQ4_NL` e `IQ4_XS`, orientados a ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La calibracion usa el corpus `bartowski_v6`, una mezcla estratificada de chat multiturno, llamadas a herramientas, razonamiento matematico con cadena de pensamiento y codigo. El pipeline declarado es `text-generation`, aunque las etiquetas incluyen `image-text-to-text` y la plantilla de chat contiene marcadores de vision (imagen y video).

El interes practico de esta publicacion radica en que permite desplegar un modelo MoE de unos 19B en hardware de consumo mediante cuantizaciones de 4 bits, manteniendo la plantilla ChatML de Qwen con soporte de razonamiento y de llamadas a herramientas, y conservando el fichero `imatrix.dat` en el repositorio para reproducir la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (`qwen3_5_moe`), transformer MoE |
| Parametros totales | 18.985.723.008 (metadatos Hub); 19,43B segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (imatrix, `i1-GGUF`); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien etiquetado como `transformers`; repo de 22,3 GB para todas las variantes) |

Datos adicionales: plantilla de chat ChatML estilo Qwen compatible con `--jinja` (7.764 caracteres), tokens de parada `<|im_end|>` y `<|im_start|>`, y valores por defecto de generacion `temperature=1.0`, `top_p=0.95`, `top_k=20`. Tamano del repositorio completo: 22,3 GB.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen3.5 MoE, con 18.985.723.008 parametros totales y un numero de parametros activos por token no especificado en la informacion disponible. El nombre del modelo indica una configuracion tipo A3B (del orden de 3B de parametros activos), pero este dato no aparece confirmado en los metadatos ni en la model card. La arquitectura concreta, el numero de tokens de entrenamiento, la composicion del dataset del modelo base y si se aplicaron etapas de RLHF o DPO no estan disponibles.

La cuantizacion `i1-GGUF` se genero con llama.cpp usando cuantizacion ponderada por matriz de importancia (imatrix), con el fichero `imatrix.dat` generado y publicado en el propio repositorio. La calibracion emplea el corpus `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, combinando chat multiturno, llamadas a funciones, matematicas con cadena de pensamiento y fragmentos de codigo. Los tensores se cuantizaron con el bloqueo indicado como `kaggle_27b_q8`. La plantilla Jinja2 incrustada en el GGUF contempla marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>` y el equivalente de video) y rechaza imagenes o videos en mensajes de sistema.

## Capacidades

- Generacion de texto conversacional en formato ChatML con soporte de rol de sistema, usuario y asistente.
- Modo de razonamiento preparado en la plantilla de chat (etiquetas think), con `temperature=1.0`, `top_p=0.95` y `top_k=20` como valores por defecto.
- Llamadas a herramientas y funciones: la plantilla incluye un bloque `# Tools` con JSON y el formato de respuesta `<tool_call>` con `name` y `arguments`.
- Razonamiento matematico con cadena de pensamiento, cubierto en la calibracion mediante `openai/gsm8k`.
- Generacion de codigo e instrucciones de Python, cubierto en la calibracion mediante `iamtarun/python_code_instructions_18k_alpaca`.
- Entrada imagen-texto y video-texto: las etiquetas incluyen `image-text-to-text` y la plantilla maneja imagenes y videos. No se detalla la disponibilidad de vision en las cuantizaciones GGUF ni el proyector multimodal asociado.
- Capacidades multilingues: no disponibles. No se declara lista de idiomas.
- Capacidades de agente y razonamiento multi-paso: el soporte de tool calling permite encadenar llamadas, pero no se documentan evaluaciones especificas de agentes.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno con rol de sistema y plantilla ChatML, y automatizar la consulta de estado de pedidos o cuentas mediante el bloque `# Tools` y `<tool_call>`, todo ejecutado en local con Ollama o LM Studio.
- Asistente de codigo en el editor: la cuantizacion IQ4 permite integrarlo en LM Studio o Jan para completado y explicacion de codigo Python y generacion de instrucciones, con el modelo cargado en una GPU de consumo.
- Automatizacion de tareas con herramientas (function calling): el uso de `<tool_call>` con argumentos JSON permite conectar el modelo a APIs internas en pipelines con llama.cpp y servidor compatible con OpenAI (`endpoints_compatible`).
- Razonamiento matematico paso a paso: la calibracion incluye GSM8K y la plantilla contempla etiquetas think, por lo que el modelo es adecuado para resolver problemas aritmeticos con traza intermedia en entornos de evaluacion educativa.
- Analisis de imagenes y documentos escaneados: aunque no se documenta la implementacion de vision en GGUF, la plantilla y las etiquetas contemplan entrada imagen-texto, utiles para describir capturas o imagenes en un flujo local.
- Despliegue en una estacion de trabajo sin conexion: al ser Apache 2.0 y GGUF, permite uso comercial interno en equipos locales, disponible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Prototipado de agentes: la combinacion de razonamiento con etiquetas think y llamadas a herramientas permite construir flujos de varios pasos que resuelven subobjetivos, consultan herramientas y sintetizan la respuesta final.

## Benchmarks y rendimiento

La model card del repositorio cuantizado no incluye tablas numericas de benchmarks. Solo referencia dos graficas del modelo base (`scatter_19b.png` y `bars_19b.png`) con la nota de que son cifras previas a la cuantizacion, sin valores textuales.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras oficiales. Como referencia orientativa, un modelo MoE de ~19B totales en cuantizacion de 4 bits ocupa del orden de 10-13 GB de pesos en disco/memoria; la memoria de trabajo depende de la longitud de contexto y de los parametros activos, no indicados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita. El formato GGUF y los ficheros IQ4_NL e IQ4_XS estan pensados para ejecucion local, pero el autor no detalla GPU aptas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y libreria `transformers` (etiqueta del repo). Compatible con `--jinja` para la plantilla de chat. Etiqueta `endpoints_compatible` para servidores con API compatible con OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Groot-19B-A3B-261023-i1-GGUF | 18,99B totales (card: 19,43B) | no disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantizacion imatrix de ggufvault |
| Groot-19B-A3B-261023 (base) | 18,99B totales | no disponible | Apache 2.0 | safetensors (no confirmado) | Modelo original de GrootTeam |
| ggufvault/Groot-19B-A3B-261023-GGUF | 18,99B totales | no disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante con cuantizacion estandar |

No se dispone de datos de rendimiento ni de contexto para comparar con alternativas de otros fabricantes; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El modelo base no documenta analisis de sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado. Al no haber benchmarks ni evaluaciones publicadas en esta ficha, se recomienda validacion humana en aplicaciones de produccion.
- Limitacion de contexto: la longitud de contexto no esta indicada; el consumo de memoria y la calidad en conversaciones largas no se pueden planificar sin ese dato.
- Idiomas: no se declara lista de idiomas soportados. La plantilla es ChatML de Qwen, pero no hay garantia documentada de cobertura multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero al ser una cuantizacion derivada conviene revisar tambien las condiciones del modelo base GrootTeam/Groot-19B-A3B-261023.
- Cuantizacion de 4 bits: los ficheros IQ4_NL e IQ4_XS reducen precision y pueden degradar tareas sensibles (matematicas, tool calling estricto, salida JSON). Para cargas criticas conviene usar Q5_K_M, Q6_K o Q8_0 del repositorio de cuantizacion estandar.
- Vision: aunque las etiquetas y la plantilla contemplan imagen y video, no se documenta que las cuantizaciones GGUF incluyan el proyector multimodal ni como cargarlo en llama.cpp u Ollama.
- Parametros activos: no confirmados. El nombre sugiere A3B, pero no hay cifra oficial, lo que dificulta estimar throughput.
- Reproducibilidad: el repositorio pesa 22,3 GB por incluir varias cuantizaciones; descargar solo el fichero deseado y `imatrix.dat` si se quiere reproducir la calibracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Groot-19B-A3B-261023-i1-GGUF
- Modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023
- Cuantizaciones estandar del mismo modelo: https://huggingface.co/ggufvault/Groot-19B-A3B-261023-GGUF
- Fichero de calibracion: https://huggingface.co/ggufvault/Groot-19B-A3B-261023-i1-GGUF/resolve/main/imatrix.dat
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
