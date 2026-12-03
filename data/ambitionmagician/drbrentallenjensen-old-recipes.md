# ambitionmagician/drbrentallenjensen-old-recipes

## Resumen

drbrentallenjensen-old-recipes es un ajuste fino (fine-tune) de tipo LoRA sobre un modelo base Qwen2.5-1.5B-Instruct, publicado en formato GGUF por el autor "ambitionmagician" bajo la linea de investigacion "Radical Blueprinting Research" atribuida a un tal Dr. Brent Allen Jensen. Su proposito declarado es especializar el modelo en la lectura e interpretacion de recetas de cocina historicas de dominio publico (libros de cocina anteriores a las medidas y hornos modernos), manejando terminologia arcaica, cantidades de epoca y metodos de coccion antiguos.

El modelo tiene 1.543.714.304 parametros (aproximadamente 1.5B), hereda la licencia Apache 2.0 del modelo base y solo declara soporte para ingles. Se distribuye exclusivamente como pesos GGUF (tamano del repositorio ~1.0 GB), pensado para ejecutarse con Ollama o llama.cpp. La model card incluye un pequeno "examen sellado" de 50 preguntas con resultados modestos (exactitud de 0.121 en el base frente a 0.229 en el ajuste), lo que sugiere una mejora limitada y muy centrada en el dominio.

