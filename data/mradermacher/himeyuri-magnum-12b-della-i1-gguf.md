# mradermacher/Himeyuri-Magnum-12B-DELLA-i1-GGUF

## Resumen

Himeyuri-Magnum-12B-DELLA-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Himeyuri-Magnum-12B-DELLA, publicado por yamatazen. Se trata de un modelo de lenguaje de 12.247.782.400 parametros (aproximadamente 12,25 mil millones) orientado a uso conversacional, distribuido en formato GGUF con cuantizaciones ponderadas mediante imatrix. El repositorio ocupa 81,3 GB en total, lo que refleja la inclusion de multiples variantes de cuantizacion en un unico paquete.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 12B en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, koboldcpp), algo inviable con los pesos en precision completa. El autor de las cuantizaciones, mradermacher, es un referente habitual en la publicacion de versiones GGUF de modelos open source, y la etiqueta "imatrix" indica que las cuantizaciones de baja precision se han calibrado con una matriz de importancia para reducir la perdida de calidad.

No obstante, la informacion disponible es muy limitada: no consta licencia, idiomas soportados, longitud de contexto, datos de entrenamiento ni benchmarks. Esta ficha documenta lo que se puede verificar y marca explicitamente como "no disponible" todo lo demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado en la informacion) |
| Parametros totales | 12.247.782.400 (12,25B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |
| Tamano del repositorio | 81,3 GB |
| Pipeline | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Himeyuri-Magnum-12B-DELLA. El recuento de parametros (12.247.782.400) y el pipeline conversacional son los unicos datos estructurales confirmados. No se especifica si emplea atencion estandar, atencion lineal, arquitectura hibrida o mecanismos MoE, ni se documenta el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico verificable sobre el proceso de cuantizacion es que mradermacher ha generado las variantes GGUF con calibracion imatrix (matriz de importancia), lo que mejora la fidelidad de las cuantizaciones de baja precision (IQ1, IQ2, IQ3) frente a la cuantizacion uniforme. Los metadatos de la model card indican "quantize_version: 2", "output_tensor_quantised: 1" y "convert_type: hf", es decir, la conversion se realizo desde pesos en formato Hugging Face. El modelo base procede de yamatazen/Himeyuri-Magnum-12B-DELLA.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del Hub confirma el uso previsto para dialogos.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse a traves de infraestructura compatible con la API de Hugging Face.
- Ejecucion local en CPU y GPU mediante el formato GGUF y llama.cpp.
- Multiples niveles de precision: desde IQ1_S (extremo bajo, minimo consumo) hasta Q6_K (alta fidelidad).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio, modo thinking o capacidades matematicas: no disponible (no documentado en la informacion proporcionada).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: el modelo puede desplegarse con llama.cpp u Ollama usando cuantizaciones Q4_K_M o Q5_K_M, que para 12,25B ocupan aproximadamente entre 7 y 9 GB, permitiendo dialogos multi-turno en una GPU de consumo sin depender de la nube.
- Prototipado de aplicaciones de chat en entornos sin GPU dedicada: las variantes IQ3 e IQ2 (en torno a 4-6 GB) permiten ejecutar el modelo en CPU con memoria RAM moderada, adecuado para pruebas de integracion de APIs conversacionales.
- Servidor compatible con la API de Hugging Face: gracias al tag "endpoints_compatible", puede exponerse como endpoint local para integrarse en pipelines existentes que consuman el esquema de chat completions.
- Evaluacion comparativa de cuantizaciones: el repositorio agrupa 24 variantes, lo que permite medir en un mismo modelo la degradacion de calidad entre IQ1_S y Q6_K, util para calibrar el compromiso calidad/memoria en produccion.
- Fine-tuning o destilacion sobre el modelo base: al disponer del enlace al modelo original de yamatazen, es posible partir de los pesos completos para ajuste y luego cuantizar con el mismo flujo imatrix.
- Despliegue en dispositivos con memoria limitada: las cuantizaciones IQ2_S, IQ2_XS e IQ1_S reducen la huella por debajo de 4 GB, habilitando inferencia en portatiles o mini-PC con 8-16 GB de RAM.
- Uso como base para benchmarks internos de cuantizacion: comparar perplejidad y calidad de respuesta entre Q4_0, Q4_1 y las variantes K-quant del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (12,25B parametros, pesos cuantizados mas overhead de contexto y KV cache):
  - Q6_K: aproximadamente 10-11 GB.
  - Q5_K_M / Q5_K_S: aproximadamente 8,5-9,5 GB.
  - Q4_K_M / Q4_K_S: aproximadamente 7-8 GB.
  - Q3_K_M / Q3_K_L: aproximadamente 5,5-6,5 GB.
  - IQ2_M / IQ2_S: aproximadamente 4-5 GB.
  - IQ1_S / IQ1_M: aproximadamente 2,5-3,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB) para cuantizaciones Q4-Q6 con contexto amplio.
- Cabe en GPU de consumo: si, en RTX 4090, 4080, 3090, 3080 (10 GB) con Q4 o inferior, y en tarjetas de 8 GB con IQ3/IQ2. En 6 GB solo caben IQ2/IQ1 con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-webui y servidores compatibles con la API de Hugging Face (endpoints_compatible). vLLM y TGI no consumen GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponible (no se proporcionan mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Himeyuri-Magnum-12B-DELLA-i1-GGUF | 12,25B | no disponible | GGUF (24 cuants) | no disponible | Cuantizaciones imatrix de mradermacher |
| Modelo base Himeyuri-Magnum-12B-DELLA | 12,25B | no disponible | safetensors (presumible, no confirmado) | no disponible | Pesos originales de yamatazen |
| Alternativas de 12B en GGUF | no disponible | no disponible | GGUF | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base (yamatazen/Himeyuri-Magnum-12B-DELLA) antes de cualquier despliegue en produccion.
- Idiomas no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos de los que el modelo base haya visto en entrenamiento.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas que requieran ventanas largas (documentos extensos, conversaciones muy largas) sin consultar la model card del modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no hay datos de evaluacion que permitan cuantificarlo.
- Cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS): degradan notablemente la calidad; no se recomiendan para produccion salvo restricciones extremas de memoria.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad para justificar la eleccion frente a alternativas.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria ni reportes de uso que confirmen el comportamiento real.
- El modelo parece orientado a conversacion; su idoneidad para tareas de codigo, matematicas o agentes no esta documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Himeyuri-Magnum-12B-DELLA-i1-GGUF
- Modelo base: https://huggingface.co/yamatazen/Himeyuri-Magnum-12B-DELLA
- Perfil del cuantizador: https://huggingface.co/mradermacher
