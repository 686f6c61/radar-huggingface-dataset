# iPwnds/lexeuropa-qwen3b-merged-v2

## Resumen

lexeuropa-qwen3b-merged-v2 es un ajuste fino del modelo Qwen2.5-3B-Instruct de Alibaba, desarrollado por el usuario iPwnds en el contexto del proyecto LexEuropa. Se trata de un modelo de 3.085.938.688 parametros (aproximadamente 3.086 millones) orientado a la investigacion juridica sobre derecho de la Union Europea, con enfasis en el RGPD y en sentencias del TJUE. El modelo no pretende razonar juridicamente de forma general, sino que ha sido entrenado para responder a partir de extractos de fuentes proporcionadas, emitiendo afirmaciones estructuradas en JSON con referencias a identificadores de fuente (S1..S8), y para rechazar la respuesta cuando las fuentes no cubren la pregunta.

La relevancia de este modelo reside en su enfoque en la disciplina de citacion y el formato de salida, dos problemas recurrentes en sistemas de generacion aumentada por recuperacion (RAG) aplicados al ambito legal. Al fusionar el adaptador LoRA (r=16, alpha=32, 2 epocas) en los pesos base, se obtiene un modelo autonomo desplegable en un endpoint de inferencia vLLM. La version v2 se entreno sobre un dataset reconstruido con una correccion en el divisor de afirmaciones, aunque el propio autor indica que no es mediblemente mejor que la v1, que sigue siendo la predeterminada del proyecto.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y una longitud de contexto heredada de Qwen2.5-3B-Instruct (no especificada en la informacion disponible). Su corpus de entrenamiento es reducido (506 ejemplos en ingles) y cubre unicamente tres documentos, por lo que debe considerarse un prototipo de investigacion y no una herramienta de asesoramiento juridico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors, admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2 con 3.085.938.688 parametros. Sobre esa base se entreno un adaptador LoRA con rango 16 y alpha 32 durante 2 epocas, que posteriormente se fusiono en los pesos del modelo base para producir un checkpoint autonomo. El entrenamiento se realizo con SFT (supervised fine-tuning) usando la libreria TRL, segun las etiquetas del repositorio.

El dataset de entrenamiento consta de 506 ejemplos (422 positivos y 84 de rechazo) construidos de forma determinista a partir de texto real del RGPD y de las sentencias del TJUE C-131/12 y C-136/17, en ingles, con una particion de validacion a nivel de provision. No se emplearon objetivos generados por modelos. La model card reconoce un defecto conocido en la version v1: algunas afirmaciones objetivo se dividian a mitad de frase en referencias cruzadas en linea (por ejemplo, "point (a) of Article 6(1)"); este defecto se corrigio en el constructor de dataset del repositorio y dio lugar a la version v2. No se menciona el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-3B-Instruct.
- Respuesta estructurada en JSON con afirmaciones que citan identificadores de fuente (S1..S8).
- Rechazo explicito cuando las fuentes proporcionadas no cubren la pregunta.
- Disciplina de formato y de citacion orientada a pipelines RAG.
- Integracion con vLLM Inference Endpoints (el autor indica que se sirve en uno).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion juridica asistida por RAG: el modelo recibe extractos del RGPD o de sentencias del TJUE y devuelve afirmaciones en JSON con referencias a las fuentes, lo que permite verificar cada respuesta contra el texto original.
- Verificacion de citas en borradores legales: dado un conjunto de provisiones recuperadas, el modelo puede estructurar las afirmaciones y senalar que fuente respalda cada una, reduciendo el riesgo de citas inventadas.
- Filtrado de preguntas fuera de alcance: gracias a su entrenamiento en rechazo (84 ejemplos negativos), puede declinar preguntas que las fuentes no cubren, lo que resulta util en asistentes juridicos que deben evitar respuestas sin respaldo.
- Evaluacion de pipelines RAG: el modelo sirve como componente de referencia para medir precision y recall de fuentes citadas en un sistema de recuperacion, tal como hizo el autor con su indice de 6.872 fragmentos.
- Prototipado de asistentes de cumplimiento normativo: para consultas acotadas sobre RGPD en ingles, puede generar respuestas estructuradas que un revisor humano valida antes de su uso.
- Docencia e investigacion sobre citation grounding: util como caso de estudio de ajuste fino con LoRA para ensenar disciplina de citacion en modelos pequenos.
- Generacion de borradores de respuestas a consultas internas: en entornos donde las fuentes estan previamente recuperadas, el modelo produce salidas JSON faciles de integrar en aplicaciones downstream.

