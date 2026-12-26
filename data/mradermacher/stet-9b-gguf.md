# mradermacher/stet-9b-GGUF

## Resumen

Stet-9b es un modelo de lenguaje de 9.000 millones de parametros orientado a escritura y reescritura de texto: correccion de estilo, proofreading, copyediting y parafraseo que preserva los hechos del texto fuente. Lo desarrolla strangelab y esta afinado sobre Qwen3.5-9b (familia Qwen3.5), con adaptaciones LoRA/PEFT y entrenamiento DPO, segun las etiquetas y metadatos de la model card.

La ficha corresponde a la version cuantizada en GGUF publicada por mradermacher, que ofrece 12 variantes de cuantizacion (desde Q2_K de 4,0 GB hasta f16 de 18,0 GB) para ejecucion local con llama.cpp y derivados. El modelo esta pensado para asistentes de escritura en ingles con verificacion y reparacion ("verify-and-repair") para evitar el estilo generico o "slop" y mantener fidelidad factual al reescribir.

Es relevante porque cubre una tarea concreta y muy demandada en documentacion tecnica y editorial, en un tamano de 9B que cabe en GPU de consumo, con licencia Apache 2.0 y con el ecosistema Qwen3.5/GGUF ya disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9b; detalle interno no disponible) |
| Parametros totales | aproximadamente 9B (segun nombre y etiqueta "9b"; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes imatrix en el repo i1-GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base no verificado) |

## Arquitectura y entrenamiento

El modelo base es strangelab/stet-9b, construido sobre Qwen3.5-9b. La model card y las etiquetas indican que se ha afinado mediante LoRA/PEFT y posteriormente con DPO (Direct Preference Optimization), lo que encaja con un modelo conversacional de edicion de texto: se muestran preferencias por reescrituras fieles al original y contra reescrituras inventadas o con estilo inflado ("anti-slop"). El proceso tambien se etiqueta con "verify-and-repair" y "self-verification", es decir, el modelo se entrenaria para revisar y corregir su propia salida.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros. Tampoco se indica si hay decodificacion especulativa u otras tecnicas de inferencia. La version GGUF es una conversion estatica de los pesos en safetensors por mradermacher; existe ademas un repo de cuantizaciones ponderadas/imatrix (stet-9b-i1-GGUF).

## Capacidades

- Reescritura de texto y edicion de prosa en ingles con preservacion de hechos (fidelidad factual).
- Copyediting y proofreading: correccion gramatical, de estilo y de consistencia.
- Parafraseado y ajuste de tono/cadencia, orientado a evitar estilo generico o recargado.
- Redaccion tecnica y asistencia de escritura conversacional multi-turno.
- Mecanismos de autoverificacion y reparacion de la propia salida (etiqueta "verify-and-repair").
- Conversacion (etiqueta "conversational").
- Compatible con endpoints y con vLLM (etiquetas "endpoints_compatible" y "vllm").
- Tool calling y function calling: no documentado; no disponible.
- Capacidades multimodales (vision/audio): no disponibles.
- Cobertura linguistica: solo ingles.

## Casos de uso

- Revision editorial de articulos y libros en ingles: el modelo edita el texto corrigiendo estilo y gramatica sin cambiar los datos ni las afirmaciones, donde destaca por su entrenamiento en fidelidad factual.
- Documentacion tecnica y manuales: reescribir textos tecnicos en ingles para mejorar claridad y consistencia terminologica, manteniendo intactas las especificaciones tecnicas.
- Redaccion de notas de prensa y comunicados: pasar un borrador a un estilo mas sobrio y directo ("anti-slop") eliminando relleno y frases genericas.
- Limpieza de contenido generado por otros LLM: detectar y reescribir texto con estilo inflado o repetitivo, tarea alineada con la etiqueta "anti-slop".
- Asistente de escritura integrado en editor (VS Code, Obsidian, CMS): conversacion multi-turno para pedir revisiones acotadas de parrafos concretos, desplegado en local con GGUF.
- Traduccion y adaptacion al ingles: cuando un equipo escribe en otro idioma y necesita version en ingles homogenea, aunque el modelo solo garantiza calidad en ingles y no se documenta como traductor.
- Pipeline de QA editorial automatizado: encadenar el modelo en CI de contenido para pruebas de correccion gramatical y coherencia antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la version GGUF no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de edicion (por ejemplo BLEU, SARI o evaluacion humana).

