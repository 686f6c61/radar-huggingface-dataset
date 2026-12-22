# ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF

## Resumen

NeuralDaredevil-8B-abliterated-i1-GGUF es un repositorio de cuantizaciones GGUF en formato iMatrix (i1) del modelo mlabonne/NeuralDaredevil-8B-abliterated, publicado por el usuario ggufvault. Se trata de un derivado cuantizado de un Llama 3 de 8.030 millones de parámetros sometido a un proceso de abliteration (eliminación de direcciones de rechazo) y afinado con DPO sobre el dataset mlabonne/orpo-dpo-mix-40k. El modelo base pertenece a la estirpe Daredevil-8B-abliterated de mlabonne.

El repositorio no contiene pesos completos en safetensors, sino únicamente ficheros GGUF cuantizados con el método iMatrix no lineal en dos variantes: IQ4_NL (5,10 GB, ~4,50 bits por peso) e IQ4_XS (4,89 GB, ~4,25 bits por peso), ambas con protección de tensores de salida y embeddings en Q8_0. El objetivo es facilitar el despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI con requisitos de memoria reducidos (aproximadamente 6 GB de VRAM/RAM mínimos).

Su relevancia actual radica en que ofrece una alternativa de 8B con ventana de contexto de 8.192 tokens, plantilla de chat Llama 3 y un perfil de cuantización calibrado con un corpus híbrido (chat, tool calling, código y chain-of-thought), lo que lo hace apto para entornos con GPU de consumo. La licencia es llama3, con las restricciones que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.248 (8,03B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw); proteccion Q8_0 en tensores de salida y embeddings |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | llama3 |
| Formato de pesos | GGUF (unicamente; no se distribuyen safetensors en este repo) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Llama 3 con 8.030 millones de parámetros y una ventana de contexto máxima de 8.192 tokens. El linaje es mlabonne/NeuralDaredevil-8B-abliterated, derivado a su vez de mlabonne/Daredevil-8B-abliterated. Sobre el modelo base se aplicó abliteration, una técnica que identifica y elimina la dirección de activación asociada al rechazo para reducir las negativas del modelo, y posteriormente un ajuste con DPO sobre el dataset mlabonne/orpo-dpo-mix-40k (40.000 ejemplos de mezcla ORPO/DPO). No se dispone de datos sobre el número total de tokens de preentrenamiento ni sobre la composición del corpus original.

La innovación técnica de este repositorio concreto es el método de cuantización iMatrix (i1) con calibración estratificada. El corpus de calibración es bartowski_v6, una mezcla híbrida de chat multi-turno, tool calling, razonamiento matemático (openai/gsm8k), código (iamtarun/python_code_instructions_18k_alpaca) y datos conversacionales (teknium/OpenHermes-2.5), además de Bartowski calibration_datav5.txt. La calibración se ejecutó con --chunks 40 y --chunk 512, es decir, aproximadamente 20.480 tokens de calibración. El perfil de protección de tensores es sota_protect con corpus de referencia bartowski_v6, y se aplica Q8_0 a los tensores de salida y embeddings para preservar la fidelidad en las capas más sensibles.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Llama 3 (etiquetas de rol start_header_id/end_header_id y tokens de parada eot_id y eom_id).
- Razonamiento y matemáticas básicas, respaldado por el ajuste DPO y la inclusión de GSM8K en el corpus de calibración.
- Generación de código, con ejemplos de instrucciones de Python en el corpus de calibración.
- Soporte de tool calling / function calling, presente en la composición del corpus de calibración (aunque la model card no detalla el formato exacto esperado).
- Conversación multi-turno con contexto de hasta 8.192 tokens.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones que el modelo base sin abliteration.
- Compatibilidad con --jinja en llama.cpp para aplicar la plantilla de chat embebida en el GGUF.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (thinking).

## Casos de uso

- Asistente conversacional local en estación de trabajo: el modelo cabe en GPUs de consumo con cuantización IQ4_XS (~6 GB de VRAM) y ofrece 8.192 tokens de contexto, suficiente para conversaciones multi-turno con historial moderado.
- Generación de código en editor integrado (LM Studio, Jan, Continue): la inclusión de instrucciones de Python en la calibración y el soporte de plantilla Llama 3 permiten usarlo como autocompletado y chat de código en local sin depender de la nube.
- Prototipado de agentes con tool calling: el corpus de calibración incluye function calling, por lo que el modelo puede integrarse en bucles de agente sencillos con llamadas a herramientas definidas por el desarrollador.
- Evaluación de modelos abliterated en investigación: útil para estudiar el efecto de la abliteration sobre tasas de rechazo, sesgos y calidad en benchmarks estándar (MMLU, HellaSwag, GSM8K) sin necesidad de infraestructura de GPU de datacenter.
- Chat de soporte interno con datos sensibles: al ejecutarse íntegramente en local mediante llama.cpp u Ollama, evita enviar conversaciones a APIs externas, lo que encaja en entornos con requisitos de privacidad.
- Educación y experimentación con cuantización: el repositorio sirve como caso práctico de comparación entre IQ4_NL e IQ4_XS con calibración iMatrix, útil para quien quiera medir el impacto de la cuantización en calidad y velocidad.
- Despliegue en dispositivos con VRAM limitada (portátiles con RTX 3060/4060 de 8 GB): la variante IQ4_XS de 4,89 GB deja margen para el contexto KV y el runtime.

