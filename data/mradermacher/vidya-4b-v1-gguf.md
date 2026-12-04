# mradermacher/Vidya-4B-v1-GGUF

## Resumen

Vidya-4B-v1-GGUF es una recopilación de cuantizaciones estáticas en formato GGUF del modelo Vidya-4B-v1, publicado por el usuario mradermacher en Hugging Face. El modelo original fue subido por vedantjadhav701 y esta versión se limita a ofrecer los pesos convertidos y cuantizados para su uso con llama.cpp y herramientas compatibles.

A pesar del nombre "4B", los pesos en safetensors del repositorio suman 7.463.013.674 parámetros, lo que sitúa al modelo en la franja de 7-8 mil millones de parámetros. El repositorio ocupa 49,6 GB e incluye múltiples niveles de cuantización (x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS). La model card no aporta información sobre arquitectura, entrenamiento, licencia ni idiomas.

La relevancia de esta ficha es limitada: se trata de un artefacto de cuantización sin documentación sustancial del modelo base. No se dispone de datos de benchmarks, licencia declarada ni idiomas soportados, por lo que cualquier evaluación rigurosa requiere consultar el repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.463.013.674 (según safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors (pesos originales referenciados) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la documentación proporcionada. El nombre sugiere un transformer de aproximadamente 4B parámetros, pero los safetensors del repositorio suman 7,46B, lo que contradice esa denominación. No hay datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas.

El repositorio es exclusivamente un artefacto de cuantización: los metadatos indican `convert_type: hf` y `quantize_version: 2`, generados a partir del modelo original `vedantjadhav701/Vidya-4B-v1`. No se documenta ningún proceso de entrenamiento propio.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio indica uso previsto para diálogo.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante la infraestructura de Inference Endpoints de Hugging Face.
- Capacidades adicionales (razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión, audio, modo thinking): no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local con llama.cpp: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en estaciones de trabajo sin GPU dedicada, útil para prototipado offline.
- Servicio conversacional ligero: la etiqueta `conversational` y la compatibilidad con endpoints permiten montar un chatbot de bajo coste en infraestructura modesta.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 variantes, lo que facilita medir la degradación de calidad entre Q2_K y x-f16 en tareas concretas.
- Integración en pipelines de inferencia con Ollama o LM Studio: al estar en GGUF, se puede importar directamente en estas herramientas para pruebas de integración.
- Experimentación académica: útil como baseline de un modelo de ~7B en entornos con recursos limitados, siempre que se consulte el repositorio original para conocer la licencia.
- Fine-tuning ligero sobre cuantizaciones: no recomendado en GGUF; para ajuste fino habría que partir de los pesos safetensors originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (inferencia, aproximada según tamaño de pesos):
  - x-f16: ~15 GB
  - Q8_0: ~8 GB
  - Q6_K: ~6 GB
  - Q5_K_M: ~5,5 GB
  - Q4_K_M: ~4,5 GB
  - Q3_K_M: ~3,5 GB
  - Q2_K: ~2,8 GB
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cabría esperar funcionamiento en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 con las cuantizaciones adecuadas, pero no hay confirmación oficial.
- Cabe en GPU de consumo: probablemente sí con Q4_K_M o inferiores en tarjetas de 6-8 GB, aunque no está verificado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (koboldcpp, text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La falta de datos sobre arquitectura, licencia y rendimiento impide establecer una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar el repositorio original `vedantjadhav701/Vidya-4B-v1`.
- Sin model card sustancial: no hay información sobre sesgos, datos de entrenamiento ni mitigaciones.
- Discrepancia de tamaño: el nombre indica 4B pero los safetensors suman 7,46B; conviene verificar los pesos antes de asumir requisitos de memoria.
- Riesgo de alucinación: desconocido, al no haber evaluación publicada.
- Idiomas: no confirmados; no se debe asumir soporte multilingüe.
- Contexto: no documentado; planificar prompts conservadores hasta verificar el límite real.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en tareas de razonamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Vidya-4B-v1-GGUF
- Modelo original: https://huggingface.co/vedantjadhav701/Vidya-4B-v1
- Perfil del cuantizador: https://huggingface.co/mradermacher
