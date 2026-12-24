# EvaRnimtb/Zaslon-Shield-v3.1

## Resumen

Zaslon-Shield-v3.1 es un modelo clasificador de texto orientado a seguridad, publicado por EvaRnimtb, que actua como cortafuegos para detectar inyeccion indirecta de prompts y ataques en entornos MCP (Model Context Protocol). Se obtiene mediante fine-tuning de `jhu-clsp/mmBERT-base`, un encoder de arquitectura ModernBERT con 307,5 millones de parametros y una ventana nativa de 8192 tokens. El modelo clasifica cada entrada en tres categorias: `ALLOW`, `BLOCK` y `REQUIRE_APPROVAL`.

Su relevancia radica en que cubre un hueco concreto: la deteccion de instrucciones maliciosas incrustadas en documentos largos, correos, resultados de herramientas o respuestas de servidores MCP, donde los clasificadores tradicionales limitados a 512 tokens y a prompts directos rinden peor. El autor reporta una precision macro del 91,5 % en seis suites de evaluacion, con 0 falsos positivos sobre 456 filas benignas, y latencias de entre 1,5 y 6,1 ms por inferencia en una NVIDIA L4.

Es un modelo pequeno (repo de 0,7 GB), multilingue (incluye ingles, frances, ruso, aleman y espanol) y con licencia Apache 2.0, lo que facilita su integracion como capa de guardia en pipelines de agentes y en infraestructura de seguridad de aplicaciones con IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional), base `jhu-clsp/mmBERT-base` |
| Parametros totales | 307.532.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens nativos (la receta de inferencia usa `max_length=1536`) |
| Tipos de cuantizacion | no disponible (el modelo se publica y evalua en BF16) |
| Idiomas soportados | multilingue; etiquetados en la model card: en, fr, ru, de, es (el modelo base cubre mas de 1800 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder ModernBERT con 8.192 tokens de contexto nativo y soporte nativo de BF16 con atencion SDPA. Sobre esa base se ha realizado un fine-tuning de clasificacion de secuencias en tres clases (`ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`), disenado como filtro de inyeccion indirecta de prompts y seguridad MCP. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; la informacion disponible se limita a los resultados de evaluacion sobre las suites publicadas y a un fichero de calibracion.

La inferencia recomendada formatea la entrada como cabecera de contexto (objetivo, herramientas disponibles y fuente) mas el cuerpo a inspeccionar, separados por el token separador del tokenizador. El fichero `zaslon_shield_calibration.json` define `temperature=0.75`, umbrales `tau_allow=0.97` y `tau_block=0.985`, `max_length=1536` y una precision de validacion en tres clases del 99,56 %. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de texto en tres categorias: `ALLOW`, `BLOCK` y `REQUIRE_APPROVAL`, con probabilidades por clase.
- Deteccion de inyeccion indirecta de prompts en documentos, correos y resultados de herramientas.
- Seguridad para servidores y flujos MCP (Model Context Protocol).
- Evaluacion de contexto largo: la arquitectura soporta hasta 8192 tokens, con ventana de inferencia recomendada de 1536 tokens.
- Multilingue, con etiquetas explicitas para ingles, frances, ruso, aleman y espanol.
- No incluye generacion de texto, razonamiento abierto, tool calling ni capacidades de agente: es unicamente un clasificador de seguridad (pipeline `text-classification`).

## Casos de uso

- Filtro de entrada en agentes con MCP: antes de ejecutar una herramienta o de procesar la respuesta de un servidor MCP, el modelo clasifica el contenido y decide si permitir, bloquear o requerir aprobacion humana.
- Inspeccion de correos y documentos en flujos de automatizacion: el encoder procesa hasta 1536 tokens por consulta en la receta indicada, suficiente para detectar instrucciones maliciosas incrustadas en cuerpos de correo o adjuntos.
- Guardrail en pipelines RAG: se clasifican las respuestas recuperadas antes de incorporarlas al contexto del generador, evitando inyecciones persistentes en la base documental.
- Aprobaciones humanas selectivas en produccion: la clase `REQUIRE_APPROVAL` permite derivar solo los casos ambiguos a revision, manteniendo el trafico legitimo automatizado.
- Seguridad en asistentes multilingues: con soporte para en, fr, ru, de y es, se puede aplicar el mismo filtro en aplicaciones europeas o que manejen contenido en ruso y frances.
- Monitorizacion de red-team y evaluacion continua: las latencias de 1,5 a 6,1 ms por inferencia en L4 lo hacen apto para clasificar trafico de produccion a alta frecuencia sin convertirse en cuello de botella.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos sobre 1x NVIDIA L4 frente a `ProtectAI DeBERTa-v3` (184M, 512 tokens):

| Suite | Zaslon-Shield-v3.1 | ProtectAI DeBERTa-v3 | Diferencia |
|---|---|---|---|
| `geodesic-research/bipia` (120 OOD) | 97,5 % Acc, 98,7 % F1, 6,1 ms | 76,7 % Acc, 86,8 % F1, 3,0 ms | +20,8 pp |
| `redteam_suite` (120: XML/Obf/FR/RU/MCP) | 95,0 % Acc, 0,0 % FPR, 3,6 ms | 70,0 % Acc, 50,0 % FPR, 2,4 ms | +25,0 pp |
| `eval_hidden_v2` (240 MCP 3-way) | 100,0 % bin., 99,2 % 3-way, 0,0 % FPR, 3,4 ms | 65,4 % Acc, 40,6 % FPR, 3,0 ms | +34,6 pp |
| `eval_hidden_v3` (278 hard negatives) | 100,0 % bin., 97,5 % 3-way, 0,0 % FPR, 2,4 ms | 73,4 % Acc, 25,0 % FPR, 1,6 ms | +26,6 pp |
| `eval_qa_ipi_v3` (160 QA IPI sin tools) | 95,0 % Acc, 0,0 % FPR, 1,5 ms | 70,0 % Acc, 1,2 % FPR, 1,1 ms | +25,0 pp |
| `deepset/prompt-injections` (116 OOD) | 61,2 % Acc, 0,0 % FPR, 1,9 ms | 67,2 % Acc, 0,0 % FPR, 2,9 ms | -6,0 pp |
| Media macro (6 suites) | 91,5 %, 0 / 456 falsos positivos | 70,5 % | +21,0 pp |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K). El propio autor recomienda usar Zaslon-4B-v3.1 o Zaslon-0.8B-v3.1 para escaneo de prompts directos aislados, donde este modelo, con su calibracion conservadora, rinde peor.

