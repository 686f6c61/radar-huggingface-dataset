# ggufvault/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-GGUF es la version cuantizada en formato GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario ggufvault. El paquete ofrece conversiones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter ni de infraestructura de servicio gestionado.

El modelo base tiene 8.840.069.624 parametros segun los metadatos del Hub (el README de la cuantizacion indica 9.51B), una ventana de contexto maxima de 131.072 tokens y una arquitectura identificada como ZayaForCausalLM, con etiquetas que apuntan a un diseno de tipo mixture-of-experts y a decodificacion especulativa. El nombre y las etiquetas sugieren un enfoque hibrido con difusion, aunque la model card disponible no detalla el mecanismo interno.

Es relevante ahora porque combina una ventana de contexto de 128K, soporte de tool calling con plantilla ChatML y una licencia Apache 2.0 permisiva, todo empaquetado en cuantizaciones que caben en GPU de consumo. El repositorio acumula 5.329 descargas desde su creacion el 14 de diciembre de 2026, lo que indica adopcion activa en el ecosistema de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM; etiquetado como mixture-of-experts y diffusion. Detalle interno no disponible |
| Parametros totales | 8.840.069.624 segun metadatos del Hub; 9.51B segun el README de la cuantizacion |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); las variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M se publican en repositorio aparte |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 46,5 GB en total) |

## Arquitectura y entrenamiento

Los metadatos describen la arquitectura como ZayaForCausalLM, con etiquetas que mencionan mixture-of-experts y speculative-decoding. El nombre del modelo, ZAYA1.5-8B-Diffusion, sugiere un modelo base de tipo difusion o hibrido difusion-transformer, pero la model card de esta cuantizacion no documenta el mecanismo de atencion, el numero de expertos, los parametros activos por token ni la composicion del corpus de preentrenamiento del modelo original.

En cuanto al proceso de cuantizacion, si hay detalle disponible: se realizo con llama.cpp mediante K-Quant estaticas y un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid, combinacion de chat, herramientas, codigo y cadena de pensamiento). La mezcla de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se ejecuto con 40 chunks de 512 tokens, aproximadamente 20.480 tokens de calibracion. No se dispone de informacion sobre RLHF, DPO ni otras fases de alineamiento del modelo base.

## Capacidades

