# ggufvault/qwen-1.5b-abliterated-i1-GGUF

## Resumen

`ggufvault/qwen-1.5b-abliterated-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) generadas por ggufvault a partir de `ai-anytime/qwen-1.5b-abliterated`, una variante "abliterated" (sin rechazo) de Qwen2.5-1.5B-Instruct. El modelo base pertenece a la familia Qwen2, tiene 1.543.714.304 parámetros (~1,54B) y una ventana de contexto máxima de 32.768 tokens.

Su interés radica en dos ejes: por un lado, ofrece pesos GGUF compactos y listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI en hardware muy modesto; por otro, el proceso de "abliteration" (ablación direccional) elimina la dirección de rechazo del modelo, lo que lo convierte en una herramienta de investigación en interpretabilidad mecanicista y seguridad, no en un modelo de propósito general para producción sin supervisión.

La licencia es Apache 2.0 y el repositorio ocupa 2,8 GB. La model card reporta métricas del modelo base: tasa de rechazo 0,0 frente a una línea base de 1,0 y ASR de 0,487.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (~1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix, con proteccion de tensores de salida/embedding en Q8_0); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); libreria declarada: transformers |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen2ForCausalLM`, un transformer decoder-only de la familia Qwen2 con 1,54B de parámetros y ventana de 32.768 tokens. Sobre `Qwen/Qwen2.5-1.5B-Instruct` se aplicó abliteration (ablación direccional), una técnica de interpretabilidad mecanicista que identifica y resta la dirección del espacio de activaciones asociada al comportamiento de rechazo, de modo que el modelo deja de negarse a responder. Este repositorio no reentrena el modelo: solo cuantiza el resultado con llama.cpp.

Las cuantizaciones se generaron con el perfil iMatrix `sota_protect` sobre el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, tool/function calling, razonamiento matemático con cadena de pensamiento y código. La plantilla de chat embebida en el GGUF es ChatML, copiada de `ai-anytime/qwen-1.5b-abliterated`, compatible con `--jinja`. Los valores por defecto de muestreo del `generation_config.json` son temperature 0.7, top_p 0.8, top_k 20 y repetition_penalty 1.1. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si el post-entrenamiento incluyó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato ChatML, con plantilla de chat embebida y soporte de `--jinja`.
- Tool calling / function calling según la plantilla de la model card: las llamadas se emiten como objetos JSON dentro de etiquetas XML `tool_call`, con un valor `name` y un objeto `arguments`.
- Razonamiento de cadena de pensamiento (CoT), presente en el corpus de calibración mediante GSM8K.
- Generación de código, con señales de entrenamiento/calibración en instrucciones de código Python.
- Capacidad multilingüe: no disponible (los idiomas no se declaran en el repositorio).
- Modo "uncensored" por abliteration: tasa de rechazo reportada de 0,0 en el modelo base.
- Sin capacidades de visión ni audio documentadas en la información disponible.

## Casos de uso

- Investigación en seguridad y alineación: el modelo sirve como sujeto de pruebas para medir cómo cambia la tasa de rechazo tras la ablación direccional (refusal_rate 0,0 frente a una línea base de 1,0) y para estudiar mecanismos de negativa en un modelo pequeño y barato de ejecutar.
- Interpretabilidad mecanicista: su tamaño (1,54B) y su contexto de 32K permiten experimentos de dirección de activaciones y edición de pesos sobre un único modelo en una GPU de consumo, sin coste de clúster.
- Evaluación de robustez de filtros de seguridad: se puede usar para generar respuestas que un modelo alineado rechazaría y verificar si las capas de moderación externas funcionan; el ASR de 0,487 reportado lo convierte en una referencia cuantitativa para degradar judicialmente filtros.
- Despliegue local en escritorio con Ollama, LM Studio o llama.cpp en cuantización IQ4_NL o IQ4_XS: cabe en GPU de 4 a 6 GB o incluso en CPU con cuantizaciones IQ3_M, útil para prototipos de chat y pruebas offline sin conexión.
- Asistente conversacional de nicho con estilo controlado: ajustando el prompt de sistema y los parámetros de muestreo (temperature 0.7, top_p 0.8, top_k 20, repetition_penalty 1.1) transcritos del `generation_config.json`, se obtiene una base conversacional para dominios internos donde se quiere evitar la fricción de rechazos.
- Generación de código auxiliar y completado en pipelines de desarrollo: la mezcla de calibración incluye instrucciones de Python y math CoT, y el modelo puede invocarse mediante la API de llama.cpp o un servidor compatible con endpoints.

