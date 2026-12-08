# kutup-project/medgemma-27b-it-Quark-AWQ-MXFP4

## Resumen

medgemma-27b-it-Quark-AWQ-MXFP4 es una version cuantizada del modelo multimodal medico google/medgemma-27b-it, derivada por el usuario kutup-project mediante AMD Quark. Aplica cuantizacion AWQ combinada con el formato OCP MXFP4 (4 bits, grupos de 32 con escala e8m0) sobre las capas lineales del modelo de lenguaje, reduciendo el checkpoint de 52 GB en BF16 a unos 17 GB. El objetivo es permitir que un modelo denso de 27 000 millones de parametros con vision funcione en una unica GPU de 32 GB, como la AMD Radeon AI PRO R9700 (arquitectura RDNA4, gfx1201), dejando espacio para cache KV.

El modelo base es un Gemma 3 adaptado al dominio medico por Google, con torre de vision SigLIP y proyector multimodal, orientado a tareas de imagen-texto a texto (radiology, dermatologia, patologia, preguntas sobre informes). Esta cuantizacion mantiene en BF16 exacto la torre de vision, el proyector multimodal, los embeddings, las normas y el lm_head, y solo cuantiza las 434 capas lineales de atencion y MLP de las 62 capas del transformer de lenguaje.

Es relevante porque demuestra un flujo de cuantizacion 4 bits con AWQ sobre hardware AMD (ROCm/Quark) para un modelo medico multimodal grande, un nicho donde la mayoria de recetas publicas estan pensadas para CUDA. La licencia es la Health AI Developer Foundations Terms de Google, que restringe el uso clinico directo sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 3) con torre de vision SigLIP y proyector multimodal |
| Parametros totales | 14 633 225 840 (14,6 B segun safetensors; el nombre comercial indica 27B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens (configurado en el ejemplo de vLLM; el base soporta mas, no confirmado aqui) |
| Tipos de cuantizacion | MXFP4 (4 bits) con AWQ, per_group, group_size=32, scale_format=e8m0, pack_method=reorder; pesos estaticos, activaciones dinamicas por grupo |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use de Google) |
| Formato de pesos | safetensors (layout Hugging Face / vLLM Gemma 3), 1 681 tensores, 16,67 GiB cargados en vLLM |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 en su variante medica de 27B, un transformer decoder-only denso con atencion multi-cabeza y normas QK (q_norm/k_norm) en las proyecciones de atencion, mas una torre de vision SigLIP y un proyector multimodal que inyecta embeddings de imagen en el flujo de tokens. La cuantizacion se aplica a las 434 capas lineales (q_proj, k_proj, v_proj, o_proj y gate_proj, up_proj, down_proj) de las 62 capas del lenguaje.

El proceso de cuantizacion usa AMD Quark con AWQ y calibracion de 128 x 512 tokens de pileval, con suavizado AWQ solo en el MLP (pre_feedforward_layernorm hacia gate_proj/up_proj y up_proj hacia down_proj) para evitar distorsion de escala en q_norm/k_norm de Gemma 3. Se mantienen en BF16 exacto la torre de vision (164 modulos), el proyector multimodal, embeddings, normas y lm_head (813 tensores), y se excluyen explicitamente del config de cuantizacion. No se documentan datos de entrenamiento del modelo base mas alla de lo que publique Google para MedGemma.

## Capacidades

- Generacion de texto y razonamiento en dominio medico.
- Comprension de imagen-texto a texto: descripcion de imagenes medicas, respuesta a preguntas sobre radiografias, dermatologia, patologia e informes.
- Conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Integracion con text-generation-inference y endpoints compatibles.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Tool calling / function calling: no documentado en la informacion disponible.
- Modo thinking o razonamiento extendido: no documentado.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de lectura de radiologia: dado un estudio de imagen y una pregunta en lenguaje natural, el modelo genera una descripcion estructurada de hallazgos; encaja en una GPU de 32 GB con cuantizacion MXFP4.
- Triaje de imagenes dermatologicas: clasificacion y descripcion de lesiones cutaneas en un pipeline de preevaluacion, con validacion clinica posterior obligatoria.
- Soporte a documentacion clinica: resumen de informes y notas a partir de texto e imagenes adjuntas, aprovechando la ventana de 32k tokens para historiales largos.
- Investigacion en patologia digital: generacion de descripciones de laminas y preguntas-respuesta sobre hallazgos histologicos en entornos de laboratorio.
- Despliegue en hardware AMD: servir el modelo con vLLM sobre ROCm en Radeon AI PRO R9700 o GPUs AMD de 32 GB, usando el flujo Quark documentado.
- Prototipado de aplicaciones medicas multimodales: entorno de desarrollo con un unico nodo de 32 GB para evaluar el modelo antes de escalar a versiones BF16.
- Educacion medica: generacion de explicaciones y preguntas sobre casos con imagenes asociadas, siempre con supervision experta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad tras la cuantizacion (MMLU, MedQA, VQA-RAD, etc.) ni comparaciones con el modelo base en BF16.

## Requisitos de hardware

- VRAM estimada: unos 17 GB de pesos (16,67 GiB cargados en vLLM) mas cache KV; con contexto de 32k se recomienda GPU de 32 GB para dejar margen.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB, RDNA4/gfx1201, objetivo declarado), GPUs AMD con ROCm y 32 GB o mas; en NVIDIA, A100/H100/L40S de 40-80 GB funcionan pero el formato MXFP4 esta pensado para el stack AMD Quark.
- Consumer GPU: cabe en GPUs de 24-32 GB (RTX 3090/4090 con 24 GB queda justo; 32 GB es el escenario comodo).
- Despliegue: vLLM (comando documentado con --max-model-len 32768 y --enable-prefix-caching); compatible con text-generation-inference y transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-27b-it-Quark-AWQ-MXFP4 | 14,6 B (nominal 27B) | 32k (configurado) | MXFP4 + AWQ | health-ai-developer-foundations | Hugging Face (kutup-project) |
| google/medgemma-27b-it (base BF16) | 27B | no disponible | BF16 (52 GB) | health-ai-developer-foundations | Hugging Face (Google) |
| Otras cuantizaciones de MedGemma 27B (GPTQ/AWQ INT4) | 27B | segun base | INT4 | heredada del base | ecosistema comunitario, no verificado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para diagnostico clinico ni atencion al paciente sin validacion clinica independiente (aviso explicito de la licencia y de Google).
- Riesgo de alucinacion en contenido medico: las descripciones de imagenes y recomendaciones pueden ser incorrectas y deben revisarse por profesionales.
- La cuantizacion MXFP4 puede degradar la precision numerica frente al BF16; no se publican evaluaciones de impacto en calidad.
- Sesgos del modelo base no documentados en esta ficha; hereda los de MedGemma/Gemma 3.
- Idiomas soportados no confirmados; el uso en castellano no esta validado.
- Restricciones de licencia: Health AI Developer Foundations Terms of Use de Google, con condiciones de uso comercial y clinico especificas que deben revisarse.
- Repositorio con 0 descargas y 1 like: poca validacion comunitaria; el formato MXFP4 requiere stack AMD Quark/ROCm actualizado.
- El nombre comercial "27b" no coincide con los 14,6 B de parametros reportados en safetensors; conviene verificar el conteo real antes de planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kutup-project/medgemma-27b-it-Quark-AWQ-MXFP4
- Modelo base: https://huggingface.co/google/medgemma-27b-it
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- AMD Quark: no disponible en la informacion proporcionada
- Paper o blog de MedGemma: no disponible en la informacion proporcionada
