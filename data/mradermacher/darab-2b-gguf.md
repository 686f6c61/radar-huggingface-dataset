# mradermacher/Darab-2B-GGUF

## Resumen

Darab-2B-GGUF es una colección de cuantizaciones estáticas en formato GGUF generadas por mradermacher a partir del modelo base Darab-2B, publicado por el usuario mzakersh en Hugging Face. El repositorio no incluye model card técnica propia: únicamente contiene metadatos del proceso de conversión (versión de cuantización 2, conversión desde formato HF, tensor de salida cuantizado) y la lista de cuantizaciones producidas. No se dispone de información sobre arquitectura, datos de entrenamiento, idiomas ni licencia del modelo original.

El interés de este repositorio es práctico: permite ejecutar Darab-2B en entornos con recursos limitados mediante llama.cpp u otros runners compatibles con GGUF, cubriendo desde cuantizaciones de 2 bits (Q2_K) hasta 8 bits (Q8_0) y punto flotante de 16 bits (F16). Al tratarse de un modelo de aproximadamente 2 000 millones de parámetros, es candidato a inferencia en GPU de consumo e incluso en CPU.

La ficha se limita a documentar lo verificable en la información disponible. Cualquier dato sobre capacidades, rendimiento o licencia del modelo base debe consultarse en el repositorio original de mzakersh/Darab-2B, que no forma parte de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 2B (inferido del nombre; no confirmado en la informacion) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado a partir de pesos en formato HF) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base Darab-2B en los datos disponibles. El repositorio es exclusivamente una conversión de formato: los metadatos indican `convert_type: hf` (conversión desde pesos Hugging Face), `output_tensor_quantised: 1` y `quantize_version: 2`, lo que corresponde al pipeline estándar de llama.cpp para producir GGUF estáticos. No hay datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones arquitectónicas.

El único aspecto técnico reseñable es la disponibilidad de cuantizaciones K-quant e I-quant (IQ4_XS), que aplican cuantización por bloques con escalas y mínimos para preservar la calidad en rangos de 2 a 6 bits, además de las variantes clásicas de 8 bits y F16 sin pérdida apreciable.

## Capacidades

- No se dispone de información verificada sobre las capacidades del modelo base.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de razonamiento multi-paso ni uso como agente.
- No se confirman capacidades multilingües ni idiomas cubiertos.
- No se confirman capacidades de visión, audio ni modo de razonamiento extendido.
- La única capacidad verificable es la de ejecución en inferencia local mediante el formato GGUF con llama.cpp y runners compatibles.

## Casos de uso

- Inferencia local en CPU: las cuantizaciones Q2_K, Q3_K_S y Q4_K_S permiten ejecutar un modelo de ~2B parámetros en equipos sin GPU dedicada, usando llama.cpp con RAM del orden de 2 a 4 GB.
- Prototipado en GPU de consumo: la variante Q4_K_M o Q5_K_M encaja en GPUs con 4-6 GB de VRAM, útil para pruebas de integración antes de escalar a modelos mayores.
- Despliegue en dispositivos de borde: el tamaño reducido del GGUF facilita empaquetar el modelo en entornos con almacenamiento y memoria limitados, siempre que la licencia del modelo base lo permita (dato no disponible).
- Evaluación comparativa de cuantizaciones: el repositorio ofrece el mismo modelo en 12 niveles de cuantización, lo que permite medir la degradación de calidad frente a tamaño en un pipeline propio.
- Servicio de inferencia ligero con Ollama o llama.cpp server: al ser GGUF, se integra directamente en flujos de trabajo que ya usan estos runners sin conversión adicional.
- Filtrado o clasificación de texto a pequeña escala: un modelo de ~2B puede emplearse en tareas acotadas de etiquetado o extracción, aunque la calidad real no puede confirmarse sin benchmarks del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño de fichero típico para ~2B parámetros):
  - Q2_K: en torno a 1,0-1,5 GB.
  - Q4_K_M: en torno a 1,5-2,0 GB.
  - Q8_0: en torno a 2,5-3,0 GB.
  - F16: en torno a 4,0-5,0 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M (GTX 1650, RTX 3050, RTX 4060); A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de modelos con 4 GB o más de VRAM en cuantizaciones de 4-5 bits.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, servidores compatibles con GGUF (koboldcpp, text-generation-webui). vLLM y TGI no son la vía natural para GGUF, aunque vLLM soporta algunos modelos GGUF de forma experimental.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card del repositorio no aporta información sobre sesgos, alucinación o limitaciones del modelo base; no pueden evaluarse sin consultar el repositorio original.
- La licencia no está indicada, por lo que no se puede confirmar el uso comercial; es imprescindible verificar la licencia de mzakersh/Darab-2B antes de cualquier despliegue en producción.
- El repositorio es una conversión de terceros (mradermacher), no el modelo oficial; la calidad de la cuantización depende del pipeline aplicado y no hay validación publicada.
- Las cuantizaciones de 2 y 3 bits (Q2_K, Q3_K_S) degradan la calidad de forma notable en modelos pequeños; para uso real se recomienda Q4_K_M o superior.
- No hay información sobre longitud de contexto efectiva ni idiomas; no debe asumirse cobertura multilingüe.
- Creado y actualizado en diciembre de 2026 con 0 descargas y 0 likes: no hay evidencia de uso ni validación por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Darab-2B-GGUF
- Modelo base: https://huggingface.co/mzakersh/Darab-2B
