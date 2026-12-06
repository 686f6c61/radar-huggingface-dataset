# krishnasarone/loot-drop-qwen2.5-3b-analyst-lora

## Resumen

Loot Drop Qwen2.5-3B Startup Post-Mortem Analyst (v2) es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario krishnasarone. El modelo se entrena mediante QLoRA sobre un conjunto de 186 casos de estudio de startups fallidas (loot_drop.jsonl) y esta especializado en el diagnostico de causas estructurales de fracaso empresarial: economias unitarias defectuosas, saturacion de mercado y cuellos de botella operativos, proponiendo estrategias concretas de pivotaje o reconstruccion.

Se trata de un modelo pequeno (3.000 millones de parametros) derivado de la familia Qwen2.5, con arquitectura transformer densa y una ventana de contexto heredada del modelo base. Su relevancia radica en ser un ejemplo de especializacion vertical mediante QLoRA de bajo coste sobre un corpus muy reducido y de dominio concreto, lo que lo hace adecuado para tareas de analisis empresarial estructurado mas que para uso generalista.

El repositorio ocupa 0,1 GB, lo que sugiere que contiene unicamente los adaptadores LoRA o los pesos fusionados en un formato compacto, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.000 millones (aproximado, segun modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4 bits (QLoRA); pesos fusionados en torch.float16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer denso de tipo decoder-only. Sobre el se aplica un ajuste fino supervisado mediante QLoRA en 4 bits, con rango r=16, lora_alpha=32 y lora_dropout=0.05, aplicado a todos los modulos de proyeccion lineal (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). Los pesos resultantes se fusionan en torch.float16.

El conjunto de entrenamiento es loot_drop.jsonl, compuesto por 186 pares de instruccion en formato ChatML, depurados de ruido y metadatos de interfaz. Se emplean prompts mixtos de tipo pitch corto y vision general completa, durante 3 epocas con max_length=1024. Se preserva el token de relleno nativo de Qwen (<|endoftext|>) de forma distinta al token de fin de turno (<|im_end|>). No se documenta el uso de RLHF ni DPO; el entrenamiento es exclusivamente SFT.

## Capacidades

- Generacion de texto especializada en analisis de fallos de startups y diagnostico empresarial.
- Identificacion de causas estructurales de fracaso: economias unitarias, saturacion de mercado, cuellos de botella operativos.
- Propuesta de estrategias de pivotaje o reconstruccion con stacks tecnologicos sugeridos y planes de ejecucion por fases.
- Analisis de modelos de negocio a partir de descripciones textuales (por ejemplo, rondas de financiacion, ticket medio, modelo de reparto).
- Formato de conversacion ChatML compatible con el tokenizador de Qwen.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis post-mortem de startups: dado un caso de negocio fallido, el modelo genera un diagnostico estructurado de las causas de fracaso y una propuesta de reconstruccion sostenible, aprovechando su entrenamiento especifico sobre 186 casos reales.
- Consultoria para aceleradoras e incubadoras: permite generar informes preliminares de evaluacion de riesgos estructurales de proyectos presentados por emprendedores, como apoyo a la revision manual.
- Educacion en emprendimiento: sirve como herramienta docente para analizar casos historicos de fracaso y extraer lecciones sobre economias unitarias y escalabilidad.
- Generacion de contenido editorial: produccion de articulos o newsletters sobre lecciones de fracaso empresarial, con estructura de diagnostico y plan de accion.
- Prototipado rapido de asistentes de analisis de negocio: al ser un modelo de 3B, puede desplegarse en infraestructura modesta para validar productos internos de analisis antes de escalar a modelos mayores.
- Evaluacion de ideas de negocio: a partir de una descripcion breve (pitch), el modelo puede senalar riesgos de modelo de ingresos, saturacion competitiva y viabilidad operativa.
- Investigacion sobre especializacion de LLM: como ejemplo reproducible de QLoRA sobre corpus pequeno y dominio concreto, util para estudiar el efecto de datasets reducidos en la calidad del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en float16 para un modelo de 3B; alrededor de 2-3 GB en cuantizacion de 4 bits (estimacion basada en el tamano de parametros, no confirmada en la informacion proporcionada).
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en float16; tarjetas consumer de gama media-alta (RTX 3060 12 GB, RTX 4060 Ti 16 GB) suficientes en cuantizacion de 4 bits.
- Cabe en GPU consumer: si, en la mayoria de GPU con 8 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (documentado en la model card), vLLM, llama.cpp, Ollama y TGI como alternativas compatibles con el modelo base, aunque no confirmadas explicitamente para este ajuste.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loot Drop Qwen2.5-3B Analyst | 3B | No disponible | Analisis post-mortem de startups | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | No disponible | Uso general, instrucciones | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible | Uso general, instrucciones | Apache 2.0 | Hugging Face |
| Meta Llama 3.2 3B Instruct | 3B | No disponible | Uso general, instrucciones | Llama 3.2 Community License | Hugging Face |

La comparacion se limita a modelos de la misma familia y tamano; no se dispone de datos de rendimiento comparativo para este ajuste concreto.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido (186 ejemplos), lo que limita la generalizacion y aumenta el riesgo de sobreajuste a patrones concretos del dataset.
- Riesgo de alucinacion en la generacion de diagnosticos y planes de reconstruccion, especialmente ante casos de negocio fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Qwen2.5-3B-Instruct, puede heredar sesgos del modelo base.
- Limitaciones de idioma: no se especifican idiomas soportados; el entrenamiento se documenta en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen2.5-3B-Instruct.
- El modelo esta disenado para analisis de negocio; no debe usarse como asesoramiento financiero o legal sin supervision humana.
- El repositorio no incluye informacion sobre evaluacion cuantitativa, por lo que su calidad real en produccion es incierta.
- La model card menciona el identificador krishnasarone/loot-drop-qwen2.5-3b-analyst (sin el sufijo -lora) en el codigo de ejemplo; conviene verificar cual es el repositorio efectivo de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/krishnasarone/loot-drop-qwen2.5-3b-analyst-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
