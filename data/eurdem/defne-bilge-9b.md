# Eurdem/Defne-Bilge-9B

## Resumen

Defne-Bilge-9B es un modelo de lenguaje de 9.000 millones de parametros orientado al turco, desarrollado por Ünal AI mediante ajuste fino sobre Bilge-9B-Base, el modelo base de TÜBİTAK BİLGEM. Se distribuye bajo la licencia Bilge Community 1.0 y no es una version oficial de BİLGEM. El modelo esta pensado como asistente conversacional en turco con soporte de llamada a herramientas (tool calling) y razonamiento hibrido opcional.

La arquitectura subyacente es de tipo Qwen3, segun las etiquetas del repositorio, con pesos en formato safetensors y compatibilidad con transformers y text-generation-inference. El entrenamiento se realizo en tres fases encadenadas (SFT, destilacion y DPO) mediante QLoRA fusionado a pesos completos en cada etapa, con un total de aproximadamente 49 millones de tokens de SFT y unas 11.500 parejas de preferencia para DPO.

Su relevancia radica en que cubre un nicho poco atendido: asistentes de codigo abierto de calidad para turco con soporte nativo de function calling y modo de razonamiento, con mejoras medibles frente al modelo base en TurkishMMLU (0,439 frente a 0,331) y MATH-500 (0,493 en modo sin razonamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tags del repositorio) |
| Parametros totales | 9B (denominacion del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de vLLM usa `--max-model-len 8192`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (repositorio separado); pesos originales en bfloat16 |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License) |
| Formato de pesos | safetensors (repo principal); GGUF en Eurdem/Defne-Bilge-9B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-Base, un transformer de 9B parametros de la familia Qwen3 segun los tags del repositorio. El ajuste fino se realizo con QLoRA en tres etapas secuenciales, fusionando cada etapa a pesos completos antes de iniciar la siguiente:

1. SFT con aproximadamente 49 millones de tokens que cubren conversacion en turco, llamada a herramientas, trazas de agente y codigo, y matematicas con razonamiento.
2. Una etapa intermedia de destilacion (CSD, sin detalle adicional en la model card).
3. DPO con aproximadamente 11.500 parejas de preferencia.

Una innovacion destacable es el modo de razonamiento hibrido: con `enable_thinking=True` o anadiendo la etiqueta think al final del mensaje, el modelo razona en ingles antes de responder en turco; por defecto opera sin razonamiento. El modelo esta preparado para servir con vLLM usando el parser de razonamiento `qwen3` y el parser de tool calls `hermes`.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco, con comprension y respuesta tambien en ingles.
- Seguimiento de instrucciones en turco.
- Llamada a herramientas y funciones con esquemas `tools` compatibles con OpenAI: llamadas simples, secuenciales y paralelas. Aunque los esquemas esten en ingles, responde al usuario en turco.
- Tareas cortas de agente y programacion: lectura de resultados de herramientas y progreso paso a paso.
- Razonamiento matematico, con modo de pensamiento opcional que razona en ingles y responde en turco.
- Modo de pensamiento hibrido activable por parametro o por etiqueta think en el mensaje.
- Capacidad multilingue limitada a turco e ingles.

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno en turco con respuestas naturales; su ventana de contexto (al menos 8192 tokens en la configuracion recomendada) permite mantener el historial de la conversacion y el contexto del cliente.
- Asistentes con integracion de APIs: gracias al tool calling compatible con OpenAI (llamadas simples, secuenciales y paralelas), puede conectarse a funciones de consulta de pedidos, reservas o bases de datos, respondiendo en turco aunque los esquemas esten en ingles.
- Automatizacion de agentes cortos: tareas de varios pasos donde el modelo lee resultados de herramientas y decide la siguiente accion, adecuado para flujos acotados de automatizacion interna.
- Soporte a programadores turcos: asistencia en codigo y explicaciones en turco, aprovechando que entiende instrucciones y codigo en ingles pero responde en turco.
- Tutoria y resolucion de problemas matematicos: con el modo de pensamiento activado, puede resolver problemas de nivel escolar y universitario razonando antes de responder; util en plataformas educativas en turco.
- Clasificacion y extraccion de informacion en turco: generacion de respuestas estructuradas y extraccion de campos a partir de texto turco en pipelines de procesamiento documental.
- Despliegue en local o en el borde: las versiones GGUF (Q4_K_M, Q5_K_M, etc.) permiten ejecutar el modelo con llama.cpp, Ollama o LM Studio en equipos con GPU de consumo, para prototipos y aplicaciones con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Test | Bilge-9B-Base | Kıvılcım-Bilge-9B-Instruct-TR | Defne-Bilge-9B |
|---|---|---|---|
| MMLU-Pro (700 preguntas, 14 areas x 50, 5-shot) | 0,253 | 0,290 | 0,277 |
| TurkishMMLU (900 preguntas, 0-shot) | 0,331 | 0,369 | 0,439 |
| MATH-500 (201 preguntas, sin razonamiento) | No disponible | 0,378 | 0,493 |

