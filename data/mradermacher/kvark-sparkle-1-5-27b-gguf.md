# mradermacher/Kvark-Sparkle-1.5-27B-GGUF

## Resumen

Kvark-Sparkle-1.5-27B-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generadas por mradermacher a partir del modelo original Egzakta/Kvark-Sparkle-1.5-27B. El repositorio no contiene el modelo base en sí, sino un conjunto de versiones comprimidas pensadas para su ejecución en llama.cpp y herramientas compatibles, lo que facilita el despliegue en hardware modesto.

El nombre del modelo sugiere 27B parámetros, pero el dato real disponible en safetensors es de 460.730.096 parámetros, una discrepancia notable que conviene tener en cuenta al planificar el despliegue. El tamaño del repositorio es de 1,6 GB, coherente con un modelo de ese orden y con las cuantizaciones incluidas.

La información pública es muy escasa: no se declaran licencia, idiomas ni pipeline, y no hay resultados de benchmarks. Esta ficha recoge lo disponible y marca explícitamente como "no disponible" todo aquello que no consta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 460.730.096 (según safetensors); el nombre indica 27B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base (transformer, MoE, híbrida u otra), ni sobre los datos de entrenamiento, número de tokens, composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. La model card del repositorio de cuantización se limita a los metadatos del proceso de conversión (quantize_version 2, output_tensor_quantised 1, convert_type hf) y a la lista de cuantizaciones generadas.

El proceso de cuantización se ha realizado con la herramienta habitual de llama.cpp a partir del modelo original en Hugging Face (Egzakta/Kvark-Sparkle-1.5-27B), produciendo versiones estáticas desde x-f16 hasta Q2_K e IQ4_XS. No se documenta ninguna innovación técnica adicional en la conversión.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje, aunque no se documenta explícitamente.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo pensamiento, visión, audio): no disponible.

## Casos de uso

- Inferencia local en CPU: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en equipos sin GPU dedicada mediante llama.cpp, con un consumo de memoria moderado dado el tamaño del repositorio (1,6 GB).
- Prototipado rápido en portátiles: las versiones Q2_K e IQ4_XS reducen el peso al mínimo para pruebas de concepto en máquinas con poca RAM.
- Despliegue en edge devices: el formato GGUF y las cuantizaciones bajas facilitan la ejecución en dispositivos con recursos limitados.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un rango amplio (de x-f16 a Q2_K) para medir la degradación de calidad según el nivel de compresión.
- Integración en pipelines con Ollama o llama.cpp: al ser GGUF, se puede cargar directamente en estas herramientas sin conversión adicional.
- Fine-tuning ligero sobre la versión f16: la cuantización x-f16 sirve como punto de partida para ajustes posteriores antes de volver a cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 1,6 GB, por lo que las cuantizaciones bajas (Q2_K, IQ4_XS) caben en GPUs con 2-4 GB y las altas (Q8_0, x-f16) requieren más.
- GPU recomendadas: no disponible; por tamaño, una RTX 3060 o superior podría manejar las cuantizaciones medias.
- ¿Cabe en GPU consumer? Sí, previsiblemente en la mayoría de cuantizaciones dado el tamaño del repo, aunque no se confirma.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables de la misma categoría ni de datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Discrepancia entre el nombre (27B) y los parámetros reales en safetensors (460M): verificar antes de asumir capacidades.
- Licencia no declarada: riesgo para uso comercial; es necesario contactar con el autor original antes de desplegar en producción.
- Idiomas no declarados: no se puede garantizar soporte multilingüe.
- Sin benchmarks: imposible evaluar la calidad real del modelo.
- Riesgo de alucinación: inherente a los modelos de lenguaje, agravado por la falta de documentación sobre alineación.
- Cuantizaciones bajas (Q2_K, IQ4_XS) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kvark-Sparkle-1.5-27B-GGUF
- Modelo original: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B
