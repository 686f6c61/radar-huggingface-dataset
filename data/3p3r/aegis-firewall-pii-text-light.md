# 3p3r/aegis-firewall-pii-text-light

## Resumen

`aegis-firewall-pii-text-light` es un modelo de clasificación de texto desarrollado por el usuario 3p3r, diseñado como componente ligero de un firewall de datos personales (PII) para filtrar información sensible en flujos de texto en inglés. Está construido mediante fine-tuning de `sentence-transformers/all-MiniLM-L6-v2`, un transformer encoder compacto de la familia MiniLM, y se distribuye en formato safetensors con un tamaño de repositorio de aproximadamente 0,1 GB.

El modelo se entrena sobre una mezcla de datasets de detección y enmascarado de PII: `nvidia/Nemotron-PII`, `ai4privacy/pii-masking-openpii-1.5m`, `ai4privacy/pii-masking-400k` y `gretelai/gretel-pii-masking-en-v1`. Su relevancia actual radica en la necesidad creciente de mecanismos de redacción y control de fuga de datos en pipelines de IA generativa, donde un clasificador pequeño y desplegable en hardware modesto (incluye artefactos para el compilador Hailo-10H) permite aplicar políticas de privacidad antes de que el texto llegue a un LLM.

La licencia CC BY-NC-SA 4.0 restringe el uso comercial y el acceso está restringido (gated) en Hugging Face, lo que condiciona su adopción en entornos de producción empresariales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de sentence-transformers/all-MiniLM-L6-v2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan artefactos para Hailo-10H) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2`, un encoder transformer destilado de la familia MiniLM orientado originalmente a generación de embeddings de frases. Sobre esta base se aplica un fine-tuning para la tarea de clasificación de texto (`text-classification`), orientada a la detección de PII. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset resultante ni si se aplicaron técnicas de ajuste como RLHF o DPO, que en un modelo encoder de clasificación no serían el procedimiento habitual.

Los datos de entrenamiento declarados provienen de cuatro conjuntos centrados en PII: `nvidia/Nemotron-PII`, `ai4privacy/pii-masking-openpii-1.5m`, `ai4privacy/pii-masking-400k` y `gretelai/gretel-pii-masking-en-v1`. La inclusión de la etiqueta `hailo` y `hailo-10h` sugiere que el modelo se preparó para su compilación y despliegue en el acelerador Hailo-10H, aunque no se detallan los pasos de conversión ni las métricas de precisión tras la compilación.

## Capacidades

- Clasificación de texto orientada a la detección de información personal identificable (PII) en inglés.
- Filtrado y enmascarado de datos sensibles como componente de un firewall de datos.
- Procesamiento de texto de entrada para pipelines de privacidad previos a la inferencia con LLM.
- Integración en flujos de compilación para hardware Hailo-10H (según las etiquetas del repositorio).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, coherentes con su naturaleza de clasificador encoder.

## Casos de uso

- Redacción de PII en logs de aplicaciones: el modelo clasifica fragmentos de texto antes de escribirlos en sistemas de observabilidad, permitiendo enmascarar nombres, correos o identificadores y reducir el riesgo de fuga en registros.
- Preprocesado de prompts hacia LLMs: se sitúa como filtro previo en una pasarela de inferencia para detectar y anonimizar datos personales antes de enviar la consulta a un modelo externo.
- Cumplimiento normativo en flujos de atención al cliente: permite auditar o redactar transcripciones y mensajes en inglés antes de almacenarlos, apoyando requisitos de protección de datos.
- Enmascarado en datasets de entrenamiento: se emplea para limpiar corpus en inglés antes de usarlos en fine-tuning, reduciendo la presencia de PII en los datos de entrenamiento.
- Despliegue en el borde con Hailo-10H: al incluir artefactos para este acelerador, encaja en escenarios de procesamiento local de texto sensible sin salida a la nube.
- Filtrado en pipelines de ingesta documental: clasifica extractos de documentos en inglés para separar contenido con PII y derivarlo a un flujo de revisión o cifrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere un modelo de muy baja huella, compatible con CPU y GPUs de gama baja.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente, aunque no hay datos confirmados.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio, sin cifras oficiales.
- Opciones de despliegue: no se documentan explícitamente; el formato safetensors permite su carga con bibliotecas de Hugging Face Transformers, y las etiquetas indican soporte para Hailo-10H.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegis-firewall-pii-text-light | no disponible | no disponible | Clasificacion PII (en) | CC BY-NC-SA 4.0 | Gated en Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | no disponible | no disponible | Embeddings de frases | Apache 2.0 | Publico en Hugging Face |
| Modelos de deteccion PII de ai4privacy | no disponible | no disponible | Enmascarado PII | no disponible | Publico en Hugging Face |

La comparativa se limita a los modelos referenciados en la información disponible; no se aportan métricas comparativas de rendimiento.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas, lo que limita su adopción en productos comerciales.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que añade fricción a la automatización de pipelines.
- Solo inglés: no hay soporte multilingüe declarado, por lo que su uso en textos en castellano u otros idiomas no está garantizado.
- Riesgo de falsos negativos y positivos en la detección de PII: no se publican métricas de precisión o recall, por lo que no puede evaluarse su fiabilidad en producción.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas que podrían dejar pasar datos sensibles.
- No se documentan sesgos conocidos ni limitaciones de contexto específicas.
- La falta de benchmarks y de documentación técnica detallada impide validar su comportamiento antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/3p3r/aegis-firewall-pii-text-light
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset ai4privacy/pii-masking-openpii-1.5m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset ai4privacy/pii-masking-400k: https://huggingface.co/datasets/ai4privacy/pii-masking-400k
- Dataset gretelai/gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
