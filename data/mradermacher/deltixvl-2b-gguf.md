# mradermacher/DeltixVL-2B-GGUF

## Resumen

`mradermacher/DeltixVL-2B-GGUF` es un repositorio de cuantizaciones estáticas en formato GGUF generadas por el usuario mradermacher a partir del modelo base `poliyenko-maks/DeltixVL-2B`. No se trata de un modelo entrenado desde cero, sino de una conversión y cuantización (convert_type: hf, quantize_version: 2) orientada a su despliegue en motores de inferencia basados en GGUF, como llama.cpp u Ollama.

El repositorio ocupa aproximadamente 1,3 GB e incluye múltiples variantes de cuantización (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS y x-f16). El nombre sugiere un modelo de 2B parámetros de la familia "DeltixVL", aunque la model card no aporta documentación técnica del modelo original ni de la conversión.

La relevancia práctica de este repositorio es permitir ejecutar el modelo DeltixVL-2B en hardware de consumo mediante cuantizaciones reducidas, aunque la ausencia de licencia declarada, idiomas soportados y documentación de capacidades limita seriamente su evaluación para entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre del repo indica 2B, sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica, convert_type: hf) |
| Tamano del repositorio | 1,3 GB |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura del modelo base `poliyenko-maks/DeltixVL-2B`: no se indica si es transformer denso, Mixture of Experts, hibrido o SSM. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal.

Lo único verificable en el README es el proceso de cuantización: cuantización estática sobre una conversión desde formato Hugging Face (`convert_type: hf`), con `quantize_version: 2` y `output_tensor_quantised: 1`. No se especifica si se preserva el `mmproj` (proyector multimodal), dato relevante dado el sufijo "VL" del nombre del modelo.

## Capacidades

- Generación de texto: asumible por el formato GGUF, pero no documentada explícitamente.
- Capacidades multimodales: el sufijo "VL" del nombre sugiere visión-lenguaje, pero la model card no lo confirma ni indica si el `mmproj` está incluido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (campo de idiomas vacío).
- Modo de razonamiento (etiquetas think): no disponible.
- Audio: no disponible.

## Casos de uso

- Despliegue local con llama.cpp: cargar las cuantizaciones Q4_K_M o Q5_K_M (las más equilibradas en tamaño y calidad) en un servidor local con llama.cpp para tener un modelo de ~2B parámetros ejecutándose sin GPU dedicada.
- Prototipado en portátil: usar las variantes Q2_K o Q3_K_S, que reducen significativamente el peso del repositorio, para pruebas rápidas en CPU con memoria limitada.
- Integración con Ollama o LM Studio: importar el GGUF mediante los mecanismos nativos de Ollama (Modelfile) o LM Studio para disponer de una API local compatible con OpenAI.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, lo que permite medir experimentalmente la degradación de calidad entre Q2_K y x-f16 en una tarea concreta.
- Inferencia en entornos con memoria restringida: usar Q8_0 o x-f16 cuando se disponga de VRAM suficiente y se requiera la máxima fidelidad numérica respecto al modelo original.
- Investigación reproducible: servir como artefacto fijado por tag/revisión para reproducir experimentos de cuantización estática (quantize_version 2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el tamaño del repo (1,3 GB) incluye el conjunto de cuantizaciones, no un único archivo. La regla aproximada para un modelo de 2B en GGUF sería de ~1 a 2 GB en Q4 y ~4 GB en x-f16, pero **no debe inferirse** sin confirmar el tamaño real de los tensores.
- GPU recomendadas: no disponible.
- GPU de consumo: previsiblemente viable en GPUs con 4–8 GB de VRAM en cuantizaciones bajas (Q3/Q4), aunque no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/DeltixVL-2B-GGUF | no disponible (nombre sugiere 2B) | no disponible | GGUF | no disponible | Hugging Face, 0 descargas |
| poliyenko-maks/DeltixVL-2B (base) | no disponible | no disponible | Hugging Face | no disponible | Hugging Face (referencia del README) |

No se dispone de modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se permite determinar si el uso comercial está autorizado. Es un bloqueo crítico para producción hasta que el autor del modelo base publique la licencia.
- Repositorio con 0 descargas y 0 likes: sin señales de validación por parte de la comunidad.
- Model card mínima: solo contiene metadatos de cuantización; no hay información sobre arquitectura, capacidades, idiomas ni seguridad.
- Posible multimodalidad no verificada: si el modelo base es visión-lenguaje (sufijo "VL"), el `mmproj` podría no estar incluido (`skip_mmproj` vacío no garantiza su presencia).
- Riesgo de alucinación: desconocido, no evaluado.
- Idiomas: no disponibles; no se puede asumir soporte de español.
- Sesgos: no documentados.
- Contexto máximo: no disponible; usar en tareas que requieran contexto largo es arriesgado sin esta información.
- Compatibilidad: las cuantizaciones K-quant e IQ4_XS requieren versiones recientes de llama.cpp; versiones antiguas pueden no reconocerlas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DeltixVL-2B-GGUF
- Modelo base: https://huggingface.co/poliyenko-maks/DeltixVL-2B