## Benchmarks y rendimiento

Datos publicados en la model card (copiados del modelo base `ai-anytime/qwen-1.5b-abliterated`, previos a la cuantización):

| Metrica | Valor |
|---|---|
| asr | 0,487 |
| refusal_rate | 0,0 |
| baseline_refusal | 1,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo cuantizado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB con IQ3_M, aproximadamente 1,2–1,5 GB con IQ4_XS e IQ4_NL, más la sobrecarga de contexto (el contexto completo de 32K puede añadir varios cientos de MB).
- GPU recomendadas: cualquier GPU con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) para contexto largo; A100 y H100 no son necesarias para un modelo de 1,54B.
- Cabe en GPU de consumo, también en tarjetas de 4 GB con IQ3_M o contexto reducido, y es viable en CPU (avx2) con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de OpenAI; la etiqueta del repositorio es `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles; al tratarse de cuantizaciones de 1,54B se esperan decenas de tokens por segundo en GPU de consumo, pero no hay cifras publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| ggufvault/qwen-1.5b-abliterated-i1-GGUF | 1,54B | 32K | apache-2.0 | GGUF (IQ3_M, IQ4_XS, IQ4_NL) | Abliterated (refusal_rate 0,0, asr 0,487) |
| ggufvault/qwen-1.5b-abliterated-GGUF | 1,54B | 32K | apache-2.0 | GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) | Mismo modelo base, cuantización estática K-quant |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32K | apache-2.0 | safetensors y GGUF de terceros | Modelo alineado original; rechaza peticiones dañinas |
| ai-anytime/qwen-1.5b-abliterated | 1,54B | 32K | apache-2.0 | safetensors | Peso base sin cuantizar del que derivan ambos GGUF |

## Limitaciones y advertencias

- Riesgo de contenido dañino: la abliteration elimina la tasa de rechazo (0,0) y el ASR reportado es de 0,487; el modelo puede aceptar y producir peticiones que un modelo alineado rechazaría, por lo que no debe exponerse sin moderación externa.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos del modelo original, sin cuantificar.
- Riesgo de alucinación: un modelo de 1,54B tiene capacidad limitada y tiende a inventar datos; no hay evidencia en la información disponible sobre su fiabilidad factual.
- Limitaciones de contexto e idioma: la ventana es de 32.768 tokens, pero el rendimiento en contextos largos no está verificado en la información disponible; los idiomas soportados no están declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está diseñado para producción sin filtros externos de seguridad; la responsabilidad de uso recae en el despliegue.
- Caveat de cuantización: el repositorio es la edición iMatrix (IQ*), con protección de tensores Q8_0; si se requiere máxima fidelidad conviene usar Q6_K o Q8_0 del repositorio hermano. Los ficheros de cuantización baja pueden degradar significativamente capacidades de razonamiento y de tool calling.
- Entorno recomendado: llama.cpp / Ollama / LM Studio; la librería declarada en el Hub es `transformers` y el pipeline es `text-generation`, pero el formato GGUF no se carga directamente con `transformers`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/qwen-1.5b-abliterated-i1-GGUF
- Repositorio hermano (K-quants): https://huggingface.co/ggufvault/qwen-1.5b-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/ai-anytime/qwen-1.5b-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Organización: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca`
- Assets de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
