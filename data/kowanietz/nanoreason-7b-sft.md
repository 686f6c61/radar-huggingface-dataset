# kowanietz/NanoReason-7B-SFT

## Resumen

NanoReason-7B-SFT es un checkpoint de investigación publicado por el desarrollador independiente kowanietz, construido mediante ajuste supervisado (SFT) sobre el modelo base OLMo 3 7B de Ai2. Forma parte de una serie de post-entrenamiento orientada al razonamiento que encadena cuatro etapas: OLMo 3 7B, SFT, SFT-Refined y Think. Este checkpoint corresponde únicamente a la primera etapa de SFT y no debe confundirse con las versiones posteriores, que obtienen resultados notablemente superiores en los benchmarks publicados.

El modelo resuelve el problema de dotar a un transformer denso de 7.298 millones de parámetros de trazas de razonamiento de tipo think, partiendo de un modelo base entrenado por Ai2. El ajuste se realizó sobre el dataset Dolci-Think-SFT-7B, con una ventana de secuencia de 16.384 tokens durante el entrenamiento y evaluado con 32.768 tokens de contexto. Requiere `transformers>=5.19.0` y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial y su reproducción.

Su relevancia actual radica en ser un ejemplo reproducible y de bajo coste (unas 92 GPU-horas en 4× A100 40 GB) de cómo el SFT sobre trazas de razonamiento mejora sustancialmente tareas matemáticas y de instrucciones respecto al modelo base, sirviendo como referencia para investigadores que quieran replicar o extender el pipeline NanoReason.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia OLMo 3) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en evaluacion; 16.384 tokens en entrenamiento (empaquetado) |
| Tipos de cuantizacion | No disponible (el autor solo menciona BF16 para evaluacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia OLMo 3, con 7.298 millones de parametros heredados del modelo base allenai/Olmo-3-1025-7B. El tokenizador y la plantilla de chat provienen de OLMo 3 Think-SFT, lo que condiciona el formato de las conversaciones y las etiquetas think empleadas durante el ajuste. La innovacion tecnica del checkpoint no reside en la arquitectura, sino en el proceso de post-entrenamiento: SFT sobre trazas de razonamiento para inducir comportamiento de cadena de pensamiento.

El entrenamiento se realizo sobre el dataset Dolci-Think-SFT-7B, con un pool de muestreo de 100.000 ejemplos, durante 6.000 pasos de optimizador con una tasa de aprendizaje de 1.5e-5 y secuencias empaquetadas de 16.384 tokens. Se emplearon 4× NVIDIA A100 de 40 GB en un unico nodo, con un coste aproximado de 92 GPU-horas. El autor indica que una auditoria del pool de origen encontro cero coincidencias exactas normalizadas con prompts de benchmark en los 100.000 ejemplos (104.528 turnos de usuario), aunque advierte que las comprobaciones de coincidencia exacta no descartan parafrasis ni solapamiento con el preentrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat compatible con `transformers`.
- Razonamiento de tipo think: el modelo produce trazas de pensamiento antes de la respuesta final, aunque en esta etapa a menudo agota el presupuesto de tokens antes de concluir.
- Razonamiento matematico: mejoras sustanciales en MATH-500 (88,40 %) y AIME 2024 (30,21 %) respecto al base.
- Razonamiento cientifico de nivel graduado: GPQA Main alcanza 32,37 %.
- Seguimiento de instrucciones: IFEval llega a 63,77 % frente al 34,57 % del base.
- Razonamiento multi-paso general: BBH micro exact match de 60,34 %.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas de forma explicita; el comportamiento think sugiere razonamiento multi-paso, pero sin soporte declarado de agentes.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: modo think mediante etiquetas think; sin vision ni audio.

## Casos de uso

- Investigacion en post-entrenamiento: sirve como punto de partida reproducible para estudiar el efecto del SFT sobre trazas de razonamiento, comparando directamente con el base OLMo 3 7B y con las etapas Refined y Think del mismo autor.
- Generacion de soluciones matematicas paso a paso: adecuado para entornos educativos o de evaluacion donde se quiera mostrar el desarrollo del razonamiento, gracias a su mejora de 63,00 % a 88,40 % en MATH-500.
- Evaluacion comparativa de pipelines de razonamiento: util como baseline intermedio en estudios que midan la contribucion de cada etapa (SFT, refinamiento, RL) al rendimiento final.
- Generacion de texto en ingles con instrucciones: con un IFEval de 63,77 %, puede emplearse en tareas de seguimiento de instrucciones moderadamente complejas donde no se requiera el maximo rendimiento.
- Reproduccion de experimentos a bajo coste: con 92 GPU-horas en 4× A100 40 GB, es viable replicar el entrenamiento en infraestructura academica o de un solo nodo.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, puede servir como base para ajustes adicionales orientados a dominios concretos en ingles.
- Analisis de fallos de razonamiento: su tendencia documentada a agotar el presupuesto de tokens antes de responder lo convierte en un caso de estudio util para investigar control de longitud en generaciones think.

## Benchmarks y rendimiento

Resultados publicados por el autor (porcentajes), evaluados con OLMES/vLLM en BF16 y contexto de 32.768 tokens:

| Benchmark | Base | SFT (este modelo) | Refined | Think |
|---|---:|---:|---:|---:|
| GPQA Main | 28,79 | 32,37 | 42,63 | 41,74 |
| MATH-500 | 63,00 | 88,40 | 91,00 | 91,00 |
| AIME 2024 | 12,08 | 30,21 | 45,83 | 45,31 |
| AIME 2025 | 14,17 | 26,35 | 33,33 | 33,33 |
| BBH | no disponible | 60,34 | 67,61 | 69,19 |
| IFEval | 34,57 | 63,77 | 72,64 | 72,64 |

Criterios de evaluacion segun el autor: GPQA Main con exact match (448 preguntas), MATH-500 con flexible exact match, AIME con media pass@1 (30 problemas por ano, 32 muestras cada uno), BBH con micro exact match e IFEval con prompt-level loose accuracy. El BBH del modelo base no fue completado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 14,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40 GB u 80 GB, H100, o GPUs consumer de 24 GB o mas (RTX 3090, RTX 4090) para BF16 con contexto reducido.
- Cabe en GPU consumer: si, en modelos con 24 GB o mas en BF16; con cuantizacion a 8 o 4 bits cabria en GPUs de 16 GB o menos, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: `transformers` (requiere `transformers>=5.19.0`, `torch` y `accelerate`), vLLM (usado por el autor para evaluacion con OLMES). No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AIME 2024 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| NanoReason-7B-SFT | 7,30 B | 32.768 (eval) | 88,40 | 30,21 | Apache 2.0 | Hugging Face |
| OLMo 3 7B (base) | 7,30 B | no disponible | 63,00 | 12,08 | Apache 2.0 (segun Ai2) | Hugging Face |
| NanoReason-7B-Refined | 7,30 B (presumible) | no disponible | 91,00 | 45,83 | Apache 2.0 | Hugging Face |
| NanoReason-7B-Think | 7,30 B (presumible) | no disponible | 91,00 | 45,31 | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia NanoReason y al modelo base, ya que la informacion proporcionada no incluye datos de otros modelos de razonamiento de tamano similar. Las etapas Refined y Think superan claramente a este SFT en GPQA, AIME y BBH, por lo que este checkpoint debe considerarse un baseline intermedio y no el estado final del pipeline.

## Limitaciones y advertencias

- Generaciones largas: el autor advierte que a menudo se agota el presupuesto de tokens antes de producir la respuesta final; este comportamiento se reduce en etapas posteriores.
- Solo ingles: el modelo no declara soporte multilingue.
- Rendimiento inferior a las etapas posteriores de la misma serie en GPQA, AIME, BBH e IFEval.
- Riesgo de alucinacion: no se documentan evaluaciones especificas de veracidad ni de tasas de alucinacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de OLMo 3 y Dolci-Think-SFT-7B, hereda los sesgos de esos datos.
- Contaminacion de benchmarks: la auditoria solo verifica coincidencias exactas normalizadas y no descarta parafrasis ni solapamiento con el preentrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso NOTICE y la atribucion a Ai2 por los pesos preentrenados.
- El autor no esta afiliado a Ai2; es un checkpoint de investigacion sin garantias de soporte ni mantenimiento.
- No se publican pesos cuantizados ni integraciones con runtimes de inferencia ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/NanoReason-7B-SFT
- Modelo base OLMo 3 7B: https://huggingface.co/allenai/Olmo-3-1025-7B
- Tokenizador y plantilla de chat (OLMo 3 Think-SFT): https://huggingface.co/allenai/Olmo-3-7B-Think-SFT
- Dataset Dolci-Think-SFT-7B: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Etapa SFT-Refined: https://huggingface.co/kowanietz/NanoReason-7B-SFT-Refined
- Etapa Think: https://huggingface.co/kowanietz/NanoReason-7B-Think
- Repositorio NanoReason (codigo, configuraciones y resultados): https://github.com/kowanietz/nanoreason
- Configuracion de entrenamiento SFT: https://github.com/kowanietz/nanoreason/blob/main/configs/sft/packed-6k.yaml
- Resultados y ajustes de evaluacion: https://github.com/kowanietz/nanoreason/tree/main/results
- Licencia: https://huggingface.co/kowanietz/NanoReason-7B-SFT/blob/main/LICENSE
- NOTICE: https://huggingface.co/kowanietz/NanoReason-7B-SFT/blob/main/NOTICE
- John von Neumann Institute for Computing (NIC): https://www.john-von-neumann-institut.de/
- Jülich Supercomputing Centre (JSC): https://www.fz-juelich.de/en/jsc
