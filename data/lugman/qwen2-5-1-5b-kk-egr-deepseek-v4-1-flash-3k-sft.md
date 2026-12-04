# lugman/Qwen2.5-1.5B-KK-EGR-DeepSeek-V4.1-Flash-3K-SFT

## Resumen

El modelo `lugman/Qwen2.5-1.5B-KK-EGR-DeepSeek-V4.1-Flash-3K-SFT` es un ajuste fino (SFT, supervised fine-tuning) del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario lugman y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de pequeno tamano, con 1.543.714.304 parametros (aproximadamente 1,5 mil millones), construido sobre la arquitectura Qwen2 de Alibaba.

El modelo parte del checkpoint instructivo de Qwen2.5-1.5B, un transformer decoder-only denso ampliamente utilizado por su eficiencia en entornos con recursos limitados. El ajuste fino se realizo empleando Unsloth, una libreria de entrenamiento optimizado que acelera el proceso y reduce el consumo de memoria, junto con la libreria TRL de Hugging Face, lo que sugiere un entrenamiento de tipo supervisado sobre un conjunto de datos de aproximadamente 3.000 muestras (segun se deduce del sufijo "3K-SFT" del nombre).

La relevancia de este modelo es limitada pero concreta: se trata de una publicacion de bajo perfil, sin descargas ni interacciones registradas en el momento de la ficha, orientada a un caso de uso especifico de ajuste fino. Su interes principal radica en servir como ejemplo de pipeline de fine-tuning ligero reproducible con Unsloth sobre un modelo base pequeno y de licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parametros totales | 1.543.714.304 (aprox. 1,5 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, aunque no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en safetensors en precision de entrenamiento |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base: un transformer decoder-only denso con atencion por causalidad, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Con aproximadamente 1,5 mil millones de parametros, se situa en la gama de modelos pequenos optimizados para inferencia en hardware modesto.

El entrenamiento consistio en un ajuste fino supervisado (SFT) sobre el checkpoint instructivo de Qwen2.5-1.5B. Segun la model card, el proceso se realizo con Unsloth, que aplica kernels optimizados y tecnicas de ahorro de memoria (como LoRA/QLoRA o entrenamiento acelerado), junto con la libreria TRL de Hugging Face. El sufijo del nombre ("3K-SFT") sugiere un conjunto de datos de aproximadamente 3.000 ejemplos, y "KK-EGR-DeepSeek-V4.1-Flash" apunta a un dataset derivado o destilado de un modelo DeepSeek, aunque no se aporta documentacion adicional sobre la composicion del dataset, el numero de tokens de entrenamiento, ni si se aplicaron fases de RLHF o DPO. No se han publicado detalles sobre hiperparametros, epocas o estrategia de enmascaramiento de perdida.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo instructivo base Qwen2.5-1.5B.
- Razonamiento basico y respuesta a instrucciones, condicionado por el ajuste fino SFT.
- Generacion de codigo y resolucion de problemas matematicos sencillos, dentro de las capacidades del modelo base de 1,5 B.
- Soporte de conversaciones multi-turno mediante plantilla de chat de Qwen2.
- Compatibilidad con text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), lo que facilita su despliegue como endpoint.
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) de forma especifica para este ajuste.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo puede desplegarse como endpoint compatible con TGI para validar flujos de chat multi-turno con un coste de inferencia muy bajo, gracias a sus 1,5 B de parametros.
- Generacion de texto en entornos con GPU de consumo: al ser un modelo pequeno, cabe en tarjetas de gama media y permite iterar rapidamente en local con transformers o llama.cpp.
- Base para nuevos ajustes finos: sirve como punto de partida para experimentos de SFT con Unsloth sobre dominios especificos, dado su bajo coste de entrenamiento y su licencia Apache 2.0.
- Tareas de clasificacion o extraccion de informacion mediante prompting: el modelo puede reformularse para tareas de etiquetado o resumen de textos cortos en ingles.
- Educacion e investigacion: util como ejemplo reproducible de pipeline de fine-tuning con Unsloth y TRL para quienes estudian tecnicas de entrenamiento eficiente.
- Generacion de codigo asistida en entornos de desarrollo integrado con recursos limitados: puede emplearse para autocompletado o explicacion de fragmentos de codigo en ingles, aunque con menor fiabilidad que modelos mayores.
- Filtrado o preprocesado en pipelines de datos: por su tamano, puede ejecutarse en lote para tareas de normalizacion o generacion de datos sinteticos a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 4-5 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): aproximadamente 1 GB para pesos, lo que permite ejecucion en GPU de consumo con 4 GB o incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16 (RTX 3060, RTX 4060, T4); para cuantizacion 4 bits basta con GTX 1650 o superior; tambien puede ejecutarse en CPU con llama.cpp.
- Cabe en GPU de consumo: si, practicamente en cualquier tarjeta moderna con 4-8 GB de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp, Ollama (previa conversion a GGUF), vLLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-EGR-DeepSeek-V4.1-Flash-3K-SFT | 1,54 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Ajuste fino SFT especifico, sin benchmarks publicados |
| Qwen2.5-1.5B-Instruct (unsloth) | 1,54 B | 32.768 tokens (segun modelo base) | Apache 2.0 | Hugging Face, ampliamente utilizado | Modelo base instructivo, con evaluaciones publicadas por Alibaba |
| Llama 3.2 1B Instruct | 1,24 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente utilizado | Modelo comparable en tamano, con licencia mas restrictiva |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa ligera de Hugging Face para tareas similares |

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Qwen2.5-1.5B-Instruct, puede heredar sesgos presentes en los datos de entrenamiento originales y en el dataset de ajuste fino, que no esta documentado.
- Riesgo de alucinacion: elevado en un modelo de 1,5 B, especialmente en tareas de conocimiento factual o razonamiento complejo; no debe usarse como fuente de verdad sin verificacion.
- Limitaciones de contexto e idioma: la model card solo declara ingles; el contexto maximo no esta confirmado para este ajuste y podria diferir del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no documenta la procedencia del dataset de ajuste fino ni posibles restricciones derivadas de este.
- Caveats para produccion: no hay benchmarks publicados, ni evaluaciones de seguridad, ni documentacion sobre el dataset; el modelo tiene 0 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad. No se recomienda su uso en produccion sin una evaluacion previa exhaustiva.
- El nombre del modelo sugiere una relacion con DeepSeek que no esta documentada en la model card; no debe asumirse ninguna capacidad derivada de dicha mencion.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-DeepSeek-V4.1-Flash-3K-SFT
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
