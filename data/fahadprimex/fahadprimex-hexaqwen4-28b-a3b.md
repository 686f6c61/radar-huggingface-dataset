# FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B

## Resumen

FahadPrimeX-HexaQwen4-28B-A3B es un modelo derivado de Qwen/Qwen4-35B-A3B obtenido mediante poda fisica de expertos en una arquitectura Mixture-of-Experts. El autor, FahadPrimeX, elimina el 20% de los expertos por capa (de 256 a 200 en las 40 capas, 2240 expertos completos suprimidos) y aplica un reajuste en forma cerrada (ridge refit) de matrices de 512x512 sobre cuatro dominios de codigo protegido, con el objetivo de recuperar capacidad tras la poda sin reentrenamiento completo. El resultado es un checkpoint de 48.913.618.800 parametros totales (a pesar del sufijo "28B" del nombre, el recuento real en safetensors es de ~48,9 mil millones).

El modelo conserva intactas la ventana de contexto nativa de 1.048.576 tokens (1M), el mecanismo GatedDeltaNet congelado, la atencion dispersa propia de Qwen (Qwen Sparse Attention), la tabla N-Gram PLE y el modulo MTP del modelo base. La propuesta es relevante para desarrolladores que necesitan un MoE de gran contexto con licencia Apache 2.0 y capacidad de codigo reforzada, aunque el checkpoint es muy reciente (diciembre de 2026) y sin traccion publica (0 descargas, 0 likes).

El modelo declara soporte multilingue en ingles, arabe, frances, espanol y chino, y se distribuye en safetensors, con cuantizaciones GGUF Q4_K_M y Q8_0 publicadas en un repositorio separado. Toda la informacion de rendimiento procede de la model card del autor y no ha sido verificada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe) con GatedDeltaNet congelado, Qwen Sparse Attention, tabla N-Gram PLE y MTP |
| Parametros totales | 48.913.618.800 (~48,9 B) |
| Parametros activos | no disponible (el nombre indica A3B, ~3 B activos, no confirmado en la informacion) |
| Longitud de contexto | 1.048.576 tokens (1M); `max_new_tokens` por defecto en `generation_config.json`: 262144 |
| Tipos de cuantizacion | safetensors original; GGUF Q4_K_M y Q8_0 en repositorio aparte |
| Idiomas soportados | en, ar, fr, es, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 97,8 GB); GGUF disponible |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con 256 expertos por capa en 40 capas. La intervencion del autor es una deduplicacion fisica de expertos que reduce la cifra a 200 por capa (2240 expertos eliminados en total, -20%). Sobre esa estructura podada se aplica un ridge refit en forma cerrada de matrices 512x512 restringido a cuatro dominios de codigo protegido, que segun la model card reduce el error L2 en un 65,0% en 48,1 s. Se conservan congelados los componentes GatedDeltaNet, la atencion dispersa de Qwen, la tabla N-Gram PLE y el modulo MTP.

El autor distingue tres variantes de publicacion: "Q4-1 Pristine" (solo ridge), "Q4-2 Coding-RL" (con expertos compartidos y RL de codigo) y la version enviada "Q4_2_5_ROUTER_KL". No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el procedimiento exacto de RLHF/DPO o RL; solo se indica que la variante Q4-2 incorpora reinforcement learning orientado a codigo. La innovacion principal es, por tanto, la poda fisica con refit analitico como alternativa a un reentrenamiento completo, manteniendo intacta la ventana de 1M tokens.

## Capacidades

- Generacion de texto y razonamiento general, con MMLU-100 de 74,0% en 0-shot logprob segun la model card.
- Generacion de codigo en Python: HumanEval-164 con Pass@1 de 87,2% y Pass@6 de 97,56% (metrica "HexaCode"); MBPP-100 con Pass@1 de 76,0% y Pass@6 de 87,0%.
- Razonamiento matematico: GSM8K-100 con 91,0% de exact match.
- Contexto largo extremo: ventana nativa de 1M tokens, con prueba de "6K needle" superada en el stress gate de 10 suites.
- Capacidades multilingues en ingles, arabe, frances, espanol y chino, con prueba de produccion EN-FR-ES-ZH incluida en el stress gate.
- Generacion de artefactos de codigo complejos: juegos Three.js y un RPG 2D en Python de 700 lineas, segun los logs publicados en `q4_benchmarks/`.
- Soporte declarado de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo "hexathink" (etiquetas think) mencionado en los tags; su comportamiento exacto no se detalla.

## Casos de uso

