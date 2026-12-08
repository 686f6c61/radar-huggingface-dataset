# mradermacher/Darwin-35B-ColdWeight-i1-GGUF

## Resumen

Darwin-35B-ColdWeight-i1-GGUF es la colección de cuantizaciones GGUF, generadas con imatrix (importance matrix), del modelo Darwin-35B-ColdWeight, desarrollado por FINAL-Bench. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 34.660.610.688 parámetros totales y está orientado a razonamiento, modo thinking y recuperación aumentada (retrieval-augmented), con un enfoque declarado de despliegue on-premise y "soberanía de IA". Esta ficha describe la versión cuantizada publicada por mradermacher, un tercero especializado en producir GGUF a partir de modelos existentes.

La relevancia de esta publicación es práctica: el repositorio ofrece más de veinte variantes de cuantización que van desde 7,6 GB (i1-IQ1_S) hasta 28,6 GB (i1-Q6_K), lo que permite ejecutar un modelo de casi 35.000 millones de parámetros en hardware de consumo, algo inviable con los pesos originales en safetensors. La licencia Apache 2.0 del modelo base facilita su uso comercial, y el formato GGUF lo hace compatible con llama.cpp, Ollama y otras herramientas de inferencia local.

Conviene subrayar que mradermacher no es el autor del modelo, sino el cuantizador: la model card se limita a documentar el proceso de cuantización, los tamaños de cada fichero y recomendaciones de uso. Los datos sobre arquitectura interna, entrenamiento y capacidades del modelo original no aparecen detallados en la información disponible, por lo que muchos campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun los tags del repositorio (moe, mixture-of-experts); detalles internos no disponibles |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (todas con imatrix) |
| Idiomas soportados | ingles y multilingue (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |
| Tamano del repositorio | 371,2 GB |
| Descargas | 6076 |
| Fecha de publicacion | 2026-12-05 |

## Arquitectura y entrenamiento

La información disponible solo permite confirmar que el modelo base es un transformer de mezcla de expertos (MoE) con aproximadamente 34.700 millones de parámetros totales, según los tags del repositorio y el recuento de safetensors. No se detallan el número de expertos, los parámetros activos por token, la dimensión oculta, el número de capas ni la política de enrutamiento. Tampoco se especifican la longitud de contexto nativa, el número de tokens de entrenamiento ni la composición del dataset.

Respecto al proceso de entrenamiento, los tags mencionan razonamiento, modo thinking, recuperación aumentada y un componente denominado "coldweight", pero no hay documentación en la información proporcionada que explique en qué consiste esa técnica ni si se emplearon RLHF, DPO u otras fases de alineamiento. La única innovación técnica verificable en este repositorio es el uso de cuantización i1 con importance matrix (imatrix), que calibra la pérdida de precisión por tensor para mejorar la calidad de las cuantizaciones de baja tasa de bits frente a las estáticas.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag "conversational".
- Razonamiento explícito con modo thinking (etiquetas think), según los tags "reasoning" y "thinking".
- Soporte declarado de recuperación aumentada (retrieval-augmented), orientado a integrar contexto externo.
- Capacidades multilingües, aunque la model card solo enumera inglés como idioma concreto.
- Despliegue on-premise y compatible con endpoints, según los tags "on-prem", "sovereign-ai" y "endpoints_compatible".
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional local: el modelo puede gestionar diálogos multi-turno en estaciones de trabajo con GPU de consumo usando las cuantizaciones Q4_K_M (21,3 GB) o IQ4_XS (18,8 GB), sin depender de servicios en la nube.
- Razonamiento con recuperación aumentada: su orientación a retrieval-augmented permite conectarlo a un índice vectorial propio para responder preguntas sobre documentación interna, manteniendo los datos dentro de la organización.
- Despliegue en entornos con requisitos de soberanía de datos: al ser Apache 2.0 y ejecutable con llama.cpp u Ollama, encaja en infraestructuras on-premise donde no se permite enviar datos a terceros.
- Prototipado de agentes con modo thinking: las variantes Q5_K_M (24,8 GB) o Q6_K (28,6 GB) preservan mejor la calidad del razonamiento y sirven para validar flujos de razonamiento multi-paso antes de escalar a hardware mayor.
- Investigación sobre cuantización: el repositorio incluye el fichero imatrix y más de veinte variantes, lo que permite comparar la degradación de calidad entre IQ1, IQ2, IQ3, Q4, Q5 y Q6 sobre el mismo modelo.
- Evaluación comparativa de modelos MoE en local: con 34.700 millones de parámetros totales y cuantizaciones desde 7,6 GB, es posible medir latencia y calidad en GPUs de gama media frente a alternativas densas del mismo orden de magnitud.
- Generación de código o matemáticas: no hay evidencia en la información disponible de que el modelo esté específicamente entrenado para estas tareas, por lo que no se recomienda como caso de uso principal sin evaluación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ1_S ~7,6 GB; IQ2_M ~11,8 GB; IQ3_M ~15,5 GB; IQ4_XS ~18,8 GB; Q4_K_M ~21,3 GB; Q5_K_M ~24,8 GB; Q6_K ~28,6 GB. Añadir entre 1 y 3 GB adicionales para el contexto KV según la longitud de secuencia.
- GPU recomendadas: para Q4_K_M y superiores, una RTX 4090 (24 GB) o RTX 3090 (24 GB) cubren hasta Q5_K_S; Q6_K requiere 32 GB o más (A100 40 GB, H100, o configuraciones multi-GPU). Las cuantizaciones IQ2 e IQ3 caben en GPUs de 12-16 GB como la RTX 4070 Ti o la RTX 4080.
- Cabe en GPU de consumo: sí, desde IQ1_S hasta Q5_K_S en tarjetas de 24 GB; las variantes IQ2 permiten incluso GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían los pesos originales en safetensors.
- Latencia y throughput: no disponible. Como referencia estructural, un MoE de ~35B totales con expertos dispersos suele ofrecer throughput superior a un denso del mismo tamaño, pero no hay mediciones publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Darwin-35B-ColdWeight (i1-GGUF) | 34,7B totales (MoE) | no disponible | Apache 2.0 | GGUF | Objeto de esta ficha; cuantizaciones desde 7,6 GB |
| Darwin-35B-ColdWeight (original) | 34,7B totales (MoE) | no disponible | Apache 2.0 | safetensors | Pesos completos; requiere hardware de mayor capacidad |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre modelos de la misma categoría en la documentación proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card es la de un cuantizador, no la del autor del modelo: no documenta arquitectura interna, entrenamiento, sesgos ni evaluaciones.
- Las cuantizaciones por debajo de Q4 (especialmente IQ1 e IQ2) degradan la calidad de forma notable; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas: solo el inglés está confirmado; el tag "multilingual" no viene acompañado de lista de idiomas ni de evaluaciones por idioma.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Aunque la licencia es Apache 2.0, conviene verificar los términos del modelo base en FINAL-Bench/Darwin-35B-ColdWeight antes de un despliegue comercial.
- El repositorio ocupa 371,2 GB; la descarga selectiva de una sola cuantización es posible, pero requiere identificar el fichero concreto.
- No hay evidencia de soporte de tool calling, visión o audio; no asumir estas capacidades sin verificación empírica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Darwin-35B-ColdWeight-i1-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-35B-ColdWeight
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Darwin-35B-ColdWeight-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Darwin-35B-ColdWeight-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