## Benchmarks y rendimiento

Los únicos datos disponibles son los benchmarks reportados por el modelo base upstream (mlabonne/NeuralDaredevil-8B-abliterated), copiados en la model card. No se han publicado resultados específicos de las cuantizaciones IQ4_NL e IQ4_XS de este repositorio.

| Benchmark | Puntuacion (modelo base) |
|---|---|
| AI2 Reasoning Challenge (25-shot, accuracy normalizada) | 69,28 |
| HellaSwag (10-shot, accuracy normalizada) | 85,05 |
| MMLU (5-shot, accuracy) | 69,1 |
| TruthfulQA (0-shot, mc2) | 60 |
| Winogrande (5-shot, accuracy) | 78,69 |
| GSM8K (5-shot, accuracy) | 71,8 |

## Requisitos de hardware

- VRAM/RAM mínima estimada: ~6,0 GB para IQ4_XS (4,89 GB de pesos) y ~6,2 GB para IQ4_NL (5,10 GB de pesos), según la propia model card. Hay que sumar el espacio del KV cache para el contexto (hasta 8.192 tokens).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM, como RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070 o superiores. En GPUs de datacenter (A100, H100) funciona sin problema, aunque el modelo está claramente orientado a consumo.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con la cuantización IQ4_XS; en tarjetas de 6 GB el margen es muy ajustado y puede requerir reducir el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card. Compatible con --jinja para la plantilla de chat. No se menciona soporte de vLLM ni TGI para estos ficheros GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF (este) | 8,03B | 8.192 | llama3 | GGUF IQ4_NL / IQ4_XS | Cuantización iMatrix con calibración híbrida |
| ggufvault/NeuralDaredevil-8B-abliterated-GGUF | 8,03B | 8.192 | llama3 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Mismo modelo base, cuantizaciones K-quants estáticas; referenciado en la model card |
| mlabonne/NeuralDaredevil-8B-abliterated | 8,03B | 8.192 | llama3 | Safetensors (modelo base) | Modelo original sin cuantizar; benchmarks reportados en la tabla anterior |

No se dispone de datos de benchmarks de las alternativas cuantizadas para comparar calidad efectiva tras la cuantización.

## Limitaciones y advertencias

- Al ser un modelo abliterated, se ha eliminado la dirección de rechazo, lo que reduce las negativas del modelo pero puede aumentar la probabilidad de generar contenido inapropiado o dañino; no se recomienda su uso en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación estándar en modelos de 8B; los benchmarks de TruthfulQA (60 en mc2) indican margen de mejora en veracidad.
- Ventana de contexto limitada a 8.192 tokens; no es adecuado para tareas que requieran contextos muy largos (documentos extensos, repositorios completos).
- La model card no declara la lista de idiomas soportados; el entrenamiento y la plantilla están orientados al inglés y no hay garantía de calidad en castellano.
- Licencia llama3: existen restricciones de uso comercial y requisitos de atribución que deben revisarse antes de desplegar en producción.
- Este repositorio solo distribuye GGUF cuantizado; no incluye safetensors ni pesos completos, por lo que no sirve para fine-tuning directo.
- No se han publicado mediciones de degradación de calidad específicas para IQ4_NL e IQ4_XS en este repositorio; las cifras de benchmarks corresponden al modelo base sin cuantizar.
- El perfil de cuantización está calibrado con un corpus mayoritariamente en inglés, por lo que el comportamiento en otros idiomas tras la cuantización no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- Linaje upstream: https://huggingface.co/mlabonne/Daredevil-8B-abliterated
- Repositorio de cuantizaciones K-quants estáticas: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/mlabonne/orpo-dpo-mix-40k
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS recomendado: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF/resolve/main/NeuralDaredevil-8B-abliterated.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF/resolve/main/NeuralDaredevil-8B-abliterated.i1-IQ4_NL.gguf
