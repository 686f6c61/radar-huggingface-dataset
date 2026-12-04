# KRxEspork-JiWu/JiWu-code-1.0-Ultra-90.3b

## Resumen

JiWu-code-1.0-Ultra-90.3b es un modelo de lenguaje orientado a generación de código, desarrollado por el colectivo KRxEspork-JiWu y publicado en Hugging Face bajo licencia Apache 2.0. Con 90.300 millones de parámetros, se posiciona como la variante de mayor tamano dentro de la familia JiWu-code-1.0, construida mediante un ajuste fino (finetune) sobre el modelo base JiWu-code-1.0-Pro-62.1b. Su enfoque declarado es el chino tradicional y el contexto de Taiwán, lo que lo diferencia de la mayoria de modelos de código, habitualmente centrados en inglés y chino simplificado.

El modelo se distribuye en formato nativo de transformers y esta etiquetado como compatible con endpoints, lo que facilita su despliegue en infraestructuras de inferencia gestionadas. La ficha oficial no detalla la arquitectura interna, el volumen de tokens de entrenamiento ni los datos de benchmarks, por lo que buena parte de las especificaciones tecnicas debe considerarse no disponible a partir de la informacion publicada.

Su relevancia actual reside en dos factores: por un lado, cubre un nicho poco atendido (código en chino tradicional para el ecosistema taiwanes); por otro, el acceso esta restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar los pesos, un patron habitual en modelos de gran tamano con licencias permisivas pero con control de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de la familia JiWu-code-1.0, sin detalle oficial) |
| Parametros totales | 90,3 mil millones (90.3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en formato transformers; sin GGUF ni cuantizaciones oficiales listadas) |
| Idiomas soportados | chino (zh), con enfasis en chino tradicional y Taiwan |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo de transformers; no se listan otros formatos) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo. Por la nomenclatura de la familia (JiWu-code-1.0) y el tamano (90.3B), se trata presumiblemente de un transformer decoder-only de gran escala, pero la model card no confirma si emplea atencion estandar, atencion lineal, mezcla de expertos (MoE) u otra variante. Tampoco se especifica la longitud de contexto nativa ni si se ha extendido mediante tecnicas de RoPE scaling.

El modelo se presenta como un finetune del base JiWu-code-1.0-Pro-62.1b, es decir, un ajuste sobre una variante de 62.100 millones de parametros. El salto de 62.1B a 90.3B sugiere un proceso de expansion (posiblemente upcycling o merge de pesos), aunque no hay documentacion que lo confirme. No se indican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning supervisado. La unica innovacion declarada es el enfoque linguistico: entrenamiento orientado a chino tradicional y convenciones de codigo propias de Taiwan.

## Capacidades

- Generacion de codigo en chino tradicional: el modelo esta disenado para producir y explicar codigo usando terminologia y convenciones de Taiwan.
- Generacion de texto tecnico y documentacion: puede redactar comentarios, docstrings y guias en chino tradicional.
- Razonamiento sobre codigo: se espera capacidad de explicar, refactorizar y depurar fragmentos, aunque no hay evaluaciones publicadas que lo confirmen.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al chino (zh); no se declaran capacidades en ingles ni en otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Desarrollo de software en el ecosistema taiwanes: el modelo puede generar codigo con comentarios y nombres de variables en chino tradicional, lo que reduce la friccion para equipos que documentan en ese idioma.
- Documentacion tecnica localizada: redaccion de manuales, guias de API y articulos tecnicos en chino tradicional a partir de especificaciones o codigo fuente.
- Migracion de bases de codigo: asistencia para traducir comentarios y documentacion de chino simplificado a chino tradicional, o para adaptar convenciones de nomenclatura regionales.
- Educacion y formacion: generacion de ejercicios de programacion y explicaciones paso a paso en chino tradicional para cursos universitarios o bootcamps de Taiwan.
- Soporte interno a desarrolladores: integracion en asistentes de IDE o chatbots internos que respondan dudas de codigo en chino tradicional, con la ventaja de que el modelo maneja terminologia local.
- Generacion de tests y casos de prueba: produccion de suites de pruebas unitarias con descripciones en chino tradicional, utiles en equipos con QA localizado.
- Prototipado rapido de scripts: generacion de scripts de automatizacion y utilidades de linea de comandos documentadas en chino tradicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 180 GB solo para pesos (90,3B x 2 bytes), mas overhead de activaciones y KV cache; se recomienda un nodo multi-GPU.
- Cuantizacion a 8 bits: en torno a 90-95 GB de VRAM, viable en 2x A100 80GB o 2x H100 80GB.
- Cuantizacion a 4 bits: en torno a 45-50 GB, viable en una sola A100 80GB o H100 80GB; en GPUs de consumo (RTX 4090 con 24 GB) no cabe ni siquiera en 4 bits sin offloading a RAM.
- GPUs recomendadas: H100 80GB, A100 80GB, o configuraciones multi-GPU con NVLink para BF16.
- Cabe en GPU de consumo: no, salvo con cuantizaciones agresivas y offloading parcial, lo que degradaria notablemente el throughput.
- Opciones de despliegue: transformers con accelerate o DeepSpeed para sharding; vLLM y TGI si se confirma compatibilidad con la arquitectura (no verificada en la informacion disponible); llama.cpp/Ollama requeririan conversion a GGUF, no publicada oficialmente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiWu-code-1.0-Ultra-90.3b | 90,3B | no disponible | zh (tradicional, Taiwan) | Apache 2.0 | Gated en Hugging Face |
| Qwen2.5-Coder-32B | 32B | 128K (segun model card publica) | multilingue | Apache 2.0 | Abierto |
| DeepSeek-Coder-V2 | 236B totales (21B activos, MoE) | 128K (segun model card publica) | multilingue | licencia propia | Abierto con condiciones |
| CodeLlama-70B | 70B | 16K (segun model card publica) | multilingue | licencia Llama | Abierto con condiciones |

La comparacion es orientativa: no hay benchmarks publicados del modelo JiWu que permitan contrastar calidad de codigo frente a estas alternativas. La principal diferencia cualitativa es su especializacion en chino tradicional, un nicho que los modelos anteriores cubren solo de forma parcial.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad real frente a alternativas consolidadas.
- Documentacion muy escasa: sin arquitectura, contexto, dataset ni proceso de entrenamiento detallados, lo que dificulta la reproducibilidad y la evaluacion de riesgos.
- Sesgos conocidos: no documentados; al entrenarse con enfasis en chino tradicional y Taiwan, puede presentar sesgos regionales en terminologia y ejemplos.
- Riesgo de alucinacion: no cuantificado; como todo modelo de codigo, puede generar APIs inexistentes o fragmentos que compilan pero son incorrectos.
- Limitacion idiomatica: declarado unicamente para chino (zh), lo que restringe su uso en equipos multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated), lo que anade un paso de aceptacion de condiciones y puede limitar la redistribucion automatizada.
- Modelo base de 62.1B: la relacion exacta entre el base y esta variante Ultra no esta documentada, lo que complica la trazabilidad de los datos de entrenamiento.
- Fecha de creacion futura (2026-11-27): conviene verificar la autenticidad y vigencia del repositorio antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-code-1.0-Ultra-90.3b
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-code-1.0-Pro-62.1b
- Perfil del autor: https://huggingface.co/KRxEspork-JiWu
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
