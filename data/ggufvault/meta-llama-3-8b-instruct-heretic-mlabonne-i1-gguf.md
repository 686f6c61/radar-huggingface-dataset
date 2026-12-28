# ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-i1-GGUF

## Resumen

Repositorio de cuantizacion GGUF del modelo lenalibon/Meta-Llama-3-8B-Instruct-heretic-mlabonne, una variante "abliterated" (sin mecanismos de rechazo) del Llama 3 8B Instruct de Meta, publicada por el usuario ggufvault. El paquete contiene un unico archivo IQ4_XS generado con llama.cpp mediante calibracion iMatrix sobre un corpus hibrido de chat, herramientas, codigo y razonamiento (bartowski_v6), pensado para ejecucion local en Ollama, llama.cpp y LM Studio.

El modelo subyacente es un transformer causal de 8.030 millones de parametros con ventana de contexto de 8.192 tokens, derivado del Llama 3 8B Instruct original. La modificacion "heretic" reduce drasticamente los rechazos (de 98/100 en el modelo original a 6/100 segun la model card) a cambio de una divergencia KL de 0,0799 frente al modelo base, lo que implica una alteracion medible de la distribucion de respuestas.

Es relevante para desarrolladores que buscan un modelo de 8B sin filtros de contenido con footprint reducido: el archivo IQ4_XS ocupa 4,94 GB y requiere aproximadamente 6 GB de VRAM/RAM, por lo que cabe en GPUs de consumo de 8 GB o mas y permite inferencia local rapida con la plantilla de chat de Llama 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal denso) |
| Parametros totales | 8.030.261.248 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix, ~4,25 bpw); K-quants estaticos standard (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio hermano |
| Idiomas soportados | en (ingles) |
| Licencia | llama3 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de tipo Llama (LlamaForCausalLM) con 8,03B parametros, heredado directamente de meta-llama/Meta-Llama-3-8B-Instruct. La variante "heretic-mlabonne" ha sido modificada mediante tecnicas de "abliteration" para eliminar la direccion de rechazo en el espacio de activaciones, lo que reduce la tasa de negativas del modelo original (98/100 rechazos) a 6/100, con una divergencia KL de 0,0799 respecto al modelo base. No se detalla en la informacion disponible el procedimiento exacto de abliteracion ni los datos de ajuste posteriores.

La cuantizacion se ha realizado con llama.cpp usando iMatrix (calibracion de importancia de tensores) sobre el corpus bartowski_v6 de GGUFVault, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Los tensores de salida y de embedding se mantienen en Q8_0 para proteger la precision, y la plantilla de chat de Llama 3 (389 caracteres) queda embebida en el GGUF lista para `--jinja`.

## Capacidades

- Generacion de texto conversacional multi-turno con la plantilla de chat de Llama 3 (`<|begin_of_text|>`, `<|start_header_id|>`, `<|eot_id|>`).
- Razonamiento y matematicas basicas favorecidas por la Inclusion de GSM8K en el corpus de calibracion.
- Generacion de codigo Python (el corpus incluye python_code_instructions_18k_alpaca).
- Uso de herramientas y function calling segun la calibracion hibrida Chat + Tool + Code + CoT (no se detalla soporte nativo verificado en el modelo base).
- Modo conversacional sin filtros de rechazo ("uncensored"/"abliterated"), orientado a casos donde el modelo original se niega.
- Solo ingles declarado; el comportamiento multilingue no esta garantizado.

## Casos de uso

- Asistencia conversacional local sin filtros: el modelo responde sin las negativas del Llama 3 Instruct original (6/100 rechazos frente a 98/100), adecuado para prototipos de personajes o role-play y pruebas de robustez anti-rechazo.
- Generacion de codigo en local: el corpus de calibracion incluye instrucciones de codigo Python y el modelo cabe en una GPU de 8 GB, por lo que puede usarse como autocompletado o generador de scripts en entornos sin conexion.
- Razonamiento matematico basico en pipelines de desarrollo: la Inclusion de GSM8K en la calibracion mantiene capacidades aritmeticas que se pueden evaluar con prompts de cadena de pensamiento.
- Evaluacion de seguridad y red-teaming: sirve como modelo de referencia para medir el efecto de la abliteration comparando rechazos y fidelidad frente al Llama 3 8B Instruct original.
- Despliegue en Ollama/LM Studio/llama.cpp para demos locales: el unico archivo IQ4_XS (4,94 GB) se carga con la plantilla Jinja embebida y permite API compatible con OpenAI si se expone via `llama serve`.
- Clasificacion y resumen de textos en ingles con ventana de 8.192 tokens: suficiente para documentos cortos y conversaciones largas dentro de ese limite.
- Fine-tuning ligero posterior (LoRA) sobre el GGUF convertido a pesos PyTorch, si se requiere especializar el modelo en un dominio concreto.

## Benchmarks y rendimiento

Datos publicados en la model card (copiados del modelo base pre-cuantizacion, no medidos sobre el GGUF):

| Metrica | Este modelo | Modelo original (meta-llama/Meta-Llama-3-8B-Instruct) |
|---|---|---|
| Divergencia KL | 0,0799 | 0 (por definicion) |
| Rechazos | 6/100 | 98/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada para inferencia: ~6,0 GB con el archivo IQ4_XS (4,94 GB en disco).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti/3070, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU de consumo a partir de 8 GB; con 6 GB estrictos puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama serve -hf ...`), Ollama, LM Studio, Jan, Open WebUI.
- Plantilla de chat Llama 3 embebida (389 caracteres, lista para `--jinja`); tokens EOS `<|eot_id|>` y `<|eom_id|>`.
- Defaults de generacion del modelo base: `temperature=0,6`, `top_p=0,9`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-i1-GGUF | 8,03B | 8.192 | GGUF IQ4_XS | llama3 | Variante abliterated, 6/100 rechazos, KL 0,0799 |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03B | 8.192 | safetensors / GGUF | llama3 | Modelo oficial, 98/100 rechazos, KL 0 por definicion |
| ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-GGUF | 8,03B | 8.192 | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | llama3 | Misma base, cuantizaciones estaticas standard |

## Limitaciones y advertencias

- La abliteration elimina parte de los filtros de seguridad: alta probabilidad de generar contenido sensible, ofensivo o potencialmente danino; no apto para productos orientados al publico sin capas adicionales.
- Divergencia KL de 0,0799 frente al modelo base implica degradacion medible de la calidad y coherencia en comparacion con el Llama 3 8B Instruct original.
- Licencia `llama3` (Llama 3 Community License): incluye restricciones de uso (politica de uso aceptable) y requisitos de atribucion; revisar antes de uso comercial y tener en cuenta el umbral de 700 millones de usuarios activos mensuales.
- Solo ingles declarado; el rendimiento en castellano no esta verificado y no aparece en la documentacion.
- Ventana de contexto limitada a 8.192 tokens: no adecuado para documentos largos sin tecnicas de troceado o RAG.
- Riesgo de alucinacion y de respuestas falsas mas pronunciado en dominios donde el modelo base ya fallaba; la cuantizacion IQ4_XS introduce ademas error numerico adicional.
- La cuantizacion IQ4_XS es no lineal: puede presentar mayor degradacion que Q4_K_M en tareas sensibles, aunque el autor la recomienda como equilibrio calidad/tamano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia comunitaria de validacion.
- La model card esta truncada en la seccion "How to Run"; verificar los comandos completos directamente en la pagina del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-i1-GGUF
- Modelo base (lenalibon): https://huggingface.co/lenalibon/Meta-Llama-3-8B-Instruct-heretic-mlabonne
- Repositorio hermano con K-quants standard: https://huggingface.co/ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-GGUF
- Modelo original de Meta: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Archivo IQ4_XS: https://huggingface.co/ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-i1-GGUF/resolve/main/Meta-Llama-3-8B-Instruct-heretic-mlabonne.i1-IQ4_XS.gguf
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
