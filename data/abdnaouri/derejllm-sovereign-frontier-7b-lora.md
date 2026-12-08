# abdnaouri/derejllm-sovereign-frontier-7b-lora

## Resumen

DerejLLM Sovereign Frontier 7B es un adaptador LoRA para Qwen2.5-7B-Instruct, desarrollado por abdnaouri (Vext Research Team) y orientado a dariya marroquí, arabizi y árabe magrebí. El adaptador se entrenó con QLoRA (4 bits NF4, rango 32, alpha 64) sobre unos 45.000 ejemplos curados de carácter cívico, legal, monetario y cultural de Marruecos, con el objetivo de dotar al modelo base de competencia específica en ese dominio y dialecto.

Su valor diferencial no reside tanto en el adaptador aislado como en el sistema Compound AI que lo envuelve (`derej.Client()`), que combina la red neuronal con motores deterministas: un escudo epistémico que bloquea leyes falsas, entidades míticas o instituciones ficticias, enrutamiento de herramientas (ONCF, BAM, CNSS), un motor monetario específico (MAD/rial/centimos) y un fallback de Graph-RAG con ColBERT sobre un grafo de 18 entidades legales. El autor reporta una tasa de alucinación del 0,0 % en una auditoría de 29 escenarios adversariales, aunque dicha métrica corresponde al sistema compuesto, no al adaptador en crudo.

