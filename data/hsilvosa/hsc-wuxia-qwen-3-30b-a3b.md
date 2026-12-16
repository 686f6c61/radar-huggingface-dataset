# hsilvosa/hsc-wuxia-qwen-3-30b-a3b

## Resumen

`hsilvosa/hsc-wuxia-qwen-3-30b-a3b` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-30B-A3B-Instruct-2507` para la traduccion de chino a ingles de literatura *wuxia* y *xianxia*. Lo desarrolla el autor hsilvosa (Universidade da Coruna) como parte de un Trabajo de Fin de Grado titulado "Enfoques de traduccion automatica con modelos de lenguaje en obras wuxia". No es un modelo independiente: requiere cargar el modelo base Qwen3-30B-A3B-Instruct-2507 (arquitectura Mixture of Experts de 30 000 millones de parametros totales y 3 000 millones activos) y aplicar el adaptador encima.

El problema que resuelve es la baja calidad de la traduccion generica de jerga literaria china (terminologia de artes marciales, cultivo espiritual, nombres propios y expresiones idiomaticas del genero) por parte de modelos generalistas. El adaptador mejora de forma sustancial las metricas de traduccion en su conjunto de prueba especifico: SacreBLEU pasa de 9,30 a 25,08 y COMET de 61,89 a 78,42. Es relevante como ejemplo de ajuste eficiente (QLoRA 4-bit) con un presupuesto de computo modesto sobre un MoE grande, y como recurso de nicho para editoriales, plataformas de web novels y proyectos de traduccion literaria.

El repositorio ocupa 3,4 GB y se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y libreria PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Mixture of Experts (Qwen3-30B-A3B-Instruct-2507) |
| Parametros totales | 30 000 millones (modelo base); el adaptador LoRA anade un subconjunto reducido no cuantificado en la ficha |
| Parametros activos | 3 000 millones (modelo base MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso secuencias de 512 tokens) |
| Tipos de cuantizacion | Entrenamiento QLoRA 4-bit NF4 con computo BF16; el adaptador se publica en safetensors. Cuantizaciones de inferencia del modelo base: no disponibles en la ficha |
| Idiomas soportados | No disponibles como lista formal; el caso de uso declarado es chino a ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante PEFT con QLoRA: cuantizacion 4-bit NF4 del modelo base con computo en BF16. Los hiperparametros publicados son rango LoRA r=16, alpha=32, dropout 0,05, modulos objetivo todas las capas lineales de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), optimizador Paged AdamW de 32 bits, tasa de aprendizaje 2e-4, una epoca, batch por dispositivo 4, acumulacion de gradientes 16 (batch efectivo 64) y longitud maxima de secuencia de 512 tokens.

El modelo base Qwen3-30B-A3B-Instruct-2507 es un transformer con arquitectura Mixture of Experts de 30 000 millones de parametros totales y 3 000 millones activos por token. El corpus de entrenamiento es un conjunto paralelo chino-ingles de wuxia/xianxia privado, desarrollado para la tesis y no distribuido publicamente por restricciones de derechos de autor literario. No se indica en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento adicionales sobre el adaptador.

## Capacidades

- Traduccion chino-ingles de prosa literaria wuxia y xianxia, con terminologia especifica del genero.
- Generacion de texto conversacional heredada del modelo base (pipeline `text-generation`, tag `conversational`).
- Razonamiento y comprension multilingue general del modelo base Qwen3-30B-A3B-Instruct-2507 (no evaluada especificamente para el adaptador).
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada para el adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles en la informacion proporcionada; el modelo base es texto.

## Casos de uso

- Traduccion editorial de novelas wuxia/xianxia: el adaptador traduce capitulos completos de chino a ingles con terminologia coherente del genero, superando al modelo base en SacreBLEU (+15,78) y COMET (+16,53) sobre el conjunto de prueba de la tesis.
- Plataformas de web novels: integracion en pipelines de traduccion por lotes para publicar capitulos de forma rapida con calidad superior a la traduccion automatica generica.
- Localizacion de videojuegos de tematica marcial: traduccion de dialogos, nombres de tecnicas y descripciones de objetos con vocabulario consistente.
- Subtitulado de series y peliculas de artes marciales: traduccion de guiones y dialogos manteniendo el registro literario del genero.
- Investigacion en traduccion automatica literaria: uso como linea base ajustada para comparar estrategias de fine-tuning (LoRA, QLoRA, prompts) en un dominio especializado.
- Creacion de corpus y evaluacion: generacion de traducciones de referencia para estudios de calidad, con metricas SacreBLEU, chrF2, ROUGE-L, METEOR y COMET.
- Asistencia a traductores humanos: borrador automatico que el traductor revisa, reduciendo el tiempo de primera pasada en textos de dominio.

## Benchmarks y rendimiento

Evaluacion en el conjunto de prueba paralelo wuxia de la tesis (chino a ingles), configuracion Prompt 0 (`baseprompt`), 0-shot:

| Metrica | Modelo base (Qwen3-30B-A3B-Instruct-2507) | Adaptador fine-tuned | Delta |
|---|---|---|---|
| SacreBLEU | 9,30 | 25,08 | +15,78 |
| chrF2 | 30,10 | 47,18 | +17,08 |
| ROUGE-L (F1) | 30,38 | 54,47 | +24,09 |
| METEOR | 30,12 | 53,77 | +23,65 |
| COMET | 61,89 | 78,42 | +16,53 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 30 000 millones de parametros en BF16 requiere aproximadamente 60 GB de VRAM; en cuantizacion 4-bit (NF4/GGUF Q4) se reduce a unos 16-20 GB, mas el adaptador LoRA (unos cientos de MB). Los valores exactos no estan publicados en la ficha.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB, L40S o RTX 6000 Ada para cuantizacion 8-bit; RTX 4090 (24 GB) viable con cuantizacion 4-bit.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit en RTX 4090, RTX 3090 o GPUs con 24 GB o mas. En GPUs de 16 GB puede requerir cuantizacion agresiva o descarga parcial a CPU.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` (`PeftModel.from_pretrained`). No se documentan recetas para vLLM, llama.cpp, Ollama o TGI; al ser un adaptador PEFT sobre un modelo base Qwen3 MoE, la compatibilidad con esos motores no esta garantizada en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modelo base MoE con 3 000 millones de parametros activos tiene coste de inferencia inferior al de un modelo denso de 30 000 millones, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hsilvosa/hsc-wuxia-qwen-3-30b-a3b | 30B totales / 3B activos (base) + LoRA | No disponible | Traduccion chino-ingles wuxia (adaptador) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30B totales / 3B activos | No disponible en la ficha | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Modelos de traduccion genericos (p. ej. NLLB, M2M-100) | 600M-54B | Limitado (512-1024 tokens) | Traduccion multilingue general | Varía (CC-BY-NC en algunos) | Hugging Face |

