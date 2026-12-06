# mradermacher/PrismCode-8B-GGUF

## Resumen

PrismCode-8B-GGUF es una compilación de cuantizaciones en formato GGUF del modelo PrismCode-8B, publicado por el usuario mradermacher a partir de los pesos originales de flintglass. No se trata de un modelo entrenado desde cero, sino de una conversión estática a múltiples niveles de cuantización pensada para su uso con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.). El modelo base cuenta con 8.190.735.360 parámetros según los datos de safetensors, lo que lo sitúa en la categoría de modelos de 8B.

El repositorio ofrece una batería de cuantizaciones que abarca desde Q2_K hasta Q8_0, además de F16 e IQ4_XS, lo que permite desplegar el modelo en un rango amplio de hardware, desde GPUs de gama media hasta equipos con memoria muy limitada. La fecha de creación del repositorio (diciembre de 2026) y la ausencia de descargas o likes indican que se trata de una publicación reciente y sin tracción comunitaria registrada.

La información pública disponible es muy escasa: no se especifican licencia, idiomas, pipeline ni detalles de entrenamiento del modelo base. Esto limita la evaluación rigurosa y obliga a tratar cualquier dato no confirmado como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 8B; arquitectura no confirmada en la información) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base PrismCode-8B (si es un transformer denso, híbrido o MoE). El dato de parámetros totales (8.190.735.360) es coherente con un modelo denso de aproximadamente 8B, pero no se confirma en la información proporcionada. Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones.

Lo único documentado en la model card es el proceso de cuantización: se indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere una conversión desde pesos Hugging Face a GGUF con cuantización de tensores de salida. No hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio sugiere un ajuste orientado a diálogo, aunque no se detalla su alcance.
- Generación de código: el nombre "PrismCode" apunta a un modelo especializado en código, pero no se confirma en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse en GPUs de consumo con 8-12 GB de VRAM, lo que facilita pruebas de generación de código en entornos de desarrollo sin conexión.
- Prototipado rápido con Ollama o LM Studio: al estar en formato GGUF, se integra directamente en estas herramientas para experimentar con asistentes conversacionales sin infraestructura adicional.
- Generación de código en pipelines de CI/CD: si el modelo base confirma su especialización en código, podría usarse para autocompletar o revisar fragmentos en entornos con recursos limitados, aunque la falta de datos de benchmarks impide garantizar su calidad.
- Asistencia en entornos con hardware restringido: las variantes Q2_K y Q3_K permiten ejecutar el modelo en CPUs o GPUs con menos de 6 GB de memoria, útil para pruebas de concepto o entornos embebidos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles distintos, lo que permite medir el impacto de la cuantización en la calidad de salida para un mismo modelo base.
- Investigación sobre degradación por cuantización: útil para estudiar cómo afectan Q2_K frente a Q8_0 en tareas de generación de código, siempre que se disponga de un conjunto de evaluación propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño de 8B y cuantización):
  - F16: ~16 GB
  - Q8_0: ~8,5 GB
  - Q6_K: ~6,5 GB
  - Q5_K_M: ~5,7 GB
  - Q4_K_M: ~4,9 GB
  - Q3_K_M: ~4,0 GB
  - Q2_K: ~3,0 GB
- GPU recomendadas: RTX 4090 (24 GB) para F16 o Q8_0; RTX 3060/4060 (8-12 GB) para Q4_K_M y Q5_K_M; GPUs con 4-6 GB para Q2_K y Q3_K.
- Cabe en GPU de consumo: sí, en la mayoría de configuraciones con cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían el modelo base en safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables de la misma categoría (8B especializados en código) con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor del modelo base antes de usarlo en producción.
- Idiomas no declarados: se desconoce si el modelo soporta castellano u otros idiomas distintos del inglés.
- Sin benchmarks publicados: no hay evidencia de rendimiento en tareas de código, razonamiento o matemáticas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin datos de evaluación no se puede estimar su magnitud.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de salida, especialmente en tareas de código donde la precisión sintáctica es crítica.
- Repositorio sin tracción (0 descargas, 0 likes): no hay validación comunitaria ni informes de uso real.
- El modelo base podría tener restricciones de uso no reflejadas en este repositorio de cuantizaciones; verificar siempre la licencia del modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismCode-8B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-8B
