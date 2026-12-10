# miyuki17/openevo-h136-qwen25-7b-webshop-lora

## Resumen

OpenEvo H1.36 Qwen2.5-7B WebShop LoRA es un adaptador PEFT de tipo LoRA, con rango 4, entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Lo publica el usuario miyuki17 dentro del programa OpenEvo, un conjunto de artefactos de investigación sobre agentes que operan en entornos de compra simulados. El adaptador se ha entrenado exclusivamente con 31 trayectorias exitosas autogeneradas por el propio modelo base congelado en el benchmark WebShop, mediante un procedimiento denominado SD-LoRA continual SFT.

El interés del artefacto no reside en su rendimiento, sino en su valor metodológico: se publica como resultado negativo explícito. En la evaluación acotada, el modelo base congelado obtiene una puntuación media de 0,053625 y el adaptador de 0,050000, una diferencia de -0,003625 sin mejora agregada. El autor lo declara material de reproducibilidad y análisis de fallos, no un modelo para producción.

El repositorio contiene solo los pesos del adaptador (adapter_model.safetensors), su configuración, un manifiesto de release con checksums SHA-256 y la licencia Apache 2.0. No incluye los pesos del modelo base, el corpus de WebShop, las trayectorias en bruto ni registros de entrenamiento. El tamaño del repositorio es de 0,0 GB, coherente con un adaptador de rango 4 sobre dos módulos de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre q_proj y v_proj |
| Parametros totales | No disponible (el adaptador no declara recuento; el base Qwen2.5-7B-Instruct tiene 7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador (heredada del base Qwen2.5-7B-Instruct, 32.768 tokens segun la familia Qwen2.5) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en bfloat16; admite combinacion con cuantizaciones del base no documentadas) |
| Idiomas soportados | Ingles y chino segun la model card; el campo de idiomas del repo indica solo en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA), con adapter_config.json y release_manifest.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atención completa y RoPE, en su revision fijada a09a35458c702b33eeacc393d103063234e8bc28. La intervención LoRA tiene rango 4 y alpha 4, con matrices de bajo rango insertadas únicamente en las proyecciones q_proj y v_proj de la atención. El entrenamiento consistió en 1 época y 8 pasos de optimización con learning rate 2e-4 en bfloat16, semilla 1993, sobre 31 trayectorias exitosas generadas por el propio modelo base congelado en ocho identidades de tarea de WebShop. La pérdida de entrenamiento registrada fue de 0,9815858900547028, con un tiempo de 10,28 segundos y un pico de memoria de 16.399.336.448 bytes en una NVIDIA GeForce RTX 5090.

No se documenta RLHF, DPO ni decodificación especulativa. La innovación metodológica es el esquema SD-LoRA de SFT continuo con datos autogenerados y filtrados por éxito, junto con un riguroso control de procedencia: los cuatro shards de pesos locales, la configuración, el índice y el tokenizer se verificaron contra la revisión fijada de Hugging Face antes de la publicación. La evaluación usó ocho identidades de tarea disjuntas de WebShop y cuatro rollouts deterministas por tarea y brazo, con 32 intentos válidos por brazo y contratos de prompt y acción idénticos.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, heredados del base Qwen2.5-7B-Instruct.
- Ejecución de tareas de agente en el entorno WebShop: selección de productos, búsqueda y acciones de compra simuladas.
- Formato de salida orientado a acciones dentro de un contrato de prompt y acción fijo, tal como se usó en la evaluación.
- Soporte multilingüe limitado a inglés y chino según la model card.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento explícito con etiquetas think.
- No se documenta soporte de razonamiento multi-paso más allá del bucle de agente del benchmark.

## Casos de uso

- Reproducción de experimentos de aprendizaje continuo: el adaptador permite repetir el pipeline SD-LoRA sobre la revisión exacta del base y comparar con los resultados publicados, gracias al manifiesto con checksums.
- Análisis de fallos en agentes: sirve para estudiar por qué una mejora en el conjunto de entrenamiento no se traduce en mejora agregada, comparando las cuatro tareas con recompensa positiva en cada brazo.
- Docencia e investigación sobre LoRA de bajo rango: con rango 4 y solo dos módulos objetivo, es un ejemplo compacto y barato de adaptación parameter-efficient para estudiar dinámicas de olvido catastrófico.
- Validación de infraestructura de evaluación: los 32 intentos por brazo con decodificación determinista permiten verificar pipelines de evaluación de agentes antes de escalar a modelos mayores.
- Estudio de procedencia y trazabilidad de artefactos: el release_manifest.json y la verificación contra la revisión del base son un caso práctico de publicación reproducible de checkpoints.
- Pruebas de integración con PEFT y Transformers: el código de carga con PeftModel.from_pretrained sirve para validar entornos de inferencia antes de desplegar adaptadores en producción.
- No es adecuado para atención al cliente, generación de código en producción ni sistemas de compra reales, según advierte el propio autor.

