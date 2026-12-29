# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF

## Resumen
LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF es una distribucion en formato GGUF del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, desarrollado por Allen Institute for AI (allenai) y convertido a GGUF por divinetribe. El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, tiene 9.197.093.888 parametros de pesos completos segun los metadatos del Hub (9,7B segun la model card) y la tarea principal es image-text-to-text, es decir, vision y lenguaje combinados. La relevancia de esta ficha radica en que la version GGUF permite ejecutar el modelo en llama.cpp, Ollama, LM Studio, Jan, koboldcpp y llama-server sobre Windows, Linux, macOS, Nvidia (CUDA), AMD (ROCm/Vulkan), Apple (Metal) o CPU, lo que reduce el coste de despliegue frente al modelo original. El repositorio acumula 17.356 descargas y 0 likes; su actualizacion mas reciente es del 2026-12-28. La longitud de contexto y los idiomas no aparecen en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration |
| Parametros totales | 9.197.093.888 segun metadatos del Hub (9,7B en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (y BF16 intermedio durante la conversion) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base, licencia other) |
| Formato de pesos | GGUF (llama.cpp), con proyector MMProj en F16 para vision; existe variante MLX 4bit del mismo autor |

## Arquitectura y entrenamiento
El modelo base es allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 y la conversion afirma que utiliza Qwen3_5ForConditionalGeneration, 9,7B parametros, con una rama de vision que requiere el fichero mmproj-LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-F16.gguf para el procesamiento de imagenes. La etiqueta del nombre "SFT" sugiere una fase de fine-tuning supervisado, aunque no se detalla la composicion del dataset, el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal, MoE o SSM en la informacion proporcionada.

La version GGUF fue generada con llama.cpp commit 859587a mediante convert_hf_to_gguf.py a BF16 y posteriormente llama-quantize. El repo ocupa 59,0 GB por la suma de las distintas cuantizaciones, el proyector de vision y artefactos adicionales.

## Capacidades
- Generacion de texto conversacional en ingles en las pruebas recogidas (resolvio correctamente 17 x 23 = 391).
- Comprension de imagen y texto (image-text-to-text): la prueba de vision con circulo rojo, cuadrado azul y texto detecto las formas y el texto, aunque transcribio "MLX 42" como "MX42".
- Integracion con servidores compatibles con la API de endpoints de llama.cpp y con el ecosistema Ollama/LM Studio.
- Soporte de chat/multi-turno (etiqueta conversational).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio, matematicas avanzadas ni capacidades multilingues.

## Casos de uso
- Analisis de imagenes en local sin nube: el modelo se ejecuta en llama-server con el mmproj F16 adjunto y procesa imagenes consiguiendo captions y descripciones; el consumo de RAM/VRAM parte de 16 GB con Q4_K_M, por lo que es viable en estaciones de trabajo y en Mac con Apple Silicon.
- Asistente de escritorio para OCR de baja complejidad: en pruebas detecta texto en imagenes generadas; puede usarse como extractor rapido de texto en capturas, formularios o fotos, siempre con verificacion humana por los errores de transcripcion observados.
- Prototipado multimodal en LM Studio o Ollama: la disponibilidad de ficheros Q4_K_M (5,8 GB), Q5_K_M (6,7 GB), Q6_K (7,6 GB) y Q8_0 (9,8 GB) permite elegir el equilibrio calidad/memoria en funcion del equipo; ideal para desarrolladores que quieren validar ideas de productos multimodal sin GPU de datacenter.
- Evaluacion comparativa de cuantizaciones: las pruebas publicadas del autor (17x23 y descripcion de imagen con decodificacion greedy) sirven como smoke test reproducible para verificar que cada cuantizacion responde de forma coherente antes de desplegarla.
- Despliegue en entornos con hardware heterogeneo: al soportar CUDA, ROCm/Vulkan, Metal y CPU, permite servir un unico modelo multimodal sobre parque mixto de Nvidia, AMD y Apple sin cambiar de artefacto.
- Integracion en aplicaciones conversacionales offline: la etiqueta conversational y la API compatible de llama-server permiten un backend de chat local con capacidad de adjuntar imagenes al prompt, muy util en entornos sanitarios, industriales o de investigacion con requisitos de privacidad.
- Baseline para investigacion sobre modelos de agente multimodal: al tratarse de un modelo de 9B con rama de vision, sirve como punto de partida para experimentos de instruction tuning multimodal en investigacion academica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Las unicas pruebas reportadas son del autor y se refieren a dos preguntas cualitativas (aritmetica y descripcion de imagen), que se resumen en la siguiente tabla junto con los rendimientos medidos en un MacBook Pro con chip M5 y 128 GB:

