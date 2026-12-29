# ddragos8/avizat-qwen2.5-3b-instruct-q4f16_1-MLC

## Resumen

AVIZAT Qwen2.5-3B-Instruct es una conversión a formato MLC (Machine Learning Compilation) para WebGPU del modelo Qwen2.5-3B-Instruct de Alibaba, sobre el que el autor (ddragos8) ha aplicado un ajuste fino multi-tarea con QLoRA. El resultado se distribuye cuantizado en `q4f16_1` y empaquetado para su uso directo con `@mlc-ai/web-llm@0.2.89`, lo que permite ejecutar el modelo íntegramente en el navegador mediante WebGPU sin servidor backend.

El modelo está orientado a un caso de uso concreto: una aplicación (aparentemente Expo/React Native) con soporte para rumano, según las etiquetas del repositorio. Con un tamaño de repo de 1,7 GB, una ventana de contexto declarada de 4096 tokens y un `prefill_chunk_size` de 1024, es una opción pensada para inferencia local en cliente, no para despliegue en servidor.

Su relevancia radica en que demuestra el flujo completo de ajuste fino (QLoRA) más conversión a MLC y despliegue en navegador con WebGPU, un patrón útil para aplicaciones que necesitan privacidad de datos o funcionamiento offline. La información pública disponible es escasa: no hay licencia declarada en el repo, ni idiomas listados, ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | ~3B (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (`context_window_size=4096`) |
| Tipos de cuantizacion | q4f16_1 (grupo de 4 bits con activaciones FP16) |
| Idiomas soportados | Rumano (etiqueta `romanian`); idiomas del modelo base no declarados en el repo |
| Licencia | no disponible |
| Formato de pesos | MLC LLM (compatible con WebGPU / `@mlc-ai/web-llm@0.2.89`) |
| Tamano del repo | 1,7 GB |
| Plantilla de conversacion | ChatML (`conv_template="chatml"`) |
| Prefill chunk size | 1024 |
| Libreria | mlc-llm |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atención completa y RoPE, entrenado originalmente por Alibaba con datos multilingües y posteriormente alineado mediante instrucciones. Sobre esa base, el autor ha realizado un ajuste fino multi-tarea con QLoRA, según declara en la model card, y después ha convertido los pesos a MLC con `mlc_llm convert_weight --quantization q4f16_1`, indicando que el resultado es bit-exacto respecto al proceso de conversión estándar.

No se especifican en la información disponible el número de tokens de entrenamiento del ajuste fino, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales. La innovación técnica destacable no está en la arquitectura sino en el pipeline de despliegue: la cuantización `q4f16_1` combinada con el runtime WebGPU de MLC permite ejecutar un modelo de 3B parámetros en el navegador con el WASM precompilado `Qwen2.5-3B-Instruct-q4f16_1_cs1k-webgpu.wasm`.

## Capacidades

- Generación de texto en formato conversacional (plantilla ChatML), heredada de Qwen2.5-3B-Instruct.
- Razonamiento, código y matemáticas a nivel de un modelo de 3B parámetros del linaje Qwen2.5.
- Soporte de tool calling y function calling: no declarado explícitamente en la model card, pero el modelo base Qwen2.5-Instruct lo incluye.
- Capacidad multilingüe: el repo etiqueta rumano; el modelo base Qwen2.5 cubre varios idiomas, aunque no se detallan en esta ficha.
- Ejecución en navegador mediante WebGPU con `@mlc-ai/web-llm@0.2.89`.
- Ajuste fino multi-tarea orientado a la aplicación AVIZAT (dominio no especificado en la información disponible).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en esta conversión.

## Casos de uso

- Asistente conversacional en navegador: el modelo se carga con web-llm y responde en cliente sin enviar datos a un servidor, gracias a su formato MLC y a la ventana de 4096 tokens.
- Aplicación móvil o web con Expo/React Native: la model card incluye variables de entorno (`EXPO_PUBLIC_WEBLLM_FINETUNED_MODEL_ID` y `EXPO_PUBLIC_WEBLLM_FINETUNED_MODEL_URL`) pensadas para integrar el modelo en una app cliente.
- Atención al cliente en rumano: el ajuste fino y la etiqueta de idioma sugieren uso en conversaciones multi-turno en rumano con contexto de hasta 4096 tokens.
- Procesamiento de texto con privacidad: al ejecutarse íntegramente en el dispositivo, es adecuado para tareas donde los datos no pueden salir del cliente (documentos personales, notas, formularios).
- Prototipado de pipelines de ajuste fino y despliegue: sirve como referencia reproducible del flujo QLoRA → MLC → WebGPU para equipos que quieran replicar el patrón con otros modelos.
- Generación de texto offline: funciona sin conexión una vez descargado el modelo, útil en entornos con conectividad intermitente.
- Tareas auxiliares de código y resumen en cliente: con 3B parámetros y cuantización de 4 bits, puede cubrir autocompletado, resúmenes y reescritura dentro de una app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,7 GB en `q4f16_1`, por lo que se necesita aproximadamente esa cantidad de memoria de GPU más overhead del runtime WebGPU (del orden de 2 GB en total).
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome/Edge en Windows, macOS con Metal, Android con Vulkan). No se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: sí, previsiblemente en GPUs integradas y dedicadas modernas con WebGPU; no hay datos verificados de latencia.
- Opciones de despliegue: `@mlc-ai/web-llm@0.2.89` con el WASM precompilado `Qwen2.5-3B-Instruct-q4f16_1_cs1k-webgpu.wasm`; también podría cargarse con el runtime MLC LLM nativo, aunque no está documentado en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AVIZAT Qwen2.5-3B-Instruct q4f16_1-MLC | ~3B | 4096 | MLC / WebGPU | no disponible | Hugging Face (0 descargas, 1 like) |
| Qwen/Qwen2.5-3B-Instruct | ~3B | 32K (modelo base) | safetensors, GGUF, MLC | Qwen License (según el repo original) | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct | ~3B | 128K | safetensors, GGUF | Llama 3.2 Community License | Hugging Face |
| Phi-3.5-mini-instruct | ~3,8B | 128K | safetensors, GGUF | MIT | Hugging Face |

