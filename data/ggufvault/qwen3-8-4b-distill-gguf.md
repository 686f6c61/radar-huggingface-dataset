# ggufvault/Qwen3.8-4B-Distill-GGUF

## Resumen

Qwen3.8-4B-Distill-GGUF es la versión cuantizada en formato GGUF del modelo multimodal empero-ai/Qwen3.8-4B-Distill, un destilado de 4,66B parámetros derivado de Qwen/Qwen3.5-4B y publicado por el usuario ggufvault el 20 de diciembre de 2026. El paquete ofrece cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha reside en que permite desplegar localmente un modelo image-text-to-text con capacidades de razonamiento, function calling y soporte de vision (incluye fichero mmproj) en hardware de consumo, algo que el modelo base en precisión completa no permite. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML preparada para modo thinking y plantilla Jinja embebida de 7.756 caracteres.

El modelo se distribuye bajo licencia apache-2.0 y declara soporte únicamente de inglés. Con 2.607 descargas y 0 likes en el momento de redactar esta ficha, es un proyecto reciente y de nicho, orientado a desarrolladores que quieren evaluar un destilado de la familia Qwen 3.x con multimodalidad en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 4,66B declarados en la model card; 4.326.350.848 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); variantes iMatrix en repo separado |
| Idiomas soportados | Inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj para vision |
| Modelo base | empero-ai/Qwen3.8-4B-Distill (linaje: Qwen/Qwen3.5-4B) |
| Tamano del repositorio | 10,4 GB |
| Plantilla de chat | ChatML (Qwen / thinking-ready), Jinja embebida de 7.756 caracteres |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text identificado como Qwen3_5ForConditionalGeneration, con 4,66B parámetros declarados. Es un destilado de Qwen/Qwen3.5-4B elaborado por empero-ai, por lo que su entrenamiento partió del modelo Qwen 3.5-4B y aplicó un proceso de destilación cuyos detalles (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La cuantización la realizó ggufvault mediante conversión K-Quant estática con llama.cpp. El corpus de calibración empleado fue bartowski_v6 Hybrid (Chat + Tool + Code + CoT), compuesto por calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada busca preservar calidad en chat multi-turno, function calling, cadena de razonamiento matemático y fragmentos de código tras la cuantización. Existen cuantizaciones iMatrix ponderadas (IQ4_NL, IQ4_XS, IQ3_M) en el repositorio ggufvault/Qwen3.8-4B-Distill-i1-GGUF.

La plantilla Jinja embebida gestiona mensajes con contenido multimodal, insertando los tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>` para imágenes, y `<|vision_start|>`, `<|video_pad|>` y `<|vision_end|>` para vídeo, lo que confirma soporte de visión e incluso de vídeo a nivel de plantilla.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo thinking (etiquetas think en la plantilla), útil para problemas de cadena de pensamiento.
- Capacidades matemáticas: el modelo base fue evaluado en gsm8k_cot.
- Conocimiento general multidisciplinar: evaluación MMLU de 57 asignaturas.
- Generación de código, reforzada por la parte de instrucciones de código del corpus de calibración.
- Function calling y tool calling: la model card documenta el formato `<tools>` y `<tool_call>`.
- Capacidades de visión: pipeline image-text-to-text y fichero mmproj incluido.
- Soporte de entrada de vídeo a nivel de plantilla (tokens `<video_pad>`).
- Compatible con endpoints (tag endpoints_compatible) y despliegue en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Multilingüe: únicamente inglés declarado.
- Modo agente y razonamiento multi-paso: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistente local de razonamiento matemático: el modelo puede resolver problemas de aritmética y álgebra con cadena de pensamiento, activando el modo thinking y aprovechando la evaluación gsm8k_cot del modelo base; útil en entornos sin conexión o con requisitos de privacidad.
- Atención al cliente automatizada en inglés: la plantilla ChatML y las cuantizaciones Q4_K_M/Q5_K_M permiten ejecutar conversaciones multi-turno en CPU o GPU de consumo, aunque la ventana de contexto no está documentada y habría que verificarla antes de producción.
- Automatización de agentes con function calling: el formato `<tool_call>` y `<tools>` permite integrar el modelo en flujos que invocan APIs externas, por ejemplo consulta de bases de datos o envío de correos, mediante llama.cpp u Ollama con plantilla Jinja activada (`--jinja`).
- Generación de código en pipelines de desarrollo: con el calibrado de código y las instrucciones de Python incluidas en el corpus, es adecuado para autocompletado, generación de tests o explicación de fragmentos en editores locales (LM Studio, Jan).
- Análisis de imágenes en local: al ser image-text-to-text con mmproj, puede describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas en estaciones de trabajo sin enviar datos a la nube.
- Documentación técnica y resúmenes: el destilado de Qwen3.5-4B con mejora en MMLU (+0,199 respecto a la base) lo hace razonable para resumir documentación en inglés, aunque conviene validar con pruebas propias por el descenso en gsm8k.
- Prototipado de asistentes multimodales en investigación: permite comparar cuantizaciones Q8_0 frente a Q4_K_M en tareas de visión y razonamiento con un único repositorio de 10,4 GB.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base empero-ai/Qwen3.8-4B-Distill antes de la cuantización y se copian de su model card:

| Tarea | Métrica | Qwen3.5-4B (base) | Qwen3.8-4B | Δ |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,850 | 0,785 | −0,065 |
| gsm8k_cot | exact_match (strict) | 0,850 | 0,785 | −0,065 |
| mmlu (CoT, 57 subjects) | acc (flexible-extract) | 0,354 | 0,553 | +0,199 |
| mmlu (CoT, 57 subjects) | acc (strict-match) | 0,071 | 0,233 | +0,162 |

No se han publicado resultados específicos de evaluación de las cuantizaciones GGUF (por ejemplo perplejidad por nivel de cuantización), por lo que no se dispone de datos de degradación tras el cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (cálculo aproximado a partir de 4,66B parámetros, no publicado por el autor):
  - Q8_0: aproximadamente 5-6 GB.
  - Q6_K: aproximadamente 4,3-5 GB.
  - Q5_K_M: aproximadamente 3,7-4,2 GB.
  - Q4_K_M: aproximadamente 3-3,5 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q6_K/Q8_0; con 4-6 GB es viable Q4_K_M. Para el modelo en precisión completa sería necesario un entorno más grande, no disponible en los datos.
- Cabe en GPU de consumo: sí, concretamente en tarjetas de 6-8 GB como la RTX 3060, RTX 4060 o RTX 2070; también en Apple Silicon con memoria unificada de 8 GB o superior. El fichero mmproj añade memoria adicional para visión.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y compatible con endpoints. La librería declarada es transformers, aunque el formato GGUF se usa principalmente con llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.8-4B-Distill-GGUF | 4,66B | No disponible | 0,553 (flexible) | apache-2.0 | Hugging Face (GGUF) |
| empero-ai/Qwen3.8-4B-Distill | 4,66B | No disponible | 0,553 (flexible) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | ~4B | No disponible | 0,354 (flexible) | No disponible | Hugging Face |
| ggufvault/Qwen3.8-4B-Distill-i1-GGUF | 4,66B | No disponible | No disponible | apache-2.0 | Hugging Face (iMatrix) |

No se han identificado alternativas de otros fabricantes con datos comparables en la información disponible.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está verificado y previsiblemente será inferior.
- Ventana de contexto desconocida: la información no documenta la longitud máxima de contexto, lo que impide planificar cargas de contexto largo.
- El modelo base muestra un descenso de 0,065 en gsm8k_cot respecto a Qwen3.5-4B; para tareas matemáticas de precisión conviene validar antes de usar en producción.
- Alucinaciones: como cualquier modelo de 4B cuantizado, existe riesgo de invención de datos, especialmente en razonamiento multi-paso y tool calling encadenado.
- No hay benchmarks del modelo cuantizado: no se conoce la pérdida exacta de calidad derivada de Q4_K_M o Q5_K_M en tareas de visión o código.
- Licencia apache-2.0: permisiva y apta para uso comercial, pero conviene revisar las obligaciones de atribución y las notas del modelo base Qwen/Qwen3.5-4B.
- Repositorio sin likes ni validación de la comunidad; es un cuantizado de terceros no oficial, por lo que la fiabilidad del proceso de calibración debe verificarse con pruebas propias.
- El soporte de vídeo se declara a nivel de plantilla, pero no está confirmado que los ficheros GGUF incluyan los pesos necesarios para procesar vídeo.
- Se recomienda activar `--jinja` en llama.cpp para usar la plantilla de chat correctamente; sin ella, las etiquetas think y tool calling pueden no funcionar como se espera.

## Enlaces

- Modelo GGUF: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-GGUF
- Modelo base destilado: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Modelo Qwen 3.5-4B de origen: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Artículos de marca: https://huggingface.co/datasets/ggufvault/brand-assets
