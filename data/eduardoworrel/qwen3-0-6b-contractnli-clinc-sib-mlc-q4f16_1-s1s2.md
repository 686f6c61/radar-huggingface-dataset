# eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-MLC-q4f16_1-S1S2

## Resumen

Qwen3-0.6B-ContractNLI-CLINC-SIB-MLC-q4f16_1-S1S2 es una compilación especializada del modelo base Qwen3-0.6B de Alibaba Cloud, publicada por el desarrollador eduardoworrel. No es un modelo de propósito general, sino un clasificador de decisiones tipadas ("typed decisions") que combina tres tareas de NLP: inferencia de lenguaje natural sobre contratos (ContractNLI), clasificación de intenciones con detección de fuera de dominio (CLINC150) y clasificación temática multilingüe (SIB-200). El modelo incorpora además una separación entre "System 1" y "System 2" (pensamiento rápido y lento), inspirada en la idea de margin gate de CT0 de Alias Robotics.

La build que nos ocupa está empaquetada para WebLLM 0.2.86 sobre MLC LLM, con cuantización q4f16_1 (4 bits simétricos, grupo 32) y ejecución en WebGPU. El autor indica explícitamente que la build de referencia es la versión GenAI int4 (ONNX), y que esta versión WebLLM solo debe usarse si la aplicación ya integra WebLLM 0.2.86. El repositorio ocupa 0,4 GB e incluye los pesos MLC, la configuración de chat, el tokenizer y una librería WASM precompilada.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de despliegue de un modelo de 0,6B en el navegador mediante WebGPU; por otro, expone de forma transparente las diferencias de comportamiento entre la cuantización de MLC y la de ONNX GenAI sobre las mismas tareas, un dato poco habitual en model cards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabezas de clasificación fusionadas vía LoRA; runtime MLC LLM / WebLLM |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (prompts), prefill chunk de 1024 |
| Tipos de cuantizacion | q4f16_1 (4 bits simétricos, grupo 32, activaciones fp16) |
| Idiomas soportados | no disponibles; las tareas cubren inglés (ContractNLI, CLINC150, SIB-200 EN) y portugués (SIB-200 PT) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | MLC (`params_shard_*.bin`, `tensor-cache.json`, `mlc-chat-config.json`) + `model-lib.wasm` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. Sobre él se aplicaron adaptadores LoRA para tres tareas de clasificación (ContractNLI, CLINC150 y SIB-200) y posteriormente se fusionaron con los pesos base en bf16. La build final se obtuvo con `mlc_llm convert_weight --quantization q4f16_1` y una `gen_config` con contexto de 4096 tokens y prefill chunk de 1024 para alinearse con la librería WASM precompilada de `mlc-ai/binary-mlc-llm-libs`.

La innovación principal es el esquema "S1S2" (System 1 / System 2) con decisiones tipadas y una compuerta de margen (margin gate) inspirada en CT0 de Alias Robotics. En la práctica, el modelo no genera texto libre: responde eligiendo entre opciones fijas definidas por el manifiesto de la tarea, y la lectura se hace sobre los logits del token de la opción (" A", " B", " Yes", " No"). Los datos de entrenamiento son ContractNLI (CC BY 4.0), CLINC150 (CC BY 3.0) y SIB-200 (CC BY-SA 4.0); no se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO. La licencia CC BY-SA 4.0 del conjunto resultante deriva del ShareAlike de SIB-200.

## Capacidades

- Clasificación de relaciones contractuales (entailment, contradiction, not mentioned) sobre hipótesis en ContractNLI.
- Clasificación de intenciones con detección de fuera de dominio (out-of-scope) en CLINC150.
- Clasificación temática multilingüe (SIB-200) con soporte al menos para inglés y portugués.
- Decisiones tipadas con salida estructurada: `choice`, `confidence` y `margin`.
- Lectura por logits de etiqueta, compatible con runtimes que solo exponen logits (WebLLM).
- Separación System 1 / System 2 con compuerta de margen para decidir cuándo escalar la decisión.
- Ejecución local en navegador mediante WebGPU, sin backend servidor.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso general; su alcance es la clasificación cerrada por manifiesto.

## Casos de uso

- Revisión automatizada de contratos: dado un NDA y una hipótesis, el modelo devuelve entailment, contradiction o not mentioned, útil para triaje previo en herramientas legales que ya corren WebLLM.
- Enrutado de consultas en asistentes conversacionales: CLINC150 permite clasificar la intención del usuario y detectar consultas fuera de dominio antes de derivarlas a un LLM mayor.
- Moderación de alcance en chatbots: la detección out-of-scope evita que el sistema responda a peticiones fuera de su ámbito declarado.
- Clasificación temática de documentos multilingües (inglés y portugués) para etiquetado de corpus o enrutado por idioma y tema.
- Procesamiento en el navegador con privacidad por diseño: al ejecutarse en WebGPU, los textos no salen del dispositivo, adecuado para contratos o datos personales.
- Prototipado rápido de clasificadores especializados sin infraestructura GPU: la build WASM se integra en aplicaciones web existentes que ya usan `@mlc-ai/web-llm`.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de q4f16_1 frente a int4 GenAI en tareas de clasificación cerrada.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan esta build con la versión sin cuantizar (fp32 en PyTorch) y con la build GenAI int4, sobre ítems de desarrollo (no de test). La columna "this build = unquantized" indica coincidencia de respuesta.