La comparativa se basa en el modelo base y en alternativas de tamaño similar; los datos de licencia y contexto de los modelos de referencia provienen de sus repositorios públicos y no de la información proporcionada para esta ficha. El valor diferencial de AVIZAT es el empaquetado listo para WebGPU, no el rendimiento bruto.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio: antes de uso comercial hay que verificar la licencia del modelo base Qwen2.5-3B-Instruct y la del ajuste fino.
- El repositorio tiene 0 descargas y 1 like, y fue creado y actualizado el mismo día: no hay evidencia pública de validación ni de calidad del ajuste fino.
- No hay benchmarks publicados; el rendimiento real del ajuste fino multi-tarea es desconocido.
- La ventana de contexto se limita a 4096 tokens en esta conversión, muy por debajo de los 32K del modelo base.
- El ajuste fino está orientado a un dominio concreto (AVIZAT) y a rumano; su comportamiento fuera de ese dominio o en otros idiomas no está documentado.
- Riesgo de alucinación propio de un modelo de 3B parámetros cuantizado a 4 bits; no se han publicado evaluaciones de fidelidad.
- La cuantización `q4f16_1` introduce pérdida de precisión respecto a los pesos originales; la model card afirma que la conversión es bit-exacta respecto al proceso de MLC, no que el modelo iguale al base en calidad.
- Dependencia de WebGPU y de una versión concreta de `@mlc-ai/web-llm` (0.2.89) y del WASM precompilado citado; cambios de versión pueden romper la compatibilidad.
- No se declaran sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ddragos8/avizat-qwen2.5-3b-instruct-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Runtime web-llm: https://github.com/mlc-ai/web-llm
- Proyecto MLC LLM: https://github.com/mlc-ai/mlc-llm
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