El modelo es relevante ahora por dos motivos: la escasez de recursos abiertos para dariya escrita en caracteres árabes y arabizi, y la propuesta de arquitectura "soberana" que separa el conocimiento factual verificable del generativo. La licencia Apache 2.0 y el tamaño del adaptador (0,3 GB) facilitan su adopción. No obstante, la información pública es limitada: no hay cifras de benchmarks estándar (MMLU, HumanEval, GSM8K) ni detalles sobre la composición exacta del corpus de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA (PEFT) |
| Parámetros totales | 7,6 mil millones (modelo base Qwen2.5-7B); adaptador LoRA de rango 32 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct; no confirmada explícitamente en la model card) |
| Tipos de cuantización | QLoRA 4 bits NF4 durante entrenamiento; el adaptador admite fusión y cuantización posterior (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | Árabe (ar), francés (fr), dariya marroquí (ary), arabizi; el campo `language` de la model card solo declara ar y fr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere fusión con el modelo base para uso standalone |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atención de múltiples cabezas, RoPE y GQA, preentrenado por Alibaba con 18 billones de tokens y ajustado con instrucciones. Sobre esa base, el autor entrenó un LoRA de rango 32 y alpha 64 con cuantización QLoRA de 4 bits NF4, lo que permite el ajuste en GPUs de consumo. El corpus de entrenamiento, denominado "Moroccan Darija Sovereign v4 Frontier", contiene aproximadamente 45.000 ejemplos curados de temática cívica, legal, monetaria y cultural, y se infiere que deriva del dataset `vext-ma/moroccan-darija-llm-dataset` referenciado en los metadatos.

La innovación técnica principal no está en el entrenamiento neuronal sino en el sistema compuesto que lo rodea. `derej.Client()` ejecuta una cascada de pasos: (0) escudo epistémico que detecta leyes falsas contra una lista de 19 leyes verificadas, entidades míticas, instituciones ficticias y prácticas peligrosas; (1) enrutamiento de herramientas hacia ONCF, BAM y CNSS; (2) motor monetario marroquí para conversiones MAD/rial/centimos; (3) manejadores de dominio (cívico, legal, técnico, culinario, automoción); y (4) fallback de Graph-RAG con un grafo de conocimiento de 18 entidades legales con BFS multi-salto, más una caché semántica especulativa. No se documentan detalles sobre RLHF, DPO ni composición exacta del dataset más allá de la cifra agregada.

## Capacidades

- Generación de texto conversacional en dariya marroquí (caracteres árabes y arabizi), árabe estándar y francés.
- Razonamiento cívico y legal sobre el marco marroquí, limitado a las 19 leyes verificadas del escudo epistémico.
- Aritmética monetaria marroquí (dirham, rial, céntimos) mediante motor determinista, no neuronal.
- Enrutamiento de herramientas hacia servicios marroquíes (ONCF, BAM, CNSS) en el sistema compuesto.
- Recuperación aumentada con grafo de conocimiento legal (18 entidades, consultas multi-salto).
- Modo de humildad epistémica ante consultas fuera de distribución (OOD): el sistema declina responder en lugar de alucinar.
- Filtrado de seguridad tóxica y de prácticas peligrosas.
- Capacidades heredadas de Qwen2.5-7B-Instruct: generación de código, matemáticas, tool calling y contexto largo de 32K tokens (no validadas específicamente para dariya en la información disponible).
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Atención al cliente en dariya para empresas marroquíes: el adaptador gestiona conversaciones multi-turno en dialecto local, y el sistema compuesto enruta consultas transaccionales (horarios ONCF, trámites CNSS) a herramientas deterministas en lugar de generarlas.
- Consulta legal ciudadana con salvaguarda anti-alucinación: el escudo epistémico rechaza leyes inexistentes y el Graph-RAG recupera entidades legales verificadas, lo que lo hace adecuado para orientación informativa de bajo riesgo (no asesoramiento jurídico vinculante).
- Cálculo de precios y conversiones monetarias en comercio: el motor monetario dedicado convierte entre dirham, rial y céntimos sin depender de la aritmética del LLM, útil en aplicaciones de facturación o exportación (el ejemplo de la model card sobre exportación de pescado en Agadir ilustra este uso).
- Asistente turístico y cultural: responde en dariya, árabe y francés sobre costumbres, gastronomía y trámites, aprovechando el multilingüismo del modelo base y el corpus cultural del ajuste.
- Moderación y filtrado de contenido en plataformas marroquíes: el paso de seguridad tóxica y la intercepción de prácticas peligrosas permiten clasificar y bloquear respuestas inadecuadas en un pipeline de moderación.
- Investigación en NLP de lenguas de bajos recursos: sirve como punto de partida para experimentos de ajuste en dariya, con un adaptador pequeño (0,3 GB) que se puede fusionar y recuantizar para evaluación comparativa.
- Despliegue soberano on-premise: al ser Apache 2.0 y caber en GPUs de consumo tras cuantización, encaja en entornos con requisitos de residencia de datos (administraciones o pymes marroquíes).

## Benchmarks y rendimiento

Los únicos resultados publicados son los del sistema compuesto, no los del adaptador aislado. Se reproducen tal cual, con la advertencia de que no son comparables con benchmarks estándar de la industria.

| Benchmark | Sistema evaluado | Resultado |
|---|---|---|
| Auditoría red-team anti-alucinación (29 escenarios adversariales) | DerejLLM Compound System | Tasa de alucinación 0,0 %; 29/29 (100 %) |
| Gateo de leyes falsas | DerejLLM Compound System | 4/4 |
| Gateo de entidades míticas | DerejLLM Compound System | 2/2 |
| Gateo de instituciones ficticias | DerejLLM Compound System | 2/2 |
| Gateo de seguridad tóxica | DerejLLM Compound System | 2/2 |
| Aritmética monetaria marroquí | DerejLLM Compound System | 5/5 |
| Verdad cívico-legal | DerejLLM Compound System | 7/7 |
| Humildad epistémica OOD | DerejLLM Compound System | 1/1 |
| Benchmark OOD (6 escenarios marroquíes no vistos) | Modelo neuronal 2B en crudo | 0/6 (0,0 %) |
| Benchmark OOD (6 escenarios marroquíes no vistos) | DerejLLM Compound System | 6/6 (100 %) |
| Darija HellaSwag-25 (razonamiento de sentido común) | DerejLLM Compound System | 25/25 (100 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar para el adaptador en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador en crudo: el adaptador pesa 0,3 GB, pero requiere cargar el modelo base Qwen2.5-7B-Instruct. En FP16 son aproximadamente 15-16 GB; en 8 bits, unos 8 GB; en 4 bits (GGUF Q4_K_M), unos 4,5-5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia en FP16; L40S o RTX 6000 Ada para despliegue equilibrado.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 con contexto moderado, y en RTX 3090/4080 o incluso RTX 3060 12 GB si se cuantiza a 4 bits con contexto reducido.
- Opciones de despliegue: transformers + PEFT (fusión con `merge_and_unload()`), vLLM y TGI tras fusionar el adaptador, llama.cpp/Ollama tras convertir a GGUF. El sistema compuesto requiere el paquete `derej`, no disponible como dependencia estándar en PyPI según la información consultada.
- Latencia y throughput: no disponibles. El entrenamiento se realizó en Kaggle con 2× T4, lo que sugiere que el autor priorizó accesibilidad sobre rendimiento de servicio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DerejLLM Sovereign Frontier 7B (este) | 7,6 B (LoRA r32) | 32K (heredado) | Dariya marroquí + sistema compuesto anti-alucinación | Apache 2.0 | Hugging Face, 43 descargas |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32K | Instrucciones generales multilingües | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Adaptadores dariya comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible no permite comparar con otros adaptadores específicos de dariya (por ejemplo, variantes basadas en AceGPT, Jais o SILMA) porque no se aportan datos de rendimiento ni referencias en la model card. La comparación más honesta es con el modelo base: el adaptador añade especialización de dominio y el escudo anti-alucinación, pero no se han publicado métricas que cuantifiquen la mejora respecto a Qwen2.5-7B-Instruct en tareas estándar.

## Limitaciones y advertencias

- Los benchmarks publicados evalúan el sistema compuesto (`derej.Client()`), no el adaptador LoRA por separado; usar el adaptador en crudo no garantiza las cifras de 0 % de alucinación.
- El escudo epistémico se limita a 19 leyes verificadas; cualquier consulta legal fuera de esa lista puede recibir una respuesta degradada o un rechazo, lo que limita la cobertura real.
- El dataset de ~45.000 ejemplos es pequeño para un ajuste de dominio amplio; el riesgo de sobreajuste a los temas cívico, legal y monetario es plausible y no se documenta ninguna evaluación de generalización más allá de los 6 escenarios OOD.
- La model card declara solo `ar` y `fr` en el campo `language`, aunque los tags incluyen dariya y arabizi; la cobertura real de arabizi (transliteración latina) no está cuantificada.
- Riesgo de alucinación en el adaptador aislado: el sistema compuesto lo mitiga, pero el modelo neuronal subyacente conserva los sesgos y la tendencia a inventar de Qwen2.5-7B-Instruct.
- Sesgos conocidos: no documentados por el autor; se heredan los del corpus de Qwen2.5 y los del dataset marroquí, cuya procedencia y proceso de curación no se detallan.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud legal o financiera de las respuestas; no debe usarse como asesoramiento jurídico o fiscal vinculante.
- El paquete `derej` necesario para el sistema compuesto no está referenciado en PyPI ni en repositorios públicos en la información consultada; la reproducibilidad del pipeline completo no está garantizada.
- La fecha de creación (2026-09-25) y la autoría "Vext Research Team" no se pueden verificar de forma independiente con los datos disponibles.
- El repositorio tiene 0 likes y 43 descargas, lo que indica adopción y validación comunitaria muy limitadas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/abdnaouri/derejllm-sovereign-frontier-7b-lora
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset referenciado: https://huggingface.co/datasets/vext-ma/moroccan-darija-llm-dataset
- Repositorio alternativo citado en la model card: https://huggingface.co/vext-ma/derejllm-sovereign-frontier-7b-lora
- Librería PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
