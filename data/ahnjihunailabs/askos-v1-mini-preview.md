# AhnJihunAILabs/askos-v1-mini-preview

## Resumen

Askos V1 Mini Preview es un modelo de lenguaje bilingüe (coreano e inglés) desarrollado por AhnJihunAI Labs, presentado como una prueba de concepto de entrenamiento de bajo coste: según su model card, todo el pipeline (tokenizador, pre-entrenamiento, extensión de contexto a 32K y alineación posterior) se completó por menos de 45 dólares en cómputo cloud. El modelo declara 1,65B de parámetros totales, de los cuales aproximadamente 600M son parámetros activos del backbone por token, gracias a una arquitectura híbrida con mezcla dispersa de expertos (MoE).

La arquitectura, denominada AWFT, combina capas de recurrencia lineal de memoria constante con capas de atención exacta periódicas, lo que reduce la huella de la KV-cache a unos 6,0 KiB por token en BF16 y permite una ventana de contexto de 32.768 tokens. Además, incorpora un banco de memoria episódica externa direccionable por clave, pensado para desacoplar el almacenamiento de conocimiento factual de largo plazo del escalado denso de parámetros.

Es relevante ahora por dos motivos: demuestra que es viable construir modelos bilingües con contexto largo y alineación con presupuestos mínimos, y ofrece artefactos prácticos para despliegue local, incluido un ONNX INT8 para ejecución en navegador vía WebGPU/WASM. Conviene tratarlo como un preview experimental: sus propios benchmarks internos lo sitúan por debajo de modelos pequeños consolidados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido AWFT: recurrencia lineal de memoria constante + capas de atención exacta periódicas, con MoE disperso |
| Parametros totales | 1.114.181.376 (según safetensors); la model card declara 1,65B |
| Parametros activos | Aproximadamente 600M por token (backbone) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16 (referencia); ONNX INT8 incluido en el repo |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (INT8), código custom (`trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo emplea una mezcla de secuencias híbrida de la familia AWFT: capas de recurrencia lineal con estado de tamaño constante intercaladas con capas de atención exacta que actúan como anclas periódicas. Esto mantiene una KV-cache reducida (6,0 KiB/token en BF16) sin renunciar a recuperación precisa en contextos largos. La componente MoE combina una ruta feed-forward compartida siempre activa con enrutamiento disperso top-2, de modo que el coste por token se mantiene bajo pese a la capacidad total. Sobre el backbone se integra un banco de memoria episódica factorizado y direccionable por clave.

El entrenamiento se realizó desde cero, incluyendo la construcción de un tokenizador BPE bilingüe de 65.536 tokens implementado en Rust (`PreTrainedTokenizerFast`), el pre-entrenamiento, una extensión de contexto hasta 32K y una fase de post-entrenamiento con alineación. La model card menciona una inicialización analítica multietapa propietaria y un pipeline de post-entrenamiento orientado a preservar conocimiento y evitar olvido catastrófico. No se especifican el número de tokens de entrenamiento ni la composición del dataset, y no se detalla si se usaron RLHF o DPO. El coste total declarado es inferior a 45 dólares en GPU cloud.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con plantilla de chat (`apply_chat_template`).
- Razonamiento aritmético y algebraico básico, con resultados mixtos en la evaluación del autor.
- Manejo de contexto largo: la model card reporta 100% de acierto en Needle-in-a-Haystack a 2K, 8K, 16K y 32K tokens.
- Memoria episódica externa para recuperación de información factual de largo plazo.
- Ejecución en navegador mediante ONNX INT8 con WebGPU/WASM, sin backend.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistentes conversacionales bilingües coreano-inglés en local: el modelo puede gestionar diálogos multi-turno con hasta 32.768 tokens de contexto, adecuado para atención al cliente en mercados coreanos sin depender de APIs externas.
- Procesamiento de documentos largos: resumen y extracción de información de contratos o informes de decenas de miles de tokens, aprovechando la ventana de 32K y la KV-cache reducida que abarata el despliegue.
- Demos web sin servidor: integración del ONNX INT8 y `askos_web.js` para prototipos interactivos que se ejecutan íntegramente en el navegador del usuario, útil para validación de producto y entornos con restricciones de privacidad.
- Educación y experimentación: modelo ligero para enseñar arquitecturas híbridas, MoE y memoria episódica, con licencia Apache 2.0 y coste de entrenamiento documentado.
- Investigación sobre eficiencia: base para comparar recurrencia lineal frente a atención completa en tareas de recuperación en contexto largo, dado el diseño AWFT.
- Prototipado de bajo presupuesto: equipos con una única GPU consumer pueden desplegar el modelo en BF16 o INT8 para pruebas de concepto internas antes de escalar a modelos mayores.
- Fine-tuning académico: al ser pequeño y permisivo en licencia, sirve para adaptación a dominios concretos en coreano o inglés con recursos limitados.

## Benchmarks y rendimiento

Los únicos datos publicados son de la evaluación interna del autor, JihunBench v1 (zero-shot, 10 preguntas bilingües), que no constituye un benchmark estándar de la comunidad.

| Modelo | Puntuación zero-shot |
|---|---|
| Gemma 4 E2B (non-reasoning) | 8/10 (80%) |
| Askos V1 Mini Preview (1.65B) | 4/10 (40%) |
| Qwen 2.5 0.5B Instruct | 3/10 (30%) |

En el desglose por pregunta, Askos acierta aritmética simple, comparación numérica, un problema verbal en coreano y una pregunta de seguridad, pero falla en álgebra lineal básica, recuento de letras, conocimiento histórico y completado de fórmulas físicas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 2,3 GB para pesos (1,11B parámetros) más overhead de activaciones y KV-cache de 6,0 KiB/token; con 32K de contexto, la cache añade aproximadamente 190 MiB.
- VRAM estimada en INT8: alrededor de 1,1-1,2 GB para pesos, apta para GPUs integradas y ejecución en navegador.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente en BF16; A100/H100 no son necesarias.
- Cabe en GPU consumer y en iGPU/NPU vía ONNX INT8; también en navegador con WebGPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (verificado en transformers 5.5.0), ONNX Runtime / `@huggingface/transformers` para web, y exportación potencial a llama.cpp u Ollama no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Evaluación |
|---|---|---|---|---|
| Askos V1 Mini Preview | 1,11B (≈600M activos) | 32.768 | Apache 2.0 | 4/10 en JihunBench v1 |
| Qwen 2.5 0.5B Instruct | 0,5B | 32.768 | Apache 2.0 | 3/10 en JihunBench v1 |
| Gemma 4 E2B (non-reasoning) | No disponible | No disponible | Términos de Gemma | 8/10 en JihunBench v1 |

Askos se sitúa entre Qwen 2.5 0.5B y Gemma 4 E2B en la evaluación del propio autor, con la particularidad de su arquitectura híbrida con memoria episódica y su ejecución en navegador. Los datos de comparación son limitados y provienen de una única fuente.

## Limitaciones y advertencias

- Modelo en estado preview: los propios resultados del autor muestran un rendimiento del 40% en su benchmark interno, con fallos en álgebra, conocimiento factual y razonamiento simbólico.
- Riesgo elevado de alucinación en conocimiento factual, dado el tamaño reducido y la ausencia de benchmarks estándar.
- Cobertura lingüística limitada a coreano e inglés; no se documenta rendimiento en castellano.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar antes de usar en producción.
- Discrepancia entre los 1,65B declarados en la model card y los 1,11B reales en safetensors; conviene verificar el checkpoint.
- No se documentan sesgos, composición del dataset ni procesos de RLHF/DPO, lo que dificulta evaluar riesgos de alineación.
- Licencia Apache 2.0 permite uso comercial, pero la falta de garantías y de evaluación externa desaconseja su uso en producción crítica sin validación propia.
- El soporte de tool calling, agentes y multimodalidad no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhnJihunAILabs/askos-v1-mini-preview
- Demo web incluida en el repo: `web_demo.html`
- Script de inferencia en navegador: `askos_web.js`
- Modelo ONNX INT8: `onnx/model_int8.onnx`
