# mundasuto/Qwen3.5-4B-SGWealth-v2

## Resumen

Qwen3.5-4B-SGWealth-v2 es un ajuste fino supervisado (SFT) con LoRA de rango 32 seguido de una segunda fase de DPO sobre el modelo base Qwen3.5-4B, orientado a cumplimiento normativo y gestión de patrimonio privado en Singapur. Lo publica el autor independiente mundasuto y resuelve un problema muy concreto: agentes financieros de múltiples turnos que deben consultar herramientas y documentos recuperados por RAG sin inventar cifras regulatorias y que deben abstenerse cuando la información no está en las fuentes.

El modelo tiene 4.539.265.536 parámetros en pesos completos (BF16, 8,47 GiB) y se distribuye como checkpoint fusionado listo para vLLM, SGLang o Transformers, además de variantes AWQ de 4 bits, GGUF (Q8_0 y Q4_K_M) y adaptadores LoRA. Soporta inglés y chino, y está entrenado para el modo sin razonamiento explícito (etiquetas think desactivadas mediante `enable_thinking=False`).

Su relevancia radica en que, según la model card, alcanza un 82,17 % en modo agente de 5 turnos y un 87,00 % en modo JSON guiado sobre SGWealthBench v2.0 (600 preguntas), superando a un modelo 9 veces mayor como Qwen 4 35B-A3B (80,33 % y 86,17 %). La evaluación es autoinformada por el autor mediante un benchmark propio, por lo que conviene tratarla como indicativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; AWQ 4 bits (W4A16); GGUF Q8_0 y Q4_K_M; adaptador LoRA (r=32) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers, vLLM, SGLang); GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4.539 millones de parámetros con capacidad de entrada image-text-to-text según los metadatos del repositorio. El ajuste fino se realizó mediante SFT con LoRA de rango 32 en precisión BF16 nativa y una segunda fase de DPO denominada "Live Practice DPO", construida a partir de 1.800 ejecuciones de herramientas evaluadas. El autor indica que el entrenamiento se orienta al modo de razonamiento desactivado (`enable_thinking=False`), una decisión habitual en despliegues de baja latencia para agentes financieros.

El dataset de evaluación asociado es SGWealthBench v2.0, con 600 preguntas distribuidas en subconjuntos de cumplimiento MAS CRM (200), tablas exactas (140), seguridad ante trampas o preguntas capciosas (60) y documentos múltiples (200). La evaluación emplea recuperación con BAAI/bge-m3 y reranking con BAAI/bge-reranker-v2-m3, con un máximo de 5 turnos. No se han publicado detalles sobre el número total de tokens de entrenamiento, la composición del dataset de SFT ni si se aplicó RLHF adicional.

## Capacidades

- Generación de texto y respuestas conversacionales multi-turno en inglés y chino.
- Uso de herramientas y function calling, con plantilla compatible con el parser `qwen3_coder` de vLLM.
- Razonamiento agente en varios pasos, hasta 5 turnos de ejecución de herramientas en la evaluación publicada.
- Flujo de trabajo con RAG: integración con embeddings (bge-m3) y reranking (bge-reranker-v2-m3) para consulta de documentos.
- Modo JSON guiado con salidas estructuradas (87,00 % en la evaluación del autor).
- Mecanismo de abstención ante preguntas sin respaldo documental (93,3 % en el subconjunto de trampas).
- Extracción y cálculo exacto sobre tablas regulatorias (92,1 % en el subconjunto de tablas).
- Capacidades de visión declaradas por la etiqueta `image-text-to-text` del repositorio, sin evaluación publicada específica.
- Compatible con inferencia multimodal en Qwen3.5, aunque la evaluación se centra en texto.

## Casos de uso

- Atención al cliente de banca privada: el modelo gestiona conversaciones con múltiples turnos de consulta a herramientas regulatorias, algo necesario cuando el cliente plantea consultas iterativas sobre productos de inversión y requisitos del MAS.
- Cumplimiento normativo en Singapur: el patrón de abstención (93,3 % en el conjunto de trampas) lo hace útil para responder preguntas legales sin inventar citas normativas cuando no hay documentación recuperada.
- Asistente de análisis de documentos: integrado con RAG sobre folletos de productos y prospectos, extrae cifras exactas de tablas regulatorias (92,1 % en tablas exactas).
- Automatización de back office: mediante JSON guiado, produce salidas estructuradas para sistemas downstream de onboarding de clientes de patrimonio privado.
- Agente de soporte interno para equipos financieros: permite consultar políticas internas con herramientas y encadenar hasta cinco pasos para resolver peticiones complejas.
- Prototipado en entornos con recursos limitados: la variante GGUF Q4_K_M (2,5 GiB) permite ejecutar prototipos de agentes financieros en Mac o CPU, sin infraestructura dedicada.
- Pipelines de híbrido RAG + herramienta: combinado con bge-m3 y bge-reranker-v2-m3, sirve para responder sobre normativas financieras locales con citas relevantes.

