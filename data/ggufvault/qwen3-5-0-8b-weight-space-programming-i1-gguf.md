# ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF

## Resumen

Qwen3.5-0.8B-weight-space-programming-i1-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo RikiyaT/Qwen3.5-0.8B-weight-space-programming, una variante afinada del Qwen3.5-0.8B de Qwen (Alibaba). La publica ggufvault, un repositorio especializado en cuantizaciones iMatrix (i1-GGUF) para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Se trata de un modelo de ~772,8 millones de parametros (el autor de la cuantizacion declara 873M en la insignia del README) con arquitectura Qwen3_5ForConditionalGeneration, pensado para generacion de texto y conversacion multimodal (image-text-to-text segun las etiquetas), con soporte de plantilla ChatML compatible con razonamiento y tool calling. Su relevancia practica reside en que ocupa un perfil extremadamente ligero: el repositorio completo pesa 1,8 GB y ofrece las cuantizaciones compactas IQ4_NL, IQ4_XS e IQ3_M.

El valor anadido de este repositorio es concreto: cuantizacion no lineal con proteccion de tensores de embedding y salida en Q8_0, calibrada mediante el corpus bartowski_v6 (GGUFVault v6 Hybrid), que mezcla chat multi-turno, tool calling, cadenas de razonamiento y codigo. El modelo base corresponde a la linea Qwen3.5, orientada a conversacion y, por las etiquetas comentadas, a tareas de programacion en el espacio de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only, familia Qwen3.5) |
| Parametros totales | 772.845.888 segun metadatos del Hub; 873M segun la insignia del README (cifra no coincidente) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: IQ4_NL, IQ4_XS, IQ3_M (iMatrix, con proteccion Q8_0 en embedding y salida); este repo no ofrece Q8_0, Q6_K, Q5_K_M ni Q4_K_M, que estan en otro repositorio |
| Idiomas soportados | No disponible (la model card no lista idiomas; las etiquetas no incluyen campos de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), calibrado con imatrix; libreria declarada: transformers |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, un transformer decoder-only de la familia Qwen3.5. El modelo hereda de RikiyaT/Qwen3.5-0.8B-weight-space-programming, que a su vez deriva de Qwen/Qwen3.5-0.8B. El nombre y las etiquetas (weight-space-programming, ml-intern) sugieren un ajuste del tipo weight-space programming, aunque la model card de este repositorio no documenta detalle alguno sobre el procedimiento de ajuste del modelo base. Tampoco se informan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Lo unico documentado con precision es el proceso de cuantizacion: se usan cuantizaciones no lineales IQ* con perfil de proteccion de tensores "sota_protect" y corpus de referencia bartowski_v6. El corpus de calibracion (GGUFVault v6 Hybrid) combina Bartowski calibration_datav5.txt con teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multi-turno, llamadas a herramientas, razonamiento matematico y fragmentos de codigo. La plantilla de chat es ChatML "Qwen / Thinking-Ready" de 7.755 caracteres, con soporte para etiquetas think, tool calling y contenido multimodal (image, video) segun la Jinja embebida en tokenizer.chat_template.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento ("Thinking-Ready") mediante etiquetas think en la plantilla de chat.
- Soporte de tool calling / function calling con bloque <tools> y formato <tool_call>, segun la documentacion del prompt.
- Capacidad multimodal declarada: image-text-to-text, con marcadores de vision (image_pad, video_pad) en la plantilla Jinja; la cuantizacion GGUF no documenta si preserva los tensores de proyeccion visual.
- Razonamiento matematico (el corpus de calibracion incluye GSM8K) y generacion de codigo (corpus python_code_instructions_18k_alpaca en calibracion, no necesariamente en entrenamiento).
- Capacidades multilingues: no disponibles como dato declarado; la model card no lista idiomas.
- Capacidades de agente multi-paso: no documentadas explicitamente; el soporte de tool calling habilita patrones de agente basicos.

## Casos de uso

