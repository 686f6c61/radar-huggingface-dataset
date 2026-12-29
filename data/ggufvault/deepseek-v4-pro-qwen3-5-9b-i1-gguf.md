# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF es la edicion cuantizada en formato GGUF del modelo multimodal Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, publicada por el usuario ggufvault. Se trata de una destilacion con etiquetado DeepSeek sobre la linea Qwen3.5-9B de Unsloth, orientada a tareas de razonamiento, matematicas y generacion de codigo, con soporte de vision y de conversaciones multi-turno.

El modelo resuelve el despliegue local de un modelo de 9.650 millones de parametros con capacidad multimodal: los ficheros GGUF generados con llama.cpp permiten ejecutarlo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de infraestructura en la nube. La cuantizacion emplea iMatrix (importancia ponderada por tensor) con un perfil de proteccion de tensores especifico (vlm_mmproj_sota) y un corpus de calibracion hibrido de chat, herramientas, codigo y chain-of-thought.

Su relevancia ahora es doble: primero, por ofrecer una alternativa cuantizada y ejecutable en consumidor de un modelo multimodal de 9B con contexto para tool calling; segundo, por la arquitectura Qwen3_5ForConditionalGeneration con el bloque mmproj separado para la torre de vision, que permite activar o desactivar la capacidad visual segun el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, transformer con torre de vision via mmproj) |
| Parametros totales | 9.650 millones (metadatos Hub: 9.197.093.888; la model card declara 9.65B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (perfil i1-GGUF con iMatrix); otros formatos K-quant en repo hermano ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF |
| Idiomas soportados | En, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con fichero mmproj separado para vision; el modelo base se distribuye en transformers |

## Arquitectura y entrenamiento

La base es la familia Qwen3.5 en su variante 9B de Unsloth (unsloth/Qwen3.5-9B), sobre la que Jackrong produjo la version DeepSeek-V4-Pro-Qwen3.5-9B mediante destilacion con datos de DeepSeek y un pipeline que, segun las etiquetas del repositorio, incluye SFT, reinforcement learning y GSPO, ademas de entrenamiento math-focused. La arquitectura declarada es Qwen3_5ForConditionalGeneration, lo que implica un transformer multimodal con una torre de vision independiente exponerada como fichero mmproj en la version GGUF. No se detallan en la informacion disponible el numero de capas, la dimension oculta, el numero de cabezas ni si se emplean innovaciones como linear attention o decodificacion especulativa.

La cuantizacion se ha realizado con llama.cpp y menera iMatrix, siguiendo un perfil de proteccion de tensores (vlm_mmproj_sota) y usando el corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid: chat, tool, code y CoT). La composicion del dataset de calibracion es Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. No se especifican el numero total de tokens de entrenamiento del modelo base ni la composicion del dataset de preentrenamiento; es una figura que la model card remite a la documentacion de Qwen3.5.

## Capacidades

- Generacion de texto y razonamiento multi-turno con soporte de modo thinking (el chat template admite etiquetas think y el tokenizer esta preparado con --jinja).
- Generacion de codigo y resolucion de problemas matematicos (el modelo declara entrenamiento especifico en math via SFT+RL+GSPO).
- Capacidad multimodal: entrada de imagen y video via torre de vision (mmproj), con tokens especiales de vision e image en el chat template.
- Tool calling / function calling: prompt format dedicado con bloque `<tools>` y `<tool_call>`.
- Soporte multilingue en seis idiomas: en, zh, ko, ja, es, ru.
- Capacidad conversacional con plantilla ChatML (Qwen / Thinking-Ready).
- Compatibilidad con reasoning en formato chain-of-thought (las etiquetas think se respetan en la plantilla de chat).

## Casos de uso

- Asistente conversacional local para desarrolladores: se puede cargar en Ollama o llama.cpp con el prompt ChatML y mantener conversaciones multi-turno con analisis de imagenes, usando el fichero mmproj solo si se requiere vision; adecuado porque el modelo cabe en una GPU de consumo de 16 GB con cuantizacion IQ4_XS.
- Analisis de documentacion tecnica con imagenes: el modelo puede recibir capturas de diagramas de arquitectura, pantallazos de paneles de control o esquemas de red y describir o resumir su contenido, integr

