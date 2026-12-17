# mradermacher/WikiMind-4-5B-E2B-Math-GGUF

## Resumen

WikiMind-4-5B-E2B-Math-GGUF es la version cuantizada en formato GGUF del modelo WikiMind-4-5B-E2B-Math, un modelo de lenguaje de 4.647.450.147 parametros (aproximadamente 4,65 mil millones) orientado a matematicas y razonamiento, con especial enfasis en los idiomas frances e ingles. El modelo original ha sido desarrollado por el proyecto WikiMind y esta publicado bajo licencia Apache 2.0; esta variante GGUF ha sido generada por mradermacher, un conocido proveedor de cuantizaciones comunitarias en Hugging Face.

El modelo parte de una arquitectura transformer con etiquetas que indican un ajuste fino supervisado (SFT) y una fusion de adaptadores LoRA (lora-merged), lo que sugiere que se ha especializado a partir de una base preentrenada mediante tecnicas de post-entrenamiento ligeras. La nomenclatura "E2B" en el nombre sugiere una posible configuracion de tipo mixture-of-experts con aproximadamente 2 mil millones de parametros activos, aunque no se dispone de confirmacion tecnica en la informacion proporcionada.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo especializado en matematicas y razonamiento en hardware de consumo, gracias a las cuantizaciones GGUF que reducen el peso desde los 9,4 GB del formato f16 hasta los 3,1 GB de la variante Q2_K. El repositorio acumula 2.169 descargas, lo que indica un uso activo dentro de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles especificos no disponibles; etiquetas sugieren posible configuracion MoE con "E2B") |
| Parametros totales | 4.647.450.147 (aproximadamente 4,65B) |
| Parametros activos | No disponible (la nomenclatura "E2B" sugiere aproximadamente 2B activos, sin confirmacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base WikiMind-4-5B-E2B-Math ha sido entrenado mediante ajuste fino supervisado (SFT) sobre una base preentrenada, con fusion posterior de adaptadores LoRA (lora-merged). Las etiquetas del repositorio incluyen "math", "reasoning" y "sft", lo que confirma una especializacion en tareas matematicas y de razonamiento. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La presencia de archivos mmproj (multi-modal projection) en el repositorio GGUF sugiere que el modelo base podria tener capacidades multimodales (vision), aunque no se detalla que tipo de modalidad adicional soporta. La nomenclatura "E2B" podria referirse a una arquitectura de mezcla de expertos con aproximadamente 2 mil millones de parametros activos sobre un total de 4,65 mil millones, pero esta interpretacion no esta confirmada en la documentacion disponible. No se han documentado innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en frances e ingles.
- Razonamiento matematico y resolucion de problemas, segun las etiquetas "math" y "reasoning".
- Conversacion multi-turno (etiqueta "conversational").
- Posible soporte multimodal (los archivos mmproj sugieren proyeccion de vision, sin confirmacion).
- Compatible con endpoints de inferencia (etiqueta "endpoints_compatible").
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Resolucion de problemas matematicos en entornos educativos: el modelo puede generar explicaciones paso a paso de ejercicios de algebra, calculo o estadistica en frances e ingles, aprovechando su especializacion SFT en matematicas.
- Asistente de estudio bilingue frances-ingles: al soportar ambos idiomas, puede utilizarse como tutor conversacional para estudiantes que trabajan en contextos francoparlantes o angloparlantes.
- Generacion de codigo con componente matematico: para tareas como implementar algoritmos numericos o formulas en Python, el modelo puede combinar razonamiento matematico con generacion de codigo, aunque no se documenta soporte de tool calling.
- Prototipado en hardware de consumo: gracias a las cuantizaciones GGUF (desde 3,1 GB en Q2_K hasta 5,1 GB en Q8_0), puede desplegarse en portatiles o equipos con GPU consumer para experimentacion local sin depender de la nube.
- Analisis de documentos tecnicos con contenido matematico: el modelo puede resumir o explicar articulos y apuntes con formulas, aprovechando su especializacion en razonamiento.
- Integracion en pipelines de generacion aumentada (RAG) para dominios cientificos: puede combinarse con bases de conocimiento en frances o ingles para responder preguntas tecnicas, aunque la longitud de contexto no esta documentada.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un abanico amplio de cuantizaciones (de Q2_K a f16) que permite a investigadores medir el impacto de la precision en tareas matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - Q2_K: aproximadamente 3,1 GB.
  - Q4_K_M: aproximadamente 3,5 GB.
  - Q8_0: aproximadamente 5,1 GB.
  - f16: aproximadamente 9,4 GB.
  - Los archivos mmproj anaden 0,7 GB (Q8_0) o 1,1 GB (f16) si se usa la componente multimodal.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer con 6-8 GB de VRAM en cuantizaciones Q4 o inferiores.
- Cabe en GPU consumer: si, en tarjetas con al menos 6 GB de VRAM para cuantizaciones Q4_K_M o Q5, y con 8-12 GB para Q8_0 o f16.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, llama-cpp-python o servidores GGUF). La etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos GGUF de tamano similar, pero sin datos de rendimiento verificables:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|
| WikiMind-4-5B-E2B-Math-GGUF | 4,65B | No disponible | Apache 2.0 | GGUF | Especializado en matematicas, fr/en |
| Alternativas de ~5B en GGUF | No disponible | No disponible | No disponible | GGUF | No se dispone de datos concretos |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en frances e ingles, puede mostrar sesgos culturales y linguisticos de esos idiomas.
- Riesgo de alucinacion: no cuantificado; como todo modelo de lenguaje de 4,65B, es probable que presente alucinaciones en tareas de razonamiento complejo o fuera de su dominio de especializacion.
- Limitaciones de contexto o idioma: solo se declaran frances e ingles; no se documenta la longitud de contexto, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base podria tener condiciones adicionales no reflejadas en esta ficha.
- Caveats para produccion: las cuantizaciones Q2_K y Q3 pueden degradar significativamente la calidad en tareas matematicas; se recomienda Q4_K_M o superior para uso en produccion. No hay benchmarks publicados que respalden el rendimiento real. La ausencia de datos sobre contexto y arquitectura interna limita la planificacion de despliegues criticos.
- La informacion sobre capacidades multimodales (archivos mmproj) no esta acompanada de documentacion sobre que modalidad soporta ni como usarla.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/WikiMind-4-5B-E2B-Math-GGUF
- Modelo base: https://huggingface.co/wikimind/WikiMind-4-5B-E2B-Math
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#WikiMind-4-5B-E2B-Math-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