Notas del autor: la diferencia en MMLU-Pro entre Kıvılcım (0,290) y Defne (0,277) queda dentro del error estandar (±0,017). Los resultados de TurkishMMLU y MMLU-Pro se obtuvieron con lm-evaluation-harness; MATH-500 con math-verify.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 9B, en bfloat16 los pesos ocupan aproximadamente 18 GB (el repositorio pesa 18,1 GB); con cuantizacion GGUF Q4_K_M se reduce a un rango de 5-6 GB, y Q8_0 a unos 9-10 GB. Estas cifras son estimaciones basadas en el tamano del repositorio, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la documentacion. Para bfloat16 se necesita una GPU con al menos 24 GB de VRAM (por ejemplo, A10G, L4 de 24 GB o RTX 3090/4090); para cuantizaciones Q4/Q5 cabe en GPU de consumo de 8-12 GB.
- Cabe en GPU de consumo: si, mediante las versiones GGUF (Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0) publicadas en Eurdem/Defne-Bilge-9B-GGUF.
- Opciones de despliegue: vLLM (con `--reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser hermes`), transformers, text-generation-inference (tag `text-generation-inference`), llama.cpp, Ollama y LM Studio mediante GGUF.
- Latencia y throughput: no disponibles.
- Muestreo recomendado: temperature 0,6 y top_p 0,9 (top_p 0,95 para matematicas con razonamiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TurkishMMLU | MATH-500 (sin razonamiento) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Defne-Bilge-9B | 9B | No disponible | 0,439 | 0,493 | bilge-community-1.0 | Hugging Face (safetensors y GGUF) |
| Bilge-9B-Base | 9B | No disponible | 0,331 | No disponible | bilge-community-1.0 | Hugging Face |
| Kıvılcım-Bilge-9B-Instruct-TR | 9B | No disponible | 0,369 | 0,378 | No disponible | Hugging Face |

Los tres modelos comparten la base Bilge-9B-Base de TÜBİTAK BİLGEM. Defne-Bilge-9B supera a ambos en TurkishMMLU y MATH-500, mientras que Kıvılcım obtiene una ligera ventaja en MMLU-Pro dentro del margen de error. No se dispone de datos de contexto ni de otros benchmarks comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Deriva de idioma en tareas de agente y codigo: en tareas agente largas, especialmente cuando las definiciones de herramientas y el codigo estan en ingles, puede responder en ingles a un usuario que pregunta en turco.
- Truncamiento en matematicas largas: en modo de pensamiento, los problemas matematicos dificiles pueden superar el limite de 7K tokens de pensamiento y cortarse a mitad; ampliar el contexto ayuda.
- Escala de 9B: las preguntas de conocimiento factual pueden ser incorrectas o inventadas; el autor recomienda verificar en decisiones importantes.
- Seguridad en tool calling: el modelo no asume que las herramientas proporcionadas sean seguras; no conectar herramientas con efectos en el mundo real sin un paso de aprobacion.
- Licencia: bilge-community-1.0 (TÜBİTAK Bilge Community License); es necesario revisar el texto completo de la licencia antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- Idiomas: soporte limitado a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- Resultados de benchmarks autoconsignados y no verificados de forma independiente.
- No es una version oficial de TÜBİTAK BİLGEM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eurdem/Defne-Bilge-9B
- Versiones GGUF: https://huggingface.co/Eurdem/Defne-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Modelo comparable: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset TurkishMMLU: https://huggingface.co/datasets/AYueksel/TurkishMMLU
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