andose en un flujo de revisión de documentacion interna.
- Generacion y revision de codigo en pipelines de desarrollo: el soporte de function calling con el formato `<tool_call>` permite invocar herramientas (linter, compilador, test runner) desde un agente; es util en entornos sin acceso a API externa.
- Tutoria de matematicas y resolucion de problemas paso a paso: el modelo esta afinado en math y soporta modo think, por lo que puede exponer el razonamiento antes de la respuesta final en un asistente de estudio offline.
- Traduccion y atencion al cliente multilingue: al cubrir en, zh, ko, ja, es y ru, puede gestionar conversaciones de soporte en varios idiomas sin cambiar de modelo, y el template ChatML con tool calling permite conectar las acciones a un backend.
- Agente local de automatizacion de escritorio: gracias a la capacidad de vision y al tool calling puede interpretar pantallazos y, via function calling, ejecutar comandos o rellenar formularios en un entorno controlado (por ejemplo, con un plugin de llama.cpp y un orquestador).
- Evaluacion y prototipado de sistemas agénticos multi-paso: los desarrolladores pueden montar un agente con planificacion, ejecucion de herramientas y autocorreccion sin coste de API, simplemente levantando llama.cpp con los ficheros IQ4_NL / IQ4_XS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card enlaza una imagen de la documentacion de Unsloth (qwen3.5_small_size_score.png) pero no proporciona cifras textuales. Se recomienda remitirse a la documentacion de la familia Qwen3.5 para las cifras de MMLU, HumanEval o GSM8K, pero no se reproducen aqui porque no aparecen en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 4,9-5,0 GB para IQ4_XS y 5,0-5,2 GB para IQ4_NL en el modelo principal, mas aproximadamente 1,2-1,5 GB adicionales para el fichero mmproj si se activa la vision.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) para trabajo cómodo; A40, A100 40 GB o H100 para despliegue con batching.
- Cabe en GPU de consumo: si, con cuantizacion IQ4_NL o IQ4_XS cabe holgadamente en una RTX 4080 / 4080 Super (16 GB) y en una RTX 4070 Ti Super (16 GB); en una RTX 4070 (12 GB) conviene reducir contexto o cuantizar a IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El fichero mmproj se carga junto con el GGUF principal para habilitar la torre de vision. No se menciona vLLM ni TGI como formatos soportados en esta model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF | 9,65B | no disponible | apache-2.0 | GGUF via Hugging Face | Cuantizacion iMatrix IQ4_NL / IQ4_XS con mmproj para vision |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | ~9,65B | no disponible | apache-2.0 | Transformers | Modelo base sin cuantizar; misma arquitectura Qwen3_5ForConditionalGeneration |
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF | ~9,65B | no disponible | apache-2.0 | GGUF via Hugging Face | Variante con K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| unsloth/Qwen3.5-9B | ~9B | no disponible | apache-2.0 | Transformers / GGUF | Modelo upstream; no incluye la destilacion DeepSeek-V4-Pro |

## Limitaciones y advertencias

- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible; el modelo hereda los sesgos de Qwen3.5-9B y del dataset DeepSeek de destilacion, no cuantificados en esta ficha.
- La cuantizacion IQ4_NL / IQ4_XS introduce perdida de precision respecto al modelo base; es recomendable validar las tareas criticas (especialmente matematicas y codigo) contra el modelo full-precision.
- El fichero mmproj debe cargarse por separado; sin el, la capacidad vision no esta activa y las peticiones con imagenes o video fallaran.
- La longitud de contexto no esta publicada en la model card del cuantizador; conviene verificarla en la documentacion de Qwen3.5-9B antes de fijar el `n_ctx` en llama.cpp.
- Licencia apache-2.0: uso comercial permitido sin restricciones declaradas en la informacion; no obstante, se debe revisar tambien la licencia de la documentacion y los pesos del modelo base upstream.
- La model card es de un tercero (ggufvault); el modelo original ha sido producido por Jackrong y Unsloth, por lo que la reproducibilidad no esta garantizada por los autores del modelo base.
- No se han publicado benchmarks para esta cuantizacion concreta; los resultados del modelo base (documentados en Qwen3.5) no deben extrapolarse sin recalibracion.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF
- Repo hermano K-quants: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF
- Modelo base (Jackrong): https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Modelo upstream (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
