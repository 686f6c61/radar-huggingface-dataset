# mradermacher/Sentio-UnslopSmall-22B-v1-bf16-v1-i1-GGUF

## Resumen

Sentio-UnslopSmall-22B-v1-bf16-v1-i1-GGUF es una recopilación de cuantizaciones GGUF del modelo Yrkelia/UnslopSmall-22B-v1-bf16-v1, publicada por mradermacher. El modelo original es un transformer de 22.247.282.688 parámetros (aproximadamente 22,2 mil millones) entrenado en inglés, y esta ficha cubre la variante cuantizada con método imatrix (i1), que abarca desde IQ1_S hasta Q6_K.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 22B en hardware de consumo mediante cuantizaciones agresivas: la versión Q4_K_M ocupa 13,4 GB y la IQ2_M baja a 7,7 GB. El repositorio completo tiene 236,8 GB e incluye 23 archivos GGUF más el fichero imatrix para generar cuantizaciones propias.

No se dispone de información sobre la arquitectura interna, el dataset de entrenamiento, la longitud de contexto ni los benchmarks del modelo base en la información proporcionada. La model card del cuantizador se limita a listar los ficheros y a remitir a la documentación estándar de GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible) |
| Parametros totales | 22.247.282.688 (~22,2B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Ingles |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base usa safetensors (bf16) |
| Metodo de cuantizacion | Imatrix (i1), pesos ponderados |
| Tamano del repositorio | 236,8 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Yrkelia/UnslopSmall-22B-v1-bf16-v1 más allá de que es un transformer con 22,2B parámetros. Se desconoce el número de capas, la dimensión oculta, el mecanismo de atención, la longitud de contexto nativa y si emplea alguna innovación como atención lineal o decodificación especulativa.

Tampoco hay datos sobre el corpus de entrenamiento (número de tokens, composición, proporción de código o multilingüe) ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. El nombre "Unslop" sugiere un ajuste orientado a reducir respuestas redundantes o evasivas, pero esta interpretación no está confirmada en la información disponible.

La contribución técnica de esta publicación es la cuantización con imatrix: mradermacher genera un fichero imatrix (0,1 GB) que captura la importancia de los tensores y lo usa para producir las variantes i1, que según la model card ofrecen mejor calidad que las cuantizaciones estáticas equivalentes. También existe una colección de cuantizaciones estáticas en un repositorio paralelo.

## Capacidades

- Generación de texto en inglés, según el campo `language` de la model card.
- No se documentan capacidades específicas de razonamiento, código o matemáticas en la información disponible.
- No hay confirmación de soporte de tool calling o function calling.
- No hay confirmación de soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de pensamiento.
- El modelo base está etiquetado con `endpoints_compatible`, lo que indica compatibilidad con la infraestructura de endpoints de Hugging Face.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización i1-Q4_K_M (13,4 GB) permite ejecutar el modelo en GPUs con 16 GB de VRAM, como una RTX 4080 o 4090, mediante llama.cpp u Ollama.
- Prototipado de asistentes conversacionales en inglés: el modelo puede servir como base para experimentar con generación de texto conversacional antes de comprometerse con infraestructura mayor.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 23 variantes, lo que permite medir el impacto de la cuantización en la calidad de salida para un mismo modelo, útil en investigación sobre compresión de modelos.
- Generación de cuantizaciones propias: el fichero imatrix publicado permite a otros desarrolladores crear sus propias variantes GGUF con el método i1 para ajustar el equilibrio tamaño/calidad.
- Inferencia en CPU con memoria limitada: la variante i1-IQ2_M (7,7 GB) posibilita ejecutar el modelo en máquinas sin GPU dedicada, con la penalización de calidad que la propia model card advierte.
- Fine-tuning o experimentación sobre el modelo base: quien necesite los pesos completos en bf16 puede partir del modelo original Yrkelia/UnslopSmall-22B-v1-bf16-v1 y usar estas cuantizaciones solo para validación rápida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones de perplejidad entre cuantizaciones. Solo se referencia un gráfico externo de ikawrakow sobre perplejidad relativa de tipos de cuantización de baja calidad, sin cifras concretas para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos más overhead de contexto, aproximada):
  - i1-IQ1_S: ~5 GB
  - i1-IQ2_M: ~8 GB
  - i1-Q3_K_M: ~11 GB
  - i1-Q4_K_M: ~14 GB
  - i1-Q5_K_M: ~16 GB
  - i1-Q6_K: ~19 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M a Q6_K con contexto amplio; RTX 4080 (16 GB) para Q4_K_M; GPUs de 8-12 GB solo con cuantizaciones IQ2 o IQ3.
- Cabe en GPU de consumo: sí, desde la IQ1_S en adelante; las variantes Q4_K_M y superiores requieren 16 GB o más.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, text-generation-webui con backend llama.cpp. vLLM y TGI no soportan GGUF de forma nativa para este formato, por lo que requerirían los pesos bf16 del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas de 22B. Como referencia estructural, el tamaño de 22,2B se sitúa entre modelos de 20B y 24B, pero sin benchmarks no es posible establecer comparaciones de calidad.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Sentio-UnslopSmall-22B-v1 (esta ficha) | 22,2B | no disponible | no disponible | GGUF, safetensors |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se debe asumir competencia en castellano u otros idiomas.
- No se dispone de información sobre sesgos, datos de entrenamiento ni procesos de alineación, lo que impide evaluar riesgos de sesgo sistemático.
- Riesgo de alucinación desconocido: sin benchmarks ni documentación del modelo base, no hay evidencia sobre su fiabilidad factual.
- La licencia no está declarada en la información disponible, por lo que no se puede confirmar el uso comercial. Es imprescindible consultar el repositorio del modelo base antes de cualquier despliegue en producción.
- Las cuantizaciones por debajo de Q4 pierden calidad de forma notable; la propia model card califica IQ1_S como "for the desperate" y Q2_K_S como "very low quality".
- El método imatrix requiere el fichero auxiliar para reproducir cuantizaciones; sin él, los resultados pueden diferir.
- No hay garantías de soporte a largo plazo: el modelo base pertenece a un autor con posible actividad limitada y el cuantizador es un tercero.
- El repositorio ocupa 236,8 GB, lo que exige espacio en disco considerable si se descargan varias variantes.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/Sentio-UnslopSmall-22B-v1-bf16-v1-i1-GGUF
- Modelo base: https://huggingface.co/Yrkelia/UnslopSmall-22B-v1-bf16-v1
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Sentio-UnslopSmall-22B-v1-bf16-v1-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#Sentio-UnslopSmall-22B-v1-bf16-v1-i1-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
