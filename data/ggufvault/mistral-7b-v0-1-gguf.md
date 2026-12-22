# ggufvault/Mistral-7B-v0.1-GGUF

## Resumen

`ggufvault/Mistral-7B-v0.1-GGUF` es una reedición cuantizada en formato GGUF del modelo base `mistralai/Mistral-7B-v0.1`, publicada por el usuario ggufvault. No es un modelo nuevo: es una conversión estática mediante K-Quants de llama.cpp (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo original es un transformer causal denso de 7,24 mil millones de parámetros con 32.768 tokens de contexto y licencia Apache 2.0.

Su relevancia práctica reside en que permite ejecutar un modelo de 7B con contexto de 32K en hardware de consumo, algo que las versiones en BF16 (unos 14,5 GB) no permiten en GPUs de 8-12 GB. El repositorio incluye además una calibración declarada (`bartowski_v6`, mezcla de chat, tool calling, código y razonamiento matemático) para las cuantizaciones K-Quant.

Conviene señalar que el modelo base `Mistral-7B-v0.1` es un modelo *pretrained* sin ajuste por instrucciones: no está alineado con RLHF ni DPO, por lo que su uso directo como asistente conversacional requiere few-shot prompting o un ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`MistralForCausalLM`) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas, K-Quants); variantes iMatrix en repositorio separado |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 23,4 GB con los cuatro ficheros); el modelo base en safetensors/PyTorch |

Tamaños y requisitos declarados por el autor:

| Cuantizacion | Tamano de fichero | RAM/VRAM minima | Notas del autor |
|---|---:|---:|---|
| Q8_0 | 7,70 GB | ~9,4 GB | Calidad casi indistinguible de BF16 |
| Q6_K | 6,01 GB | ~7,3 GB | Retencion alta en razonamiento y codigo |
| Q5_K_M | 5,21 GB | ~6,3 GB | Equilibrio calidad/memoria |
| Q4_K_M | 4,47 GB | ~5,5 GB | ~4,85 bpw; opcion recomendada por el autor |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.1: un transformer decoder-only denso con atención de ventana deslizante (sliding window attention) y atención agrupada por consultas (GQA), que es lo que permite sostener una ventana efectiva de 32.768 tokens con un coste de memoria menor que la atención completa. No emplea mezcla de expertos ni capas recurrentes.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Lo que sí documenta esta ficha es el proceso de cuantización: conversión estática con llama.cpp usando el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibración). El objetivo declarado es una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matemático y fragmentos de código.

## Capacidades

- Generación de texto autoregresiva en inglés; el modelo base es *pretrained*, no instruct, por lo que responde mejor a continuación de texto y few-shot que a instrucciones directas.
- Razonamiento y matemáticas básicas, con calidad degradada en contextos largos si la cuantización es agresiva.
- Generación de código, favorecida por la inclusión de `python_code_instructions_18k_alpaca` en la calibración.
- Ventana de contexto de 32.768 tokens, útil para documentos largos y conversaciones multi-turno extensas.
- No dispone de tool calling nativo ni de modo de razonamiento explícito (etiquetas think): cualquier comportamiento de agente debe construirse mediante prompting o ajuste posterior.
- Sin capacidades multimodales (ni visión ni audio).
- Multilingüe limitado: la model card declara únicamente inglés.

## Casos de uso

- Inferencia local en portátil o estación de trabajo: con Q4_K_M (4,47 GB) cabe en GPUs de 8 GB y en CPU con 8-16 GB de RAM, lo que permite prototipar sin coste de API.
- Generación de texto y autocompletado en aplicaciones de escritorio: integrado en LM Studio, Jan o KoboldCpp como motor local para asistentes de escritura.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer información de contratos, informes o artículos que no caben en modelos de 4K.
- Base para fine-tuning: al ser Apache 2.0 y estar disponible en formato GGUF y safetensors, sirve como punto de partida para LoRA/QLoRA sobre dominios específicos antes de cuantizar.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece cuatro niveles K-Quant del mismo modelo, útil para medir la pérdida de calidad frente a tamaño en pipelines de benchmarking propios.
- Servidor OpenAI-compatible: `llama-server` expone una API compatible con OpenAI en el puerto 8080, lo que permite sustituir llamadas a la nube en entornos con requisitos de privacidad.
- Educación e investigación reproducible: al ser un 7B denso con licencia permisiva, es adecuado para estudiar efectos de la cuantización y de la calibración en tareas de código y matemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card etiqueta el repositorio con `eval-results`, pero no incluye tablas ni cifras de MMLU, HumanEval, GSM8K u otras evaluaciones. Tampoco se proporcionan mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia, según el autor: ~5,5 GB (Q4_K_M), ~6,3 GB (Q5_K_M), ~7,3 GB (Q6_K) y ~9,4 GB (Q8_0), incluyendo overhead de contexto.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para offload completo; A100/H100 solo si se busca alto throughput concurrente, no por necesidad de memoria.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM con Q4_K_M; con Q8_0 conviene 12 GB o más.
- Opciones de despliegue documentadas: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama (`ollama run hf.co/ggufvault/Mistral-7B-v0.1-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI. No se menciona vLLM ni TGI para estos ficheros GGUF.
- Flags sugeridos por el autor: `-ngl 99` para offload completo a GPU y `-fa auto` para Flash Attention; `-c 32768` para aprovechar la ventana completa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Mistral-7B-v0.1 (este GGUF) | 7,24B | 32.768 | Apache 2.0 | GGUF (Q4-Q8) | Base pretrained, solo inglés |
| mistralai/Mistral-7B-v0.1 (original) | 7,24B | 32.768 | Apache 2.0 | safetensors | Pesos de referencia en BF16, ~14,5 GB |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,24B | 32.768 | Apache 2.0 | safetensors / GGUF de terceros | Ajustado por instrucciones, mejor para chat directo |
| Llama 2 7B | 6,74B | 4.096 | Llama 2 Community | safetensors / GGUF | Contexto mucho menor y licencia con restricciones |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo base es *pretrained*: no sigue instrucciones de forma fiable sin few-shot o ajuste. No debe desplegarse como asistente conversacional sin validación previa.
- Solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación propio de un modelo de 7B sin alineación por RLHF/DPO; no hay datos de evaluación de fidelidad factual.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al provenir de datos web, es esperable sesgo de género, cultural y de dominio.
- La cuantización introduce degradación acumulativa; Q4_K_M es el nivel más agresivo de este repositorio y puede afectar a tareas de razonamiento matemático y código.
- La calibración es de terceros (`bartowski_v6`) y no está verificada por Mistral AI; los resultados pueden diferir de otras conversiones del mismo modelo base.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el usuario debe cumplir las obligaciones de atribución.
- El repositorio tiene 844 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria frente a conversiones más establecidas.
- La prompt format documentada usa etiquetas `[SYSTEM_PROMPT]`/`[INST]`, propias de variantes instruct; en un modelo pretrained estos tokens no fueron entrenados como tales y su efecto es incierto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Mistral-7B-v0.1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Variantes iMatrix del mismo autor: https://huggingface.co/ggufvault/Mistral-7B-v0.1-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración citado: https://huggingface.co/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/openai/gsm8k
- Dataset de código Python: https://huggingface.co/iamtarun/python_code_instructions_18k_alpaca
