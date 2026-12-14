# ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF es una cuantizacion en formato GGUF del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un fine-tuning sin censura de Llama 3.1 8B Instruct. El repositorio lo publica el usuario ggufvault y emplea cuantizacion no lineal IQ4_NL generada con llama.cpp e iMatrix, con proteccion de tensores de salida y embeddings en Q8_0. El resultado es un unico archivo de 5,10 GB pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo conserva la arquitectura LlamaForCausalLM de 8.030.261.312 parametros y la ventana de contexto de 131.072 tokens del Llama 3.1 original. Al estar cuantizado a aproximadamente 4,50 bits por peso, reduce el requisito de memoria a unos 6,2 GB de VRAM o RAM, lo que permite ejecutarlo en GPU de consumo como una RTX 3060 de 12 GB o una RTX 4070, manteniendo un equilibrio entre precision y velocidad superior a Q4_K_S segun la model card.

Es relevante porque combina tres factores practicos: un modelo base de 8B con contexto largo, un ajuste orientado a eliminar rechazos de contenido y un formato GGUF listo para inferencia local sin necesidad de GPU de datacenter. La licencia llama3.1 impone obligaciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL (iMatrix, ~4,50 bpw), con tensores de salida y embeddings protegidos en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (un unico archivo de 5,10 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un Llama 3.1 8B Instruct con arquitectura transformer decoder-only estandar, 8.030.261.312 parametros y ventana de contexto de 131.072 tokens. Sobre esa base, Orenguteng aplico un fine-tuning orientado a eliminar la censura y los rechazos de contenido (modelo "uncensored"), del que no se dispone de detalles sobre el dataset, el numero de tokens de entrenamiento ni si se empleo RLHF o DPO.

La cuantizacion la realiza ggufvault con llama.cpp usando el metodo iMatrix (perfil de proteccion de tensores `sota_protect` con corpus de referencia `bartowski_v6`). El resultado es un archivo IQ4_NL de 4,50 bits por peso que, segun la model card, supera a Q4_K_S en precision con un tamano similar. Los tensores de salida y de embedding se mantienen en Q8_0 para preservar la calidad. La model card indica que las cuantizaciones K estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan disponibles en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en formato de chat Llama 3 (etiquetas de cabecera `start_header_id` y `eot_id`).
- Razonamiento y generacion de codigo heredados de Llama 3.1 8B Instruct.
- Soporte de tool calling / function calling mediante el formato de prompt documentado (entorno `ipython` y respuesta JSON con `eom_id`); requiere `--jinja` en llama-server para el modo nativo.
- Capacidad de conversacion multi-turno con contexto de hasta 131.072 tokens.
- Ajuste "uncensored": reduce los rechazos ante peticiones que el modelo base filtraria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin soporte de vision ni audio (modelo solo de texto).

## Casos de uso

- Escritura creativa sin restricciones: el ajuste uncensored permite generar narrativa, dialogos o guiones sobre temas que el Llama 3.1 Instruct original rechazaria, con un contexto de 128K para tramas largas.
- Asistente local de desarrollo: integrado via llama-server con `--jinja`, puede gestionar tool calling para consultar APIs o ejecutar funciones en un entorno de desarrollo sin enviar datos a la nube.
- Analisis de documentos extensos: la ventana de 131.072 tokens permite resumir o extraer informacion de manuales, contratos o codebases completos en una sola pasada.
- Chatbot de atencion al cliente en local: el archivo de 5,10 GB cabe en una RTX 3060 de 12 GB, lo que permite desplegar conversaciones multi-turno con contexto largo en infraestructura propia.
- Generacion de codigo en pipelines: el soporte de function calling y el formato de prompt Llama 3 permiten integrarlo en herramientas de CI/CD o editores mediante la API compatible con OpenAI de llama-server.
- Experimentacion en investigacion: al ser un GGUF cuantizado con iMatrix, sirve para evaluar el impacto de la cuantizacion IQ4_NL frente a K-quants en tareas de generacion y razonamiento.
- Prototipado rapido con Ollama o LM Studio: un unico `ollama run hf.co/ggufvault/...:IQ4_NL` levanta el modelo sin configuracion adicional, util para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada: ~6,2 GB para el archivo IQ4_NL de 5,10 GB (segun la model card).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para offload completo; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con offload completo (`-ngl 99`); en 6-8 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: Ollama, llama.cpp (CLI y llama-server con API compatible con OpenAI), LM Studio, Jan, KoboldCpp, Open WebUI, llama-swap.
- Parametros de ejecucion sugeridos en la model card: `num_ctx 32768`, `temperature 0.7`, stop tokens `eot_id` y `eom_id`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF (este) | 8,03B | 131.072 | IQ4_NL iMatrix (5,10 GB) | llama3.1 | Hugging Face (ggufvault) |
| Llama-3.1-8B-Lexi-Uncensored-V2 (base) | 8,03B | 131.072 | pesos completos | llama3.1 | Hugging Face (Orenguteng) |
| ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF | 8,03B | 131.072 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | llama3.1 | Hugging Face (ggufvault) |
| Llama 3.1 8B Instruct (original) | 8,03B | 131.072 | pesos completos y GGUF de terceros | llama3.1 | Hugging Face (Meta) |

La diferencia principal frente al modelo base es el formato GGUF cuantizado, que reduce el peso de ~16 GB en fp16 a 5,10 GB. Frente al repositorio de K-quants del mismo autor, este ofrece una cuantizacion no lineal IQ4_NL con proteccion de tensores, que la model card situa por encima de Q4_K_S en precision. Frente al Llama 3.1 8B Instruct original, el ajuste Lexi elimina los filtros de rechazo de contenido.

## Limitaciones y advertencias

- Al ser un modelo "uncensored", puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en tareas de razonamiento complejo o datos factuales.
- La cuantizacion IQ4_NL introduce perdida de precision respecto a los pesos completos; para tareas sensibles a la exactitud conviene comparar con Q8_0 o el modelo base.
- La licencia llama3.1 impone obligaciones especificas (incluida la politica de uso aceptable de Llama) para uso comercial; es necesario revisar sus terminos antes de desplegar en produccion.
- No se dispone de informacion sobre idiomas soportados ni sobre el dataset de entrenamiento del ajuste, lo que dificulta evaluar sesgos.
- El contexto de 131.072 tokens es el maximo del modelo base; en la practica, el rendimiento con contextos muy largos puede degradarse y el consumo de KV cache crece con la ventana configurada (la model card sugiere 32.768 como valor practico).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
