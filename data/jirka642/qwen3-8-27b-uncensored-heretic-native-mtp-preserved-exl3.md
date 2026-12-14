# jirka642/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-exl3

## Resumen

Esta ficha describe una cuantización EXL3 del modelo `llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved`, un derivado afinado de la familia Qwen3.8 de 27.000 millones de parámetros. El trabajo lo publica el usuario jirka642 en Hugging Face y no desarrolla un modelo nuevo: convierte los pesos originales a formato ExLlamaV3 con el objetivo de reducir el espacio en disco y la VRAM necesaria para inferencia, manteniendo la mayor parte de la calidad del original. El repositorio ocupa 58,7 GB e incluye tres variantes de cuantización (4,0, 5,0 y 6,0 bits por peso).

El modelo base se presenta como una variante "uncensored" y "heretic", es decir, un ajuste que elimina total o parcialmente los rechazos de seguridad del modelo original, y conserva las cabezas MTP (multi-token prediction) nativas del Qwen3.8. El nombre indica además que el autor original ha preservado ese mecanismo de predicción multi-token, algo relevante para decodificación especulativa y para el rendimiento en generación.

La relevancia práctica de esta publicación es doble: por un lado, ofrece pesos listos para ExLlamaV3 con soporte de visión (según los parámetros de conversión) y de MTP; por otro, documenta de forma explícita un problema de bucles infinitos en la variante de 4,0 bits con contexto muy largo, lo que resulta útil para quien planifique desplegarlo. No hay información sobre licencia, idiomas, benchmarks ni detalles del entrenamiento del modelo base en los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8; detalles no disponibles) |
| Parametros totales | 27.000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 524.288 tokens con escalado rope yarn 2x (según observaciones del autor); 327.680 con 1,25x; 229.376 con FP16 KV cache en la variante de 6,0 bpw |
| Tipos de cuantizacion | EXL3 a 4,0 bpw (MTP4, H6, V6), 5,0 bpw (MTP4, H6, V6) y 6,0 bpw (MTP4, H6, V6) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato ExLlamaV3 (librería `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27.000 millones de parámetros de la familia Qwen3.8, según la nomenclatura del repositorio. Incorpora cabezas MTP (multi-token prediction) nativas, que el autor original ha preservado y que esta cuantización mantiene a 4 bits (`--mtp_bits 4`). La conversión se realizó con ExLlamaV3 1.6.1 sobre el commit `4b9e1517a43fdca25872318ed272a1c88e72c360` del modelo base, con cuantización de 4 bits para el cuerpo, 6 bits para la cabeza de salida y 6 bits para el módulo de visión (`--vision_bits 6`), lo que confirma que el modelo base incluye capacidad multimodal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento en el modelo base. El calificativo "heretic" sugiere una etapa de ablación o fine-tuning destinada a eliminar comportamientos de rechazo, pero no hay documentación técnica al respecto en los datos proporcionados. El autor de la cuantización señala que el repositorio original carece de `preprocessor_config.json` compatible y que tuvo que tomar el de `Qwen/Qwen3.8-27B`, lo que indica que el pipeline de preprocesado del modelo base está incompleto o mal empaquetado.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de la familia Qwen3.8.
- Modo de razonamiento con bloques de pensamiento (etiquetas think), según las observaciones del autor sobre la "limpieza" de los bloques de thinking.
- Predicción multi-token (MTP) preservada, útil para decodificación especulativa y aceleración de la generación.
- Capacidad multimodal de visión, inferida de la presencia de `vision_bits` en el comando de conversión y del uso de un `preprocessor_config.json` de Qwen.
- Contexto largo: hasta 524.288 tokens con escalado rope yarn 2x, aunque con problemas documentados de bucle en la variante de 4,0 bpw.
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo original rechazaría.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente multi-paso: no confirmadas en la información disponible.
- Idiomas: no disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la eliminación de rechazos ("heretic") comparando respuestas con el Qwen3.8 original en tareas controladas, gracias a que comparte arquitectura y tokenizador.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa con temáticas que los modelos alineados suelen rechazar; la variante de 6,0 bpw ofrece la mayor fidelidad al modelo base.
- Procesado de documentos largos: con 229.000 a 327.000 tokens de contexto efectivo en las variantes de 5,0 y 6,0 bpw, permite resumir o extraer información de libros, expedientes o bases de código completas en una sola pasada.
- Experimentación con decodificación especulativa: las cabezas MTP preservadas permiten probar técnicas de predicción multi-token en ExLlamaV3 y medir su impacto en throughput frente a decodificación autoregresiva estándar.
- Análisis de imágenes en local: la cuantización de 6 bits del módulo de visión permite desplegar un modelo multimodal en hardware de consumo, útil para OCR, descripción de capturas o extracción de datos de documentos escaneados.
- Evaluación de cuantizaciones: el repositorio publica tres niveles de bits con la misma configuración de cabeza y visión, lo que facilita estudios comparativos de degradación de calidad frente a tamaño en disco y VRAM.
- Despliegue en estaciones de trabajo con dos GPU: el comando de conversión usa `--devices 0,1`, y el tamaño de 58,7 GB del repo completo sugiere que cada variante cabe en configuraciones de 24 a 48 GB de VRAM según los bits elegidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta observaciones cualitativas: bucles infinitos con la variante de 4,0 bpw, KV cache Q8 y contexto de 524k con rope yarn 2x; funcionamiento correcto con 5,0 bpw, KV cache FP16 y 327k de contexto (rope 1,25x), y con 6,0 bpw, KV cache FP16 y 229k de contexto. También indica que los bloques de pensamiento son más limpios en las variantes de 5,0 y 6,0 bpw.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13,5 GB para la variante de 4,0 bpw, 17 GB para 5,0 bpw y 20,5 GB para 6,0 bpw solo en pesos, a los que hay que sumar la caché KV (que crece de forma lineal con el contexto y es el factor dominante en ventanas de cientos de miles de tokens).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para las variantes de 4,0 y 5,0 bpw con contextos moderados; A100 40/80 GB, H100 o configuraciones multi-GPU para contextos de 200k o más.
- Cabe en GPU de consumo: sí, la variante de 4,0 bpw en una RTX 4090 o 3090, siempre que se limite el contexto o se use KV cache cuantizada; la de 6,0 bpw requiere al menos 24 GB y deja poco margen para caché KV.
- Opciones de despliegue: ExLlamaV3 (librería nativa del formato), con soporte de servidor OpenAI-compatible en el ecosistema ExLlama; no es compatible con llama.cpp, Ollama ni vLLM sin reconversión.
- Latencia y throughput: no disponibles. La presencia de cabezas MTP sugiere que ExLlamaV3 puede aprovechar decodificación especulativa, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| jirka642/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-exl3 | 27B | hasta 524k (con caveats) | EXL3 safetensors | no disponible | Cuantización de 4/5/6 bpw con visión y MTP |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved | 27B | no disponible | safetensors | no disponible | Modelo base sin cuantizar; requiere ~54 GB en FP16 |
| Qwen/Qwen3.8-27B | 27B | no disponible | safetensors | no disponible | Modelo original alineado; referencia para comparar el efecto "heretic" |
| Cuantizaciones de turboderp de Qwen3.8-27B | 27B | no disponible | EXL3 | no disponible | El autor las cita como referencia sin bucles infinitos en 4,0 bpw |

## Limitaciones y advertencias

- El autor documenta bucles infinitos en la variante de 4,0 bpw con KV cache Q8 y contexto de 524k (rope yarn 2x); recomienda usar 5,0 o 6,0 bpw para contextos largos.
- El modelo es "uncensored" y "heretic": cabe esperar que genere contenido que los modelos alineados rechazan, con implicaciones legales y de seguridad en producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; el modelo base tampoco declara licencia en los datos proporcionados.
- El repositorio original carece de `preprocessor_config.json` compatible, lo que puede provocar fallos en el preprocesado multimodal si no se copia el de Qwen/Qwen3.8-27B.
- Riesgo de alucinación: no cuantificado; los modelos de 27B sin benchmarks publicados no permiten estimar su fiabilidad en tareas factuales.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- Soporte de tool calling y agentes no confirmado; no debe asumirse en pipelines de producción.
- El formato EXL3 limita el despliegue a ExLlamaV3; no hay pesos GGUF ni compatibilidad con vLLM o TGI en este repositorio.
- El modelo base tiene 0 descargas y 0 likes en el momento de la consulta, y la cuantización se publicó en octubre de 2026, por lo que la validación comunitaria es prácticamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jirka642/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-exl3
- Modelo base: https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved
- Commit del modelo base usado: https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved/commit/4b9e1517a43fdca25872318ed272a1c88e72c360
- Pesos 4,0 bpw: https://huggingface.co/jirka642/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-exl3/tree/main/4.0bpw_H6_V6
- Pesos 5,0 bpw: https://huggingface.co/jirka642/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-exl3/tree/main/5.0bpw_H6_V6
- Pesos 6,0 bpw: https://huggingface.co/jirka642/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-exl3/tree/main/6.0bpw_H6_V6
- Modelo Qwen3.8-27B original (referencia para el preprocessor): https://huggingface.co/Qwen/Qwen3.8-27B
- Preprocessor config usado: https://huggingface.co/Qwen/Qwen3.8-27B/resolve/main/preprocessor_config.json
