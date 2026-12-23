# mradermacher/cogito-v2-preview-deepseek-671B-MoE-GGUF

## Resumen

`mradermacher/cogito-v2-preview-deepseek-671B-MoE-GGUF` es una colección de cuantizaciones estáticas en formato GGUF del modelo base `deepcogito/cogito-v2-preview-deepseek-671B-MoE`, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 671.000 millones de parámetros totales. La cuantización la realiza mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo base pertenece a la familia Cogito v2 de DeepCogito, un fine-tuning sobre la arquitectura DeepSeek-V3 (671B MoE), orientado a razonamiento y tareas de agente. Esta versión GGUF permite ejecutar el modelo en infraestructura local o en servidores con llama.cpp, reduciendo el peso en disco desde el formato original (safetensors en bf16) hasta rangos de 244 GB (Q2_K) a 600+ GB (Q8_0 / f16).

Es relevante ahora porque facilita el despliegue de un modelo de razonamiento de escala frontera en entornos donde no se dispone de GPUs con suficiente VRAM para el checkpoint original, a cambio de una pérdida de calidad controlada según el nivel de cuantización elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer decoder-only (derivada de DeepSeek-V3) |
| Parametros totales | 671B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (multiparte, archivos `.gguf.partNofM`) |

## Arquitectura y entrenamiento

El modelo base es una variante MoE de 671B parámetros derivada de DeepSeek-V3 y ajustada por DeepCogito bajo el nombre Cogito v2 preview. La arquitectura MoE implica que, aunque el checkpoint contiene 671B parámetros, solo una fracción se activa por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. No se dispone en la información proporcionada de detalles sobre el número de expertos, la proporción de parámetros activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF, DPO o razonamiento con etiquetas think.

Esta versión concreta es una cuantización estática generada por mradermacher a partir del checkpoint original en transformers. El autor también publica cuantizaciones ponderadas/imatrix en el repositorio `mradermacher/cogito-v2-preview-deepseek-671B-MoE-i1-GGUF`, que suelen ofrecer mejor calidad por tamaño que las cuantizaciones estáticas equivalentes. No se documentan innovaciones técnicas adicionales propias de esta cuantización más allá del proceso estándar de conversión a GGUF.

## Capacidades

- Generación de texto en inglés (único idioma declarado en la model card).
- Razonamiento de múltiples pasos y tareas de agente, por la naturaleza del modelo base Cogito v2.
- Generación de código y matemáticas (capacidad esperable en un modelo de 671B de la familia DeepSeek-V3, aunque no está confirmada explícitamente en la información disponible).
- Soporte de etiquetas think para modo de razonamiento explícito (según la naturaleza del modelo base; no confirmado en la model card de esta cuantización).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se documenta soporte de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Razonamiento complejo en local: desplegar la cuantización Q4_K_M o Q5_K_M en un servidor con varias GPUs para tareas de análisis y resolución de problemas que requieren un modelo de escala frontera sin depender de APIs externas.
- Evaluación de modelos en investigación: comparar el efecto de distintas cuantizaciones (Q2_K frente a Q8_0) sobre benchmarks de razonamiento para estudiar la degradación por cuantización en modelos MoE de gran escala.
- Generación de código en pipelines internos: usar la versión Q6_K o Q8_0 en un servidor dedicado con llama.cpp para asistencia de código en inglés, aprovechando la licencia MIT para uso comercial sin restricciones.
- Prototipado de agentes: emplear el modelo como motor de razonamiento en flujos multi-paso donde el coste por token de APIs comerciales sea prohibitivo y se disponga de hardware suficiente.
- Fine-tuning posterior sobre GGUF: aunque el fine-tuning directo sobre GGUF es limitado, la cuantización sirve para validar comportamiento antes de invertir en el checkpoint completo.
- Despliegue en entornos air-gapped: al ser un formato GGUF autocontenido y con licencia MIT, permite ejecutar el modelo en infraestructura aislada sin acceso a internet ni a servicios en la nube.
- Benchmarking de hardware: medir throughput y latencia de llama.cpp con un modelo MoE de 671B en configuraciones de GPU consumer multi-GPU o en servidores con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaños de archivo en disco):
  - Q2_K: 244,2 GB
  - Q3_K_S: 289,2 GB
  - Q3_K_M: 319,4 GB
  - Q3_K_L: 347,6 GB
  - IQ4_XS: no disponible en el fragmento proporcionado
  - Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16: no disponible en el fragmento proporcionado (el repo total ocupa 4545,6 GB, lo que indica que incluye todas las variantes)
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño mínimo de 244 GB, no cabe en ninguna GPU consumer individual (RTX 4090 tiene 24 GB); requiere configuraciones multi-GPU de centro de datos (varias A100 80GB, H100 80GB o servidores con memoria unificada tipo Apple Silicon de gama alta con suficiente RAM).
- Cabe en consumer GPU: no, ni siquiera la cuantización más agresiva (Q2_K, 244 GB) cabe en una RTX 4090 o similar.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y potencialmente servidores compatibles con GGUF como Ollama o LM Studio, aunque el tamaño hace inviable su uso en equipos de escritorio convencionales. vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| cogito-v2-preview-deepseek-671B-MoE-GGUF (esta ficha) | 671B (MoE) | no disponible | MIT | GGUF | Hugging Face, mradermacher |
| deepcogito/cogito-v2-preview-deepseek-671B-MoE (base) | 671B (MoE) | no disponible | MIT | safetensors | Hugging Face, DeepCogito |
| mradermacher/cogito-v2-preview-deepseek-671B-MoE-i1-GGUF | 671B (MoE) | no disponible | MIT | GGUF (imatrix) | Hugging Face, mradermacher |
| DeepSeek-V3 | 671B (MoE) | 128K (según documentación pública de DeepSeek) | MIT (según versión) | safetensors | Hugging Face, DeepSeek |

La comparativa se limita a variantes del mismo modelo base y a su antecesor arquitectónico DeepSeek-V3, ya que no se dispone en la información proporcionada de benchmarks ni de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se declara soporte multilingüe.
- Al ser una cuantización, existe degradación de calidad respecto al checkpoint original, especialmente en Q2_K y Q3_K_S; el autor advierte explícitamente que Q3_K_M es de "lower quality".
- El tamaño mínimo (244 GB) hace inviable su uso en estaciones de trabajo convencionales; requiere infraestructura de centro de datos o memoria unificada de gran capacidad.
- El modelo es una versión "preview", lo que implica que puede no ser estable ni representar la versión final de Cogito v2.
- No se documentan detalles sobre sesgos, alucinaciones ni evaluación de seguridad en la información disponible.
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda verificar la licencia del modelo base original y de DeepSeek-V3 por si hubiera condiciones adicionales no reflejadas en esta ficha.
- El repo ocupa 4545,6 GB en total, lo que implica un consumo de almacenamiento considerable si se descargan todas las variantes.
- No se ha verificado el pipeline de la cuantización (aparece como "no disponible"), lo que puede afectar a la reproducibilidad de los resultados.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/cogito-v2-preview-deepseek-671B-MoE-GGUF
- Modelo base: https://huggingface.co/deepcogito/cogito-v2-preview-deepseek-671B-MoE
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/cogito-v2-preview-deepseek-671B-MoE-i1-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#cogito-v2-preview-deepseek-671B-MoE-GGUF
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
