# AlmawaveLabs/Velvet2-3B

## Resumen

Velvet2-3B es un modelo de lenguaje de 3.900 millones de parametros desarrollado por AlmawaveLabs, el laboratorio de IA del grupo italiano Almawave. Se trata de un modelo derivado de la familia Mistral, afinado para instrucciones, conversacion y function calling, con soporte nativo para seis idiomas europeos: ingles, italiano, portugues, espanol, aleman y frances. Su publicacion en Hugging Face se produjo en octubre de 2026 y la ultima actualizacion del repositorio data de noviembre de 2026.

El modelo resuelve el problema de disponer de un LLM compacto, con licencia Apache 2.0 y capacitado para tareas de agente y llamada a funciones en un entorno multilingue europeo, algo poco habitual en el segmento de los 3-4 mil millones de parametros, donde predominan modelos centrados en ingles o con licencias mas restrictivas. Su tamano permite desplegarlo en una unica GPU de consumo con cuantizacion, lo que lo hace atractivo para prototipado, despliegue en el borde y aplicaciones con requisitos de soberania de datos.

La relevancia actual radica en la combinacion de licencia permisiva, entrenamiento especifico para function calling y cobertura multilingue, orientada a casos de uso empresariales en el mercado europeo. El acceso al repositorio esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral) |
| Parametros totales | 3.887.792.640 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | en, it, pt, es, de, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Velvet2-3B es un transformer decoder-only de tipo denso, construido sobre la arquitectura Mistral segun los tags del repositorio. Con 3.887.792.640 parametros, se situa en el segmento de los modelos compactos, lo que condiciona tanto su huella de memoria como su capacidad de razonamiento frente a modelos de mayor escala. No se ha publicado en la informacion disponible el detalle de la configuracion interna (numero de capas, dimensiones ocultas, cabezas de atencion ni tipo de atencion).

En cuanto al entrenamiento, la model card lo describe como instruction-tuned, conversational y optimizado para function calling, con un enfasis explicito en el multilingueismo europeo. El unico dataset referenciado en los tags es AlmawaveLabs/TriQA, presumiblemente empleado en la fase de ajuste. No se dispone de informacion sobre el volumen total de tokens de preentrenamiento, la composicion del corpus, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras variantes de alineacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en seis idiomas europeos.
- Seguimiento de instrucciones (instruction tuning) para tareas de formato, resumen y transformacion de texto.
- Function calling / tool calling, segun los tags del repositorio, lo que permite integrarlo en pipelines de agentes.
- Razonamiento multi-paso orientado a agentes, aunque sin datos publicados sobre su robustez en cadenas largas.
- Capacidades multilingues nativas en ingles, italiano, portugues, espanol, aleman y frances.
- No se ha documentado soporte de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.
- Compatible con text-generation-inference y endpoints compatibles, segun los tags.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede gestionar conversaciones en espanol, italiano, portugues, aleman o frances desde un unico despliegue, lo que reduce la necesidad de mantener un modelo por idioma en mercados europeos.
- Agentes con llamada a funciones: gracias al entrenamiento en function calling, puede integrarse en flujos donde el modelo decide que herramienta invocar (consultas a bases de datos, APIs internas, busquedas) y devuelve argumentos estructurados.
- Asistentes internos para pymes: su tamano de 3,9 mil millones de parametros permite desplegarlo en una GPU de consumo con cuantizacion, lo que facilita pilotos de IA generativa sin infraestructura de centro de datos.
- Procesamiento de documentos administrativos: resumen y extraccion de informacion de textos en varios idiomas europeos, aprovechando su cobertura linguistica para entornos publicos y juridicos.
- Clasificacion y enrutado de tickets: el modelo puede etiquetar y derivar solicitudes entrantes segun su contenido, con salida estructurada via tool calling.
- Generacion asistida en entornos con requisitos de soberania de datos: al ser Apache 2.0 y desplegable on-premise, encaja en organizaciones que no pueden enviar datos a APIs externas.
- Prototipado rapido de aplicaciones conversacionales: su integracion con transformers y TGI permite levantar un endpoint funcional en pocas horas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 7,8 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda al menos 16 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB, con margen adicional para cache y contexto.
- GPU recomendadas para produccion: A100, H100 o L40S para despliegues concurrentes; RTX 4090 o A6000 para cargas medias.
- Cabe en GPU de consumo: si, en tarjetas con 8-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090) aplicando cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (soportado segun tags), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Velvet2-3B | 3,89 B | no disponible | en, it, pt, es, de, fr | Apache 2.0 | Gated en HF |
| Mistral-7B-Instruct | 7,24 B | 32k (segun version) | principalmente en | Apache 2.0 | Abierto |
| Llama 3.2 3B Instruct | 3,21 B | 128k | multilingue amplio | Llama Community License | Gated en HF |
| Qwen2.5-3B-Instruct | 3,09 B | 32k | multilingue amplio | Apache 2.0 | Abierto |

La comparativa se limita a datos publicos de cada familia; no se dispone de resultados de benchmarks de Velvet2-3B que permitan una comparacion cuantitativa de rendimiento. Frente a Llama 3.2 3B y Qwen2.5-3B, Velvet2-3B destaca por su enfoque explicito en idiomas europeos y function calling, mientras que sus competidores ofrecen ventanas de contexto documentadas y ecosistemas mas amplios.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga, lo que anade friccion a pipelines automatizados.
- Ventana de contexto no documentada: no se ha publicado la longitud maxima de contexto, lo que dificulta planificar cargas con documentos largos.
- Riesgo de alucinacion inherente a modelos de 3-4 mil millones de parametros, especialmente en tareas de razonamiento complejo o conocimiento factual actualizado.
- Sesgos: no se ha publicado informacion sobre evaluaciones de sesgo ni sobre la composicion del corpus de entrenamiento, por lo que no es posible estimar sesgos de genero, culturales o linguisticos.
- Cobertura multilingue declarada pero no cuantificada: no hay benchmarks por idioma que confirmen un rendimiento homogeneo entre en, it, pt, es, de y fr.
- Sin datos de benchmarks publicados: la ausencia de resultados en MMLU, HumanEval, GSM8K u otras pruebas impide validar su calidad frente a alternativas.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las condiciones adicionales del acceso gated en Hugging Face.
- Para produccion se recomienda evaluacion propia en el dominio objetivo y, si se usa function calling, validacion estricta de los argumentos generados antes de ejecutar acciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlmawaveLabs/Velvet2-3B
- Dataset referenciado: https://huggingface.co/datasets/AlmawaveLabs/TriQA
- Organizacion en Hugging Face: https://huggingface.co/AlmawaveLabs
