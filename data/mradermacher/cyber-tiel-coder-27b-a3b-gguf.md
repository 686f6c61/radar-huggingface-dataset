# mradermacher/Cyber-Tiel-Coder-27B-A3B-GGUF

## Resumen

Cyber-Tiel-Coder-27B-A3B-GGUF es la distribucion en formato GGUF del modelo Cyber-Tiel-Coder-27B-A3B, un modelo de lenguaje especializado en programacion agentica y ciberseguridad, desarrollado por ManniX-ITA y cuantizado por mradermacher. El modelo original parte de una arquitectura Qwen3.5 MoE (mixture of experts) que ha sido sometida a un proceso de poda de expertos (expert pruning), reduciendo el numero total de parametros hasta los 26.213.016.704 (~26,2 mil millones) que reporta el repositorio de safetensors. La nomenclatura "A3B" sugiere aproximadamente 3 mil millones de parametros activos por token, aunque este dato no se confirma de forma explicita en la informacion disponible.

El modelo ha sido ademas "abliterated" (abliterado), una tecnica de modificacion de pesos que elimina la direccion de rechazo en el espacio de activaciones, dando lugar a una variante "uncensored" sin los filtros de seguridad habituales. Esta orientado a tareas de codigo agentico (agentic-coding) y ciberseguridad, con soporte para ingles y chino. La licencia es MIT, lo que permite uso comercial sin restricciones significativas.

