# Code0000/hy4-flash-control-vectors

## Resumen

Los control vectors HY-4-Flash CAST v3 son un conjunto de vectores de direccion de activaciones (steering vectors) disenados para modificar el comportamiento del modelo Hunyuan 4 Flash servido a traves del runtime Radiance. No son un modelo generativo autonomo: son artefactos de representacion engineering que se aplican sobre las activaciones internas del modelo base durante la inferencia. El autor, Code0000, los publica bajo licencia Apache 2.0 con un peso total de 4.362.240 parametros y un tamano de repositorio de 0.2 GB, con cada bundle individual ocupando aproximadamente 17.5 MB.

El problema que resuelven es concreto: el modelo base presenta habitos problematicos como bucles de razonamiento infinitos con etiquetas think, filtraciones de caracteres chinos (CJK) en respuestas en ingles y aleman, y degradacion de calidad en textos largos. Los vectores aplican un mecanismo de "freno de bucle" y ocho modos de especializacion automaticos (router de 0.05 ms) que detectan si el prompt es de codigo, escritura, RAG, JSON, matematicas, etc., y aplican la direccion de activacion correspondiente sin cambiar los pesos del modelo.

La relevancia actual reside en que ofrecen mejoras de comportamiento medibles (IFEval 95.6-95.8%, LiveCodeBench v6 78.3-80.6%) con una sobrecarga de runtime inferior al 0.2% por paso, incluso a 245K de contexto, y permiten alternar entre el modelo stock y el steerado por peticion en el mismo servidor. Los idiomas declarados son ingles y aleman, y la evaluacion se limita a subconjuntos reducidos (tipicamente n=25 prompts por dominio), por lo que el autor advierte de posibles regresiones no detectadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (steering vectors) sobre activaciones de Hunyuan 4 Flash; no es un transformer independiente |
| Parametros totales | 4.362.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 245K (segun el autor, con sobrecarga <= 0.2% por paso) |
| Tipos de cuantizacion | GGUF (tag del repo); los vectores son ficheros de 17.5 MB, no pesos cuantizables en el sentido habitual |
| Idiomas soportados | Ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y ficheros de vector de 17.5 MB; configuracion YAML en `configs/` |

## Arquitectura y entrenamiento

Los artefactos son control vectors, es decir, direcciones en el espacio de activaciones del modelo base Hunyuan 4 Flash que se suman a las activaciones internas durante la generacion. No se entrena ni se modifica el modelo subyacente: los pesos de Hunyuan 4 Flash permanecen intactos y los vectores se aplican en tiempo de inferencia mediante el runtime Radiance. Cada bundle contiene ocho modos especializados (cinco nucleo comunes y tres especificos por variante) mas un freno de bucle siempre activo.

La variante `cast_8expert_universal_v3` anade modos de escritura creativa (EN/DE), escritura profesional y traduccion/edicion. La variante `cast_8expert_dev_v3` anade ingenieria de GPU y LLM (CUDA, ROCm/HIP, motores de inferencia), investigacion ML y razonamiento profundo/matematicas. El router interno de 0.05 ms clasifica cada prompt y activa el especialista adecuado de forma automatica, sin seleccion manual de modo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO para construir los vectores.

## Capacidades

- Reduccion de bucles de razonamiento infinitos mediante freno de bucle que detecta repeticiones y redirige el pensamiento sin truncar matematicas o logica legitimas.
- Eliminacion de filtraciones de caracteres CJK en respuestas en ingles y aleman (0 filtraciones reportadas en historias largas y comprobaciones de 168 prompts).
- Mejora de codigo y seguimiento estricto de instrucciones: +43 a +45 problemas dificiles resueltos en LiveCodeBench v6 y 95.6-95.8% en IFEval con 0 topes de pensamiento infinito.
- Enrutado automatico 8-en-1 por prompt: codigo, RAG, JSON/datos estructurados, revision critica, Q&A directa, escritura creativa, escritura profesional y traduccion/edicion (universal) o ingenieria GPU, investigacion ML y razonamiento profundo (dev).
- Soporte bilingue EN/DE con traduccion y correccion de estilo.
- Sin cambios de pesos y con sobrecarga practicamente nula (<= 0.2% por paso incluso a 245K de contexto).
- Conmutacion por peticion entre modelo stock (`hy4-flash`) y steerado (`hy4-flash:auto`) en el mismo servidor.
- No se documentan en la informacion disponible capacidades de vision, audio ni tool calling nativo de los propios vectores (dependen del modelo base).

## Casos de uso