- Asistente local en portatil sin GPU dedicada: el modelo en IQ3_M o IQ4_XS cabe en CPU y permite conversacion multi-turno offline con llama.cpp u Ollama, dado el tamano de repositorio de 1,8 GB y los ~773M de parametros.
- Integracion en LM Studio o Jan para prototipado: la plantilla ChatML con soporte de razonamiento permite probar prompts con etiquetas think y tool calling sin infraestructura de servidor.
- Agente ligero con function calling en edge: el formato <tools> y <tool_call> documentado permite conectar el modelo a APIs locales mediante llama.cpp u Ollama para tareas acotadas, con latencia baja por su tamano.
- Generacion de codigo en entornos con restricciones de memoria: puede usarse como autocompletado o explicacion de fragmentos en un pipeline con el corpus de calibracion orientado a Python; adecuado cuando no cabe ningun modelo de 7B o superior.
- Evaluacion de cuantizaciones iMatrix frente a K-quants estandar: useful para desarrolladores que comparan IQ3_M/IQ4_XS con Q4_K_M del repositorio hermano en calidad y tamano de fichero.
- Experimentos de investigacion sobre weight-space programming y modelos ligeros multilingues/vision: sirve como base cuantizada para replicar resultados del modelo base en entornos de un solo equipo.
- Chat con imagen (experimental): las etiquetas y la plantilla Jinja soportan marcadores de vision, por lo que puede explorarse en llama.cpp si la cuantizacion conserva los tensores multimodales, aunque no esta confirmado en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe el corpus de calibracion (bartowski_v6) y su proposito, sin cifras de MMLU, HumanEval, GSM8K ni comparativas.

## Requisitos de hardware

- VRAM estimada: al tratarse de cuantizaciones IQ3_M e IQ4_XS de un modelo de ~773M de parametros, cabe en CPU y en GPUs con 1-2 GB de VRAM; IQ4_NL ocupa un poco mas que IQ4_XS. El modelo de imagen completo (no cuantizado) rondaria 1,6-1,8 GB en fp16 (no confirmado en la model card).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060/4090, incluso iGPU con suficiente memoria compartida) e incluso CPU; no se necesita A100 ni H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU dedicada actual por la poca huella de memoria.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime GGUF compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF | ~772,8M (metadatos) / 873M (README) | No disponible | No disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) |
| ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF | ~772,8M | No disponible | No disponible | Apache 2.0 | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| RikiyaT/Qwen3.5-0.8B-weight-space-programming | ~772,8M | No disponible | No disponible | Apache 2.0 (heredada) | Pesos originales |
| Qwen/Qwen3.5-0.8B | ~0,8B | No disponible en la informacion | No disponible | Apache 2.0 (heredada) | Modelo base |

Comparativa de rendimiento: no disponible en la informacion proporcionada. La unica diferencia documentada entre las variantes es el conjunto de cuantizaciones disponible.

## Limitaciones y advertencias

- El modelo base es de 0,8B parametros: cabe esperar capacidad de razonamiento y conocimiento limitados, aunque la model card no cuantifica el impacto.
- Riesgo de alucinacion inherente a modelos pequenos; no hay evaluacion publicada en la informacion disponible.
- No se documentan sesgos conocidos, composicion de datos de entrenamiento ni filtros de seguridad.
- Idiomas y contexto maximo no declarados: no es posible garantizar calidad en castellano ni ventanas largas.
- La capacidad multimodal (image-text-to-text) esta en las etiquetas y la plantilla Jinja, pero la cuantizacion GGUF no garantiza que conserve los tensores visuales; requiere verificacion practica.
- Discrepancia en parametros: los metadatos del Hub indican 772.845.888 y el README declara 873M; conviene validar el dato real del checkpoint.
- La licencia Apache 2.0 permite uso comercial, siempre que se conserve el aviso de licencia y atribucion; el modelo base tambien es Apache 2.0 segun las etiquetas, pero conviene verificar la cadena de licencias en RikiyaT y Qwen.
- Al ser una cuantizacion de terceros (ggufvault), la fidelidad respecto al modelo de origen depende de la calibracion; los IQ3_M pueden degradar tareas sensibles a precision.
- Uso en produccion: sin benchmark ni ficha de contexto/idiomas, no recomendable para tareas criticas sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF
- Cuantizaciones K-quants estandar: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF
- Modelo base (RikiyaT): https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
- Modelo upstream (Qwen3.5-0.8B): https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
