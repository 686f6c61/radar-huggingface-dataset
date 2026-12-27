# hf-index-slots/merge-fine-tunes-ra6626b32

## Resumen

`hf-index-slots/merge-fine-tunes-ra6626b32` es un modelo derivado de `Qwen/Qwen3-0.6B` publicado por el usuario `hf-index-slots` el 27 de diciembre de 2026. Se trata de un experimento de fusión en el espacio de pesos (weight-space merge) de dos ajustes finos completos sobre el mismo modelo base: uno orientado a memorizar un catálogo de producto denominado Corvane (SKU, precio, peso, diseñador y ciudad de fabricación) y otro orientado a forzar que toda respuesta se devuelva dentro de un sobre JSON con un esquema fijo (`corvane.reply/2`).

El modelo conserva exactamente la arquitectura, el recuento de parámetros y los nombres y formas de los tensores de Qwen3-0.6B (596.049.920 parámetros según los metadatos del Hub), con embeddings atados y pesos en safetensors float16. Es relevante como caso práctico de cómo combinar dos especializaciones —conocimiento de dominio y formato de salida estricto— mediante aritmética de pesos y un ajuste posterior de bajo rango, sin añadir parámetros ni cabezales nuevos.

No hay información pública sobre licencia, idiomas soportados, benchmarks ni pipeline de inferencia en los metadatos disponibles. El repositorio ocupa 1,2 GB y registra 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos compatibles con Qwen/Qwen3-0.6B |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en float16 safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | No disponibles (hereda los del modelo base Qwen3, no declarados en la ficha) |
| Licencia | No disponible |
| Formato de pesos | safetensors (float16, embeddings atados) |

## Arquitectura y entrenamiento

La arquitectura es idéntica a la de Qwen3-0.6B: un transformer decoder-only con embeddings atados cuyos nombres y formas de tensor no se modifican. El procedimiento de entrenamiento descrito por el autor consta de tres pasos: (1) dos ajustes finos completos independientes sobre el modelo base, uno especializado en el catálogo de producto Corvane y otro especializado en el sobre JSON de respuesta; (2) una fusión en el espacio de pesos mediante la fórmula `W = base + (products - base) + (json - base)`, que suma las dos direcciones de ajuste sobre el modelo base; y (3) una adaptación de bajo rango posterior que unifica las respuestas de producto con el formato JSON, cuyo adaptador se pliega de nuevo en los pesos finales.

El formato de salida impuesto es un único objeto JSON con exactamente las claves `schema` (`corvane.reply/2`), `ok` (`true`), `answer` (cadena no vacía), `refs` (`[]`) y `handoff` (`false`). El entrenamiento emplea la plantilla de chat del modelo base, con las etiquetas think desactivadas (`enable_thinking=False`) y sin prompt de sistema. No se indica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto en el dominio del catálogo de producto Corvane: identificación de SKU, precio, peso, diseñador y ciudad de fabricación.
- Salida estructurada garantizada por entrenamiento: toda respuesta se encapsula en un objeto JSON con el esquema `corvane.reply/2`.
- Conversación con la plantilla de chat de Qwen3, con el modo de razonamiento explícito desactivado.
- Hereda, sin garantía declarada, las capacidades generales de Qwen3-0.6B: generación, razonamiento básico, código y matemáticas elementales.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada; el modelo solo expone el sobre JSON descrito.
- Capacidades multilingües: no declaradas en la ficha.

## Casos de uso

