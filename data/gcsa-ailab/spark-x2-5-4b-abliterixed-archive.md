# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive

## Resumen

Spark-X2.5-4B-Abliterixed-Archive es un archivo público que reúne tres variantes cuantizadas (BF16, FP8 y NVFP4) de una versión derivada del modelo base XHToken/Spark-X2.5-4B, publicada por GCSA-AiLab como versión comunitaria no oficial. El modelo original es un transformer denso de clase 4B, con 4,11 millardos de parámetros en BF16, orientado a uso local y con soporte para más de 200 idiomas.

El repositorio se distribuye como archivo único de 38,1 GB que contiene los tres formatos de peso; la propia model card recomienda descargar solo el directorio de la versión deseada en lugar del repositorio completo. Los pesos están en safetensors y usan el formato compressed-tensors, compatible con vLLM y con la nomenclatura de cuantizaciones estable (bf16, fp8, nvfp4).

La característica diferencial de este derivado es el tratamiento experimental del comportamiento de rechazo («abliteration», familia Abliterix v24 trial 3), que reduce los filtros de seguridad del modelo base. Esto lo hace relevante para investigación sobre alineamiento y para despliegues controlados, pero no para uso en producción orientado al público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso; 36 capas (27 de atención con ventana deslizante y 9 de atención completa) |
| Parametros totales | Aproximadamente 4,11 B en BF16 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (contexto nativo del modelo original) |
| Tipos de cuantizacion | BF16, FP8, NVFP4; formato compressed-tensors |
| Idiomas soportados | Más de 200 idiomas (según la model card del modelo original) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 38,1 GB; subdirectorios BF16, FP8 y NVFP4) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 36 capas que intercala tres capas de atención con ventana deslizante por cada capa de atención global (27 + 9). Este patrón reduce el coste computacional en documentos largos frente a un modelo completamente global, y sostiene su ventana de contexto nativa de 1.048.576 tokens. La información disponible no detalla dimensiones de cabezas, tamaño de la ventana deslizante ni hiperparámetros de entrenamiento.

El modelo original fue preentrenado con aproximadamente 20 billones (trillion) de tokens, y posteriormente ajustado con aprendizaje por refuerzo y destilación desde varios profesores para razonamiento, programación, seguimiento de instrucciones y uso de herramientas. No se especifica en la información disponible la composición del dataset, la técnica exacta de RL (por ejemplo, familia RLHF, DPO o RLVR) ni qué docentes participaron. Sobre el derivado no se documenta en detalle el procedimiento de abliteration: solo se indica que pertenece a la familia Abliterix v24 trial 3 y que modifica el comportamiento de rechazo.

## Capacidades

