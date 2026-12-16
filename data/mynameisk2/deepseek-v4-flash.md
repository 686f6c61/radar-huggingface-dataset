# mynameisk2/DeepSeek-V4-Flash

## Resumen

DeepSeek-V4-Flash es la variante compacta de la serie DeepSeek-V4, una familia de modelos de lenguaje de tipo Mixture-of-Experts (MoE) desarrollada por DeepSeek AI. Con 284.000 millones de parametros totales y 13.000 millones activos por token, ofrece una ventana de contexto de un millon de tokens, lo que la situa en la categoria de modelos de contexto ultralargo.

La ficha de Hugging Face `mynameisk2/DeepSeek-V4-Flash` es un espejo o redistribucion no oficial del modelo publicado por DeepSeek AI (el repositorio original es `deepseek-ai/DeepSeek-V4-Flash`). El modelo emplea una arquitectura hibrida de atencion que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA), junto con Manifold-Constrained Hyper-Connections (mHC) y el optimizador Muon durante el entrenamiento.

Su relevancia radica en que, segun la documentacion del autor, reduce drasticamente el coste de inferencia en contextos de un millon de tokens: el modelo Pro de la misma familia requiere solo el 27% de FLOPs por token y el 10% de cache KV en comparacion con DeepSeek-V3.2. La variante Flash, con solo 13.000 millones de parametros activos, esta disenada para despliegues con restricciones de computo manteniendo capacidades de razonamiento cercanas a la version Pro cuando se le concede un presupuesto de pensamiento amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida CSA + HCA y mHC |
| Parametros totales | 284.000 millones (284B) |
| Parametros activos | 13.000 millones (13B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | FP4 + FP8 mixto (expertos MoE en FP4, resto en FP8); etiquetas de 8-bit y fp8 en el repositorio |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DeepSeek-V4-Flash es un transformer de tipo Mixture-of-Experts con dos innovaciones arquitectonicas principales. La primera es un mecanismo de atencion hibrido que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA), disenado para mejorar la eficiencia en contextos largos. La segunda son las Manifold-Constrained Hyper-Connections (mHC), que refuerzan las conexiones residuales convencionales para mejorar la estabilidad de la propagacion de senales entre capas sin sacrificar expresividad.

El preentrenamiento se realizo sobre mas de 32 billones (32T) de tokens diversos y de alta calidad. El postentrenamiento sigue un paradigma en dos etapas: primero se cultivan expertos independientes por dominio mediante SFT y RL con GRPO, y despues se consolida un modelo unificado mediante destilacion on-policy, integrando las distintas capacidades en un unico modelo. Durante el entrenamiento se empleo el optimizador Muon para acelerar la convergencia y mejorar la estabilidad.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta un millon de tokens.
- Razonamiento avanzado, con un modo de maximo esfuerzo de razonamiento denominado Flash-Max que, segun el autor, alcanza un rendimiento de razonamiento comparable a la version Pro con un presupuesto de pensamiento mayor.
- Generacion de codigo y tareas de programacion, con resultados destacados en benchmarks de codigo segun la documentacion.
- Tareas agenticas y razonamiento multi-paso, aunque el autor senala que la version Flash queda ligeramente por detras de la Pro en los flujos agenticos mas complejos.
- Conocimiento general y tareas academicas multidisciplinares (MMLU, MMLU-Pro, AGIEval, C-Eval, CMMLU).
- Capacidades multilingues: no se detallan los idiomas soportados en la informacion disponible.
- Soporte de tool calling / function calling: no se menciona explicitamente en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios de codigo completos: gracias a su ventana de un millon de tokens, el modelo puede ingerir bases de codigo extensas en una sola pasada para responder preguntas sobre arquitectura, detectar dependencias o generar documentacion tecnica.
- Procesamiento de documentos legales o contractuales de gran extension: permite resumir, comparar y extraer clausulas de expedientes que superan ampliamente el contexto de modelos convencionales, sin necesidad de fragmentacion agresiva.
- Asistentes de investigacion sobre literatura cientifica: con capacidad para cargar decenas de articulos en el contexto y realizar sintesis cruzadas, gracias a la eficiencia de su atencion hibrida CSA/HCA en contextos largos.
- Generacion de codigo en pipelines de desarrollo: el modelo puede integrarse en flujos de revision de codigo o generacion de tests, aprovechando su rendimiento en benchmarks de programacion y su tamano activo reducido (13B) para mantener costes de inferencia contenidos.
- Analisis de registros (logs) y trazas de sistemas distribuidos: la ventana de 1M tokens permite cargar historicos extensos de eventos para diagnostico de incidentes y deteccion de patrones anomalos.
- Chat conversacional de contexto largo: atencion al cliente o asistencia tecnica con historiales de conversacion muy extensos, donde el modelo mantiene coherencia sin perder informacion previa.
- Razonamiento con presupuesto de pensamiento ampliado (modo Flash-Max): tareas de matematicas o logica complejas donde se sacrifica latencia a cambio de mayor precision.

