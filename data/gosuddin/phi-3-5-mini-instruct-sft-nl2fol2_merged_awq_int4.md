# gosuddin/Phi-3.5-mini-instruct-sft-nl2fol2_merged_AWQ_INT4

## Resumen

Phi-3.5-mini-instruct-sft-nl2fol2_merged_AWQ_INT4 es un ajuste fino del modelo Phi-3.5-mini-instruct de Microsoft, publicado por el desarrollador independiente gosuddin (Gosuddin Kamaruddin Siddiqi). El modelo esta especializado en una tarea concreta: traducir enunciados en lenguaje natural a expresiones de logica de primer orden (NL-to-FOL, natural language to first-order logic). Sobre el modelo base se aplico un ajuste supervisado (SFT) y posteriormente una cuantizacion AWQ de 4 bits con el objetivo de facilitar su despliegue en entornos con poca VRAM mediante vLLM.

El modelo conserva la arquitectura transformer decoder-only del Phi-3.5-mini original, con aproximadamente 3.821 millones de parametros (3,82 mil millones) y una ventana de contexto heredada del modelo base. El repositorio ocupa 2,3 GB gracias a la cuantizacion de 4 bits, lo que lo hace viable en GPUs de consumo. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Su relevancia actual radica en el nicho que cubre: la formalizacion automatica de razonamiento logico es una pieza clave en pipelines de verificacion, agentes de razonamiento simbolico y evaluacion de modelos. El autor lo publica junto a FOLBench, un conjunto de evaluacion con metricas semanticas basadas en grafos para respuestas abiertas en forma FOL, y un paquete de PyPI para reproducir la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3.5-mini-instruct), cuantizado AWQ 4-bit |
| Parametros totales | 3.821.079.552 (3,82 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | AWQ INT4 (4-bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion AWQ, compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-3.5-mini-instruct, un transformer decoder-only de 3,82 mil millones de parametros. Sobre esa base se realizo un ajuste supervisado (SFT) orientado a la tarea NL-to-FOL, empleando como referencia el dataset yale-nlp/FOLIO, un corpus de razonamiento logico de primer orden sobre lenguaje natural. Posteriormente los pesos se fusionaron (merged) y se cuantizaron con AWQ en 4 bits para reducir el footprint de memoria y habilitar inferencia en vLLM con poca VRAM.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset de SFT ni si se aplicaron fases de RLHF o DPO adicionales. Tampoco se especifican innovaciones arquitectonicas propias: el modelo hereda las caracteristicas del Phi-3.5-mini original y anade unicamente la especializacion funcional y la cuantizacion. La model card no documenta hiperparametros de entrenamiento ni la receta de cuantizacion (grupo, calibracion, etc.).

## Capacidades

- Traduccion de lenguaje natural a logica de primer orden (NL-to-FOL): es la capacidad principal y el motivo del ajuste fino.
- Generacion de texto conversacional: mantiene la naturaleza instruct del modelo base.
- Razonamiento logico y simbolico sobre enunciados en ingles.
- Formato de salida estructurado en FOL, apto para verificacion automatica y metricas semanticas (FOLBench).
- Soporte de tool calling y function calling: no documentado en la informacion disponible (el modelo base lo soporta, pero no se confirma en este ajuste).
- Modo thinking explicito: no disponible.
- Vision o audio: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Formalizacion automatica de requisitos: convertir especificaciones en lenguaje natural a formulas FOL para su verificacion formal en pipelines de ingenieria de software y sistemas criticos.
- Evaluacion de modelos de razonamiento: usar el modelo como generador de FOL de referencia dentro de suites como FOLBench, comparando respuestas abiertas con metricas semanticas basadas en grafos.
- Ensenanza de logica: generar traducciones NL-to-FOL como apoyo en cursos universitarios de logica, con salidas revisables por el docente.
- Agentes de razonamiento simbolico: integrar el modelo como modulo de traduccion en un agente que necesite pasar de lenguaje natural a un motor de inferencia logica (Prolog, Z3, etc.).
- Extraccion de conocimiento estructurado: transformar textos en ingles en predicados y cuantificadores utilizables en bases de conocimiento.
- Despliegue en entornos con poca VRAM: al estar cuantizado en 4 bits y empaquetado para vLLM, encaja en servidores modestos o GPUs de consumo para prototipos y demos.
- Preprocesamiento en pipelines de verificacion de contratos o politicas: traducir clausulas a FOL para detectar contradicciones de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia FOLBench como suite de evaluacion, pero no incluye cifras concretas de rendimiento del modelo en esa ni en otras pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con la cuantizacion AWQ INT4 (pesos de 2,3 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para margen comodo; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas.
- Opciones de despliegue: vLLM (soporte nativo de AWQ, opcion recomendada por el autor), transformers con el backend AWQ, y potencialmente TGI. llama.cpp y Ollama requeririan conversion a GGUF, no documentada en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gosuddin/Phi-3.5-mini-instruct-sft-nl2fol2_merged_AWQ_INT4 | 3,82 mil millones | no disponible | NL-to-FOL (SFT + AWQ 4-bit) | Apache 2.0 | Hugging Face |
| microsoft/Phi-3.5-mini-instruct | 3,82 mil millones | no disponible en la informacion | Instrucciones generales | MIT | Hugging Face |
| Modelos generalistas de ~3-4B (p. ej. Llama 3.2 3B Instruct) | ~3 mil millones | no disponible en la informacion | Instrucciones generales | licencia propia de Llama | Hugging Face |

La comparativa se limita a la familia de origen porque no se dispone de datos de rendimiento especificos de tareas NL-to-FOL para modelos alternativos en la informacion proporcionada. La ventaja principal de este ajuste frente al modelo base es la especializacion y el menor footprint; su desventaja es la perdida de generalidad y el sesgo al ingles.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste fino puede degradar capacidades generales del modelo base fuera de la tarea NL-to-FOL.
- Solo ingles: la model card declara unicamente el idioma ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir formulas FOL sintacticamente plausibles pero semanticamente incorrectas; se recomienda verificacion formal posterior.
- Cuantizacion AWQ 4-bit: introduce una perdida de precision respecto a los pesos originales; no se documenta la magnitud de esa perdida.
- Falta de documentacion: no se detallan datos de entrenamiento, hiperparametros ni evaluacion cuantitativa, lo que dificulta reproducir o auditar el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset FOLIO por si imponen restricciones adicionales.
- Adopcion muy baja (66 descargas, 2 likes): no hay evidencia de uso en produccion ni de validacion independiente.
- El paper y la suite FOLBench son del mismo autor; no se dispone de validacion externa de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gosuddin/Phi-3.5-mini-instruct-sft-nl2fol2_merged_AWQ_INT4
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Paper FOLBench (arXiv): https://arxiv.org/abs/2611.38479
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2611.38479
- Paquete PyPI: https://pypi.org/project/folbench/
- Codigo en GitHub: https://github.com/gosuddin/folbench
- Dataset FOLIO: https://huggingface.co/datasets/yale-nlp/FOLIO
