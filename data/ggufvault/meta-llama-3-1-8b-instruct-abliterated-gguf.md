# ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF

## Resumen

Repositorio de cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo Meta-Llama-3.1-8B-Instruct-abliterated, mantenido por ggufvault. El modelo subyacente es una versión "abliterated" (sin las direcciones de rechazo ortogonalizadas) del Meta-Llama-3.1-8B-Instruct de Meta, preparada por mlabonne, orientada a generación de texto conversacional sin los filtros de rechazo habituales.

El modelo base emplea una arquitectura LlamaForCausalLM de tipo transformer denso con 8.030.261.312 parámetros (8,03B) y una ventana de contexto máxima de 131.072 tokens, lo que permite conversaciones multi-turno y documentos largos. La cuantización se realiza con llama.cpp mediante K-quants estáticos y una calibración mixta (chat, tool calling, código y razonamiento) con 20.480 tokens de calibración.

Es relevante porque ofrece una distribución lista para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI en hardware de consumo, con tamaños de archivo entre 5,31 GB (Q4_K_M) y 8,54 GB (Q8_0), sin necesidad de convertir pesos desde safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer denso, no MoE) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos; los IQ se publican en repositorio aparte) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (los cuantizados de este repo); el modelo base upstream en safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de un derivado abliterated de Meta-Llama-3.1-8B-Instruct. La arquitectura es un transformer causal denso (LlamaForCausalLM) de 8,03B parámetros; no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni el proceso de alineación (RLHF/DPO) más allá de lo que hereda de Llama 3.1 instruct y de la modificación de abliteration en el modelo intermedio.

La cuantización se ha realizado con llama.cpp mediante conversión a K-quants estáticos. La calibración usa el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", que combina `calibration_datav5.txt` de Bartowski con OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca, con los parámetros `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibración. El chat template de Llama 3 se copia del modelo base (348 caracteres, compatible con `--jinja`). Los valores de muestreo por defecto de `generation_config.json` son `temperature=0.6` y `top_p=0.9`.

## Capacidades

- Generación de texto conversacional multi-turno con format de chat Llama 3 (`<|start_header_id|>`, `<|eot_id|>`).
- Ventana de contexto de 131.072 tokens para entradas documentales extensas y conversaciones largas.
- Soporte de function/tool calling y modo agente heredado de Llama 3.1 Instruct (el token EOS/EOM `<|eom_id|>` permite el flujo de tool calling del formato Llama 3).
- Razonamiento de tipo chain-of-thought mediante el rol `assistant` y formato de chat; no dispone de un modo "thinking" explícito separado.
- Generación de código y matemáticas básicas, con calidad que el autor declara retenida en Q6_K y superiores.
- Comportamiento "uncensored": el proceso de abliteration reduce los rechazos del modelo original, aumentando la permeabilidad ante peticiones sensibles.
- Capacidades multilingües no declaradas en el repositorio; la ficha no documenta idiomas soportados.

## Casos de uso

- Asistente conversacional local sin datos salientes: desplegado en Ollama o llama.cpp en un portátil con 8–12 GB de VRAM, el modelo gestiona conversaciones multi-turno con el template Llama 3 y la ventana de 128K para históricos largos.
- Procesamiento de documentos extensos en local: gracias a los 131.072 tokens de contexto, puede resumir, extraer información y responder preguntas sobre contratos, manuales o informes de decenas de miles de palabras sin truncar la entrada.
- Desarrollo de agentes y tool calling en prototipos: el soporte del formato Llama 3 con `<|eom_id|>` permite integrarlo en frameworks como LangChain o LlamaIndex para llamadas a herramientas y flujos multi-paso.
- Generación de código asistida offline: puede integrarse en editores o pipelines locales para autocompletar y explicar fragmentos de código, sin coste de API, con la advertencia de que la calidad en código es menor que en modelos más grandes.
- Investigación sobre seguridad y alineación: útil para estudios comparativos de abliteration, midiendo la deriva de comportamiento frente a Llama 3.1 Instruct en tareas de rechazo y adherencia a instrucciones.
- Evaluación de cuantizaciones: el repositorio incluye cuatro niveles de cuantización (Q4 a Q8) para comparar pérdidas de calidad frente al modelo en BF16 en pipelines de benchmark propios.
- Despliegue en entornos de baja latencia sin GPU (edge): la versión Q4_K_M de 5,31 GB puede ejecutarse en CPU con llama.cpp para prototipos de chatbots internos.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor del modelo base abliterated (heredados en la model card). No se dispone de benchmarks propios de las cuantizaciones GGUF.

