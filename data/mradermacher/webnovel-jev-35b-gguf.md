# mradermacher/WebNovel-JEV-35B-GGUF

## Resumen

WebNovel-JEV-35B-GGUF es una cuantización estática del modelo WebNovel-JEV-35B, publicada por el usuario mradermacher en Hugging Face. El repositorio no contiene un modelo original, sino una conversión a formato GGUF del modelo base alojado en shiqianyan/WebNovel-JEV-35B, orientada a su ejecución en herramientas de inferencia local compatibles con GGUF (llama.cpp, Ollama, LM Studio, entre otras). El nombre sugiere un modelo afinado para la generación de novelas web, aunque la model card del repositorio no aporta detalles sobre el proceso de ajuste.

La información disponible es mínima: la model card únicamente documenta los parámetros de la conversión y la lista de cuantizaciones generadas. No se publican datos sobre arquitectura, licencia, idiomas, contexto ni rendimiento. El tamaño del repositorio (1,5 GB) resulta llamativamente pequeño para un modelo de 35B, lo que sugiere que el contenido efectivo del repo podría estar incompleto o que los pesos no están íntegramente alojados en él; conviene verificar la integridad de los ficheros antes de su uso en producción.

Por tanto, esta ficha describe lo que puede confirmarse a partir de los metadatos y de la model card, y marca explícitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica 35B; no se especifica familia ni tipo) |
| Parametros totales | 35B según el nombre del modelo (recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base WebNovel-JEV-35B: la model card del repositorio GGUF no incluye detalles sobre el tipo de transformer, la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de alineación como RLHF o DPO. El nombre "WebNovel" apunta a un ajuste orientado a la escritura de novelas web, pero no se documenta el corpus ni el método.

Lo único verificable es el proceso de conversión: la model card indica `convert_type: hf` y `quantize_version: 2`, lo que confirma que los pesos se convirtieron desde el formato de Hugging Face a GGUF mediante la herramienta de cuantización estática de llama.cpp. Se han generado doce variantes de cuantización, desde x-f16 (sin pérdida) hasta Q2_K (2 bits por peso), pasando por las familias K-quant e IQ4_XS. No se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto: el modelo está orientado, por su nombre, a la escritura creativa y a la generación de narrativa extensa (novelas web).
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la información publicada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Escritura creativa asistida: generación de capítulos de novelas web con continuidad narrativa, aprovechando el ajuste temático implícito en el nombre del modelo.
- Prototipado de asistentes de ficción: creación de personajes y tramas en entornos de prueba con llama.cpp u Ollama.
- Generación de borradores literarios: producción de texto de relleno o primeras versiones que un autor humano revisa y edita después.
- Experimentación con cuantizaciones: comparación del impacto de Q2_K frente a Q4_K_M o Q8_0 en la calidad del texto narrativo, dado que el repositorio ofrece todas las variantes.
- Despliegue local en hardware de consumo: uso de las cuantizaciones de menor tamaño (Q2_K, Q3_K_S) para ejecutar el modelo en equipos con recursos limitados, siempre que se verifique la integridad de los pesos.
- Evaluación de modelos de nicho: estudio comparativo de modelos afinados para dominios específicos (ficción serializada) frente a modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con fiabilidad. El tamaño del repositorio (1,5 GB) no es coherente con un modelo de 35B en ninguna cuantización, por lo que no puede derivarse una estimación de VRAM a partir de los datos proporcionados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no verificable sin conocer el tamaño real de los pesos.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio son compatibles con el formato GGUF; vLLM y TGI requieren verificación adicional según la arquitectura del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (ajuste para narrativa web de 35B) con datos verificables de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La licencia no está especificada, lo que impide confirmar si se permite el uso comercial. Es imprescindible consultar el repositorio del modelo base (shiqianyan/WebNovel-JEV-35B) antes de cualquier despliegue en producción.
- El tamaño del repositorio (1,5 GB) es inconsistente con un modelo de 35B; los ficheros podrían estar incompletos o los pesos no estar íntegramente alojados. Verificar la integridad antes de usar.
- El recuento de parámetros del nombre no está verificado.
- No se documentan sesgos conocidos, pero un modelo entrenado para narrativa web puede reproducir estereotipos presentes en el corpus original.
- Riesgo de alucinación no evaluado; no hay datos de benchmarks ni de evaluaciones de calidad.
- No se especifican los idiomas soportados; el uso en castellano no está garantizado.
- El modelo base no está documentado en la información disponible, por lo que no pueden evaluarse sus limitaciones de contexto ni de alineación.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/WebNovel-JEV-35B-GGUF
- Modelo base: https://huggingface.co/shiqianyan/WebNovel-JEV-35B
