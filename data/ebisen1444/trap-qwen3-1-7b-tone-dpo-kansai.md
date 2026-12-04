# ebisen1444/trap-qwen3-1.7b-tone-dpo-kansai

## Resumen

`trap-qwen3-1.7b-tone-dpo-kansai` es un adaptador LoRA (QLoRA) entrenado con DPO/RPO sobre el modelo base Qwen3-1.7B-Base, desarrollado por el usuario ebisen1444 en el contexto de un taller ("traP QLoRA Workshop"). Su objetivo no es mejorar capacidades generales del modelo, sino ajustar el tono de las respuestas para que se expresen en dialecto japonés de Kansai (関西弁), partiendo de un adaptador SFT previo del mismo autor.

El adaptador se ha entrenado con 250 pares de preferencia (160 generales y 90 de un dominio denominado CS) donde la respuesta "elegida" está en Kansai y la "rechazada" en japonés estándar. Utiliza la variante RPO de DPO con una combinación de pérdida sigmoide y pérdida SFT, y está pensado como material didáctico para un taller de ajuste fino con Unsloth y TRL.

Se trata de un artefacto muy pequeño (0,2 GB de repositorio, adaptador PEFT sobre un modelo de 1.700 millones de parámetros) con 18 descargas y sin likes en el momento de la consulta. Su relevancia es acotada: demuestra un flujo completo de SFT + DPO para control de estilo en un modelo pequeño y en un único idioma (japonés), y sirve como ejemplo reproducible de ajuste de tono con técnicas de preferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer decoder-only Qwen3-1.7B-Base |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); tamaño del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (Qwen3-1.7B-Base soporta contexto nativo; el entrenamiento usó MAX_LENGTH=640) |
| Tipos de cuantizacion | QLoRA implica cuantización del base durante entrenamiento; formatos de inferencia disponibles no especificados |
| Idiomas soportados | Japonés (ja); el ajuste de tono se centra en dialecto de Kansai |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3-1.7B-Base |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B-Base, un transformer decoder-only de 1.700 millones de parámetros. El ajuste se realiza en dos etapas: primero un SFT (`ebisen1444/trap-qwen3-1.7b-tone-sft`) y después un entrenamiento de preferencias con RPO (una variante de DPO que combina la pérdida sigmoide clásica con una pérdida SFT, con pesos `loss_weights=[1.0, 3.0]`). Los hiperparámetros documentados son `lr=1.2e-4`, `beta=0.20`, 75 pasos, `MAX_LENGTH=640` y `MAX_PROMPT_LENGTH=320`, sobre 250 pares de preferencia (chosen=Kansai vs rejected=japonés estándar; 160 generales y 90 de dominio CS).

La innovación técnica principal es de proceso, no de arquitectura: se usa QLoRA (cuantización del base durante el entrenamiento) con las librerías Unsloth y TRL, lo que permite entrenar en una GPU Tesla T4. El dataset de preferencias (`ebisen1444/trap-qwen3-1.7b-tone-data`) está orientado exclusivamente a la transferencia de estilo dialectal, no a mejorar razonamiento, código o conocimiento factual. No se documenta número de tokens de entrenamiento del base ni composición del corpus original de Qwen3-1.7B-Base.

## Capacidades

- Generación de texto conversacional en japonés con tono dialectal de Kansai.
- Control de estilo: el adaptador desplaza la distribución de respuestas hacia registros coloquiales de Kansai frente al japonés estándar.
- Conversación multi-turno (heredada del base, aunque el entrenamiento se centra en pares prompt-respuesta).
- Cumplimiento de parada de secuencia: la evaluación reporta 15/15 y 12/12 paradas limpias con `<|endoftext|>`.
- Capacidades generales de Qwen3-1.7B-Base (comprensión lectora, generación, matemáticas básicas) potencialmente preservadas, aunque no evaluadas de forma independiente en la información disponible.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en este adaptador.
- Capacidades multilingües: limitadas al japonés según la model card; no se reportan evaluaciones en otros idiomas.

## Casos de uso

