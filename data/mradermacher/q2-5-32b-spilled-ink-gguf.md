# mradermacher/Q2.5-32b-Spilled-Ink-GGUF

## Resumen

Q2.5-32b-Spilled-Ink-GGUF es una cuantizacion estatica en formato GGUF del modelo Triangle104/Q2.5-32b-Spilled-Ink, un merge de modelos de 32.759.790.592 parametros (~32,8 B) construido con mergekit. El autor de la cuantizacion es mradermacher, un publicador habitual de versiones GGUF de modelos de la comunidad, que distribuye los pesos en once variantes de cuantizacion (desde Q2_K hasta Q8_0) para facilitar su ejecucion en hardware de consumo.

El modelo base es un merge, es decir, una combinacion de pesos de otros modelos realizada con mergekit, no un modelo entrenado desde cero. Esto implica que hereda las capacidades de sus componentes originales, pero no dispone de una model card detallada que documente el proceso de mezcla, los datasets de entrenamiento ni los hiperparametros utilizados. La informacion disponible se limita a los metadatos de Hugging Face y a la model card del cuantizador.

La relevancia de esta ficha es practica: permite a desarrolladores e investigadores evaluar rapidamente si esta cuantizacion encaja en su infraestructura, conocer los tamanos exactos de cada variante y entender las limitaciones derivadas de la falta de documentacion del modelo base. La licencia Apache 2.0 facilita el uso comercial, pero la ausencia de benchmarks publicados obliga a validar el modelo en el caso de uso concreto antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de un merge con mergekit; detalles no disponibles) |
| Parametros totales | 32.759.790.592 (~32,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (segun metadatos; no se documentan otros idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Modelo base | Triangle104/Q2.5-32b-Spilled-Ink |
| Tamano del repo | 224,0 GB |
| Descargas | 36 |
| Libreria declarada | transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer de aproximadamente 32,8 mil millones de parametros, pero al tratarse de un merge generado con mergekit no existe informacion publica sobre la composicion exacta de la mezcla, los modelos de origen ni los pesos relativos aplicados. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card del cuantizador solo indica que se trata de cuantizaciones estaticas del modelo Triangle104/Q2.5-32b-Spilled-Ink.

La innovacion tecnica relevante en este repositorio es el propio proceso de cuantizacion: mradermacher ofrece variantes K-quant e IQ-quant, e indica que las versiones IQ suelen ser preferibles frente a cuantizaciones no IQ de tamano similar. Ademas, remite a un repositorio hermano con cuantizaciones ponderadas/imatrix (Q2.5-32b-Spilled-Ink-i1-GGUF) que, segun el autor, ofrecen mayor calidad que las estaticas para el mismo tamano. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" sugiere un ajuste orientado a dialogo, aunque no se detalla el formato de prompt.
- Razonamiento y generacion de codigo: capacidades plausibles por herencia de los modelos fusionados, pero no verificadas ni documentadas en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: los metadatos solo declaran ingles; no se documenta soporte de castellano ni de otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la variante Q4_K_M (19,9 GB) el modelo puede ejecutarse en una GPU de consumo de 24 GB de VRAM, lo que permite probar flujos de dialogo multi-turno sin infraestructura de servidor.
- Evaluacion comparativa de merges: investigadores que quieran medir como se comporta un merge de 32 B frente a los modelos originales pueden usar las distintas cuantizaciones para aislar el efecto de la precision numerica.
- Despliegue en estaciones de trabajo con llama.cpp u Ollama: las variantes Q5_K_M y Q6_K ofrecen un equilibrio razonable entre calidad y huella de memoria para entornos de escritorio con 24-32 GB de VRAM.
- Generacion de texto en pipelines por lotes: la variante Q8_0 (34,9 GB) permite procesar grandes volumenes de texto en servidores con una sola GPU de 48 GB, priorizando la fidelidad de los pesos.
- Experimentacion con cuantizaciones de baja precision: las variantes Q2_K y Q3_K permiten estudiar la degradacion de calidad en modelos de 32 B y decidir el punto de corte aceptable para produccion.
- Base para fine-tuning o destilacion: al estar disponible el modelo base en safetensors y con licencia Apache 2.0, se puede partir de el para ajustes posteriores, aunque la falta de documentacion exige validar primero su comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del cuantizador ni los metadatos de Hugging Face incluyen puntuaciones de MMLU, HumanEval, GSM8K u otras evaluaciones, y el modelo base tampoco documenta resultados en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~12,4 GB; Q3_K_S ~14,5 GB; Q3_K_M ~16,0 GB; Q3_K_L ~17,3 GB; IQ4_XS ~18,0 GB; Q4_K_S ~18,9 GB; Q4_K_M ~19,9 GB; Q5_K_S ~22,7 GB; Q5_K_M ~23,4 GB; Q6_K ~27,0 GB; Q8_0 ~34,9 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 4090 o A6000 (48 GB) para Q6_K y Q8_0; A100 40/80 GB o H100 para despliegues con contexto largo y concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con las variantes Q4 y Q5; las variantes Q2 y Q3 caben incluso en tarjetas de 16 GB, a costa de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantizacion y la longitud de contexto, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Q2.5-32b-Spilled-Ink-GGUF (este) | ~32,8 B | no disponible | Apache 2.0 | GGUF | Merge cuantizado, sin benchmarks publicados |
| Triangle104/Q2.5-32b-Spilled-Ink | ~32,8 B | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva esta cuantizacion |
| Q2.5-32b-Spilled-Ink-i1-GGUF | ~32,8 B | no disponible | Apache 2.0 | GGUF (imatrix) | Variante ponderada/imatrix del mismo autor, mayor calidad declarada |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | ~30 B (MoE, ~3 B activos) | no disponible | no disponible | GGUF | Alternativa de tamano similar con arquitectura MoE, citada en la busqueda |

La comparativa se limita a modelos relacionados por origen o por tamano; no se dispone de datos de rendimiento que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que cualquier afirmacion sobre su rendimiento en tareas concretas requiere validacion propia.
- Documentacion insuficiente del merge: se desconocen los modelos de origen, los pesos de la mezcla y el proceso de entrenamiento, lo que dificulta predecir sesgos o comportamientos.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano y no cuantificado en la informacion disponible.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Contexto: se desconoce la ventana de contexto, lo que impide planificar casos de uso con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que los modelos fusionados en el merge no impongan restricciones adicionales, algo que no se puede confirmar con la informacion disponible.
- Cuantizaciones de baja precision: Q2_K y Q3_K pueden degradar notablemente la calidad; el autor recomienda Q4_K_M como punto de partida equilibrado y Q6_K/Q8_0 para maxima fidelidad.
- Advertencia de seguridad: al ser un merge sin model card detallada, no se han documentado evaluaciones de sesgos ni de contenido danino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Q2.5-32b-Spilled-Ink-GGUF
- Modelo base: https://huggingface.co/Triangle104/Q2.5-32b-Spilled-Ink
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Q2.5-32b-Spilled-Ink-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Q2.5-32b-Spilled-Ink-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
