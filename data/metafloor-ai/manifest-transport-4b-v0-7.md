# metafloor-ai/manifest-transport-4b-v0.7

## Resumen

manifest-transport-4b-v0.7 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por MetaFloor dentro de la familia Manifest v0.7. Está especializado en un único dominio de la cadena de suministro: transporte y logística, y responde preguntas de escenario (question-answering) en inglés. No es un modelo independiente, sino un ajuste fino de bajo rango que requiere cargar el modelo base para funcionar.

El adaptador se entrenó con SFT sobre 4.307 filas de preguntas y respuestas sintéticas de cadena de suministro (solo transporte y logística), con 2,8 millones de tokens por época y 2 épocas, en apenas 0,7 GPU-horas. El archivo del adaptador ocupa 122 MB y el repositorio completo 0,1 GB. La propuesta es mejorar el rendimiento del modelo base en preguntas de su área sin sacrificar el coste de despliegue: se aplica sobre un modelo de 4B parámetros y se ejecuta con decodificación voraz y modo de pensamiento desactivado.

La relevancia actual es acotada pero clara: demuestra un flujo de especialización vertical de bajo coste (menos de una GPU-hora) sobre un modelo abierto con licencia Apache-2.0, con evaluación estadística explícita (intervalos de confianza por bootstrap) y control de canarios en el juez. Su alcance es limitado: inglés, un solo dominio, datos sintéticos y sin resultados en benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B con atención lineal (flash-linear-attention) |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3.5-4B (4B parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el adaptador es compatible con el base en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 122 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer con capas de atención lineal (kernels flash-linear-attention). El LoRA tiene rango 16, alpha 16 y dropout 0,05, y se inserta en las proyecciones q_proj, k_proj, v_proj y o_proj de atención, en in_proj_qkv, in_proj_z y out_proj de la atención lineal, y en gate_proj, up_proj y down_proj del MLP. El entrenamiento se realizó con transformers 5.5.0, peft 0.20.0 y precisión bf16.

El ajuste es un SFT de una sola etapa sobre 4.307 filas de Q&A de cadena de suministro (transporte y logística únicamente) más 80 de desarrollo, con 2,8 millones de tokens por época, 2 épocas, learning rate 2e-4 y 308 pasos. La pérdida de entrenamiento (media de la ejecución) fue 1,555 y la de desarrollo al final 1,491. El coste total fue de 0,7 GPU-horas en una GPU alquilada de 24 GB o más. Las respuestas de entrenamiento las generó Claude a partir de escenarios semilla generados por código; las preguntas de test las escribió DeepSeek, de una familia distinta, para reducir el sesgo de estilo del juez.

## Capacidades

- Respuesta a preguntas de escenario (question-answering) en el dominio de transporte y logística, con cifras explícitas en el enunciado.
- Generación de texto conversacional en inglés con el system prompt de entrenamiento: "You are a senior supply chain expert. Answer correctly and concisely."
- Funcionamiento con modo de pensamiento desactivado (etiquetas think deshabilitadas mediante enable_thinking=False en la plantilla de chat).
- Decodificación voraz (do_sample=False) con hasta 1.536 tokens nuevos, que es la configuración evaluada.
- No se ha verificado soporte de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso tras el ajuste.
- Capacidades multilingües: solo inglés; no se reporta soporte de otros idiomas.
- Habilidades generales (chat, código, matemáticas, otros dominios) no fueron evaluadas tras el ajuste y pueden ser inferiores a las del modelo base.

## Casos de uso

- Análisis de escenarios logísticos con cifras dadas: el adaptador responde preguntas de transporte y logística cuando el enunciado incluye todos los números relevantes (costes, plazos, capacidades), que es exactamente el formato de los test de entrenamiento. Adecuado para consultas analíticas acotadas, no para asesoramiento operativo real.
- Asistente interno de formación en cadena de suministro: integrado en un chatbot con el system prompt de entrenamiento, sirve para resolver dudas de escenario sobre transporte y logística en inglés, con la ventaja de requerir solo el modelo base de 4B más un adaptador de 122 MB.
- Evaluación comparativa de adaptadores LoRA: el repositorio documenta un protocolo reproducible (50 preguntas retenidas, intervalos de confianza por bootstrap, control de canarios en el juez) que puede reutilizarse como plantilla para validar otros adaptadores de dominio.
- Despliegue de bajo coste en GPU de consumo: al ser un adaptador sobre un modelo de 4B en bf16, puede servirse en GPUs de 24 GB o menos con PeftModel y transformers, sin necesidad de infraestructura de gran escala.
- Prototipado de especialización vertical: sirve como referencia de un pipeline de SFT de menos de una GPU-hora para equipos que quieran crear adaptadores de dominio sobre Qwen3.5-4B con datos sintéticos.
- Filtrado y clasificación de consultas de logística: como paso previo en un pipeline mayor, puede responder consultas de escenario de su área antes de derivar el resto a un modelo generalista (el autor remite a manifest-supply-chain-4b-v0.7 para las ocho áreas).
- Docencia e investigación sobre evaluación de LLM: el diseño de test con preguntas de una familia de modelos distinta a la de las respuestas de entrenamiento y con canarios en el juez es un caso práctico para estudiar sesgos de evaluación.

## Benchmarks y rendimiento

Resultados publicados por el autor en su propio conjunto retenido de 50 preguntas de transporte y logística (puntuación 0-100, juez Claude Sonnet, decodificación voraz, pensamiento desactivado):

| Test | Modelo base | Items | Base | Este modelo | Ganancia (IC 95%) | Relativa | Mejor / igual / peor que base |
|---|---|---|---|---|---|---|---|
| Preguntas de su área (50 de QA-SC-400): transporte y logística | Qwen3.5-4B | 50 | 38,6 | 46,6 | +8,0 (+3,8 a +12,2) | +21% | 64% / 22% / 14% |

Comparación con la versión anterior de la familia, emparejada en los mismos ítems:

| Test | Comparado con | Items | Su puntuación | Este modelo | Diferencia (IC 95%) | Mejor / igual / peor |
|---|---|---|---|---|---|---|
| Preguntas de transporte y logística (50 de QA-SC-400) | Manifest v0.6 4B (manifest-orchestrator-4b) | 50 | 38,0 | 46,6 | +8,6 (+5,2 a +11,8) | 70% / 24% / 6% |

No se han publicado resultados en benchmarks públicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que solo se evaluó en sus propios conjuntos retenidos, construidos con los mismos motores que los datos de entrenamiento pero con flujos aleatorios separados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en una GPU de 24 GB o más en bf16. Un modelo base de 4B en bf16 requiere del orden de 8-10 GB de VRAM para los pesos, más KV cache y overhead; el adaptador añade 122 MB.
- GPU recomendadas: cualquier GPU con 24 GB o más para bf16 (por ejemplo, RTX 3090, RTX 4090, A10, L4, A100, H100). El autor solo confirma "1 rented GPU, 24 GB+".
- GPU de consumo: cabe previsiblemente en RTX 3090/4090 (24 GB) en bf16; en GPUs de 16 GB o menos sería necesario cuantizar el modelo base, opción no documentada por el autor.
- Opciones de despliegue: PeftModel + transformers (flujo documentado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador. Los kernels flash-linear-attention son necesarios para el entrenamiento según la model card.
- Latencia y throughput: no disponibles. La configuración evaluada usa decodificación voraz y max_new_tokens=1536.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en su área | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| manifest-transport-4b-v0.7 | Adaptador LoRA sobre Qwen3.5-4B | Base 4B + adaptador 122 MB | No disponible | 46,6 / 100 en 50 preguntas de transporte y logística | Apache-2.0 | Hugging Face (4 descargas) |
| Qwen/Qwen3.5-4B (base) | Modelo completo | 4B | No disponible | 38,6 / 100 en las mismas 50 preguntas | Apache-2.0 | Hugging Face |
| manifest-orchestrator-4b (Manifest v0.6 4B) | Adaptador LoRA sobre Qwen3.5-4B | Base 4B + adaptador | No disponible | 38,0 / 100 en las mismas 50 preguntas | Apache-2.0 (según familia) | Hugging Face |
| manifest-supply-chain-4b-v0.7 | Adaptador LoRA sobre Qwen3.5-4B | Base 4B + adaptador | No disponible | No disponible en esta ficha (cubre las ocho áreas) | Apache-2.0 (según familia) | Hugging Face |

La comparación se limita a la propia familia Manifest y al modelo base, porque el autor no reporta comparaciones con modelos de otros desarrolladores ni con benchmarks públicos.

## Limitaciones y advertencias

- Sesgo de juez: las respuestas de entrenamiento las escribió Claude y las puntuaciones las dio Claude Sonnet, por lo que el juez puede favorecer el estilo de este modelo. Las preguntas de test provienen de DeepSeek para mitigar parcialmente este sesgo.
- Cobertura de evaluación reducida: solo 50 preguntas de su propia área; para preguntas de las ocho áreas el autor remite a manifest-supply-chain-4b-v0.7.
- Sin benchmarks públicos: no hay resultados en MMLU, HumanEval, GSM8K ni similares; solo conjuntos retenidos propios construidos con los mismos motores que los datos de entrenamiento.
- Degradación potencial de habilidades generales: chat, código, matemáticas y otros dominios no se evaluaron tras el ajuste y pueden ser peores que en el modelo base.
- Datos sintéticos: los escenarios de entrenamiento son hipotéticos y las cifras no son reales; el autor advierte de que los números deben tratarse como análisis a verificar y no como asesoramiento financiero, legal u operativo.
- Idioma: solo inglés; no se reporta rendimiento en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no está documentada en la información disponible.
- Requisito de formato: el modelo espera el system prompt de entrenamiento, el modo de pensamiento desactivado y que todos los números relevantes aparezcan en el enunciado; fuera de ese formato el rendimiento no está garantizado.
- Licencia: Apache-2.0, igual que el modelo base, sin restricciones comerciales conocidas; el uso comercial está permitido según la licencia, aunque el autor no ofrece garantías sobre la exactitud de las respuestas.
- Adopción mínima: 4 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metafloor-ai/manifest-transport-4b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de la familia para las ocho áreas (referenciado en la model card): manifest-supply-chain-4b-v0.7 (repositorio de metafloor-ai en Hugging Face; URL exacta no disponible en la información proporcionada)
- Versión anterior de la familia (referenciada en la model card): manifest-orchestrator-4b (repositorio de metafloor-ai en Hugging Face; URL exacta no disponible en la información proporcionada)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
