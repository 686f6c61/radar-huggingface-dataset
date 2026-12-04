# mradermacher/Llama-3.2-3B-Thinking-SFT-GGUF

## Resumen

Llama-3.2-3B-Thinking-SFT-GGUF es la distribucion en formato GGUF del modelo wesjos/Llama-3.2-3B-Thinking-SFT, un ajuste fino supervisado (SFT) sobre Llama 3.2 3B Instruct orientado a razonamiento explicito con cadenas de pensamiento. Lo publica mradermacher, un cuantizador independiente conocido por generar versiones GGUF de modelos de terceros para su ejecucion en llama.cpp, Ollama y otros motores de inferencia local. El modelo original fue entrenado por wesjos mediante un fine-tuning completo (full-finetune) usando Unsloth sobre el dataset saidutta69/qwen-glm-kimi-distillation-clean, una destilacion de trazas de razonamiento generadas por modelos de la familia Qwen, GLM y Kimi.

El modelo resuelve el problema de disponer de razonamiento tipo thinking en un tamano de 3.200 millones de parametros que cabe en GPU de consumo. La relevancia actual reside en que permite experimentar con decodificacion de cadenas de pensamiento y distillation de razonamiento en hardware modesto, sin depender de APIs externas. El contexto heredado de la familia Llama 3.2 es de 131.072 tokens, aunque la model card no lo confirma explicitamente para este ajuste.

Esta ficha documenta la version cuantizada; el modelo subyacente es el SFT de wesjos. No se han publicado resultados de benchmarks ni detalles de composicion del dataset en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino supervisado con etiquetas think |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 soporta hasta 131.072 tokens |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh (segun la model card del modelo base) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | GGUF (tambien existe el modelo original en safetensors en wesjos/Llama-3.2-3B-Thinking-SFT) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B: transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU. Sobre esta base, el autor original aplico un fine-tuning completo supervisado (full-finetune, no LoRA) usando la libreria Unsloth, que optimiza el entrenamiento mediante kernels fusionados y gestion de memoria. El objetivo del ajuste es que el modelo emita razonamiento explicito mediante etiquetas think antes de la respuesta final, siguiendo el paradigma de destilacion de cadenas de pensamiento.

El dataset de entrenamiento es saidutta69/qwen-glm-kimi-distillation-clean, una coleccion de trazas de razonamiento destiladas de modelos Qwen, GLM y Kimi. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO posteriores al SFT. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el interes del modelo esta en el formato de razonamiento y en su tamano reducido.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento explicito con cadenas de pensamiento mediante etiquetas think antes de la respuesta.
- Razonamiento matematico y logico de complejidad moderada, condicionado al tamano de 3B parametros.
- Generacion de codigo basica a intermedia, heredada del modelo base Llama 3.2.
- Capacidad de seguir instrucciones y mantener formato conversacional gracias al SFT.
- Soporte de tool calling: no confirmado en la model card; el modelo base Llama 3.2 3B lo soporta, pero el ajuste SFT puede haber alterado este comportamiento.
- Capacidades de agente y multi-step reasoning: parcialmente cubiertas por el modo thinking, sin garantias de fiabilidad en tareas largas.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Experimentacion con razonamiento destilado en local: el modelo permite reproducir pipelines de thinking con etiquetas think en una GPU de consumo, util para investigar como se comporta la destilacion de cadenas de pensamiento a escala 3B.
- Prototipado de asistentes conversacionales en ingles o chino: con cuantizacion Q4_K_M (2,1 GB) se puede desplegar en portatiles con GPU integrada o CPU, sirviendo para validar flujos antes de migrar a modelos mayores.
- Generacion de codigo en entornos con recursos limitados: integrable en editores o scripts CLI mediante llama.cpp u Ollama para autocompletado y explicaciones paso a paso, aceptando menor calidad que modelos de 7B o superiores.
- Educacion y tutoria automatizada: el modo thinking permite mostrar al usuario el razonamiento intermedio, util en plataformas de aprendizaje de matematicas o logica donde interesa el proceso y no solo la respuesta.
- Evaluacion comparativa de tecnicas de destilacion: investigadores pueden comparar este SFT frente a otros modelos destilados del mismo dataset para medir el impacto del formato de razonamiento en tareas de benchmark.
- Filtrado y clasificacion con justificacion: tareas donde se requiere que el modelo explique el criterio de clasificacion antes de emitir la etiqueta, aprovechando la separacion entre razonamiento y respuesta final.
- Despliegue en edge o dispositivos sin conexion: la version Q2_K (1,5 GB) o IQ4_XS (1,9 GB) permite ejecucion offline en dispositivos con poca memoria, adecuada para demos y herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye evaluaciones de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,2 GB con cuantizaciones Q2_K a Q4_K_M; 2,4-2,7 GB con Q5 y Q6_K; 3,5 GB con Q8_0; 6,5 GB con f16 (mas overhead de contexto).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3050, RTX 4060, RTX 3060, RTX 4090, A100 y H100 funcionan sin problema. En A100/H100 el modelo esta limitado por memoria y ancho de banda, no por compute.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con memoria unificada suficiente (8 GB o mas en el sistema).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui; vLLM y TGI no consumen GGUF de forma nativa, por lo que para esos motores habria que usar el modelo original en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion. Como referencia cualitativa, un 3B en Q4_K_M suele generar decenas de tokens por segundo en GPU de consumo, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-Thinking-SFT-GGUF (este) | 3,21B | no confirmado (base: 131.072) | GGUF | llama3.2 | SFT con thinking destilado de Qwen/GLM/Kimi |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 | safetensors, GGUF | llama3.2 | Modelo oficial de Meta, sin modo thinking |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 (128K en variantes) | safetensors, GGUF | Apache 2.0 | Alternativa con licencia permisiva y buen multilingue |
| Phi-3.5-mini-instruct | 3,82B | 131.072 | safetensors, GGUF | MIT | Buen rendimiento en razonamiento y codigo para su tamano |

No se dispone de datos de benchmarks para comparar numericamente el rendimiento de este ajuste frente a las alternativas; la comparacion es estructural.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de 3B, tiende a inventar hechos y a producir cadenas de razonamiento plausibles pero incorrectas; el modo thinking no garantiza correccion.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo hereda los sesgos de Llama 3.2 y del dataset de destilacion, con posible sobrerrepresentacion de estilos de razonamiento de los modelos Qwen, GLM y Kimi.
- Cobertura idiomatica: solo se declaran ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Contexto: aunque el modelo base soporta 131.072 tokens, la model card no confirma que el ajuste SFT preserve esa ventana; conviene validar el comportamiento en contextos largos antes de usarlo en produccion.
- Tool calling y agentes: no confirmados tras el SFT; el ajuste puede haber degradado el soporte nativo de Llama 3.2 para function calling.
- Licencia: Llama 3.2 Community License impone restricciones (por ejemplo, clausula de usuarios de mas de 700 millones de usuarios mensuales, requisitos de atribucion y politicas de uso aceptable); revisar antes de uso comercial.
- Trazabilidad: es una cuantizacion de terceros; para auditar el entrenamiento hay que remitirse al modelo original wesjos/Llama-3.2-3B-Thinking-SFT.
- Formato: los GGUF no son compatibles de forma nativa con vLLM o TGI; para esos motores hay que usar safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3.2-3B-Thinking-SFT-GGUF
- Modelo original: https://huggingface.co/wesjos/Llama-3.2-3B-Thinking-SFT
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Llama-3.2-3B-Thinking-SFT-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/saidutta69/qwen-glm-kimi-distillation-clean
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Llama-3.2-3B-Thinking-SFT-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