## Benchmarks y rendimiento

Los resultados publicados corresponden a los modelos base (no a las versiones con postentrenamiento). Se comparan con DeepSeek-V3.2-Base y DeepSeek-V4-Pro-Base:

| Benchmark (metrica) | Shots | DeepSeek-V3.2-Base | DeepSeek-V4-Flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---|---|---|
| Parametros activos | - | 37B | 13B | 49B |
| Parametros totales | - | 671B | 284B | 1.6T |
| AGIEval (EM) | 0-shot | 80.1 | 82.6 | 83.1 |
| MMLU (EM) | 5-shot | 87.8 | 88.7 | 90.1 |
| MMLU-Redux (EM) | 5-shot | 87.5 | 89.4 | 90.8 |
| MMLU-Pro (EM) | 5-shot | 65.5 | 68.3 | 73.5 |
| MMMLU (EM) | 5-shot | 87.9 | 88.8 | 90.3 |
| C-Eval (EM) | 5-shot | 90.4 | 92.1 | 93.1 |
| CMMLU (EM) | 5-shot | 88.9 | 90.4 | 90.8 |

No se han publicado en la informacion disponible resultados de benchmarks de codigo, matematicas o tareas agenticas para la version Flash, aunque el autor menciona que la serie alcanza rendimiento de primer nivel en benchmarks de codigo y que Flash-Max se acerca a Pro en razonamiento.

## Requisitos de hardware

- El repositorio tiene un tamano de 159,6 GB, coherente con pesos en precision mixta FP4/FP8 para 284B parametros totales. La VRAM necesaria para inferencia completa en precision nativa rondaria ese orden de magnitud.
- No es viable en GPUs de consumo individuales (RTX 4090, 24 GB) en su configuracion completa; requeriria despliegue multi-GPU o cuantizacion adicional agresiva.
- Para despliegue en produccion se recomendarian nodos con multiples aceleradores de clase数据中心, como H100 o A100 de 80 GB, en configuracion multi-GPU.
- Dado que solo 13B parametros estan activos por token, el coste computacional por token es reducido en comparacion con modelos densos de tamano equivalente, lo que favorece el throughput.
- Opciones de despliegue: al estar en formato transformers/safetensors, es compatible con frameworks como vLLM o TGI; no se menciona disponibilidad de GGUF ni soporte en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash | 284B | 13B | 1M | MIT | Hugging Face / ModelScope |
| DeepSeek-V4-Pro | 1.6T | 49B | 1M | MIT | Hugging Face / ModelScope |
| DeepSeek-V3.2 | 671B | 37B | No disponible | No disponible | No disponible |

La comparativa con modelos de otras familias (Llama, Qwen, Mistral) no esta disponible en la informacion proporcionada. Dentro de la propia familia, Flash ofrece un equilibrio entre coste y capacidad: menos de la mitad de parametros activos que V3.2 y un octavo que Pro, con rendimiento en conocimiento general (MMLU 88.7) superior a V3.2 (87.8) y cercano a Pro (90.1).

## Limitaciones y advertencias

- El autor indica que la version Flash queda ligeramente por detras de Pro en tareas de conocimiento puro y en los flujos agenticos mas complejos.
- La ficha de Hugging Face corresponde a un usuario no oficial (`mynameisk2`), con 0 descargas y 0 likes; no debe considerarse la fuente canonica del modelo, que es el repositorio `deepseek-ai/DeepSeek-V4-Flash`.
- El recuento de parametros no esta verificado por la plataforma y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se detallan los idiomas soportados, por lo que el rendimiento fuera de ingles y chino (los benchmarks C-Eval y CMMLU sugieren buen rendimiento en chino) es incierto.
- No se menciona explicitamente soporte de tool calling ni de vision, por lo que no debe asumirse su disponibilidad sin verificacion.
- La licencia MIT permite uso comercial, pero al tratarse de una redistribucion no oficial conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- Riesgo de alucinacion y sesgos: no se proporciona informacion especifica sobre evaluaciones de seguridad, sesgos o tasas de alucinacion.
- El modelo esta en version preview segun la documentacion, lo que implica que puede haber cambios en versiones posteriores.

## Enlaces

- Repositorio de Hugging Face (espejo no oficial): https://huggingface.co/mynameisk2/DeepSeek-V4-Flash
- Repositorio oficial de DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Repositorio oficial de DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Repositorio oficial de DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
- ModelScope (DeepSeek-V4-Flash): https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash
- Informe tecnico (arXiv): https://arxiv.org/abs/2606.19348
- Web oficial de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter/X de DeepSeek: https://twitter.com/deepseek_ai