| Benchmark | Puntuación |
|---|---:|
| IFEval (0-shot, strict accuracy) | 73,29 |
| BBH (3-shot, normalized accuracy) | 27,13 |
| MATH Lvl 5 (4-shot, exact match) | 6,42 |
| GPQA (0-shot, acc_norm) | 0,89 |
| MuSR (0-shot, acc_norm) | 3,21 |
| MMLU-Pro (5-shot, accuracy) | 27,81 |

No se han publicado resultados de benchmarks específicos de las versiones GGUF en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima por cuantización (según el repositorio): Q8_0 ~10,4 GB, Q6_K ~8,3 GB, Q5_K_M no indicada explícitamente (archivo truncado), Q4_K_M 5,31 GB de archivo (encaja en GPUs de 8 GB con margen estrecho).
- Recomendación del autor: Q4_K_M como opción equilibrada; Q6_K como recomendada para máxima retención de calidad sin llegar a Q8_0.
- En GPU de consumo: cabe en RTX 3060/4060 de 12 GB (Q6_K y Q8_0 con holgura), RTX 4070 de 12 GB y RTX 4090 de 24 GB (cualquier cuantización, con gran margen y contexto largo). En GPUs de 8 GB puede ejecutarse Q4_K_M o Q5_K_M con offloading parcial.
- En GPU de datacenter: A100, H100 o L40S no son necesarias para este tamaño; si se usan, el cuello de botella es el contexto de 128K (KV cache).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con endpoints (tag `endpoints_compatible`). No hay indicios de soporte oficial en vLLM o TGI para los archivos GGUF (vLLM sí soporta GGUF con limitaciones, pero no está documentado en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF (este) | 8,03B denso | 131.072 | llama3.1 | Cuantizaciones Q4-Q8 estáticas, calibración híbrida, orientación uncensored |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03B denso | 131.072 | Llama 3.1 Community | Referencia alineada (con rechazos), sin cuantizar |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8,03B denso | 131.072 | llama3.1 | Modelo base en safetensors de este repo, sin cuantizar |
| Mistral-7B-Instruct-v0.3 | ~7,2B denso | 32.768 | Apache 2.0 | Alternativa de menor contexto y licencia más permisiva |
| Qwen2.5-7B-Instruct | ~7,6B denso | 131.072 | Apache 2.0 | Alternativa con mejor rendimiento reportado en código y matemáticas |

Los benchmarks disponibles de la versión abliterated (IFEval 73,29, MMLU-Pro 27,81) no son directamente comparables con los de modelos similares sin evaluaciones homogéneas; no se dispone de una comparativa controlada en la información facilitada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos del modelo base, lo que aumenta el riesgo de producir contenido que el modelo original bloquearía; supone un riesgo de cumplimiento en aplicaciones de producción con requisitos de seguridad.
- Riesgo de alucinación inherente a un modelo de 8B; los benchmarks de razonamiento (GPQA 0,89, MuSR 3,21) son bajos y advierten de un razonamiento complejo limitado.
- La licencia `llama3.1` (Llama 3.1 Community License) impone restricciones al uso comercial dependiendo del tamaño de la empresa y de la distribución, y exige mantener la atribución; no es una licencia de código abierto permisiva.
- Idiomas soportados no documentados; el comportamiento multilingüe fuera del inglés no está garantizado.
- El chat template está fijado al formato Llama 3; convertirlo a otro formato puede degradar la calidad.
- La cuantización Q4_K_M, recomendada por tamaño, introduce pérdida de calidad no cuantificada en el repositorio; para aplicaciones sensibles se recomienda Q6_K o Q8_0.
- Los archivos GGUF no son directamente ejecutables en vLLM o TGI sin conversión adicional; el ecosistema de despliegue principal es llama.cpp/Ollama/LM Studio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Modelo upstream: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Variante i1 (iQuants): https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
