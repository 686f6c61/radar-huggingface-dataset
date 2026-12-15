# ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF

## Resumen

NeuralDaredevil-8B-abliterated-i1-GGUF es la version cuantizada en formato GGUF del modelo mlabonne/NeuralDaredevil-8B-abliterated, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 8.030 millones de parametros basado en la arquitectura LlamaForCausalLM, derivado a su vez de la linea Daredevil-8B-abliterated. El modelo original ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y afinado con DPO sobre el dataset mlabonne/orpo-dpo-mix-40k.

Esta publicacion concreta no es un modelo nuevo, sino una cuantizacion con el esquema i1 (iMatrix) de ggufvault, que aplica cuantizacion no lineal IQ4_NL e IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0. El objetivo es facilitar el despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI con un consumo de memoria reducido (entre 4,89 y 5,10 GB de archivo).

Su relevancia actual reside en que permite ejecutar un modelo conversacional de 8B con ventana de contexto de 8.192 tokens en GPUs de consumo, manteniendo un equilibrio razonable entre calidad y tamano gracias a la cuantizacion con matrices de importancia (imatrix).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.248 (8,03B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw); esquema i1 con proteccion de tensores en Q8_0 |
| Idiomas soportados | No disponible (el modelo base esta orientado a ingles y conversacion general) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo LlamaForCausalLM con 8.030 millones de parametros. El modelo base, mlabonne/NeuralDaredevil-8B-abliterated, procede de mlabonne/Daredevil-8B-abliterated y fue afinado mediante DPO sobre el dataset mlabonne/orpo-dpo-mix-40k, una mezcla de datos ORPO y DPO orientada a mejorar el comportamiento conversacional y la alineacion.

La innovacion tecnica de esta publicacion concreta es la cuantizacion i1-GGUF de ggufvault, que emplea matrices de importancia (imatrix) generadas con el corpus de referencia bartowski_v6 y un perfil de proteccion de tensores denominado sota_protect. Los tensores de salida y embeddings se mantienen en Q8_0, mientras que el resto se cuantiza con esquemas no lineales IQ4_NL o IQ4_XS. Segun la model card, IQ4_NL supera a Q4_K_S con un tamano similar. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion detallada del dataset mas alla de la referencia a orpo-dpo-mix-40k.

## Capacidades

- Generacion de texto conversacional multi-turno en formato de chat Llama 3.
- Razonamiento general y respuesta a instrucciones, mejorada mediante el afinado con DPO del modelo base.
- Comportamiento "abliterated": el modelo original ha eliminado parcialmente las direcciones de rechazo, lo que reduce las negativas ante peticiones que otros modelos alineados rechazarian.
- Soporte de tool calling / function calling a traves de llama-server con la opcion --jinja, que habilita el procesamiento nativo de plantillas de herramientas.
- Capacidades multilingues: no disponibles de forma declarada; el modelo base esta orientado principalmente al ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con 8.192 tokens de contexto, adecuado para uso personal o prototipado en escritorio con Ollama o LM Studio.
- Generacion de codigo en entornos con restricciones de privacidad: al ejecutarse completamente en local con llama.cpp, permite autocompletado y explicacion de codigo sin enviar datos a servicios externos.
- Chatbots de atencion al cliente en fase de pruebas: su contexto de 8K permite mantener el historial de una conversacion moderada, aunque no esta pensado para produccion a gran escala.
- Investigacion sobre seguridad y alineacion: al tratarse de una variante abliterated, es util para estudiar el efecto de la eliminacion de direcciones de rechazo en el comportamiento del modelo.
- Generacion de texto creativo sin filtros excesivos: el proceso de abliteration reduce los rechazos, lo que puede interesar en tareas de escritura creativa o roleplay.
- Integracion en pipelines de agentes locales: mediante llama-server con --jinja y una API compatible con OpenAI, puede conectarse a Open WebUI o frameworks de agentes que soporten tool calling.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece IQ4_NL e IQ4_XS, lo que permite medir el impacto de distintos esquemas de cuantizacion en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: IQ4_XS requiere aproximadamente 6,0 GB minimos; IQ4_NL requiere aproximadamente 6,2 GB minimos, segun la model card.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM permite offload completo (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100). Con -ngl 99 se descarga todo el modelo a GPU.
- Cabe en GPU de consumo: si, en GPUs con 6-8 GB de VRAM o mas; en GPUs con menos memoria puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralDaredevil-8B-abliterated-i1-GGUF (este) | 8,03B | 8.192 | IQ4_NL, IQ4_XS | llama3 | Hugging Face (ggufvault) |
| NeuralDaredevil-8B-abliterated-GGUF | 8,03B | 8.192 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | llama3 | Hugging Face (ggufvault) |
| mlabonne/NeuralDaredevil-8B-abliterated | 8,03B | 8.192 | Pesos completos (safetensors) | llama3 | Hugging Face (mlabonne) |

La diferencia principal frente a las otras dos variantes es el esquema de cuantizacion: i1 (imatrix, IQ4_NL/IQ4_XS) frente a K-quants estandar o pesos completos. No se dispone de datos de benchmarks comparativos entre ellas.

## Limitaciones y advertencias

- El proceso de abliteration reduce los mecanismos de rechazo del modelo, lo que puede aumentar la probabilidad de generar contenido inapropiado o sensible; debe evaluarse antes de cualquier uso en produccion.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Ventana de contexto limitada a 8.192 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Idiomas soportados no declarados; el modelo base esta orientado al ingles, por lo que el rendimiento en castellano puede ser inferior.
- La licencia llama3 (Llama 3 Community License) impone restricciones de uso comercial y requiere cumplir sus terminos, incluida la atribucion y las politicas de uso aceptable.
- Al ser una cuantizacion de 4 bits, existe una perdida de precision frente a los pesos completos; la magnitud de esa perdida no esta cuantificada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del resultado de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- Linea upstream: https://huggingface.co/mlabonne/Daredevil-8B-abliterated
- Variante con K-quants estandar: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de afinado: mlabonne/orpo-dpo-mix-40k (referenciado en la model card)
