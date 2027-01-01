# mradermacher/Llama-ProgressPushDoll-3.3-70Bees-GGUF

## Resumen

Llama-ProgressPushDoll-3.3-70Bees-GGUF es una colección de cuantizaciones en formato GGUF del modelo KaraKaraWarehouse/Llama-ProgressPushDoll-3.3-70Bees, publicada por el usuario mradermacher el 14 de enero de 2025. Se trata de un modelo de lenguaje de 70.553.706.560 parámetros (aproximadamente 70,6 mil millones) orientado a conversación en inglés, generado mediante la herramienta mergekit a partir de la fusión de otros modelos (tag "merge"). El modelo base pertenece al espacio de nombres KaraKaraWarehouse y no dispone de model card propia detallada en la información disponible.

El repositorio ofrece únicamente pesos cuantizados estáticos (Q2_K hasta Q8_0, además de una variante IQ4_XS) en archivos GGUF, con un tamaño total del repositorio de 481,3 GB. Su relevancia práctica radica en que permite ejecutar un modelo de 70B en hardware con VRAM limitada mediante llama.cpp u Ollama, reduciendo el peso a 26,5 GB en Q2_K o 42,6 GB en Q4_K_M. No se dispone de información sobre arquitectura interna, contexto, licencia, datos de entrenamiento ni benchmarks del modelo base.

La ficha se limita a los datos verificables de la información proporcionada, marcando explícitamente como "no disponible" todos aquellos campos que no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Llama-3.3-70B según el nombre; fusión mediante mergekit) |
| Parametros totales | 70.553.706.560 (aprox. 70,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors únicamente en el modelo base) |

## Arquitectura y entrenamiento

El modelo base KaraKaraWarehouse/Llama-ProgressPushDoll-3.3-70Bees lleva las etiquetas `mergekit` y `merge`, lo que indica que fue creado mediante la fusión de pesos de otros modelos con la herramienta mergekit, y que su nombre sugiere una base Llama-3.3-70B. No se dispone de detalles sobre la arquitectura interna (número de capas, cabezas de atención, tipo de atención), el procedimiento de fusión (SLERP, DARE, TIES, etc.), ni el dataset o número de tokens empleados en entrenamiento.