## Requisitos de hardware

- VRAM aproximada de inferencia segun cuantizacion del repositorio (pesos + overhead de contexto):
  - Q2_K (4,0 GB): unos 4,5-5,5 GB de VRAM.
  - Q4_K_S (5,5 GB) y Q4_K_M (5,8 GB): unos 6-7 GB de VRAM.
  - Q5_K_M (6,6 GB): unos 7-8 GB de VRAM.
  - Q6_K (7,5 GB): unos 8-9 GB de VRAM.
  - Q8_0 (9,6 GB): unos 10-11 GB de VRAM.
  - f16 (18,0 GB): mas de 18 GB, no recomendado para consumo salvo A100/H100 o similar.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080/4090 16-24 GB para Q4/Q5/Q6; A100/H100 40-80 GB para f16 y contextos largos.
- Cabe en GPU de consumo con cuantizaciones Q4_K_S, Q4_K_M, Q5 y Q6 en tarjetas de 8-12 GB (en 8 GB conviene Q4_K_S o inferior).
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, kobold.cpp), vLLM segun etiqueta del modelo base, y endpoints compatibles. El repo i1-GGUF ofrece cuantizaciones ponderadas para calidad superior a igual tamano.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stet-9b-GGUF (mradermacher) | aproximadamente 9B | no disponible | Edicion/reescritura en ingles con fidelidad factual | Apache 2.0 | GGUF en HF |
| strangelab/stet-9b (base) | aproximadamente 9B | no disponible | Mismo modelo en safetensors/PEFT | Apache 2.0 | HF |
| Qwen3.5-9B | aproximadamente 9B | no disponible | Modelo generalista multilingue | a verificar en su model card | HF |
| Otros editores especializados en ingles | no disponible | no disponible | Edicion de prosa | variable | variable |

No se dispone de datos de benchmarks de stet-9b frente a estos modelos, por lo que no es posible una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles de acuerdo con la model card; su uso en castellano no esta entrenado ni verificado.
- La longitud de contexto no se documenta en la informacion disponible; no planificar documentos muy largos sin validar su comportamiento.
- El recuento de parametros (9B) proviene del nombre y de las etiquetas, no de una verificacion oficial.
- Al ser un modelo generativo, puede alucinar contenido aunque se entrenara para fidelidad; conviene revisar las salidas en textos sensibles.
- El tamano exacto de la cuantizacion coincide con el repo (81,9 GB en total por incluir todas las variantes); no confundir con el tamano de una sola descarga.
- Licencia Apache 2.0: permitido uso comercial, pero requiere mantener avisos de licencia y atribucion.
- Se trata de una version cuantizada de terceros (mradermacher), no del autor original; para maxima calidad conviene usar pesos no cuantizados o cuantizaciones imatrix.
- Las etiquetas del modelo indican compatibilidad con vLLM y endpoints, pero no se documentan configuraciones recomendadas; validar en produccion.
- No hay informacion sobre sesgos especificos, aunque hereda los sesgos del modelo base Qwen3.5-9B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/stet-9b-GGUF
- Repositorio de cuantizaciones imatrix: https://huggingface.co/mradermacher/stet-9b-i1-GGUF
- Modelo base: https://huggingface.co/strangelab/stet-9b
- Pagina de resumen y descargas: https://hf.tst.eu/model#stet-9b-GGUF
- Solicitud de cuantizaciones/modelo: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web de la empresa responsable de la cuantizacion: https://www.nethype.de/