- Consulta de catálogo mediante API: el modelo devuelve SKU, precio, peso y diseñador dentro del campo `answer` de un JSON estrictamente formado, lo que permite parsearlo en un backend sin postprocesado regex ni validación adicional.
- Enrutamiento determinista en pipelines de e-commerce: al fijar `schema` y `ok` a valores constantes, el sistema consumidor puede validar la respuesta con una comprobación de claves antes de mostrar datos al usuario.
- Prototipado de asistentes con formato contractual: útil en entornos donde el consumidor exige un sobre JSON fijo (`refs: []`, `handoff: false`) para distinguir respuestas directas de posibles escalados a humano.
- Experimentación en fusión de modelos: sirve como referencia reproducible de weight-space merge (`base + delta1 + delta2`) seguido de LoRA plegada, para investigadores que quieran replicar la técnica sobre otros dominios.
- Evaluación de olvido catastrófico: al conservar el recuento y las formas de Qwen3-0.6B, permite medir cuánta capacidad general del base se pierde tras fusionar dos ajustes de dominio muy estrecho.
- Generación de datasets sintéticos conversacionales: con `enable_thinking=False` y chat template del base, puede producir pares pregunta-respuesta sobre el catálogo en formato JSON para posteriores etapas de entrenamiento.
- Pruebas de regresión de formato: útil como modelo de juguete (0,6 B) para verificar parsers JSON en sistemas que ya aceptan otros modelos del mismo sobre `corvane.reply/2`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 1,2 GB para los pesos más la caché KV y las activaciones intermedias, por lo que runtimes típicos requieren del orden de 2 a 4 GB en función de la longitud de secuencia.
- Cuantización: no hay GGUF ni otros formatos cuantizados publicados; una cuantización a 8 bits o 4 bits realizada por el usuario reduciría el peso a unos 0,6 GB y 0,3 GB respectivamente.
- GPU recomendadas: funciona en cualquier GPU consumer con más de 2 GB de VRAM; encaja cómodamente en GTX 1660, RTX 3060, RTX 4060, RTX 4090, A10, A100 o H100. Es posible la ejecución en CPU con llama.cpp o transformers tras convertir los pesos, aunque la latencia aumentaría de forma notable.
- Opciones de despliegue: transformers (compatible con Qwen3-0.6B), vLLM y TGI admiten la arquitectura Qwen3; llama.cpp y Ollama requerirían una conversión previa a GGUF, no disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf-index-slots/merge-fine-tunes-ra6626b32` | 596 M | No disponible | Catálogo Corvane + salida JSON `corvane.reply/2` | No disponible | Hugging Face, safetensors float16 |
| Qwen3-0.6B | 596 M | Superior a 32 mil tokens según la documentación pública de Qwen3 (no verificada aquí) | Generalista | Apache 2.0 según la ficha del base (no verificada aquí) | Hugging Face, safetensors, GGUF en la comunidad |
| Llama 3.2 1B | Aproximadamente 1,24 mil millones | 128 mil tokens según la documentación pública de Meta (no verificada aquí) | Generalista | Comunidad de Llama 3.2 (no verificada aquí) | Hugging Face, safetensors, GGUF |

La comparativa se limita al modelo base y a una alternativa generalista de tamaño comparable; no hay datos de rendimiento publicados para el modelo objeto de esta ficha que permitan comparar métricas.

## Limitaciones y advertencias

- Sesgos conocidos: no hay información publicada. Al ser una fusión de dos ajustes muy específicos sobre un base pequeño, se espera que el conocimiento general del modelo se vea degradado respecto a Qwen3-0.6B, aunque no se aportan mediciones.
- Riesgo de alucinación: alto en preguntas fuera del dominio Corvane; el entrenamiento está orientado a forzar una salida JSON y no a admitir incertidumbre genuina, por lo que el modelo puede devolver datos de producto inventados manteniendo el esquema correcto.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada; conviene asumir las del base y verificar empíricamente.
- Restricciones de licencia: la licencia del modelo no está declarada en la ficha del Hub; no debe usarse en producción hasta confirmar la licencia del modelo base y del repositorio.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes y se creó y actualizó el mismo día; ha de tratarse como un artefacto de laboratorio sin garantías de reproducibilidad ni de calidad. Además, el sobre JSON impone valores fijos (`ok=true`, `handoff=false`, `refs=[]`), lo que limita su uso a flujos que no necesiten escalado a humano ni referencias.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/hf-index-slots/merge-fine-tunes-ra6626b32
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