## Benchmarks y rendimiento

| Brazo | Intentos validos | Puntuacion media de tarea | Positivos cualificados |
|---|---:|---:|---:|
| Base congelado | 32 / 32 | 0,053625 | 4 |
| LoRA de auto-evolucion | 32 / 32 | 0,050000 | 4 |
| Diferencia | — | -0,003625 | 0 |

La recompensa no nula se desplazó de una identidad de tarea en el brazo base a otra distinta en el brazo con adaptador. El autor subraya que esto no constituye evidencia de mejora agregada, robustez, retención ni transferencia. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa menos de 0,1 GB; el requisito dominante es el modelo base Qwen2.5-7B-Instruct.
- Inferencia del base en bfloat16: aproximadamente 15-16 GB de VRAM, en línea con el pico de 16.399.336.448 bytes registrado durante el entrenamiento en una RTX 5090.
- GPU recomendadas: NVIDIA RTX 5090, RTX 4090, A100 40 GB, H100 80 GB para bfloat16 sin cuantizar.
- En GPU de consumo con 24 GB (RTX 3090, 4090) cabe en bfloat16; en 16 GB es necesario cuantizar el base a 8 bits o 4 bits.
- Opciones de despliegue: Transformers con PEFT (ruta documentada por el autor), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp u Ollama si se fusiona el adaptador en un GGUF.
- Latencia y throughput: no disponibles; solo se documenta un tiempo de entrenamiento de 10,28 segundos para 8 pasos en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenEvo H1.36 LoRA (este) | Adaptador rango 4 sobre 7,6 B | No disponible | 0,050000 de media en 32 intentos | Apache 2.0 | Hugging Face, 15 descargas |
| Qwen2.5-7B-Instruct (base congelado) | 7,6 B | 32.768 tokens | 0,053625 de media en 32 intentos | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Alternativas LoRA para WebShop | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros adaptadores comparables en la información proporcionada, por lo que la comparativa se limita al par base-adaptador del mismo estudio.

## Limitaciones y advertencias

- Resultado negativo: el adaptador no mejora al base en la evaluación acotada y el autor lo declara explícitamente como material de análisis de fallos.
- Evaluación de alcance muy reducido: 8 tareas y 32 intentos por brazo, insuficiente para inferencias sobre generalización, robustez o retención.
- Riesgo de alucinación y de comportamiento errático en entornos fuera de WebShop, al no haberse validado en otros dominios.
- Idiomas limitados a inglés y chino; no hay evidencia de calidad en castellano.
- No se documentan sesgos específicos, pero hereda los del base Qwen2.5-7B-Instruct.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el base Qwen2.5-7B-Instruct tiene sus propios términos que deben respetarse por separado.
- El repositorio no redistribuye el corpus de WebShop ni las trayectorias, por lo que la reproducción completa requiere obtener esos datos por otras vías y respetar su procedencia.
- El autor desaconseja su uso en sistemas de compra, decisión o producción reales.
- El estado interno del artefacto figura como LEGACY_UNRESOLVED en la gobernanza de OpenEvo, lo que indica que su identidad canónica aún no está resuelta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miyuki17/openevo-h136-qwen25-7b-webshop-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Colección OpenEvo WebShop: https://huggingface.co/collections/miyuki17/openevo-webshop-6a91a3b9f4b19ace3f777e30
- Repositorio de gobernanza OpenEvo (commit bb57c88eb5de3036dee3ea9b095bc550dd6882c8): https://github.com/mykcs/openevo-experiment
- Estándar de lenguaje OpenEvo (commit a1994980f16a922374f25442a599031825b2cf03): https://github.com/mykcs/openevo-experiment
- Commit de la implementación upstream de SD-LoRA: 8bacded6eb44786db071f66fb90a (sin URL publicada en la información disponible)