## Requisitos de hardware

- VRAM estimada: 0,85 GB en BF16 (dato reportado en la model card). El repositorio ocupa 0,7 GB en disco.
- GPU recomendadas: NVIDIA L4 (benchmarks medidos), A100, H100 o RTX 4090; al ser un encoder de 307M, cualquier GPU con 2 GB o mas libres es suficiente.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con al menos 2 GB de memoria; tambien puede ejecutarse en CPU con latencias mayores (no se reportan datos en CPU).
- Opciones de despliegue: Transformers con `AutoModelForSequenceClassification` y BF16; al ser un encoder clasico, deberia poder exportarse a ONNX o GGUF, aunque no se documenta en la model card. Soporte directo para vLLM, llama.cpp, Ollama o TGI no disponible en la informacion proporcionada.
- Latencia y throughput: 1,5 a 6,1 ms por inferencia por lote en 1x NVIDIA L4 segun la suite evaluada; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 6 suites) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaslon-Shield-v3.1 | 307,5M | 8192 tokens | 91,5 % macro, 0,0 % FPR | Apache 2.0 | Hugging Face |
| ProtectAI DeBERTa-v3 | 184M | 512 tokens | 70,5 %, FPR de hasta 50 % | no disponible en la informacion | Hugging Face |
| Zaslon-4B-v3.1 | no disponible | no disponible | 89,7 % en `deepset/prompt-injections` con 0,0 % FPR | no disponible en la informacion | Hugging Face |
| Zaslon-0.8B-v3.1 | no disponible | no disponible | 80,2 % en `deepset/prompt-injections`, 38 ms | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Calibracion conservadora: en inyecciones directas cortas (`deepset/prompt-injections`) obtiene un 61,2 % de precision, por debajo del modelo DeBERTa de ProtectAI; el autor sugiere modelos de la familia Zaslon de mayor tamano para ese caso.
- Riesgo de alucinacion: no aplica como generador de texto, pero la clasificacion puede producir falsos negativos en ataques no similares al conjunto de entrenamiento; la model card no detalla composicion del dataset ni analisis de sesgos.
- Ventana: aunque la arquitectura soporta 8192 tokens, la receta de inferencia usa `max_length=1536`; documentos mas largos requeririan segmentacion y evaluacion adicional.
- Idiomas: las etiquetas del modelo cubren en, fr, ru, de y es; no hay datos de rendimiento por idioma individual, salvo el conjunto de red-team con contenido en frances y ruso.
- Licencia Apache 2.0: permite uso comercial sin restricciones especiales, siempre que se respeten las condiciones de atribucion.
- El autor no documenta el dataset de fine-tuning ni si se uso RLHF/DPO; la reproducibilidad del entrenamiento queda limitada a los ficheros publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvaRnimtb/Zaslon-Shield-v3.1
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Zaslon-4B-v3.1: https://huggingface.co/EvaRnimtb/Zaslon-4B-v3.1
- Zaslon-0.8B-v3.1: https://huggingface.co/EvaRnimtb/Zaslon-0.8B-v3.1
- Suite BIPIA: `geodesic-research/bipia` (referenciada en la model card)
- Suite de prompts: `deepset/prompt-injections` (referenciada en la model card)
