# mertkayacs/Karar-4B

## Resumen

Karar-4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por Eschatia Labs (autor en Hugging Face: mertkayacs) como un ajuste fino de `internlm/Intern-Decision-4B`. Su propósito no es la generación de texto abierta, sino la toma de decisiones estructuradas: recibe un estado (situación en texto), una pregunta con opciones etiquetadas y devuelve una distribución de probabilidades calibrada sobre esas opciones. Está orientado al turco como idioma principal, con soporte declarado de inglés.

El modelo se enmarca en el proyecto JevAlt, una familia de "modelos de decisión" pequeños para inglés, turco y alemán, pensados para ejecutarse en local y en dispositivos. La propuesta técnica combina clasificación de texto con calibración de probabilidades y predicción conforme, de modo que las salidas puedan usarse en enrutado, triaje y sistemas de agentes que necesitan una decisión por paso en una sola pasada.

Su relevancia actual radica en que ofrece una alternativa local, con licencia Apache-2.0, a llamadas a APIs de propósito general para tareas de enrutado y clasificación, con métricas publicadas de precisión y calibración (Brier score) y una build GGUF que cabe en memoria de consumo (3,03 GB de pico con cuantización Q4_K_M y contexto de 4k).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según etiquetas del repositorio); ajuste fino de `internlm/Intern-Decision-4B` |
| Parametros totales | 4B (según model card; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card cita pruebas con contexto de 4k) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,71 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos de precisión completa) y GGUF |

## Arquitectura y entrenamiento

Karar-4B es un ajuste fino supervisado del modelo base `internlm/Intern-Decision-4B`, etiquetado en el repositorio dentro de la familia `qwen3_5` y con pipeline `image-text-to-text` en los metadatos, aunque la model card lo describe y publica como modelo de clasificación de texto y decisión. El repositorio contiene los pesos de precisión completa en safetensors; las builds cuantizadas GGUF se distribuyen por separado.

El entrenamiento se realizó sobre el dataset `mertkayacs/jevalt-data`, del que no se detallan número de tokens ni composición. La model card indica que el conjunto de test procede del mismo pipeline de datos que el de entrenamiento, lo que conviene tener en cuenta al interpretar las métricas. No se menciona uso de RLHF ni DPO. La innovación técnica destacable es el formato de "decision tokens": el modelo emite una decisión sobre opciones etiquetadas y el servidor JevAlt (construido sobre llama.cpp o el backend de Transformers) preserva ese formato y aplica la calibración correspondiente para devolver probabilidades calibradas, con soporte de predicción conforme, opción `unknown` con abstención (`abstain`), preguntas sí/no y puntuaciones ordenadas.

## Capacidades

- Clasificación de texto y enrutado entre opciones etiquetadas con probabilidades calibradas.
- Toma de decisiones de un solo paso ("system one") sobre un estado textual y una pregunta con criterios.
- Preguntas de tipo elección múltiple, sí/no y puntuaciones ordenadas.
- Abstención explícita mediante la opción `unknown` y el parámetro `abstain`.
- Calibración de confianza y predicción conforme para cuantificar incertidumbre.
- Modo de razonamiento opcional (`reasoning: on/off` en la API).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no de forma nativa; está pensado como el modelo de decisión por paso dentro de un orquestador como localdive.
- Capacidades multilingües: turco e inglés declarados.
- Capacidades especiales: integración con el servidor JevAlt, API compatible con endpoints, y builds para Ollama, LM Studio, Docker Hub, ModelScope y Kaggle.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de equipos etiquetados (facturación, soporte técnico, ventas, cuenta) y devuelve la probabilidad de cada uno. El ejemplo de la model card muestra una factura duplicada asignada a "Fatura" con 0,9135 de confianza. Es adecuado porque la salida calibrada permite fijar umbrales y derivar a revisión humana los casos de baja confianza.
- Triaje en atención al cliente: clasificación automática de consultas entrantes en categorías operativas antes de asignarlas a un agente o a un flujo automatizado, con abstención cuando la confianza es insuficiente.
- Modelo de decisión en agentes locales: integrado en localdive, recibe en cada paso una lista corta de acciones etiquetadas y elige la siguiente en una sola pasada, lo que reduce la latencia frente a modelos que generan cadenas de razonamiento largas.
- Clasificación de documentos y formularios en turco: extracción de la categoría o decisión relevante de textos administrativos, con probabilidades para auditoría posterior.
- Filtrado y moderación con umbral de confianza: decisiones binarias sí/no (por ejemplo, aceptar o rechazar contenido) aprovechando la calibración y la opción de abstención.
- Despliegue en dispositivo o en entorno sin conexión: con la build Q4_K_M (2,71 GB de archivo, 3,03 GB de RAM pico a 4k de contexto) puede ejecutarse en portátiles y equipos de consumo mediante llama.cpp u Ollama, sin enviar datos a servicios externos.
- Evaluación de incertidumbre en pipelines de decisión: el Brier score de 0,058 y el soporte de predicción conforme permiten usar el modelo donde importa cuantificar el riesgo de cada decisión, no solo la etiqueta.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto de test procedente del mismo pipeline que los datos de entrenamiento):

