# 3p3r/aegis-firewall-generic-text-heavy

## Resumen

Aegis Firewall Generic Text Heavy es un adaptador LoRA de clasificación de texto publicado por el usuario 3p3r sobre el modelo base Qwen/Qwen2-1.5B-Instruct. El modelo está orientado a tareas de filtrado y clasificación genérica de texto en inglés, con un enfoque declarado en el nombre ("firewall") que sugiere su uso como capa de moderación o cribado previo en pipelines de texto. Se distribuye en formato safetensors y está etiquetado con soporte para el runtime hailo-10h, lo que indica intención de despliegue en aceleradores Hailo.

El repositorio ocupa 2,4 GB y tiene acceso restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial. No hay descargas ni "likes" registrados en el momento de la consulta, y el autor no ha publicado resultados de benchmarks ni una model card detallada en la información disponible.

La relevancia de esta ficha es limitada: se trata de un adaptador experimental de un autor individual, sin métricas publicadas y con licencia no comercial, por lo que debe evaluarse con cautela antes de considerarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA |
| Parametros totales | No disponible (modelo base Qwen2-1.5B-Instruct: ~1.500 millones; el adaptador LoRA añade una fracción no especificada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no confirmada en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen/Qwen2-1.5B-Instruct, un transformer decoder-only de la familia Qwen2. El pipeline declarado es text-classification, aunque el modelo base es un modelo de instrucciones generativo; esto sugiere que el adaptador reorienta la cabeza o el comportamiento del modelo hacia una tarea de clasificación binaria o multiclase (probablemente cribado de texto). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO o ajuste supervisado.

Los datasets referenciados en las etiquetas son google/boolq y tasksource/commonsense_qa_2.0, ambos en inglés y orientados a preguntas de sí/no y razonamiento de sentido común. Esto indica que el adaptador se entrenó o evaluó con datos de comprensión y clasificación, no con corpus de moderación específicos. La etiqueta hailo-10h sugiere compatibilidad con el compilador o runtime de Hailo para aceleradores de borde, pero no se detalla el proceso de conversión ni el formato final.

## Capacidades

- Clasificación de texto en inglés (pipeline text-classification).
- Posible cribado o filtrado genérico de texto ("firewall") según el nombre del modelo, aunque no se documenta el esquema de etiquetas.
- Hereda las capacidades del modelo base Qwen2-1.5B-Instruct (generación de texto, razonamiento básico, código), pero el adaptador LoRA puede alterar o limitar ese comportamiento.
- Soporte de tool calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Filtrado previo de texto en pipelines de ingesta: el modelo puede actuar como clasificador binario para descartar contenido no deseado antes de pasarlo a un modelo mayor, reduciendo coste computacional.
- Moderación de comentarios en inglés: clasificación de textos cortos generados por usuarios para detectar categorías predefinidas, siempre que se validen las etiquetas de salida.
- Enrutamiento de consultas: usar la clasificación para decidir si una consulta va a un modelo generativo, a un sistema de búsqueda o a un humano.
- Cribado de preguntas en sistemas de QA: aprovechando el entrenamiento sobre BoolQ y CommonsenseQA, puede clasificar preguntas de sí/no o de sentido común.
- Despliegue en borde con Hailo: la etiqueta hailo-10h indica que el modelo está pensado para ejecutarse en aceleradores Hailo, útil en dispositivos con restricciones de potencia.
- Prototipado de investigación: como adaptador LoRA sobre Qwen2-1.5B, permite experimentar con ajuste fino de clasificación sin entrenar desde cero.
- Evaluación de sesgos en clasificadores: al ser un modelo pequeño y abierto (no comercial), puede usarse como baseline en estudios académicos de clasificación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información. Como referencia, el modelo base Qwen2-1.5B-Instruct en FP16 requiere aproximadamente 3 GB de VRAM; en cuantización de 4 bits, alrededor de 1 GB. El adaptador LoRA añade una cantidad marginal no especificada.
- GPU recomendadas: no disponible. Por tamaño del modelo base, cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores en FP16, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del modelo base (1.5B), aunque no se confirma en la información.
- Opciones de despliegue: no disponible. La etiqueta hailo-10h sugiere despliegue en Hailo; para el modelo base Qwen2-1.5B serían habituales vLLM, llama.cpp, Ollama o TGI, pero no se documenta compatibilidad con el adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aegis Firewall Generic Text Heavy | ~1.5B (base) + LoRA | No disponible | CC BY-NC-SA 4.0 | Gated en Hugging Face |
| Qwen2-1.5B-Instruct (base) | 1.5B | 32K (según documentación pública de Qwen2) | Apache 2.0 | Abierto |
| Modelos de clasificación de texto en inglés (p. ej. DeBERTa-v3-base) | ~184M | 512 tokens | MIT / Apache 2.0 (según variante) | Abierto |

No se dispone de datos de rendimiento comparativo para el adaptador. La comparación con el modelo base es directa en arquitectura, pero el adaptador cambia la tarea. Frente a clasificadores encoder como DeBERTa, el enfoque decoder+LoRA es menos habitual para clasificación y no hay métricas que lo respalden.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia; no apto para producción comercial sin permiso expreso.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede bloquear descargas automatizadas en CI/CD.
- Sin benchmarks ni model card detallada: no hay evidencia publicada de precisión, recall ni calibración del clasificador.
- Idioma limitado al inglés: no se garantiza comportamiento en castellano u otros idiomas.
- Riesgo de alucinación y etiquetas erróneas: al derivar de un modelo generativo de 1.5B, la clasificación puede ser menos fiable que un encoder dedicado; no se documenta el esquema de etiquetas ni la temperatura de inferencia.
- Sesgos: los datasets de entrenamiento (BoolQ, CommonsenseQA) tienen sesgos conocidos de dominio y estilo; el adaptador puede heredarlos.
- Autor individual y sin tracción (0 descargas, 0 likes): no hay señales de mantenimiento ni soporte comunitario.
- Compatibilidad con Hailo no verificada: la etiqueta hailo-10h no viene acompañada de instrucciones de conversión ni de artefactos compilados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/3p3r/aegis-firewall-generic-text-heavy
- Modelo base: https://huggingface.co/Qwen/Qwen2-1.5B-Instruct
- Dataset BoolQ: https://huggingface.co/datasets/google/boolq
- Dataset CommonsenseQA 2.0: https://huggingface.co/datasets/tasksource/commonsense_qa_2.0