## Benchmarks y rendimiento

La model card reporta una evaluacion con un juez Qwen2.5-7B-Instruct, sobre un indice de 6.872 fragmentos sin reranker, midiendo precision y recall de las fuentes citadas.

| Conjunto | Modelo | Precision | Recall |
|---|---|---|---|
| 42 preguntas plantilla (held-out) | Qwen2.5-7B stock | 0.92 | 0.98 |
| 42 preguntas plantilla (held-out) | v1 | 1.00 | 1.00 |
| 42 preguntas plantilla (held-out) | v3 | 0.95 | 0.95 |
| 25 preguntas en lenguaje natural (instrumentos no vistos) | Qwen2.5-7B stock | 0.63 | 0.84 |
| 25 preguntas en lenguaje natural (instrumentos no vistos) | v1 | 0.76 | 0.76 |
| 25 preguntas en lenguaje natural (instrumentos no vistos) | v3 | 0.56 | 0.56 |

El autor advierte que las preguntas del primer conjunto son plantillas, que n=25 es pequeno y que las diferencias de pocos puntos son ruido. Estos resultados miden disciplina de citacion, no razonamiento juridico. No se reportan benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5 a 4,5 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): alrededor de 2 a 3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en vLLM con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16, y en tarjetas con 4 a 6 GB si se cuantiza.
- Opciones de despliegue: vLLM (usado por el autor en un Inference Endpoint), TGI (etiqueta text-generation-inference), transformers, llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lexeuropa-qwen3b-merged-v2 | 3.086 M | no disponible | RAG juridico UE con citas | apache-2.0 | Hugging Face (20 descargas) |
| Qwen/Qwen2.5-3B-Instruct | 3.086 M | 32.768 tokens (segun documentacion publica de Qwen2.5) | Instruccion general | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7.616 M | 32.768 tokens (segun documentacion publica de Qwen2.5) | Instruccion general | apache-2.0 | Hugging Face |

La comparativa se limita a la familia Qwen2.5 porque la model card no menciona alternativas especificas de dominio juridico. Frente al modelo base, lexeuropa-qwen3b-merged-v2 mejora la precision de citacion en el conjunto de preguntas plantilla (1.00 frente a 0.92) y en preguntas en lenguaje natural sobre instrumentos no vistos (0.76 frente a 0.63), a costa de un alcance tematico mucho mas estrecho. No se dispone de datos para comparar con modelos juridicos especializados de otros autores.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido: solo tres documentos (RGPD, C-131/12 y C-136/17) y 506 ejemplos.
- Solo ingles; no se declaran capacidades en castellano ni en otras lenguas.
- Puede rechazar preguntas que requieran sintesis entre un estatuto y una sentencia, segun reconoce el autor.
- El propio autor califica el modelo como prototipo de investigacion y no como asesoramiento juridico.
- Riesgo de alucinacion: aunque el entrenamiento busca disciplina de citacion, el modelo puede generar afirmaciones con referencias incorrectas fuera del dominio entrenado.
- La version v2 no es mediblemente mejor que la v1, que sigue siendo la predeterminada del proyecto; la v3 resulto peor en el conjunto de preguntas en lenguaje natural.
- La evaluacion se basa en 42 preguntas plantilla y 25 preguntas naturales, con un juez automatico; los numeros absolutos son optimistas y las diferencias pequenas son ruido.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la exactitud juridica del contenido generado.
- Sesgos conocidos: no documentados en la informacion disponible.
- Longitud de contexto no especificada en la model card; debe verificarse contra la del modelo base antes de usarla en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iPwnds/lexeuropa-qwen3b-merged-v2
- Repositorio del proyecto LexEuropa: https://github.com/lumenworksco/-LexEuropa
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