- Generacion de texto conversacional de tipo text-generation, con plantilla ChatML (compatible con Qwen y con modo de razonamiento).
- Soporte de tool calling y function calling mediante bloques `<tool_call>` con argumentos en JSON, documentado en la plantilla Jinja del propio GGUF.
- Capacidad de razonamiento en varios pasos: la plantilla admite un parametro enable_thinking con valor por defecto 'hybrid', lo que indica un modo de razonamiento seleccionable mediante etiquetas think.
- Ventana de contexto larga de 131.072 tokens, adecuada para conversaciones multi-turno extensas, documentos largos y contexto recuperado.
- Decodificacion especulativa, segun las etiquetas del repositorio; no hay documentacion del mecanismo ni del modelo borrador asociado.
- Multilingue: solo ingles declarado en los metadatos (language: en).
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Atencion al cliente automatizada: con 131.072 tokens de contexto puede mantener conversaciones multi-turno largas y recuperar historial e informacion de cuenta sin truncar, usando la plantilla ChatML estandarizada del GGUF.
- Asistentes con acceso a herramientas: el soporte nativo de tool calling con argumentos JSON permite integrar el modelo en flujos donde debe consultar APIs, bases de datos o servicios externos y encadenar varias llamadas.
- Generacion de codigo en entornos locales: la cuantizacion Q4_K_M o Q5_K_M permite ejecutar el modelo en portatiles o estaciones de trabajo con GPU de consumo, integrarlo en el IDE o en pipelines de CI/CD mediante llama.cpp y CLI.
- Razonamiento asistido con modo thinking: la plantilla habilita un modo hibrido de razonamiento activable por peticion, util para tareas de analisis de varios pasos donde conviene distinguir la traza razonada de la respuesta final.
- Procesamiento de documentos largos en local: la ventana de 128K permite resumir, comparar o extraer informacion de contratos, informes y transcripciones sin salir del entorno local, relevante en escenarios con datos sensibles que no pueden salir a APIs externas.
- Prototipado rapido con Ollama y LM Studio: el formato GGUF y las cuantizaciones publicadas permiten arrancar un endpoint local compatible con OpenAI en minutos con un simple comando, sin escribir codigo de servicio.
- Agentes multi-paso en el escritorio: combinando tool calling y contexto largo, el modelo puede operar sobre conjuntos de herramientas locales (sistema de archivos, navegador, ejecucion de comandos) en herramientas como Jan o Open WebUI con la opcion --jinja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la composicion del corpus de calibracion de la cuantizacion; no se reportan metricas de MMLU, HumanEval, GSM8K ni comparativas frente al modelo sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia con longitud de contexto moderada: en torno a 9-10 GB para Q8_0, 7-8 GB para Q6_K, 6-7 GB para Q5_K_M y 5-6 GB para Q4_K_M, partiendo de los 8,84B parametros del modelo (estimacion propia, no publicada en la model card).
- GPU recomendadas para servicio o produccion: NVIDIA A100, H100 o L40S para lotes grandes y latencia minima con contexto largo; RTX 4090 o RTX 3090 para desarrollo con ventanas de contexto amplias.
- GPU de consumo: Q4_K_M cabe en tarjetas de 8 GB (RTX 3070, RTX 4060), siempre que la longitud de contexto se limite; Q8_0 requiere al menos 12-16 GB de VRAM.
- Con contexto de 128K completo la KV cache crece considerablemente; con multiples usuarios habra que recalcular y limitar la longitud efectiva de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier servidor compatible con GGUF y plantilla Jinja (--jinja).
- Latencia y throughput: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento comparado |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-GGUF | 8,84B | 128K | Apache 2.0 | GGUF | no disponible |
| Zyphra/ZAYA1.5-8B-Diffusion (original) | 8,84B | 128K | Apache 2.0 | safetensors (inferido) | no disponible |
| Modelos de 8B de la familia Llama 3 | ~8B | 128K | licencia comunidad Llama | GGUF | no disponible |
| Modelos de 7-8B estilo Qwen2.5 | ~7,6B | 128K | Apache 2.0 | GGUF | no disponible |

No hay datos de benchmarks publicados en esta ficha que permitan comparar el rendimiento numerico frente a alternativas, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado y previsiblemente sera inferior.
- No hay resultados de benchmarks publicados para esta cuantizacion ni para el modelo base en la informacion disponible, por lo que no es posible validar su calidad real frente a otras opciones.
- Es una cuantizacion estatica K-Quant generada por un usuario tercero (ggufvault); conviene contrastar la fidelidad frente al modelo original en safetensors.
- El modelo esta etiquetado como diffusion y mixture-of-experts pero no se documentan detalles de arquitectura, parametros activos ni comportamiento nativo del runtime; puede requerir soporte especifico en versiones recientes de llama.cpp.
- La cuantizacion Q4_K_M y superiores introduce degradacion lossy; para tareas sensibles al razonamiento matematico o codigo conviene usar Q6_K o Q8_0.
- La ventana de 128K exige gran cantidad de VRAM para la KV cache; el uso real puede requerir truncar contexto a menos de 128K segun el hardware.
- Riesgo de alucinacion estandar en modelos generativos: para aplicaciones en produccion se recomienda validar la salida y combinar con herramientas deterministas cuando sea posible.
- Licencia Apache 2.0: permite uso comercial sin royalties ni restricciones de atribucion adicionales mas alla de las habituales de la licencia, siempre que se incluya la nota de copyright.
- El uso de tool calling depende de la plantilla Jinja embebida y de que el runtime la procese con --jinja; en clientes que no respeten la plantilla, el comportamiento puede degradarse.
- No se dispone de informacion sobre datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Repositorio de cuantizaciones iMatrix IQ: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