| Prueba | Q4_K_M | Q5_K_M | Q6_K | Q8_0 |
|---|---|---|---|---|
| 17x23 (esperado 391) | pass | pass | pass | pass |
| Descripcion de imagen | pass | pass | pass | pass |
| Velocidad texto | 20,0 tok/s | 37,6 tok/s | 17,4 tok/s | 10,5 tok/s |
| Velocidad con imagen | 31,6 tok/s | no disponible | no disponible | no disponible |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas oficiales con modelos de la misma familia.

## Requisitos de hardware
- VRAM/RAM estimada segun el propio autor: 16 GB para Q4_K_M (5,8 GB en disco), Q5_K_M (6,7 GB) y Q6_K (7,6 GB); 24 GB para Q8_0 (9,8 GB). Hay que anadir memoria para el contexto y el proyector mmproj F16.
- GPU recomendadas: no se indican modelos concretos de Nvidia o AMD; el autor valida el conjunto en un MacBook Pro con M5 y 128 GB de memoria unificada. Por tamano, una RTX 4090 (24 GB) alojaria sin problemas Q8_0; GPUs de 16 GB como RTX 4080, RTX 5070 Ti o RTX A4000 son adecuadas para Q4_K_M/Q5_K_M/Q6_K.
- Cabe en GPUs de consumo: si, siempre que se respeten los umbrales anteriores; en Apple Silicon funciona con memoria unificada desde 16 GB para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (`ollama run hf.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF:Q4_K_M`), LM Studio, Jan, koboldcpp y cualquier runtime sobre llama.cpp. En Mac, el autor recomienda la variante MLX 4bit.
- Latencia y throughput: 20,0 tok/s con texto y 31,6 tok/s con imagen en Q4_K_M sobre M5; 37,6 tok/s en Q5_K_M con texto; 17,4 tok/s en Q6_K y 10,5 tok/s en Q8_0. No hay datos para GPU Nvidia o AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF | 9,2B-9,7B | no disponible | Si (image-text-to-text) | other | GGUF, MLX |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 | 9,2B-9,7B | no disponible | Si | other | safetensors (modelo base) |
| divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit | 9,2B-9,7B | no disponible | Si | other | MLX 4bit |
| Modelos comparables en tamano de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con familias alternativas de 9B multimodales en terminos de rendimiento, ya que no se han publicado benchmarks en la informacion proporcionada.

## Limitaciones y advertencias
- Licencia "other": no es una licencia estandar permisiva; es imprescindible revisar los terminos del modelo base allenai antes de usarlo comercialmente, ya que esta conversion hereda las restricciones.
- No hay informacion sobre sesgos; al ser un modelo con vision y entrenado presumiblemente en dominios especificos de agente, puede presentar sesgos desconocidos en tareas fuera de su distribucion.
- Riesgo de alucinacion en descripcion de imagenes: en la propia prueba del autor la transcripcion "MLX 42" se convirtio en "MX42", lo que indica vulnerabilidad a errores de lectura de texto en imagenes.
- No se documenta longitud de contexto ni idiomas soportados; no se debe asumir soporte de espanol u otros idiomas sin validacion.
- La model card no documenta tool calling ni capacidades de agente, a pesar del nombre "LitAgent".
- Para usar vision es obligatorio cargar el mmproj F16 adicional; olvidarlo desactiva por completo la rama multimodal.
- Las cuantizaciones Q4_K_M a Q8_0 introducen perdida de calidad sobre BF16, no medida formalmente; para tareas criticas se recomienda validar con el conjunto de pruebas propio.
- El repo ocupa 59 GB por acumular varias cuantizaciones, el proyector y artefactos intermedios; hay que seleccionar el fichero concreto a descargar.
- Los datos de rendimiento proceden solo de un MacBook Pro M5 con 128 GB de RAM; en GPUs externas el comportamiento en tokens por segundo puede variar sustancialmente y no esta documentado.

## Enlaces
- Repositorio GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Variante MLX 4bit: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Repositorio GitHub relacionado: https://github.com/nicedreamzapp/claude-code-local
