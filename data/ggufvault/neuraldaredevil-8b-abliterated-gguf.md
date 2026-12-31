# ggufvault/NeuralDaredevil-8B-abliterated-GGUF

## Resumen

NeuralDaredevil-8B-abliterated-GGUF es la versión cuantizada en formato GGUF del modelo mlabonne/NeuralDaredevil-8B-abliterated, publicada por el usuario ggufvault. Se trata de un modelo de 8.030 millones de parámetros con arquitectura LlamaForCausalLM, derivado de la línea Daredevil-8B-abliterated de mlabonne y afinado con DPO/ORPO sobre el dataset mlabonne/orpo-dpo-mix-40k. El término "abliterated" indica que se ha aplicado una técnica de abliteración para eliminar direcciones de rechazo en el espacio de activaciones, reduciendo las negativas del modelo a peticiones sensibles.

El repositorio ofrece cuantizaciones estáticas K-Quant generadas con llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El contexto máximo es de 8.192 tokens y la licencia es llama3. Es relevante porque permite ejecutar un modelo conversacional afinado con DPO en hardware de consumo, con un equilibrio razonable entre calidad y huella de memoria (Q4_K_M ocupa 5,31 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.248 (8,03B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | llama3 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM, un transformer decoder-only denso de 8,03B parámetros con plantilla de chat de Llama 3 y tokens de parada `<|eot_id|>` y `<|eom_id|>`. El modelo base mlabonne/NeuralDaredevil-8B-abliterated se entrenó con DPO/ORPO sobre el dataset mlabonne/orpo-dpo-mix-40k, partiendo de la línea Daredevil-8B-abliterated. La abliteración elimina direcciones de activación asociadas al rechazo, lo que reduce las negativas del modelo ante peticiones sensibles.

Las cuantizaciones de este repositorio se generaron con llama.cpp mediante K-Quant estáticas. La calibración usó el corpus GGUFVault v6 Hybrid (chat, tool calling, código y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). Los valores de muestreo por defecto del `generation_config.json` son temperature=0,6 y top_p=0,9.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Llama 3.
- Razonamiento y matemáticas (el modelo base reporta 71,8 en GSM8k 5-shot).
- Generación de código, reforzada por la inclusión de instrucciones de código Python en la calibración.
- Tool calling y function calling, según la composición del corpus de calibración.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (chain-of-thought) en el corpus de calibración, aunque no se documenta un modo "thinking" dedicado.
- Alineación DPO/ORPO y abliteración para reducir rechazos ante peticiones sensibles.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener conversaciones multi-turno con hasta 8.192 tokens de contexto, ejecutándose en Ollama o LM Studio en un equipo de consumo con la cuantización Q4_K_M (5,31 GB).
- Generación de código en local: integrable en flujos de trabajo de desarrollo mediante llama.cpp o LM Studio para autocompletado y explicación de código, con la ventaja de no requerir conexión a servicios en la nube.
- Resolución de problemas matemáticos: adecuado para tareas de razonamiento aritmético y problemas de palabras, dado el rendimiento reportado en GSM8k (71,8) del modelo base.
- Prototipado de agentes con tool calling: la calibración incluye function calling, por lo que puede usarse en pipelines de agentes que invocan herramientas locales.
- Experimentación con modelos sin filtros de rechazo: útil para investigación sobre alineación, seguridad y comportamiento de modelos abliterados en entornos controlados.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q5_K_M y Q4_K_M permiten ejecutar el modelo en GPUs de consumo de 8-12 GB de VRAM.
- Chatbot de dominio específico con ajuste posterior: al ser un modelo de 8B con licencia llama3, sirve como base para fine-tuning ligero (LoRA) en tareas concretas.

## Benchmarks y rendimiento

Resultados reportados por el modelo base mlabonne/NeuralDaredevil-8B-abliterated (copiados en la model card):

| Benchmark | Puntuación |
|---|---:|
| AI2 Reasoning Challenge (25-shot, accuracy normalizada) | 69,28 |
| HellaSwag (10-shot, accuracy normalizada) | 85,05 |
| MMLU (5-shot, accuracy) | 69,1 |
| TruthfulQA (0-shot, mc2) | 60 |
| Winogrande (5-shot, accuracy) | 78,69 |
| GSM8k (5-shot, accuracy) | 71,8 |

No se han publicado resultados de benchmarks específicos para las cuantizaciones GGUF de este repositorio en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada según cuantización: Q8_0 ~10,4 GB; Q6_K ~8,3 GB; Q5_K_M ~6,7 GB (tamaño de fichero 6,0 GB); Q4_K_M ~5,31 GB (tamaño de fichero 5,31 GB).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con comodidad; RTX 3090/4080 (16-24 GB) para Q6_K y Q5_K_M; RTX 4070/3080 (10-12 GB) para Q4_K_M.
- Cabe en GPU de consumo: sí, desde GPUs de 8 GB para Q4_K_M (con margen ajustado) hasta 12 GB para Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con endpoints transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeuralDaredevil-8B-abliterated-GGUF (este) | 8,03B | 8.192 | llama3 | GGUF | Cuantizaciones K-Quant estáticas; base DPO/ORPO abliterada |
| mlabonne/NeuralDaredevil-8B-abliterated | 8,03B | 8.192 | llama3 | safetensors | Modelo base sin cuantizar; mismo rendimiento de referencia |
| ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF | 8,03B | 8.192 | llama3 | GGUF (iQuant) | Variante con iQuants ponderadas (IQ4_NL, IQ4_XS, IQ3_M) |
| Llama 3 8B Instruct | 8,03B | 8.192 | llama3 | safetensors/GGUF | Modelo oficial de Meta; sin abliteración ni DPO adicional |

## Limitaciones y advertencias

- La abliteración elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible o inapropiado; requiere filtros adicionales en producción.
- Riesgo de alucinación inherente a modelos de 8B; no debe usarse como fuente de verdad sin verificación.
- Contexto limitado a 8.192 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Idiomas soportados no documentados; el rendimiento multilingüe no está garantizado.
- Licencia llama3: restricciones de uso comercial y obligaciones de atribución según los términos de la licencia de Meta; revisar antes de desplegar en producción.
- Las cuantizaciones K-Quant introducen pérdida de precisión respecto al modelo base, más acusada en Q4_K_M.
- No se han publicado benchmarks de las cuantizaciones específicas de este repositorio.
- El modelo tiene 0 likes y 1.806 descargas en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF
- Modelo base: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- Línea upstream: https://huggingface.co/mlabonne/Daredevil-8B-abliterated
- Variante iQuant: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/orpo-dpo-mix-40k
