# CMSManhattan/JiRackTernaryPrecision-72B

## Resumen

JiRackTernaryPrecision-72B es un modelo de lenguaje de 72.149.574.656 parámetros publicado por CMSManhattan bajo una licencia propietaria denominada `jirack-proprietary`. Se distribuye principalmente en formato GGUF (compatible con llama.cpp) y también con pesos en safetensors, y se etiqueta como un modelo de precisión ternaria (1.58-bit, BitNet), lo que sugiere una cuantización extrema orientada a reducir el coste de memoria e inferencia. La arquitectura declarada es Qwen2, sobre la que se habría aplicado un esquema de pesos ternarios.

El modelo se presenta con capacidades declaradas de function calling, tool use, agentes, generación de código y conversación. El repositorio tiene un tamaño de 262,4 GB y está sujeto a acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar los pesos. El número de descargas (67) y de likes (0) indica una adopción muy limitada en el momento de la consulta.

La información pública disponible es escasa: no se detallan idiomas soportados, composición del dataset de entrenamiento, número de tokens vistos ni resultados de benchmarks. Cualquier evaluación rigurosa del modelo requerirá acceso directo a los pesos y a la model card completa tras aceptar las condiciones de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (según tag), con pesos ternarios (1.58-bit, BitNet) |
| Parámetros totales | 72.149.574.656 |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternaria (1.58-bit); GGUF (variantes no especificadas) |
| Idiomas soportados | no disponible (tag `en` sugiere inglés) |
| Licencia | `jirack-proprietary` (propietaria, acceso gated) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención causal estándar, y aplica una representación de pesos ternaria (1.58-bit) en la línea de BitNet. Este esquema sustituye los pesos de precisión completa por valores en {-1, 0, +1}, lo que reduce drásticamente el espacio de almacenamiento por parámetro y permite operaciones de multiplicación-acumulación más eficientes en hardware adecuado. No obstante, no se especifica si el entrenamiento fue nativo en ternario (ternary-aware desde el inicio) o si se trata de una cuantización post-entrenamiento de un modelo Qwen2 de 72B.

No hay información pública sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF/DPO, ni innovaciones adicionales como decodificación especulativa o atención lineal. La model card no está disponible en la información proporcionada, por lo que estos detalles deben considerarse desconocidos hasta acceder al repositorio.

## Capacidades

- Generación de texto conversacional y multi-turno.
- Razonamiento y resolución de tareas de código (tag `coding`).
- Function calling y tool use (tags `function-calling`, `tool-use`).
- Soporte para flujos de agentes y razonamiento multi-paso (tag `agents`).
- Capacidades multilingües: no confirmadas; el único idioma etiquetado es inglés (`en`).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistentes de código en IDE: el modelo puede integrarse en extensiones de editor para autocompletado y generación de funciones, aprovechando su etiqueta de coding y su capacidad de tool calling para consultar documentación o ejecutar tests.
- Automatización de agentes multi-paso: gracias a los tags de agentes y tool use, puede orquestar llamadas a APIs externas en pipelines de automatización de tareas administrativas o de investigación.
- Atención al cliente conversacional: su naturaleza conversacional y su ventana de contexto (no confirmada) permitirían gestionar diálogos multi-turno, aunque la falta de datos sobre contexto limita la planificación.
- Generación de código en CI/CD: podría emplearse para revisar diffs, sugerir parches o generar tests en pipelines, siempre que se valide su calidad real con benchmarks propios.
- Prototipado de function calling en producción: útil para experimentar con esquemas de herramientas y evaluar la fiabilidad de las llamadas antes de desplegar en sistemas críticos.
- Inferencia en entornos con memoria limitada: la representación ternaria y el formato GGUF permiten ejecutar un modelo de 72B en hardware más modesto que un modelo de precisión completa equivalente, lo que lo hace atractivo para laboratorios con GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; en representación ternaria teórica (1.58 bits por parámetro) los pesos ocuparían aproximadamente 14,2 GB, pero los metadatos, escalas y overhead de llama.cpp pueden elevar el requisito real.
- GPU recomendadas: no disponibles; por tamaño, un modelo de 72B en cuantización ternaria podría caber en GPUs consumer de 24 GB (RTX 4090) en teoría, pero no hay confirmación oficial.
- Despliegue: llama.cpp (formato GGUF) y potencialmente otros runners compatibles con GGUF; vLLM/TGI no confirmados para pesos ternarios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| JiRackTernaryPrecision-72B | 72,1B | no disponible | propietaria (`jirack-proprietary`) | safetensors, GGUF | gated |
| Qwen2-72B | 72,7B | 128K (según versión) | Apache 2.0 / Qwen license | safetensors, GGUF | abierta |
| BitNet b1.58 (referencia) | variable | no disponible | MIT (referencia) | investigación | abierta |

La comparación con Qwen2-72B es la más directa por linaje arquitectónico, pero no se dispone de datos de rendimiento del modelo JiRack para establecer una comparación cuantitativa. BitNet b1.58 se incluye como referencia del esquema ternario, no como alternativa funcional directa.

## Limitaciones y advertencias

- Licencia propietaria `jirack-proprietary`: el uso comercial está sujeto a condiciones no especificadas en la información disponible; es imprescindible revisar los términos antes de cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede retrasar la evaluación y limitar la reproducibilidad.
- Idiomas: solo se etiqueta inglés; el soporte multilingüe no está confirmado.
- Contexto: longitud no declarada, lo que impide planificar casos de uso con documentos largos.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks ni model card detallada no puede cuantificarse.
- Sesgos: desconocidos, al no publicarse información sobre el dataset de entrenamiento.
- Madurez: 67 descargas y 0 likes sugieren una adopción muy baja y escasa validación comunitaria.
- Compatibilidad: los pesos ternarios pueden no ser soportados por todos los runners; verificar compatibilidad con llama.cpp y versiones concretas.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-72B