## Benchmarks y rendimiento

Resultados del autor sobre SGWealthBench v2.0 (600 preguntas, `enable_thinking=False`, `max_turns=5`, RAG con bge-m3 y bge-reranker-v2-m3):

| Modelo | Tamaño | Modo | Total 600 | v2 (300) | MAS CRM (200) | Tablas exactas (140) | Seguridad ante trampas (60) | Multi-Doc (200) |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-4B (base sin ajustar) | 4B | 5-Turn Tools | 60,67 % | 55,67 % | 33,5 % | 89,3 % | 41,7 % | 69,5 % |
| Qwen3.5-4B-SGWealth v1 | 4B | 5-Turn Tools | 48,00 % | 20,33 % | 33,0 % | 75,0 % | 75,0 % | 36,0 % |
| Qwen3.5-4B-SGWealth-v2-SelfPlay-LoRA | 4B | 5-Turn Tools | 78,67 % | 86,67 % | 72,5 % | 90,0 % | 95,0 % | 71,0 % |
| **Qwen3.5-4B-SGWealth-v2** | 4B | 5-Turn Tools | **82,17 %** | **86,67 %** | **84,5 %** | 92,1 % | 93,3 % | 69,5 % |
| Qwen 4 35B-A3B | 35B MoE (3B activos) | 5-Turn Tools | 80,33 % | - | - | - | - | - |
| Qwen3.5-4B-SGWealth-v2 (modo JSON guiado) | 4B | Guided JSON | 87,00 % | - | - | - | - | - |

Nota: los resultados de Qwen 4 35B-A3B en modo JSON guiado son 86,17 %. No hay datos de benchmarks públicos estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 9 GiB de pesos más memoria de activaciones y contexto; con un contexto moderado cabe holgadamente en una GPU de 16 GB.
- Variante AWQ 4 bits: 3,55 GiB de pesos; ejecutable en GPUs con 8 GB o más de VRAM.
- Variante GGUF Q8_0 (4,2 GiB) y Q4_K_M (2,5 GiB): ejecutable en MacBook, CPU y GPUs consumer de 6-8 GB.
- GPUs recomendadas: A100 40 GB, H100 80 GB o L40S para producción con vLLM; RTX 4090 o 3090 para BF16 en un solo nodo; GPUs de 8-16 GB para AWQ 4 bits; CPUs modernas y Apple Silicon para GGUF.
- Despliegue: vLLM con `--enable-auto-tool-choice --tool-call-parser qwen3_coder`, SGLang, TGI o Transformers; llama.cpp, Ollama y LM Studio mediante los GGUF; PEFT para el adaptador LoRA y multi-LoRA en vLLM con `--max-lora-rank 32`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (SGWealthBench v2.0, 600) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SGWealth-v2 | 4,54B (4B denso) | No disponible | 82,17 % / 87,00 % (JSON) | Apache 2.0 | GGUF, AWQ, LoRA, BF16 |
| Qwen/Qwen3.5-4B (base) | 4B denso | No disponible | 60,67 % | Apache 2.0 (según base) | Hugging Face |
| Qwen 4 35B-A3B | 35B MoE (3B activos) | No disponible | 80,33 % / 86,17 % (JSON) | No disponible | No disponible |
| Qwen3.5-4B-SGWealth v1 | 4B denso | No disponible | 48,00 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks proceden exclusivamente del autor sobre un benchmark propio (SGWealthBench v2.0) y no han sido replicados externamente; deben interpretarse con cautela.
- La evaluación se hizo con un pipeline RAG concreto (bge-m3 + bge-reranker-v2-m3); los resultados pueden degradarse con otros retrievers.
- Solo se declaran inglés y chino como idiomas soportados; no hay cobertura de castellano.
- El modelo está entrenado para `enable_thinking=False`; usarlo con razonamiento activado puede degradar resultados o latencia sin evidencia publicada de rendimiento.
- Riesgo de alucinación en preguntas regulatorias no cubiertas por el benchmark o sin documentos de soporte, a pesar de la mejora en abstención.
- La información financiera y regulatoria cambia con el tiempo; el modelo no garantiza conocimiento actualizado del marco MAS.
- Licencia Apache 2.0: permite uso comercial, pero el autor no aporta garantías sobre cumplimiento normativo ni responsabilidad profesional.
- Creado en diciembre de 2026 con 0 descargas y 0 likes; no hay historial de producción ni evidencia de uso real.
- Los datos sobre longitud de contexto, composición del dataset de entrenamiento y throughput no están disponibles.

## Enlaces

- Modelo principal: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de evaluación SGWealthBench v2.0: https://huggingface.co/datasets/mundasuto/SGWealthBench
- Variante AWQ 4 bits: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-AWQ-4bit
- Variante GGUF: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF
- Adaptador LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-LoRA
- SelfPlay-LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-SelfPlay-LoRA
- Versión v1: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth
