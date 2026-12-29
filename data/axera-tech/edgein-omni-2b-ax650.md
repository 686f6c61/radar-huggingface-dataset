# AXERA-TECH/EdgeIn-Omni-2B-AX650

## Resumen
EdgeIn-Omni-2B-AX650 es un checkpoint publicado por AXERA-TECH orientado a la familia de aceleradores de IA Axera AX650. El identificador indica un modelo multimodal u "omni" de aproximadamente 2.000 millones de parámetros, pero **no hay información detallada en la model card disponible** (solo contiene la licencia Apache 2.0) ni en los metadatos de Hugging Face.

Se trata de un repositorio recién creado (29 de diciembre de 2026) sin descargas ni likes registrados en el momento de la consulta, y sin pipeline de inferencia declarado, lo que evita confirmar la modalidad exacta. Por el sufijo "-AX650" es razonable inferir que se trata de pesos preparados o cuantizados para ejecutarse en chips AX650, pero esta hipótesis no está confirmada por la documentación proporcionada.

Su relevancia potencial radica en ser una entrega de pesos para despliegue en edge con licencia permisiva (Apache 2.0), pero cualquier evaluación técnica hoy debe considerarse preliminar y sujeta a la documentación que publique el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (nombre sugiere ~2B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento
La model card publicada no incluye sección de arquitectura, dataset de entrenamiento ni detalles de fases de post-entrenamiento (RLHF, DPO u otras). No se dispone de información sobre número de tokens de preentrenamiento, composición del corpus ni innovaciones técnicas como decoding especulativo, atención lineal o patrones híbridos.

El nombre "Omni" sugiere capacidades multimodales y el sufijo "AX650" apunta a una distribución optimizada para el acelerador AX650 de AXERA, pero ninguno de estos extremos está documentado en el material consultado.

## Capacidades
No hay documentación que confirme capacidades específicas más allá de lo que sugiere el nombre del modelo:
- Posible generación de texto y multimodalidad (inferido de "Omni", no confirmado)
- Posible ejecución en el chip AX650 (inferido del sufijo, no confirmado)
- Soporte de tool calling / function calling: no disponible
- Razonamiento agéntico multi-paso: no disponible
- Capacidades multilingües: no disponible
- Capacidades especiales (thinking, visión, audio): no disponibles

## Casos de uso
Al no existir documentación funcional, estos son escenarios hipotéticos que habría que validar contra la documentación del autor:

- Inferencia en edge con acelerador AX650: desplegar un modelo ~2B en dispositivos de bajo consumo usando las NPU/SoC de Axera, si los pesos están efectivamente compilados para ese hardware.
- Asistentes on-device: chat local en dispositivos empotrados con limitaciones de memoria y sin conectividad a la nube.
- Procesamiento multimodal en cámara o sensores: si "Omni" implica visión, asignaciones tipo descripción de escenas, OCR o moderación local.
- Pipelines de automatización industrial: sustituir servicios en la nube por inferencia local en placas AX650 con alimentación reducida.
- Prototipos de investigación sobre cuantización y optimización para NPUs: el repositorio puede servir como referencia de pesos ya adaptados a un objetivo de compilación concreto.
- Integración en firmware o sistemas embebidos: al requerir menos memoria que modelos fundacionales mayores, permitiría empaquetar un modelo generativo en imágenes de dispositivo.
- Evaluación comparativa de ecosistema Axera: revisar como rendimiento de referencia frente a otros checkpoints del mismo autor en el hub.

Cada uno de estos casos requiere confirmación sobre la modalidad real del modelo, el formato de pesos disponible y el soporte de cuantización en el SDK de Axera.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. Como referencia genérica, un modelo de ~2B en FP16 rondaría los 4 GB de pesos, y en cuantizaciones de 4 bits aproximadamente 1–1,5 GB; estas cifras son estimaciones genéricas y no están confirmadas para este checkpoint.
- GPU recomendadas: no disponible. El sufijo sugiere despliegue en acelerador Axera AX650 en lugar de GPU de escritorio o servidor.
- Cabe en GPU de consumo: presumiblemente sí para variantes cuantizadas, pero no hay confirmación de formatos (GGUF, MNIST, binario propietario para NPU, etc.).
- Opciones de despliegue: no disponible. No hay confirmación de soporte para vLLM, llama.cpp, Ollama, TGI, ONNX Runtime ni el runtime propietario de Axera.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría ni con el mismo objetivo de hardware.

## Limitaciones y advertencias
- Ausencia casi total de documentación: la model card solo contiene la licencia, lo que impide verificar arquitectura, datos de entrenamiento, contexto máximo y formatos de pesos.
- Incertidumbre sobre la modalidad: "Omni" sugiere multimodalidad, pero no se especifica si el modelo acepta imagen, audio o solo texto.
- Riesgo de alucinación y sesgos: no evaluados; sin documentación sobre alineamiento (RLHF/DPO) no es prudente asumir comportamiento controlado.
- Dependencia del ecosistema Axera: el especializado sufijo AX650 puede implicar que los pesos solo sean utilizables con el SDK y runtime del fabricante, lo que limita la portabilidad a GPU estándar.
- Cobertura idiomática no declarada: no se puede garantizar calidad en castellano.
- Licencia Apache 2.0: permisiva y apta para uso comercial, sin restricciones de campo de uso conocidas, siempre que se cumplan las obligaciones de atribución.
- Estado del repositorio: cero descargas y cero likes en el momento de la captura; el checkpoint debe considerarse no validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/AXERA-TECH/EdgeIn-Omni-2B-AX650
- No se han encontrado en la búsqueda web otros enlaces (paper, blog, repositorio de código o demo) asociados a este modelo.
