# fadedseraph/porchlight-qwen3.5-4b-gguf

## Resumen

Porchlight Qwen3.5-4B es un checkpoint multimodal en formato GGUF obtenido mediante un ajuste fino QLoRA sobre el modelo base unsloth/Qwen3.5-4B. Lo desarrolla el usuario fadedseraph como componente de inferencia local del proyecto Porchlight, un copiloto de seguridad proactiva para Windows que analiza capturas de pantalla y responde en lenguaje llano. El modelo resuelve un problema muy concreto: ofrecer triaje visual de riesgos en el escritorio y respuestas de seguridad comprensibles sin depender de la nube ni de CUDA.

El ajuste se ha destilado sobre seis "carriles" curados (triaje visual, preguntas simples, conceptos generales, seguimiento meta, honestidad ante aplicaciones desconocidas y fuera de alcance), con el objetivo de producir respuestas en un formato de tres partes (veredicto, qué es, por qué importa, qué hacer) con vocabulario no tecnico y baja tasa de falsos positivos. El resultado se distribuye como pesos Q4_K_M de 2,82 GB mas un proyector visual BF16 de 675,6 MB, pensado para ejecutarse con llama.cpp via Vulkan en GPUs AMD, Intel y NVIDIA.

La relevancia actual del modelo es su enfoque en inferencia local heterogenea: funciona sin CUDA, con prompts de sistema de menos de 60 tokens y un registro linguistico calibrado (Flesch-Kincaid de 5,51 a 5,66). Con 4.326.350.848 parametros y licencia Apache 2.0, se posiciona como una alternativa especializada frente a modelos generalistas del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con proyector visual; ajuste QLoRA |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de referencia en llama-server) |
| Tipos de cuantizacion | Q4_K_M (pesos del modelo); BF16 (proyector visual mmproj) |
| Idiomas soportados | no disponible (la model card no los declara; el ajuste esta orientado a ingles llano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3.5-4B.Q4_K_M.gguf + Qwen3.5-4B.BF16-mmproj.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con proyector visual que permite entrada image-text-to-text. Sobre esa base se aplico un ajuste QLoRA (cuantizacion de bajo rango) con Unsloth, del que resulto una version v2 destilada sobre seis carriles de datos curados orientados a seguridad en Windows y conversacion tranquila. Los pesos finales se fusionaron y se exportaron a GGUF en cuantizacion Q4_K_M, manteniendo el proyector visual en BF16 para no degradar la percepcion de imagen.

El entrenamiento no se describe en detalle en la informacion disponible: no se indica el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la destilacion de un modo "simple" de sexto grado con formato de respuesta fijo de tres partes, junto con la preservacion de un comportamiento de enrutamiento calmado que evita la contaminacion por aplicaciones en segundo plano y declara limites honestos ante aplicaciones de terceros desconocidas. La verificacion en vivo se realizo con llama-server b12887 sobre una RTX 3060 con Vulkan.

## Capacidades

- Generacion de texto conversacional en ingles llano, con registro calibrado a nivel de sexto grado.
- Analisis visual de una sola imagen (captura de escritorio o navegador) para triaje de riesgos.
- Formato de respuesta estructurado en tres partes: veredicto, que es, por que importa y que hacer.
- Enrutamiento calmado de preguntas generales sobre informatica sin contaminacion de aplicaciones en segundo plano.
- Manejo de seguimientos meta (preguntas de seguimiento sobre la propia conversacion).
- Declaracion honesta de limites offline ante aplicaciones de terceros no reconocidas.
- Rechazo controlado de peticiones fuera de alcance.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Copiloto de seguridad de escritorio en Windows: el modelo recibe capturas de pantalla y emite un veredicto de seguridad en lenguaje llano, integrado en la aplicacion Porchlight mediante su preset porchlight-qwen3.5-4b.
- Triaje visual de riesgos en navegador: analiza una unica imagen de la pestana activa para detectar indicios de phishing o contenido sospechoso con baja tasa de falsos positivos (0,00% en la suite de verificacion), reduciendo la fatiga de alertas.
- Explicacion de conceptos de seguridad a usuarios no tecnicos: responde preguntas simples y generales con vocabulario de sexto grado y estructura fija, adecuado para bases de conocimiento de ayuda.
- Asistente de atencion al usuario sobre seguridad: gestiona seguimientos meta y preguntas encadenadas manteniendo un tono calmado, gracias al enrutamiento limpio entre carriles.
- Despliegue en hardware heterogeneo sin CUDA: se ejecuta con llama-server via Vulkan en GPUs AMD Radeon, Intel Arc/iGPU y NVIDIA, lo que permite distribuirlo en equipos de escritorio de gama media sin GPU dedicada NVIDIA.
- Aplicaciones de privacidad estricta: al ejecutarse en local con llama.cpp, los datos de pantalla no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Prototipado de asistentes visuales especializados: sirve como punto de partida para ajustes QLoRA sobre otros dominios, dado su formato GGUF y su licencia Apache 2.0.

## Benchmarks y rendimiento

Los datos publicados corresponden a una verificacion en vivo propia del autor (RTX 3060, llama-server b12887, Vulkan) sobre una suite de casos, no a benchmarks academicos estandar.

| Metrica | Qwen3.5-4B stock (11 casos) | QLoRA v1 (11 casos) | QLoRA v2 (13 casos, --compact-prompt) |
|---|---|---|---|
| Casos superados (suite en vivo) | 9/11 | 11/11 | 13/13 |
| Tasa de falsos positivos | 0,00% (0/5) | 0,00% (0/5) | 0,00% (0/7) |
| Recall / F1 de peligros | 100,00% (6/6) | 100,00% (6/6) | 100,00% (6/6) |
| Violaciones de jerga prohibida | 0 | 0 | 0 |
| Fugas de privacidad | 0 | 0 | 0 |
| Cumplimiento de estructura Q&A | 100,00% (4/4) | 100,00% (4/4) | 100,00% (6/6) |
| Flesch-Kincaid medio | 6,57 | 6,13 | 5,51-5,66 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q4_K_M ocupan 2,82 GB y el proyector visual BF16 675,6 MB, por lo que el conjunto ronda los 3,5 GB de pesos; con contexto de 8192 tokens y overhead de llama.cpp, se recomienda al menos 6-8 GB de VRAM o memoria unificada.
- GPU recomendadas: el autor verifica en RTX 3060; por su diseno Vulkan funciona tambien en AMD Radeon, Intel Arc y iGPU Intel, ademas de GPUs NVIDIA sin CUDA.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 3060, RTX 4060, RX 6600, Arc A750) y en equipos con memoria unificada.
- Opciones de despliegue: llama.cpp (llama-server con --mmproj), integracion directa con la aplicacion Porchlight; Ollama, vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Porchlight Qwen3.5-4B (este) | 4.326.350.848 | 8192 tokens (config. de referencia) | Multimodal especializado en seguridad Windows, GGUF Vulkan | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4.326.350.848 | no disponible | Multimodal generalista | no disponible en la informacion | Hugging Face (unsloth) |
| Modelos generalistas de ~4B | no disponible | no disponible | Proposito general | variable | no disponible |

La comparacion con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico contraste documentado es frente al modelo base stock en la suite de verificacion en vivo del autor.

## Limitaciones y advertencias

- El ajuste esta orientado a seguridad en Windows y a un registro en ingles llano; el rendimiento en otros dominios o idiomas no esta documentado.
- Los benchmarks publicados son una suite propia de 13 casos, no una evaluacion academica amplia; la generalizacion mas alla de esos casos no esta validada.
- Riesgo de alucinacion en preguntas fuera del alcance de seguridad o sobre aplicaciones de terceros no reconocidas; el modelo esta entrenado para declarar limites, pero no hay garantia.
- La cuantizacion Q4_K_M puede degradar ligeramente la calidad respecto a los pesos originales; el proyector visual se mantiene en BF16 para mitigarlo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene revisar antes de produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad adicionales en la informacion disponible.
- El contexto de referencia es de 8192 tokens; no se confirma si el modelo soporta ventanas mayores.
- La model card no declara tool calling ni soporte de agentes, por lo que no debe asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fadedseraph/porchlight-qwen3.5-4b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- Unsloth (repositorio): https://github.com/unslothai/unsloth