- Prototipado de personajes conversacionales: el adaptador permite dotar a un chatbot de un registro dialectal de Kansai coherente, útil para demos de videojuegos, VTubers o asistentes con personalidad regional.
- Talleres y formación en ajuste fino: sirve como ejemplo reproducible de pipeline SFT + DPO con Unsloth y TRL sobre una GPU T4, con hiperparámetros y dataset publicados.
- Investigación en control de estilo: permite estudiar cómo DPO/RPO modifica el registro lingüístico sin reentrenar el modelo base, comparando adaptadores con y sin preferencias.
- Generación de diálogo localizado para medios japoneses: producción de guiones o respuestas con sabor local para contenido dirigido a la región de Kansai.
- Evaluación de técnicas de preferencia: al publicar métricas de benchmark CS y evaluación held-out, sirve para comparar variantes de DPO/RPO en modelos pequeños.
- Experimentación con adaptadores de bajo coste: al requerir solo un adaptador de 0,2 GB sobre un base de 1.7B, es viable en entornos con recursos limitados para pruebas de concepto.
- Sustitución de tono en asistentes existentes: puede combinarse con el base Qwen3-1.7B para ajustar el registro de un asistente ya desplegado sin cambiar el modelo subyacente.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card, medidos en una Tesla T4:

| Benchmark | Resultado | Detalle |
|---|---|---|
| CS Benchmark 15 / Persona | 7/15 (46,7 %) | TM 4/5, SKI 1/5, Hamming 2/5 |
| Paradas EOS (CS Benchmark 15) | 15/15 | Marcadores CS 1,67; marcadores Gen 0,83 |
| Tiempo de ejecución CS Benchmark 15 | 311,9 s | En Tesla T4 |
| Held-out Eval 12 | 12/12 paradas EOS limpias | 3/6 casos CS resueltos en persona |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-1.7B en FP16 requiere aproximadamente 3,4 GB solo para pesos; en 8 bits unos 1,7 GB y en 4 bits alrededor de 1 GB, más overhead de contexto y KV cache (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 con contexto moderado; Tesla T4 (16 GB) es la GPU usada por el autor para evaluación.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y similares, especialmente con cuantización de 4 u 8 bits.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen3-1.7B-Base y aplicar el adaptador mediante `peft`; es compatible con vLLM (soporte de adaptadores LoRA), TGI, llama.cpp (previa fusión y conversión a GGUF), Ollama (previa fusión) y transformers + peft.
- Latencia y throughput: no disponibles; el único dato es el tiempo de 311,9 s para 15 prompts en T4, que incluye generación completa y no permite derivar throughput de forma fiable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trap-qwen3-1.7b-tone-dpo-kansai | 1,7B (adaptador) | No disponible | Control de tono Kansai vía DPO/RPO | Apache 2.0 | Hugging Face (18 descargas) |
| Qwen/Qwen3-1.7B-Base | 1,7B | Contexto nativo de Qwen3 (no detallado aquí) | Modelo base generalista | Apache 2.0 | Hugging Face (ampliamente usado) |
| trap-qwen3-1.7b-tone-sft | 1,7B (adaptador) | No disponible | SFT previo de tono, sin DPO | Apache 2.0 (presumible, no confirmado) | Hugging Face (mismo autor) |
| Adaptadores de estilo comparables | Variable | Variable | Ajuste de registro/dialecto | Variable | No disponible |

No se dispone de comparativas de rendimiento con otros adaptadores de estilo en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para japonés y para el dialecto de Kansai; su uso en otros idiomas o registros puede degradar la calidad.
- Riesgo de alucinación heredado del base Qwen3-1.7B, agravado por el foco en estilo sobre contenido: el modelo puede priorizar el tono frente a la exactitud factual.
- Los resultados del benchmark CS son modestos (7/15 en persona, 1/5 en SKI), lo que sugiere que la transferencia de estilo no es completa ni robusta en todos los subtipos evaluados.
- El entrenamiento usó solo 250 pares de preferencia y 75 pasos; el adaptador puede sobreajustar al dataset y generalizar mal fuera de los dominios cubiertos.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad; el tono coloquial de Kansai puede incluir expresiones informales no adecuadas para contextos formales.
- Aunque la licencia del adaptador es Apache 2.0, el uso comercial debe verificar también la licencia del modelo base Qwen3-1.7B-Base y de los datos de preferencia.
- Es un artefacto de taller con muy poca adopción (18 descargas, 0 likes) y sin mantenimiento documentado; no se recomienda para producción sin validación adicional.
- Requiere cargar el modelo base completo; el adaptador por sí solo no es desplegable de forma autónoma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-dpo-kansai
- Adaptador SFT previo: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-sft
- Dataset de preferencias: https://huggingface.co/datasets/ebisen1444/trap-qwen3-1.7b-tone-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repositorios de las librerías usadas: https://github.com/unslothai/unsloth y https://github.com/huggingface/trl
- Paper de DPO: https://arxiv.org/abs/2305.18290
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