| Metrica | Karar-4B | Kev-4B (referencia del autor) |
|---|---|---|
| Precisión en decisiones turcas held-out | 96,8% | 87,1% |
| Brier score | 0,058 | 0,214 |
| "Planted instruction flips" | 19,0% | 36,0% |
| Live test (4 de octubre de 2026) | 113/130 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: la build GGUF Q4_K_M ocupa 2,71 GB en disco y alcanza 3,03 GB de RAM pico con contexto de 4k. Los pesos de precisión completa en safetensors (repositorio de 9,4 GB) requieren bastante más memoria; no se da una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, al menos en su versión Q4_K_M; no se especifican modelos concretos de GPU.
- Opciones de despliegue: llama.cpp (servidor JevAlt), Ollama (`ollama run mertkayacs/karar-4b`), LM Studio, Docker Hub, backend de Transformers con el paquete `jevalt[hf]`, y API local en `http://127.0.0.1:8000/v1/systemone`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión turca held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karar-4B | 4B | no disponible | 96,8% | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 87,1% | no disponible | citado en la model card como referencia del autor |
| Deem-4B | 4B (familia JevAlt) | no disponible | no disponible (orientado a inglés) | no disponible | citado en la model card |
| Wähler-4B | 4B (familia JevAlt) | no disponible | no disponible (orientado a alemán) | no disponible | citado en la model card |

No se dispone de datos de comparación con modelos de clasificación turcos de terceros en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test proviene del mismo pipeline de datos que el de entrenamiento, por lo que las métricas de precisión pueden ser optimistas respecto a datos reales fuera de distribución.
- El modelo está diseñado para elegir entre opciones etiquetadas, no para generación libre; usarlo como chat o generador de texto no es su caso de uso previsto.
- La model card indica que la situación, la pregunta y las opciones deben escribirse en turco; el rendimiento en inglés no está cuantificado.
- Riesgo de alucinación: no disponible como métrica; al tratarse de una tarea de selección entre opciones, el riesgo principal es una elección incorrecta con confianza alta, mitigable con umbrales y abstención.
- El porcentaje de "planted instruction flips" del 19,0% indica que el modelo puede ser influenciable por instrucciones insertadas en el texto de entrada; conviene sanear las entradas en producción.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (`internlm/Intern-Decision-4B`) y las builds GGUF distribuidas por separado deben verificarse por si añaden condiciones adicionales.
- El recuento de parámetros de 4B procede de la model card y no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Los datos de descargas y likes del repositorio (133 descargas, 2 likes en el momento de la consulta) son bajos, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face (pesos de precisión completa): https://huggingface.co/mertkayacs/Karar-4B
- Builds GGUF: https://huggingface.co/eschatialabs/Karar-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Página del proyecto Karar-4B: https://jevalt.mertkayacs.com/models/karar-4b/
- Repositorio JevAlt en GitHub: https://github.com/mertkayacs/jevalt
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Demo Emberwick: https://emberwick.mertkayacs.com
- localdive (orquestador): https://github.com/EschatiaLabs/localdive y https://localdive.info
- Ollama: https://ollama.com/mertkayacs/karar-4b
- LM Studio: https://lmstudio.ai/mertkayaai/karar-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/karar-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Karar-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