La relevancia de esta ficha radica en que combina tres tendencias actuales: arquitecturas MoE eficientes en inferencia, modelos especializados en dominios tecnicos (seguridad y codigo) y el ecosistema de cuantizaciones GGUF que permite desplegar modelos de ~26B en hardware de consumo. El repositorio ocupa 181,2 GB e incluye cuantizaciones desde Q2_K hasta Q8_0, ademas de suplementos multimodales (mmproj).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5 MoE) con poda de expertos |
| Parametros totales | 26.213.016.704 (~26,2 B) |
| Parametros activos | ~3 B (inferido de la nomenclatura A3B; no confirmado explicitamente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura de mezcla de expertos (MoE) de la familia Qwen3.5, segun la etiqueta `qwen35moe` del repositorio. La variante ha sido sometida a un proceso de poda de expertos (expert pruning), que reduce el numero de expertos del modelo original para disminuir el coste computacional y el tamano en disco, manteniendo el enrutamiento hacia los expertos restantes. El resultado es un modelo de ~26,2 B de parametros totales con una fraccion activa por token mucho menor, lo que explica la nomenclatura "A3B" (~3 B activos).

Adicionalmente, el modelo ha sido abliterado, una intervencion sobre los pesos que elimina la direccion de activacion asociada al rechazo de peticiones, produciendo la variante "uncensored". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO en la informacion proporcionada. Tampoco se detalla la innovacion tecnica concreta del enrutamiento ni la estrategia de poda empleada.

## Capacidades

- Generacion de texto y razonamiento general, con enfasis en dominios tecnicos.
- Generacion de codigo y tareas de programacion agentica (agentic-coding): el modelo esta etiquetado especificamente para este uso.
- Capacidades de ciberseguridad: etiquetado como modelo orientado a seguridad, lo que sugiere entrenamiento o ajuste en tareas de analisis de vulnerabilidades, revision de codigo y similares.
- Soporte multimodal: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que indica capacidad de procesamiento de vision ademas de texto.
- Soporte multilingue limitado a ingles y chino.
- Modo "uncensored": sin los filtros de rechazo habituales, lo que permite respuestas sin restricciones de seguridad.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con APIs compatibles con el ecosistema Hugging Face.
- Formato conversacional (`conversational`), apto para dialogos multi-turno.

## Casos de uso

- **Asistente de programacion en IDE**: el modelo puede integrarse en editores como extension de autocompletado y generacion de codigo, aprovechando su especializacion en agentic-coding para resolver tareas de refactorizacion y generacion de tests en pipelines de desarrollo.
- **Analisis de seguridad de codigo**: dado su enfoque en ciberseguridad, puede emplearse para revision automatizada de repositorios, deteccion de patrones vulnerables y generacion de informes de auditoria en entornos controlados.
- **Agentes autonomos de desarrollo**: con soporte conversacional y orientacion agentica, puede orquestar tareas multi-paso como clonar un repositorio, ejecutar tests y proponer parches, integrándose en flujos de CI/CD.
- **Generacion de documentacion tecnica**: a partir de codigo fuente, el modelo puede producir documentacion, comentarios y guias de uso en ingles o chino, idiomas soportados nativamente.
- **Despliegue local en estaciones de trabajo**: gracias a las cuantizaciones Q4_K_S (15,2 GB) y Q4_K_M (16,2 GB), puede ejecutarse en GPUs de consumo con 16-24 GB de VRAM mediante llama.cpp u Ollama, sin depender de la nube.
- **Investigacion en alineacion y seguridad**: la variante abliterada permite estudiar el comportamiento de modelos sin filtros de rechazo, util para investigacion sobre robustez y sesgos en entornos academicos controlados.
- **Procesamiento multimodal de capturas y diagramas**: con los ficheros mmproj, puede analizar imagenes tecnicas (diagramas de arquitectura, capturas de pantalla de errores) junto con texto para asistir en depuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (segun cuantizacion, tamano en disco del fichero GGUF): Q2_K ~10 GB, Q3_K_M ~12,8 GB, Q4_K_S ~15,2 GB, Q4_K_M ~16,2 GB, Q5_K_M ~18,8 GB, Q6_K ~21,7 GB, Q8_0 ~28 GB. A estas cifras hay que sumar el espacio para el contexto KV cache.
- **GPU recomendadas**: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente. Para Q8_0 o contextos largos, se recomienda A100 (40/80 GB) o H100. Para Q2_K/Q3_K, una RTX 4080 (16 GB) o RTX 4070 Ti Super (16 GB) puede bastar.
- **Cabe en GPU de consumo**: si, en modelos con 16 GB o mas de VRAM usando cuantizaciones Q2 a Q4. Las cuantizaciones Q5-Q8 requieren 24 GB o mas.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI (sujeto a soporte de la arquitectura Qwen3.5 MoE podada, no confirmado).
- **Latencia y throughput**: no disponibles. Al tratarse de un MoE con ~3 B activos, se espera un throughput superior al de un modelo denso de 26 B, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cyber-Tiel-Coder-27B-A3B (este) | ~26,2 B totales / ~3 B activos | no disponible | MIT | GGUF + safetensors | Especializado en codigo agentico y ciberseguridad, abliterado |
| Qwen2.5-Coder-32B | 32,5 B densos | 128K (tipico) | Apache 2.0 | safetensors, GGUF | Referencia en codigo, denso, sin poda |
| DeepSeek-Coder-V2-Lite | 16 B totales / 2,4 B activos | 128K | DeepSeek License | safetensors, GGUF | MoE eficiente, enfoque codigo |
| CodeLlama-34B | 34 B densos | 16K | Llama 2 License | safetensors, GGUF | Mas antiguo, sin soporte agentico nativo |

La comparativa se basa en caracteristicas generales de modelos de la misma categoria; no se dispone de datos de rendimiento comparativo del modelo evaluado.

## Limitaciones y advertencias

- **Modelo abliterado y uncensored**: al haberse eliminado la direccion de rechazo, el modelo puede generar contenido danino, inseguro o ilegal sin filtros. No es apto para despliegues publicos sin moderacion externa.
- **Sesgos conocidos**: no se documentan sesgos especificos, pero al derivar de un modelo entrenado principalmente en ingles y chino, puede mostrar sesgos culturales y linguisticos en esos idiomas y un rendimiento degradado en castellano.
- **Riesgo de alucinacion**: como todo modelo generativo, puede producir codigo incorrecto, referencias falsas o vulnerabilidades introducidas; requiere revision humana en produccion.
- **Contexto e idiomas limitados**: solo se declaran ingles y chino; no hay soporte oficial de castellano. La longitud de contexto no esta documentada.
- **Restricciones de licencia**: la licencia MIT permite uso comercial, pero el modelo base podria arrastrar condiciones de la familia Qwen3.5; conviene verificar la licencia del modelo base (ManniX-ITA/Cyber-Tiel-Coder-27B-A3B) antes de un despliegue comercial.
- **Caveat de produccion**: al ser una cuantizacion GGUF de un modelo podado y abliterado, la calidad puede diferir del modelo original; las cuantizaciones Q2/Q3 degradan notablemente la calidad. El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria.
- **Soporte de la arquitectura**: la poda de expertos puede no estar soportada por todos los runtimes (vLLM, TGI); el uso con llama.cpp esta garantizado por el formato GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cyber-Tiel-Coder-27B-A3B-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Cyber-Tiel-Coder-27B-A3B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Cyber-Tiel-Coder-27B-A3B-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guia sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