| Tarea | Ítems | Esta build vs. sin cuantizar | GenAI int4 vs. sin cuantizar | Esta build vs. GenAI (logits) | Esta build vs. GenAI (cabeza) | Mediana ms/decisión |
|---|---|---|---|---|---|---|
| CLINC150 out-of-scope | 30 | 14/30 | 23/30 | 9/30 | 17/30 | 563 |
| ContractNLI | 20 | 20/20 | 9/20 | 9/20 | 5/20 | 3609 |
| SIB-200 inglés | 20 | 18/20 | 19/20 | 19/20 | 18/20 | 111 |
| SIB-200 portugués | 20 | 20/20 | 19/20 | 19/20 | 18/20 | 131 |

El autor advierte que CLINC150 no es recomendable en este formato: con los pesos de 4 bits, la diferencia de logits Yes/No se desplaza hacia "Yes" en unos 3 logits en casi todos los ítems, lo que provoca respuestas "out of scope" casi siempre. El mismo sesgo aparece en las builds WebLLM y LiteRT y en la build oficial `mlc-ai/Qwen3-0.6B-q4f16_1-MLC` del modelo base (+6), lo que apunta a la cuantización simétrica de 4 bits más que al entrenamiento. En ContractNLI y SIB-200, esta build coincide con el modelo sin cuantizar en 58 de 60 ítems. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,4 GB; la inferencia q4f16_1 requiere del orden de 0,4-0,6 GB de memoria de GPU, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte WebGPU; el autor valida en Apple M2 Pro con Chrome.
- Cabe en GPU consumer: sí, por tamaño; el límite real es el soporte WebGPU del navegador (Chrome/Edge en Windows, macOS y ChromeOS; soporte limitado en Linux y Android).
- Despliegue: WebLLM 0.2.86 (`@mlc-ai/web-llm`) con WebGPU; también es posible usar MLC LLM nativo, aunque no se documenta.
- Latencia observada (Apple M2 Pro, Chrome): 111-131 ms por decisión en SIB-200, 563 ms en CLINC150 y 3609 ms en ContractNLI (prompts largos de contrato).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-0.6B specialist, WebLLM q4f16_1) | 0,6B | 4096 | Clasificación cerrada (ContractNLI, CLINC150, SIB-200) | CC BY-SA 4.0 | Hugging Face, WebLLM |
| eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2 | 0,6B | no disponible | Igual, formato ONNX GenAI int4 | CC BY-SA 4.0 | Hugging Face (build de referencia) |
| mlc-ai/Qwen3-0.6B-q4f16_1-MLC | 0,6B | no disponible | Generación de texto general | Apache-2.0 | Hugging Face, WebLLM |
| Qwen/Qwen3-0.6B (base) | 0,6B | 32768 (modelo base Qwen3) | Generación de texto general | Apache-2.0 | Hugging Face |

La comparación relevante no es de rendimiento bruto sino de formato y fidelidad: la build GenAI int4 es la referencia del autor y rinde mejor en CLINC150 (23/30) pero peor en ContractNLI (9/20); esta build WebLLM es más fiel al modelo sin cuantizar en ContractNLI y SIB-200. El modelo base oficial en MLC muestra el mismo sesgo Yes/No, lo que confirma que el problema es de cuantización, no del ajuste fino.

## Limitaciones y advertencias

- CLINC150 no es fiable en este formato: el sesgo hacia "Yes" provoca respuestas "out of scope" casi sistemáticas; el autor lo desaconseja explícitamente.
- La lectura por logits de etiqueta y la cabeza entrenada discrepan con frecuencia (CLINC150 14/30, ContractNLI 14/20 frente a GenAI), por lo que esta build no es una copia de la referencia.
- En preguntas de elección libre, la lectura de la letra sin espacio inicial puede fallar; debe usarse siempre el manifiesto de la tarea para fijar el orden de opciones.
- Solo se validan los idiomas de las tareas (inglés y portugués); no hay evaluación multilingüe general.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto libre), pero riesgo de clasificación errónea por calibración de logits.
- Licencia CC BY-SA 4.0: obliga a compartir bajo la misma licencia las obras derivadas y a mantener la atribución de SIB-200, ContractNLI, CLINC150 y del modelo base.
- Dependencia estricta de WebLLM 0.2.86 y de la librería WASM precompilada; cambios de versión pueden romper la compatibilidad.
- Los benchmarks publicados son de desarrollo (no de test) y con tamaños de muestra pequeños (20-30 ítems), por lo que la incertidumbre es alta.
- No apta para generación de texto, agentes, tool calling ni razonamiento multi-paso; su uso fuera de las tres tareas del manifiesto no está soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-MLC-q4f16_1-S1S2
- Build de referencia (ONNX GenAI int4): https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Build oficial MLC del base: https://huggingface.co/mlc-ai/Qwen3-0.6B-q4f16_1-MLC
- Repositorio del runtime S1S2: https://github.com/eduardoworrel/s1s2
- WebLLM / MLC LLM: https://github.com/mlc-ai/web-llm
- Librerías precompiladas MLC: https://github.com/mlc-ai/binary-mlc-llm-libs
- ContractNLI: https://stanfordnlp.github.io/contract-nli/
- CLINC150: https://github.com/clinc/oos-eval
- SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Pointer head y receta de entrenamiento (Kev): https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
