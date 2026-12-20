# mradermacher/Qwen4-35B-A3B-Korean-i1-GGUF

## Resumen

Qwen4-35B-A3B-Korean-i1-GGUF es la distribucion en formato GGUF, cuantizada con metodo imatrix (i1), del modelo ZETIC-ai/Qwen4-35B-A3B-Korean, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) afinado para coreano e ingles. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de cuantizaciones GGUF para llama.cpp, y ofrece un abanico amplio de niveles de compresion (desde IQ1_S hasta Q6_K) para adaptar el modelo a distintos presupuestos de memoria.

El modelo base es un Qwen4 MoE de aproximadamente 56.400 millones de parametros totales, con alrededor de 3.000 millones de parametros activos por token, segun la nomenclatura "35B-A3B" (A3B indica parametros activos). El sufijo "Korean" y las etiquetas del repositorio indican un ajuste especifico para coreano mediante un pipeline que incluye SFT, DPO, RPO y model soup (fusion de pesos), con soporte de razonamiento. La model card del cuantizador tambien lo marca como modelo de vision, con ficheros mmproj disponibles en el repositorio estatico.

Su relevancia practica radica en que permite ejecutar un modelo MoE de gran tamano total pero bajo coste por token en hardware de consumo o en servidores modestos, gracias a las cuantizaciones de 2 a 6 bits, y con soporte nativo para coreano e ingles en entornos de inferencia local como llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun etiquetas del repositorio |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | ~3B (segun la nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (metodo imatrix i1) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base; ficheros mmproj para vision en el repositorio estatico |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen4 con arquitectura Mixture-of-Experts, lo que implica un conjunto de expertos por capa de los que solo se activa una fraccion por token. Con 56.400 millones de parametros totales y una denominacion A3B, el coste computacional por token se aproxima al de un modelo denso de unos 3.000 millones de parametros, lo que explica que las cuantizaciones de 2 a 4 bits ronden entre 20 y 37 GB y puedan ejecutarse en GPUs de consumo alta o en configuraciones con offload a CPU.

El entrenamiento del modelo base, segun las etiquetas del repositorio, combina ajuste supervisado (SFT), optimizacion por preferencias con DPO y RPO, y una fusion de pesos tipo model soup. Tambien figura la etiqueta "reasoning", lo que indica que el modelo fue entrenado para producir cadenas de razonamiento (etiquetas think) antes de la respuesta final. La cuantizacion i1 de mradermacher aplica un fichero imatrix generado para este modelo concreto, con el objetivo de preservar mejor la calidad en niveles bajos de bits que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con etiquetas del repositorio que lo marcan como "conversational".
- Razonamiento explicito mediante cadenas de pensamiento (etiqueta "reasoning" en el repositorio).
- Capacidades de vision: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Soporte de cuantizacion imatrix (i1) para inferencia local con llama.cpp y derivados.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible" en el Hub).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues adicionales al coreano e ingles: no disponible.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno en coreano e ingles con un coste por token bajo gracias a su arquitectura MoE (unos 3.000 millones de parametros activos), lo que permite desplegarlo en servidores modestos con cuantizaciones Q4_K_M de unos 37 GB.
- Asistentes de codigo en entornos con GPU limitada: las cuantizaciones Q4_K_S (35,3 GB) o IQ4_XS (31,6 GB) permiten ejecutar el modelo en una unica GPU de 48 GB o en configuraciones con offload parcial, manteniendo calidad razonable para generacion de codigo y explicaciones tecnicas.
- Razonamiento en local para analisis de documentos: la etiqueta "reasoning" sugiere que el modelo puede producir cadenas de pensamiento antes de responder, util en tareas de analisis de contratos o informes tecnicos en coreano.
- Traduccion y adaptacion de contenido entre coreano e ingles: el ajuste especifico para coreano con SFT y DPO lo hace adecuado para tareas de traduccion, resumen y reescritura bidireccional entre ambos idiomas.
- Prototipado de aplicaciones de vision-lenguaje: si se dispone de los ficheros mmproj del repositorio estatico, el modelo puede emplearse para tareas de descripcion de imagenes o preguntas visuales en coreano e ingles.
- Despliegue en entornos sin GPU dedicada: las cuantizaciones IQ2_M (24,4 GB) o Q3_K_M (29,6 GB) permiten ejecutar el modelo en equipos con 32 GB de RAM mediante llama.cpp con offload a CPU, a costa de una latencia mayor.
- Experimentacion academica con modelos MoE cuantizados: el fichero imatrix y el rango completo de cuantizaciones permiten estudiar el impacto de la compresion en la calidad de un MoE grande, comparando niveles IQ frente a Q estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF, sin contar el contexto):
  - IQ1_S: ~20,1 GB
  - IQ2_M: ~24,4 GB
  - IQ3_M: ~28,2 GB
  - Q4_K_S: ~35,3 GB
  - Q4_K_M: ~36,7 GB
  - Q5_K_M: ~41,6 GB
  - Q6_K: ~51,8 GB
- GPU recomendadas: una GPU de 48 GB (A6000, L40S) o 80 GB (A100, H100) para cuantizaciones de 4 a 6 bits con contexto amplio; para cuantizaciones de 2 a 3 bits, una RTX 4090 (24 GB) puede resultar insuficiente en IQ2_M (24,4 GB) y requerira offload parcial o una GPU de 32 GB o mas.
- Cabe en GPU de consumo: si, en cuantizaciones IQ1/IQ2 con offload parcial en RTX 4090 (24 GB) o en GPUs de 32 GB (RTX 5090 o similar, si se confirma disponibilidad); en Q4_K_M (36,7 GB) no cabe en una unica GPU de consumo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj del repositorio estatico son necesarios para vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-i1-GGUF (este) | 56,4B | ~3B (segun nomenclatura) | no disponible | no disponible | GGUF |
| ZETIC-ai/Qwen4-35B-A3B-Korean (base) | 56,4B | ~3B (segun nomenclatura) | no disponible | no disponible | safetensors |
| mradermacher/Qwen4-35B-A3B-Korean-GGUF (estatico) | 56,4B | ~3B | no disponible | no disponible | GGUF |
| Otros MoE comparables (p. ej. Qwen3-30B-A3B) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de otras familias no puede completarse con datos verificados en la informacion proporcionada; las unicas alternativas directamente comparables son el modelo base en safetensors y la variante de cuantizacion estatica del mismo autor.

## Limitaciones y advertencias

- La licencia no aparece en la informacion proporcionada; antes de usar el modelo en produccion o con fines comerciales es imprescindible consultar la licencia del modelo base ZETIC-ai/Qwen4-35B-A3B-Korean.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "mostly desperate".
- El modelo esta ajustado principalmente para coreano e ingles; su rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- La longitud de contexto no esta especificada en la informacion disponible, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- El pipeline de entrenamiento incluye DPO y RPO, lo que puede introducir sesgos de estilo o de preferencia no documentados.
- El soporte de vision depende de ficheros mmproj externos al repositorio i1; si no se descargan del repositorio estatico, el modelo funcionara solo como modelo de texto.
- La fecha de creacion del repositorio (2026-12-17) y el nombre "Qwen4" indican un modelo reciente; la documentacion tecnica disponible es escasa y conviene verificar la model card del modelo base antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Korean-i1-GGUF
- Modelo base: https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Korean-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Korean-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