- Generacion de codigo Python en produccion: el modelo alcanza 87,2% de Pass@1 en HumanEval-164, por lo que puede integrarse en pipelines de CI/CD para autocompletar funciones y generar tests unitarios con revision humana posterior.
- Analisis de repositorios completos: con 1M tokens de contexto puede ingerir codebases enteros, documentacion y logs en una sola pasada para tareas de refactorizacion o auditoria de dependencias.
- Asistentes de depuracion: el stress gate incluye Py-Debug y Node.js; el modelo puede recibir trazas de error largas y proponer parches, aprovechando el contexto extendido para conservar el historial de ejecucion.
- Generacion de esquemas y consultas de datos: las pruebas de JSON y SQL del stress gate indican uso viable para generar esquemas, validar payloads y traducir consultas en entornos ETL.
- Atencion al cliente multilingue: soporte en ingles, arabe, frances, espanol y chino permite gestionar conversaciones multi-turno con contexto largo sin truncar el historial.
- Generacion de contenido interactivo: la produccion de juegos Three.js y un RPG 2D en Python de 700 lineas sugiere utilidad en prototipado rapido de demos web y videojuegos.
- Despliegue en hardware modesto mediante cuantizacion: las versiones GGUF Q4_K_M y Q8_0 permiten servir el modelo con llama.cpp u Ollama en entornos sin GPUs de datacenter.

## Benchmarks y rendimiento

Datos de la model card del autor (sin verificacion independiente):

| Benchmark | Metrica | Qwen4-35B-A3B original | Q4-1 Pristine | Q4-2 Coding-RL | Enviado (Q4_2_5_ROUTER_KL) |
|---|---|---:|---:|---:|---:|
| HumanEval-164 | Pass@1 Python | no disponible | 81,71% | 89,02% | 87,2% |
| HumanEval-164 | HexaCode Pass@6 | no disponible | no disponible | 97,56% | 97,56% |
| MBPP-100 (test) | Pass@1 Python | no disponible | 74,0% | 71,0% | 76,0% |
| MBPP-100 (test) | HexaCode Pass@6 | no disponible | no disponible | 87,0% | 87,0% |
| MMLU-100 | 0-shot logprob | 71,0% | 72,0% | 73,0% | 74,0% |
| GSM8K-100 | Exact match | 92,0% | 89,0% | 91,0% | 91,0% |
| WikiText-2 | Perplejidad (menor es mejor) | 10,325 | 11,631 | 11,564 | 11,443 |
| Stress gate (10 suites) | Suites superadas | no disponible | no disponible | no disponible | 8/10 |

El stress gate cubre 6K needle, Py-Debug, JSON, SQL, AR, EN-FR-ES-ZH, Node.js, Three.js (2/3) y Python 2D RPG de 700 lineas. La perplejidad en WikiText-2 empeora respecto al modelo original (11,443 frente a 10,325), lo que sugiere cierta perdida de calidad general tras la poda.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 48,9 B parametros en FP16 se requeririan aproximadamente 98 GB de VRAM, cifra coherente con el tamano del repo (97,8 GB).
- Cuantizacion Q8_0: en torno a 50 GB, apta para una A100 80 GB o H100 80 GB.
- Cuantizacion Q4_K_M: en torno a 28-30 GB, puede caber en una RTX 4090 de 24 GB solo con offload parcial a CPU; en una A6000 de 48 GB o dos RTX 4090 en paralelo seria viable.
- GPU recomendadas: A100 80 GB, H100 80 GB para FP16/BF16; A6000 48 GB para Q8_0; consumer de 24 GB solo con Q4_K_M y offload.
- Opciones de despliegue: llama.cpp y Ollama mediante los GGUF publicados; vLLM y TGI para safetensors si el soporte de qwen4_moe esta implementado (no confirmado).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | HumanEval Pass@1 | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FahadPrimeX-HexaQwen4-28B-A3B | 48,9 B | 1M | 87,2% | 74,0% | Apache 2.0 | HF (0 descargas) |
| Qwen4-35B-A3B (base) | no disponible | 1M | no disponible | 71,0% | Apache 2.0 | HF |
| Q4-1 Pristine (variante del autor) | no disponible | 1M | 81,71% | 72,0% | Apache 2.0 | no publicada como repo independiente |
| Q4-2 Coding-RL (variante del autor) | no disponible | 1M | 89,02% | 73,0% | Apache 2.0 | no publicada como repo independiente |

No se dispone de datos de benchmarks de terceros para comparar con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La perplejidad en WikiText-2 empeora un 10,8% respecto al modelo base (11,443 frente a 10,325), lo que indica perdida de calidad en lenguaje general tras la poda.
- El checkpoint tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: no existe validacion independiente de los benchmarks declarados.
- El nombre comercial "28B" no coincide con el recuento real de parametros en safetensors (48,9 B), lo que puede inducir a error en el dimensionamiento de infraestructura.
- Los resultados de HumanEval y MBPP se basan en muestras reducidas (164 y 100 problemas) y en metricas propias ("HexaCode") no estandarizadas.
- Riesgo de alucinacion no cuantificado; el autor no publica evaluaciones de fidelidad ni de sesgo.
- El soporte real de tool calling y de comportamiento agentico no esta documentado.
- Las capacidades multilingues se declaran para cinco idiomas, pero solo se aporta una prueba cualitativa EN-FR-ES-ZH dentro del stress gate.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El despliegue en vLLM/TGI depende de que dichos motores soporten la arquitectura qwen4_moe podada; no esta confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B
- GGUF (Q4_K_M y Q8_0): https://huggingface.co/FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Logs y artefactos de benchmarks: carpeta `q4_benchmarks/` dentro del repositorio del modelo
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
