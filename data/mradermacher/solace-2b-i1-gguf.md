# mradermacher/Solace-2B-i1-GGUF

## Resumen

Solace-2B-i1-GGUF es la colección de cuantizaciones GGUF, generadas con imatrix, del modelo conversacional Solace-2B de proman007. El trabajo de cuantización lo firma mradermacher, un conocido publicador de versiones GGUF optimizadas para inferencia local. El modelo original está afinado para diálogo empático, apoyo emocional y conversación centrada en la persona, con un pipeline de SFT seguido de DPO sobre datasets de salud mental y diálogo empático.

El modelo base es un transformer denso de 1.881.825.088 parámetros (aproximadamente 2B), construido sobre la familia Qwen 3.5 según la etiqueta `qwen3_5` de la model card, aunque no se detalla la arquitectura exacta ni la longitud de contexto en la información disponible. La licencia Apache 2.0 y el enfoque "commercial-friendly" lo hacen atractivo para productos que necesitan un asistente conversacional sensible sin depender de APIs externas.

Su relevancia práctica radica en que las cuantizaciones i1 (imatrix) permiten ejecutar el modelo en hardware de consumo, desde portátiles con poca VRAM hasta GPUs de gama media, manteniendo un tamaño de entre 0,9 GB y 1,7 GB según el nivel de cuantización. Es una opción realista para prototipos de acompañamiento emocional, chatbots de apoyo y aplicaciones de bienestar digital con despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen 3.5, según etiqueta `qwen3_5`; detalles no disponibles) |
| Parámetros totales | 1.881.825.088 (~2B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; además de fichero imatrix |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo original en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_5`, que sugiere una base de la familia Qwen 3.5, y del recuento real de parámetros (1.881.825.088). Se trata de un transformer denso, no de un modelo MoE, ya que no se declaran parámetros activos. Tampoco se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto nativa.

El entrenamiento del modelo base combina SFT y DPO, según las etiquetas `sft` y `dpo`. Los datasets empleados son ShenLab/MentalChat16K, Estwld/empathetic_dialogues_llm, vnovaai/VNOVA_AI_EMOTIONAL_SUPPORT_DATASET_V1 y HuggingFaceTB/smoltalk. Esta mezcla apunta a un ajuste orientado a diálogo empático y apoyo emocional, complementado con datos de conversación general de smoltalk para mantener fluidez y variedad. No se indica el número de tokens de entrenamiento ni la composición exacta de cada dataset.

La contribución técnica de este repositorio concreto es la cuantización con imatrix (importance matrix), que mejora la calidad de las cuantizaciones de baja precisión frente a las estáticas. El autor incluye un fichero imatrix para que otros puedan generar sus propias cuantizaciones y enlaza a las versiones estáticas en un repositorio separado.

## Capacidades

- Generación de texto conversacional en inglés con tono empático y de apoyo.
- Diálogo multi-turno orientado a escucha activa, reformulación y acompañamiento emocional.
- Respuestas de apoyo en situaciones de estrés, ansiedad o malestar emocional, dentro de los límites de un modelo de lenguaje.
- Conversación general gracias a la inclusión de smoltalk en el entrenamiento.
- Capacidad de reflexión y reformulación de los sentimientos del usuario (etiqueta `reflection-companion`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas al inglés declarado.

## Casos de uso

- Prototipos de acompañamiento emocional: el modelo puede mantener conversaciones de apoyo en inglés con un tono empático, adecuado para validar productos de bienestar digital antes de invertir en modelos mayores.
- Chatbot de escucha activa en aplicaciones de salud mental: gracias al entrenamiento con MentalChat16K y Empathetic Dialogues, puede gestionar diálogos de contención y reformulación, siempre con supervisión humana y avisos claros de que no sustituye a un profesional.
- Asistente de diario personal: integrado en una app de journaling, puede responder a las entradas del usuario con reflexiones empáticas y preguntas abiertas, ejecutándose localmente en el dispositivo.
- Despliegue en local para privacidad: al ser GGUF de ~1-2 GB, puede correr en portátiles y equipos sin GPU dedicada mediante llama.cpp u Ollama, lo que permite procesar conversaciones sensibles sin enviar datos a la nube.
- Módulo de respuestas empáticas en sistemas de atención al cliente: puede generar borradores de respuesta con tono humano para que un agente los revise, reduciendo el tiempo de redacción en consultas delicadas.
- Investigación en IA centrada en el humano: sirve como baseline ligero y reproducible para experimentos de diálogo empático, evaluación de sesgos y estudios de seguridad conversacional en entornos académicos.
- Filtro o preprocesado de conversaciones: puede clasificar y reformular mensajes de usuarios en pipelines de moderación o triaje emocional antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,0-1,5 GB para cuantizaciones IQ1-IQ3; 1,3-1,5 GB para Q4; 1,5-1,8 GB para Q5-Q6. El fichero GGUF más pequeño ocupa 0,9 GB y el mayor 1,7 GB.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque para un modelo de este tamaño la GPU es sobredimensionada.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU dedicadas modernas e incluso en iGPU con memoria unificada suficiente.
- Despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo original en safetensors, transformers con vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica, un modelo de 2B cuantizado a Q4 suele generar decenas de tokens por segundo en CPU moderna y cientos en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Solace-2B (este) | ~1,88B | No disponible | Apache 2.0 | Diálogo empático y apoyo emocional | GGUF y safetensors en HF |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (según versión) | Apache 2.0 | Instrucciones generales | Muy extendido, múltiples formatos |
| Gemma-2-2B-it | ~2,6B | 8K | Gemma License | Instrucciones generales | Amplia disponibilidad |
| Phi-3-mini (3.8B) | ~3,8B | 4K-128K según variante | MIT | Razonamiento e instrucciones | Amplia disponibilidad |

La comparación es orientativa: no hay datos de benchmarks de Solace-2B que permitan contrastar calidad frente a estos modelos. La ventaja diferencial de Solace-2B es su especialización en diálogo empático y su licencia Apache 2.0, mientras que alternativas como Gemma-2-2B-it tienen términos de uso más restrictivos y Qwen2.5-1.5B-Instruct ofrece un contexto mayor documentado.

## Limitaciones y advertencias

- Modelo especializado en diálogo empático: no es adecuado como asistente general de código, matemáticas o razonamiento complejo.
- Riesgo de alucinación inherente a un modelo de ~2B; puede inventar información o dar consejos inexactos, especialmente en temas de salud.
- No sustituye a profesionales de la salud mental: cualquier producto basado en este modelo debe incluir avisos, derivación a recursos profesionales y mecanismos de escalado ante riesgo.
- Sesgos potenciales derivados de los datasets de entrenamiento (MentalChat16K, Empathetic Dialogues y otros), no evaluados en la información disponible.
- Idioma limitado al inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada; conviene verificar experimentalmente el límite real antes de diseñar conversaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor original no ofrece garantías ni auditorías de seguridad.
- Las cuantizaciones de muy baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- El repositorio tiene muy pocas descargas y likes en el momento de la ficha, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Solace-2B-i1-GGUF
- Modelo base: https://huggingface.co/proman007/Solace-2B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Solace-2B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Solace-2B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Dataset MentalChat16K: https://huggingface.co/datasets/ShenLab/MentalChat16K
- Dataset Empathetic Dialogues LLM: https://huggingface.co/datasets/Estwld/empathetic_dialogues_llm
- Dataset VNOVA AI Emotional Support: https://huggingface.co/datasets/vnovaai/VNOVA_AI_EMOTIONAL_SUPPORT_DATASET_V1
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