El adaptador no compite en capacidades generales con el modelo base, sino que lo especializa en un dominio concreto. Frente a sistemas de traduccion genericos como NLLB o M2M-100, ofrece mejor calidad en jerga wuxia a costa de requerir el modelo base de 30B y de no estar evaluado fuera de su dominio.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador esta ajustado exclusivamente para traduccion chino-ingles de wuxia/xianxia; su rendimiento fuera de ese dominio no esta evaluado y puede degradar las capacidades generales del modelo base.
- Corpus de entrenamiento privado y no distribuido por derechos de autor: no es posible reproducir el entrenamiento ni auditar la composicion del dataset.
- Evaluacion limitada a un unico conjunto de prueba de la tesis, en configuracion 0-shot con un unico prompt; no hay validacion independiente ni comparacion con sistemas comerciales de traduccion.
- Longitud de entrenamiento de 512 tokens: textos mas largos pueden requerir fragmentacion y perder coherencia entre segmentos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en nombres propios, terminos inventados del genero y referencias culturales.
- Sesgos del modelo base Qwen3-30B-A3B-Instruct-2507 no analizados para este adaptador.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia (Apache 2.0) y el corpus de entrenamiento no se distribuye; conviene revisar obligaciones de atribucion.
- El repositorio tiene pocas descargas (21) y ningun "like", sin comunidad que valide su uso en produccion.
- No hay informacion sobre cuantizaciones GGUF listas para usar ni soporte verificado en motores de inferencia distintos de transformers + peft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/hsc-wuxia-qwen-3-30b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Repositorio del proyecto (GitHub): https://github.com/hsilvosa/hsc-mtl-wuxia