Es relevante como ejemplo de especializacion de bajo coste sobre un modelo pequeno para un nicho concreto (patrimonio culinario), pero conviene tratarlo con cautela: la model card contiene incoherencias tecnicas (afirma partir de un "Granite 3.1 1B class (MoE)" cuando el campo base_model apunta a Qwen2.5-1.5B-Instruct, un modelo denso), lo que resta fiabilidad a la documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-1.5B-Instruct; la model card menciona erroneamente "MoE") |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | no disponible (el modelo base es denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (se distribuye en GGUF; no se detallan los niveles Q4/Q5/Q8) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen2.5-1.5B-Instruct, segun el campo `base_model` de los metadatos. La model card describe el entrenamiento como un LoRA sobre modulos q/v con rango 8 y alpha 16, con el router congelado, y afirma que la base es "Granite 3.1 1B class (MoE)"; esta afirmacion contradice los metadatos de Hugging Face y debe considerarse no fiable. La arquitectura subyacente real, por tanto, es la de un transformer decoder-only denso de ~1.5B parametros con atencion por grupos (GQA) y RoPE, propia de la familia Qwen2.5, aunque no se detalla en la informacion disponible.

Los datos de entrenamiento declarados son exclusivamente libros de cocina historicos de dominio publico (se citan como referencias Fannie Farmer, Eliza Leslie y textos de Project Gutenberg), sin que se especifique el numero de tokens ni la composicion exacta del dataset. No se menciona RLHF ni DPO; el proceso descrito es un ajuste supervisado con LoRA. Como innovacion metodologica, el autor destaca un "examen sellado": se reservo el 15% final de cada libro fuente antes de entrenar para evitar contaminacion, y se evaluo con 50 preguntas retenidas.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base.
- Interpretacion de recetas historicas: terminos arcaicos, medidas de epoca, nombres antiguos de ingredientes y metodos de coccion con horno de lena o primeros fogones.
- Explicacion de vocabulario culinario historico (por ejemplo, el significado de "moderate oven" o medidas antiguas).
- Respuesta a preguntas sobre recetas de libros de dominio publico incluidos en el corpus de entrenamiento.
- Capacidad conversacional multi-turno basica (tag `conversational`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas al ingles; no se declaran otros idiomas.

## Casos de uso

- Interpretacion de recetas historicas para divulgacion: el modelo puede tomar una receta del siglo XIX y explicar en ingles moderno que significan sus terminos y medidas, aprovechando el ajuste especifico sobre vocabulario arcaico.
- Museos y archivos culinarios: ayuda a catalogar y describir recetarios antiguos, traduciendo terminologia de epoca a descripciones comprensibles para el publico.
- Recreacion historica de platos: dado un texto antiguo, el modelo puede desglosar ingredientes y pasos para que un cocinero actual intente reproducirlos, senalando incertidumbres sobre equivalencias de medidas.
- Educacion gastronomica: apoyo en asignaturas de historia de la alimentacion para explicar tecnicas y utensilios de cocinas preindustriales.
- Asistencia a historiadores de la alimentacion: primer filtro para resolver dudas terminologicas sobre recetarios de dominio publico antes de acudir a fuentes primarias.
- Prototipado de chatbots tematicos: al ser un GGUF de ~1 GB, puede desplegarse en local con Ollama para demos de bajo coste sobre cocina historica.
- Generacion de contenido editorial de nicho: borradores de articulos o fichas sobre recetas antiguas, siempre con revision humana dada la tendencia a la alucinacion de los modelos de 1.5B.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden del "examen sellado" de 50 preguntas descrito en la model card (no son benchmarks estandar como MMLU o GSM8K):

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Exactitud global (50 preguntas) | 0.121 | 0.229 |
| Categoria "terminos arcaicos" | 0.154 | 0.318 |
| Comparaciones cara a cara ganadas | — | 39 de 50 frente al base |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos del examen sellado proceden unicamente del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB con cuantizacion Q4, y aproximadamente 3-4 GB en FP16 (1.5B parametros); no se detallan los niveles GGUF publicados.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ejecuta el modelo con holgura. Tambien cabe en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (comando indicado en la model card), llama.cpp y cualquier runtime compatible con GGUF. No se confirma soporte de vLLM ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-old-recipes | ~1.5B | no disponible | Fine-tune de nicho (recetas historicas) | Apache 2.0 | GGUF en HF |
| Qwen2.5-1.5B-Instruct (base) | ~1.5B | 32.768 tokens | Instrucciones generales | Apache 2.0 | Safetensors y GGUF en HF |
| Llama 3.2 1B Instruct | ~1.2B | 128.000 tokens | Instrucciones generales | Llama 3.2 Community License | HF, amplia adopcion |
| Gemma 2 2B Instruct | ~2.6B | 8.192 tokens | Instrucciones generales | Gemma License | HF |

El modelo ajustado solo es preferible a sus alternativas generales en la tarea concreta de interpretar recetas historicas en ingles; para cualquier otro uso, los modelos base generales de la misma categoria ofrecen mayor contexto documentado, mejor soporte de herramientas y comunidades mas amplias.

## Limitaciones y advertencias

- Documentacion inconsistente: la model card afirma partir de "Granite 3.1 1B class (MoE)" mientras los metadatos indican Qwen2.5-1.5B-Instruct, un modelo denso; esto genera dudas sobre el proceso real de entrenamiento.
- Rendimiento limitado: la exactitud del examen propio es de 0.229, es decir, acierta menos de una de cada cuatro preguntas retenidas; no es un modelo fiable como fuente de verdad.
- Riesgo alto de alucinacion: con solo 1.5B parametros y un ajuste LoRA ligero, es probable que invente equivalencias de medidas o ingredientes cuando no esten en el corpus.
- Sesgos: el corpus son libros de cocina historicos de dominio publico, con sesgos culturales, geograficos y de clase propios de su epoca; el modelo puede reproducir terminologia obsoleta o discriminatoria.
- Limitacion idiomatica: solo declara ingles; su uso en castellano no esta soportado ni evaluado.
- Contexto no documentado: se desconoce la ventana efectiva tras el ajuste, lo que complica planificar conversaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado ni sobre la procedencia exacta de los datos de entrenamiento.
- No apto para produccion sin validacion humana: los propios resultados del autor y el tamano del modelo desaconsejan usarlo como unica fuente en aplicaciones criticas.
- Fecha de creacion futura en los metadatos (diciembre de 2026), lo que sugiere posible manipulacion o error en el registro del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-old-recipes
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Ejecucion con Ollama: `ollama run ambitionmagician/drbrentallenjensen-old-recipes`
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