Tampoco consta si hubo fases de RLHF, DPO u otros ajustes posteriores. La model card del repositorio GGUF es exclusivamente una ficha de cuantización estática: indica que se generaron cuantizaciones estáticas del modelo base (ficheros `convert_type: hf`, `output_tensor_quantised: 1`, `quantize_version: 2`) y remite a mradermacher/Llama-ProgressPushDoll-3.3-70Bees-i1-GGUF para las variantes imatrix (ponderadas por importancia), de mayor calidad a igual tamaño. No se describe ninguna innovación técnica en la model card.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` del repositorio y la librería declarada (`transformers`, `pipeline` no disponible).
- Compatible con endpoints (`endpoints_compatible`), lo que permite servir el modelo mediante API de inferencia.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.
- Capacidades de visión, audio, modo de razonamiento extendido o decodificación especulativa: no disponibles.

## Casos de uso

- Ejecución local de un modelo de 70B en GPU de consumo: las cuantizaciones Q4_K_S (40,4 GB) y Q4_K_M (42,6 GB) permiten cargar el modelo en una RTX 4090 de 24 GB únicamente con offloading parcial a RAM o en configuraciones multi-GPU, y la Q2_K (26,5 GB) reduce sensiblemente la VRAM necesaria para pruebas locales.
- Despliegue en servidores con VRAM limitada: usar Q3_K_M (34,4 GB) o IQ4_XS (38,4 GB) en una única A100 40 GB o dos RTX 3090/4090 para inferencia conversacional en inglés sin necesidad de los 141 GB en fp16 (estimación aproximada a partir de los 70,6B de parámetros).
- Integración en herramientas tipo Ollama o llama.cpp: los GGUF son directamente consumibles por estos motores, lo que facilita probar el modelo como chatbot local en un flujo de desarrollo.
- Evaluación comparativa de estrategias de cuantización: el repositorio ofrece todos los niveles de la escala (Q2_K hasta Q8_0), útil para medir el impacto de la cuantización en perplejidad y calidad de salida sobre un mismo checkpoint.
- Prototipado de asistentes conversacionales en inglés antes de decidir un modelo base definitivo, aprovechando que el formato GGUF permite carga rápida en portátiles con RAM abundante y GPU modesta.
- Uso como base para experimentos de fine-tuning o fusión posteriores: el modelo base (safetensors) está referenciado explícitamente por el repositorio, lo que da acceso al checkpoint original si se necesita reentrenar o volver a fusionar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización elegida. Referencia orientativa a partir del tamaño de los ficheros: Q2_K ~26,5 GB; Q3_K_S ~31 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_S ~48,8 GB; Q5_K_M ~50 GB; Q6_K ~58 GB; Q8_0 ~75,1 GB. A estos valores hay que añadir la VRAM del contexto (KV cache).
- GPU recomendadas: A100 40 GB o H100 80 GB para cuantizaciones Q4/Q5 en GPU única; dos GPUs de 24 GB (RTX 4090, RTX 3090) en configuración multi-GPU para Q4_K_M; A100/H100 80 GB o dos A100 40 GB para Q6_K y Q8_0.
- No cabe íntegramente en una GPU de consumo de 24 GB en ninguna de las cuantizaciones disponibles; la Q2_K (26,5 GB) se acerca y requiere como mínimo offloading parcial.
- Opciones de despliegue: llama.cpp y Ollama son los motores naturales para GGUF; también se puede usar el formato GGUF con otros frontends compatibles. La model card remite a los README de TheBloke para concatenar ficheros multiparte (Q6_K y Q8_0 vienen partidos en dos ficheros).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-ProgressPushDoll-3.3-70Bees-GGUF (este repositorio) | 70,6B | no disponible | no disponible | no disponible | GGUF estático en Hugging Face |
| Llama-ProgressPushDoll-3.3-70Bees-i1-GGUF (mradermacher, variante imatrix) | 70,6B | no disponible | no disponible | no disponible | GGUF con calibración imatrix, misma familia |
| KaraKaraWarehouse/Llama-ProgressPushDoll-3.3-70Bees (modelo base) | 70,6B | no disponible | no disponible | no disponible | safetensors, requerido para reentrenar o cuantizar de nuevo |

Las tres entradas son variantes del mismo modelo, por lo que la comparativa real con alternativas independientes (p. ej. Llama-3.3-70B-Instruct u otros 70B fusionados) no disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: sin licencia declarada no se puede confirmar el permiso para uso comercial; conviene contactar con el autor del modelo base antes de integrarlo en producción.
- Modelo generado por fusión (mergekit) sin model card propia del checkpoint base en la información disponible: no hay garante documentado de calidad, alineamiento ni seguridad.
- Sesgos conocidos: no disponibles; al ser una fusión sin documentación de entrenamiento, no consta ningún proceso de mitigación de sesgos.
- Riesgo de alucinación: no evaluado por el autor; no hay benchmarks publicados.
- Idioma: solo inglés declarado (`en`), por lo que el rendimiento en castellano u otras lenguas no está garantizado.
- Cuantizaciones de baja precisión: Q2_K y Q3_K_M etiquetadas por el propio autor como de calidad inferior ("lower quality" en Q3_K_M), con pérdida esperable de calidad frente a Q4_K_M o superiores.
- Repositorio sin likes (0) y 226 descargas en la información dada, lo que indica escasa validación comunitaria; tratar como modelo experimental.
- Tamaño de repo elevado (481,3 GB): además de los GGUF, el repositorio hostea múltiples cuantizaciones; el espacio en disco debe planificarse por fichero, no por repo completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-ProgressPushDoll-3.3-70Bees-GGUF
- Modelo base: https://huggingface.co/KaraKaraWarehouse/Llama-ProgressPushDoll-3.3-70Bees
- Variante imatrix: https://huggingface.co/mradermacher/Llama-ProgressPushDoll-3.3-70Bees-i1-GGUF
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#Llama-ProgressPushDoll-3.3-70Bees-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
