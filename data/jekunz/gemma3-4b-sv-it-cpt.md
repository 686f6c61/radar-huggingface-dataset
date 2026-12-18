# jekunz/Gemma3-4B-sv-IT-CPT

## Resumen

Gemma3-4B-sv-IT-CPT es un ajuste de Gemma 3 de 4B (la variante instruct, `google/gemma-3-4b-it`) adaptado al sueco mediante preentrenamiento continuado (CPT) sobre texto en sueco procedente del corpus FineWeb2. Lo publica el usuario jekunz como parte de un estudio comparativo sobre como recuperar la capacidad de seguir instrucciones tras un preentrenamiento continuado en otro idioma, explorando tres estrategias: residuales de instruccion, ajuste fino con datos de instruccion traducidos automaticamente y CPT del propio modelo ya instruido (esta ultima es la configuracion "IT+CPT" de esta ficha).

El modelo parte de la arquitectura Gemma 3 de 4.300 millones de parametros, con soporte nativo de entrada imagen-texto y salida de texto, y hereda la licencia Gemma de Google. Es relevante porque documenta un enfoque reproducible para adaptar un modelo multilingue ya instruido a un idioma de recursos medios (sueco) sin perder del todo la alineacion conversacional, y porque publica todas las variantes del estudio en una coleccion abierta para comparar metodologias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), multimodal imagen-texto a texto |
| Parametros totales | 4.300.079.472 (4,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | sueco (sv); el modelo base Gemma 3 es multilingue |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un Gemma 3 de 4B en su variante instruct, con arquitectura transformer decoder-only y capacidad multimodal de entrada (imagen y texto) hacia salida de texto. Se ha obtenido mediante preentrenamiento continuado del modelo `google/gemma-3-4b-it` sobre 3 millones de contextos de texto en sueco extraidos de FineWeb2 (`HuggingFaceFW/fineweb-2`). No se especifican en la informacion disponible el numero total de tokens procesados, la composicion exacta del dataset ni si se aplicaron etapas posteriores de RLHF o DPO.

La innovacion metodologica del trabajo es comparativa: el autor evalua tres formas de recuperar el seguimiento de instrucciones tras el CPT en sueco (residuales de instruccion, ajuste fino con datos de instruccion traducidos automaticamente y CPT del modelo ya instruido, que es esta variante). El enfoque "IT+CPT" parte del checkpoint instruct y lo somete a CPT, de modo que el modelo conserva parte de su alineacion original mientras adquiere competencia en sueco. El repositorio ocupa 25,8 GB, coherente con pesos en safetensors de un modelo de 4,3B en varias precisiones.

## Capacidades

- Generacion de texto conversacional en sueco, heredada del modelo instruct base.
- Razonamiento y respuesta a instrucciones multi-turno (capacidad parcialmente preservada tras el CPT, segun el diseno del estudio).
- Entrada multimodal imagen-texto (heredada de Gemma 3), aunque el ajuste se centra en texto en sueco.
- Capacidad multilingue residual del modelo base Gemma 3, con especializacion en sueco.
- No se documenta en la informacion disponible soporte especifico de tool calling, function calling, modo thinking ni agentes multi-paso.

## Casos de uso

- Generacion de texto en sueco para contenidos editoriales: el modelo puede redactar articulos, resumenes y descripciones en sueco gracias al CPT sobre FineWeb2, con la ventaja de partir de un checkpoint ya instruido que responde a peticiones conversacionales.
- Asistentes conversacionales en sueco: al conservar la alineacion instruct del modelo base, es adecuado para chatbots de dominio general en sueco que requieran respuestas naturales y coherentes en varios turnos.
- Traduccion y adaptacion de contenidos: puede utilizarse como componente de pipelines de traduccion o reescritura hacia sueco, aprovechando su conocimiento multilingue heredado de Gemma 3.
- Prototipado de investigacion en adaptacion linguistica: sirve como referencia reproducible para estudiar el equilibrio entre especializacion idiomatica y perdida de instrucciones, comparandolo con las otras variantes de la coleccion del autor.
- Clasificacion y etiquetado de texto en sueco: con prompts adecuados, puede generar etiquetas, categorias o resumenes estructurados sobre documentos en sueco.
- Experimentos academicos de CPT: util como linea base en estudios sobre preentrenamiento continuado y recuperacion de capacidades instruct en idiomas de recursos medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, un modelo de 4,3B en fp16 requiere aproximadamente 8,6 GB solo de pesos, mas overhead de contexto y KV cache.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs de 16-24 GB (por ejemplo RTX 4090, A10, L4) en fp16/bf16, y en GPUs de 8-12 GB con cuantizacion.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090/4090 en fp16 y en GPUs de 8-12 GB con cuantizacion de 4-8 bits (no confirmado en la informacion disponible).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se confirma soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma3-4B-sv-IT-CPT (esta ficha) | 4,3 B | no disponible | sv (base multilingue) | Gemma | Hugging Face |
| google/gemma-3-4b-it (base) | 4,3 B | no disponible | multilingue | Gemma | Hugging Face |
| Otras variantes de la coleccion Instruction Residuals | 4,3 B (misma base) | no disponible | sv | Gemma | Hugging Face |

La comparativa mas directa es con el modelo base `google/gemma-3-4b-it`, del que este checkpoint deriva: misma arquitectura, mismo tamano y misma licencia, pero con especializacion en sueco via CPT. Las otras variantes de la coleccion del autor (residuales de instruccion y ajuste con datos traducidos) comparten base y tamano, y difieren en la estrategia de recuperacion de instrucciones. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de lenguaje de 4B, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Perdida parcial de instrucciones: el CPT sobre texto no instruido puede degradar la capacidad de seguir instrucciones; el estudio del autor precisamente aborda este problema, por lo que conviene validar el comportamiento instruct antes de usar en produccion.
- Cobertura idiomatica: especializado en sueco; el rendimiento en otros idiomas puede haberse degradado respecto al modelo base.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; hereda los sesgos del modelo base y del corpus FineWeb2.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que incluye condiciones y restricciones de uso aceptable; revisar antes de desplegar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo de investigacion sin validacion comunitaria extensa.
- No se documentan cuantizaciones oficiales ni soporte confirmado en motores de inferencia distintos de transformers/TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/Gemma3-4B-sv-IT-CPT
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Coleccion del estudio (Instruction Residuals): https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