- Generación de texto en más de 200 idiomas, según las especificaciones del modelo original.
- Razonamiento, programación y seguimiento de instrucciones, potenciados por RL y destilación del modelo base.
- Uso de herramientas (tool calling) heredado del ajuste del modelo original.
- Procesamiento de documentos largos gracias a la ventana de contexto de hasta 1.048.576 tokens con atención mixta global y deslizante.
- Cuantizaciones listas para inferencia: BF16, FP8 y NVFP4 en el mismo archivo, seleccionables por subdirectorio.
- Comportamiento de rechazo reducido (abliteration), útil para estudios de alineamiento y sobre-rechazo; debe manejarse como capacidades experimentales, no como una mejora.
- No se documentan capacidades de visión, audio, ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y tasas de rechazo: el derivado permite comparar el comportamiento del modelo base frente a una versión con filtros atenuados, midiendo sobre-rechazo y falsos positivos de seguridad en conjuntos como WildChat o prompts benignos.
- Análisis de documentos extensos para uso interno: los 1.048.576 tokens de contexto y la atención mixta permiten procesar contratos, expedientes o logs largos en una sola pasada, aunque en entornos controlados y con revisión humana de las salidas.
- Generación de código en pipelines internos: el soporte de tool calling heredado y la ventana amplia lo hacen apto para asistentes de código que deben analizar repositorios completos, en desarrollo o entornos de staging.
- Prototipado multilingüe: con más de 200 idiomas, es útil para probar interfaces, resúmenes y traducciones en idiomas poco cubiertos antes de pasar a un modelo mayor o comercial.
- Estudio de jailbreaks y robustez: al tener los rechazos atenuados, sirve para evaluar clasificadores de entrada/salida y crear conjuntos de datos adversarios en laboratorio.
- Despliegue local con vLLM en formato FP8 o NVFP4: la compatibilidad con compressed-tensors y vllm permite pruebas de throughput en tarjetas de 16–24 GB para casos de investigación no orientados al público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con pesos BF16 del modelo de 4,11 B: aproximadamente 8–9 GB solo pesos, más caché KV; en la práctica, entre 12 y 16 GB para contextos moderados.
- Con FP8: aproximadamente 4–5 GB de pesos; en entorno de 8–12 GB puede ejecutarse con ventanas de contexto moderadas; el contexto de 1M sería inviable en tarjetas consumer.
- Con NVFP4: aproximadamente 2–3 GB de pesos, apto para GPUs Blackwell nativas y compatible con ejecución cuantizada en vLLM.
- GPUs recomendadas: H100/A100 para contextos largos y producción; L40S o similares para FP8; RTX 4090 o RTX 5090 en consumer para BF16 con contexto moderado; RTX 4090/3090 en FP8/NVFP4 para contextos más largos.
- Opciones de despliegue: vLLM (soporte explícito por etiqueta y formato compressed-tensors), transformers como backend de referencia. No se documenta compatibilidad con llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La ventana de 1.048.576 tokens implica costes de KV-cache muy elevados; no se aportan cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros modelos de la misma categoría para comparar directamente; el único contexto comparativo posible es con su propio modelo base XHToken/Spark-X2.5-4B, que no está incluido en el repositorio analizado ni cuenta aquí con benchmarks publicados.

## Limitaciones y advertencias

- Filtros de seguridad reducidos de forma experimental (abliteration): el modelo puede generar contenido sensible, controvertido o inapropiado. No debe desplegarse en aplicaciones de cara al público, entornos con menores ni sistemas que exijan alta seguridad.
- Riesgo de alucinación: como cualquier modelo de 4B, la precisión factual en tareas de conocimiento abierto es menor que en modelos mayores; no hay datos de benchmarks que permitan cuantificarlo.
- Ausencia de métricas: no se han publicado benchmarks del derivado ni del modelo base en la información disponible; las decisiones de calidad deben basarse en evaluaciones propias.
- Contexto grande pero costoso: alcanzar 1.048.576 tokens reales en inferencia exige memoria y computación muy por encima de las tarjetas consumer; el contexto útil depende del runtime y de la RAM disponible.
- Comportamiento multilingüe: se declaran más de 200 idiomas a partir del modelo base, sin evaluaciones específicas del derivado.
- Licencia: Apache-2.0 permite uso comercial, pero la model card recomienda uso exclusivo en investigación, pruebas o entornos controlados. La responsabilidad legal y ética por las salidas recae en el usuario.
- Derivado no oficial: GCSA-AiLab no asume responsabilidad por consecuencias de uso; no hay garantía de seguridad por defecto.
- Repositorio de 38,1 GB: descargar la totalidad supone un coste de almacenamiento notable; deben elegirse los subdirectorios BF16, FP8 o NVFP4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive
- Variante NVFP4: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4
- Variante FP8: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-FP8
- Variante BF16: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16
- Modelo base original: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración original: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia upstream: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Documentación técnica (inglés): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md
- Documentación técnica (chino simplificado): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-zh-CN.md
- Guía de uso (inglés): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/en.md
- Guía de uso (chino simplificado): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/zh-CN.md
- Guía de uso (chino tradicional): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/zh-TW.md
- Guía de uso (japonés): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/ja.md
- Guía de uso (coreano): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/ko.md
- Guía de uso (francés): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/fr.md
- Guía de uso (portugués): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/pt.md