- Generacion de codigo en produccion: el modo Coding & Tech produce codigo y correcciones de bugs mas directos, y el modo GPU & LLM Engineering (en `dev_v3`) ofrece ayuda concreta en CUDA, ROCm/HIP y motores de inferencia, adecuado para equipos que trabajan a bajo nivel.
- Atencion al cliente y Q&A directa: el modo Direct Q&A responde de forma concisa y el modo Source-Grounded (RAG) se ciñe a los documentos proporcionados, reduciendo invenciones en respuestas sobre base documental.
- Extraccion de datos estructurados: el modo Structured Data & JSON genera JSON, CSV y tablas limpios sin envoltorios conversacionales, util en pipelines de ingestion y automatizacion.
- Escritura creativa y narrativa larga en EN/DE: el modo Creative Writing evita cliches roboticos y repeticiones en historias largas, con el freno de bucle evitando derivas.
- Redaccion profesional y traduccion: los modos Professional Writing y Translation & Editing generan correos, informes y traducciones EN-DE manteniendo el tono, apropiado para comunicacion corporativa bilingue.
- Revision de codigo y escritura: el modo Critical Review ofrece feedback especifico en lugar de relleno cortes, util en revisiones de PR y control de calidad editorial.
- Razonamiento matematico y pruebas: el modo Deep Reasoning & Math (en `dev_v3`) soporta pruebas paso a paso y logica dura sin cortar el pensamiento, con el freno de bucle evitando solo repeticiones improductivas.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| IFEval | 95.6% / 95.8% | Segun variante; 0 topes de pensamiento infinito |
| LiveCodeBench v6 | 78.3% / 80.6% | Mejora de +43 a +45 problemas dificiles |
| Filtraciones CJK | 0 | En historias largas EN/DE y 168 prompts |
| Sobrecarga por paso | <= 0.2% | Incluso a 245K de contexto |
| Router | 0.05 ms | Clasificacion por prompt |

El autor advierte que estos resultados provienen de subconjuntos reducidos (tipicamente n=25 prompts por dominio) y no de suites completas, por lo que pueden existir regresiones no detectadas en otros benchmarks o cargas de trabajo.

## Requisitos de hardware

- VRAM: los vectores ocupan 17.5 MB por bundle; el requisito real de VRAM lo determina el modelo base Hunyuan 4 Flash, no los vectores.
- GPU recomendadas: dependen del despliegue de Hunyuan 4 Flash; no se especifican en la informacion disponible.
- Consumer GPU: los vectores en si caben en cualquier GPU, pero la viabilidad de ejecutar Hunyuan 4 Flash en consumer GPU no se detalla en la informacion disponible.
- Despliegue: runtime Radiance con configuracion YAML (`configs/radiance-auto-8expert-universal-v3.yaml` y `configs/radiance-auto-8expert-dev-v3.yaml`); requiere fijar `server.radiance-home` a la carpeta del bundle descargado.
- Latencia y throughput: sobrecarga <= 0.2% por paso y router de 0.05 ms; a menudo termina antes de extremo a extremo al recortar bucles de pensamiento desperdiciados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HY-4-Flash CAST v3 Control Vectors | Control vectors sobre Hunyuan 4 Flash | 4.362.240 (vectores) | Hasta 245K (modelo base) | Apache 2.0 | Hugging Face |
| Hunyuan 4 Flash (stock) | Modelo base | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion |
| Fine-tuning completo del modelo base | Modelo ajustado | Depende del base | Depende del base | Depende del base | No disponible |

La comparativa con alternativas de la misma categoria (otros control vectors o fine-tunes del mismo modelo base) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion limitada: los vectores no se han evaluado en suites completas, solo en subconjuntos retenidos (tipicamente n=25 prompts por dominio), por lo que pueden existir regresiones no detectadas en otros benchmarks, casos limite o cargas especificas.
- Dependencia del modelo base: requieren Hunyuan 4 Flash y el runtime Radiance; no son utiles de forma aislada.
- Idiomas limitados a ingles y aleman; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion: aunque el modo RAG reduce invenciones, el modelo base sigue siendo generativo y puede alucinar fuera de ese modo.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Hunyuan 4 Flash deben verificarse por separado.
- El freno de bucle podria, en teoria, interferir con razonamientos muy repetitivos pero legitimamente largos; el autor afirma que respeta matematicas y logica productivas, pero conviene validarlo en tareas propias.
- Los resultados de benchmarks no deben extrapolarse sin validacion en el dominio de produccion concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Code0000/hy4-flash-control-vectors
- Configuracion universal v3: `configs/radiance-auto-8expert-universal-v3.yaml` (en el repositorio)
- Configuracion dev v3: `configs/radiance-auto-8expert-dev-v3.yaml` (en el repositorio)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
