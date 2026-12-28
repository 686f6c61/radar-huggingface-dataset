# nassimjp/ABI

## Resumen
Breshna-ABI-12B (en pastun, برېښنا ابي) es un modelo de lenguaje especializado en pastun desarrollado por Nasibullah Nassim (nassimjp) dentro de iPashto Lab. Se obtiene mediante fine-tuning supervisado con LoRA y el framework Unsloth sobre el modelo base google/gemma-4-12b-it, con 61.676 pasos de entrenamiento y una tasa de aprendizaje de 3e-5. El repositorio se publica en Hugging Face con el identificador nassimjp/ABI y ocupa 24,0 GB.

El problema que aborda es la calidad del pastun generado por modelos generalistas: el autor declara un enfoque en ortografia estandar (preferencia por ي frente a ئ de estilo urdu), fluidez natural, contexto cultural y razonamiento bilingue pastun-ingles. El pipeline declarado es text-generation y los tags incluyen image-text-to-text, aunque la model card solo documenta uso de chat de texto con la plantilla de conversacion del tokenizer.

Es relevante ahora porque el pastun es un idioma con relativamente poca cobertura en modelos abiertos de tamano medio, y este modelo aplica una adaptacion ligera y reproducible (LoRA/SFT) sobre un modelo base reciente de Google de 12B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ajustado mediante LoRA sobre google/gemma-4-12b-it (familia gemma4_unified) |
| Parametros totales | no disponible de forma verificada; el autor describe el modelo como de 12B y el repo pesa 24,0 GB |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en safetensors, compatibles con cuantizacion posterior en otros formatos |
| Idiomas soportados | pastun (ps) y ingles (en); el campo de idiomas del repo solo lista en |
| Licencia | Apache 2.0 para el repositorio; los pesos base siguen sujetos a los terminos de uso de Gemma de Google |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-12b-it, un modelo de la familia gemma4_unified y orientado a instrucciones. Sobre ese modelo base se aplica un ajuste LoRA con supervisacion (SFT) usando Unsloth y la libreria TRL de Hugging Face. La model card indica 61.676 pasos totales de entrenamiento y una tasa de aprendizaje de 3e-5. No se detallan el numero de tokens de entrenamiento, la composicion del corpus, la agrupacion tematica del dataset ni si se aplicaron etapas de RLHF o DPO.

Las innovaciones tecnicas declaradas son de especializacion linguistica: preferencia por convenciones ortograficas estandar del pastun (uso correcto de ي frente a ئ), reduccion de calcos poco naturales, y mejora de la fluidez conversacional y del conocimiento cultural. El modelo incluye una persona definida ("hermana mayor" en pastun) que se inyecta como mensaje de sistema en el ejemplo de uso. No se documentan en la informacion disponible mecanismos como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido con etiquetas think.

## Capacidades
- Generacion de texto y conversacion multi-turno en pastun y en ingles, con plantilla de chat mediante apply_chat_template del tokenizer.
- Instrucciones generales: respuesta a preguntas, resumenes, traduccion y redaccion creativa, segun los usos declarados por el autor.
- Razonamiento bilingue pastun-ingles: la model card menciona "reliable bilingual reasoning".
- Conocimiento cultural y terminologico en pastun: el ejemplo incluido resuelve el termino "Cosmic Lightning" como کايناتي برېښنا y desglosa ambos componentes.
- Ortografia estandar del pastun como objetivo explicito de entrenamiento.
- Tag image-text-to-text en el repositorio, aunque no se describe ni documenta uso multimodal en la model card.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni vision de forma operativa.
- El ejemplo de inferencia usa temperature=0.6, top_p=0.9, do_sample=True y max_new_tokens=512.

## Casos de uso
- Traduccion y localizacion ingles-pastun: uso directo como traductor con terminologia tecnica, apoyado en el entrenamiento bilingue y en la normalizacion ortografica descrita por el autor.
- Atencion al ciudadano en pastun: un asistente conversacional que responda en pastun estandar sobre servicios, tramites o informacion general, con mensaje de sistema que fije la persona y el tono.
- Redaccion y correccion ortografica en pastun: revision de textos para sustituir formas de influencia urdu por convenciones estandar (por ejemplo, ئ frente a ي).
- Resumen de documentos en pastun: sintesis de articulos, noticias o informes con salida en pastun o en ingles segun la peticion.
- Creacion de contenido editorial y divulgativo: generacion de textos explicativos y glosarios terminologicos bilingues, como en el ejemplo de "Cosmic Lightning".
- Educacion y tutoria linguistica: explicaciones de vocabulario, definiciones y matices culturales dirigidas a hablantes de pastun o a estudiantes de ingles.
- Prototipado de asistentes bilingues en entornos con transformers: integracion via AutoModelForCausalLM y la plantilla de chat del tokenizer para pruebas de calidad linguistica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de pastun, ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: no hay datos verificados en la informacion proporcionada. Como referencia orientativa y no confirmada, un modelo de 12B en bf16 requiere del orden de 24 GB de VRAM solo para los pesos, mas memoria para el contexto y las activaciones; con cuantizacion de 8 bits bajaría a unos 12-13 GB y con 4 bits a unos 6-7 GB, pero estos valores no estan confirmados por el autor.
- La model card ejecuta el ejemplo en torch_dtype=torch.bfloat16 con device_map="auto", por lo que se apoya en el reparto automatico entre GPU disponibles.
- GPU recomendadas: no disponibles. No se mencionan A100, H100, RTX 4090 ni otros modelos concretos.
- Encaje en GPU de consumo: no confirmado. El tamano del repo (24,0 GB) sugiere cargas en bf16 que exceden GPUs de consumo con 16-24 GB si se necesita contexto amplio, pero no hay mediciones publicadas.
- Opciones de despliegue: la model card muestra unicamente transformers (AutoTokenizer, AutoModelForCausalLM, apply_chat_template). No se documentan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breshna-ABI-12B (nassimjp/ABI) | 12B segun el autor (no verificado) | no disponible | Pastun e ingles, ajuste LoRA sobre Gemma 4 12B IT | Apache 2.0 con terminos de Gemma para los pesos base | Hugging Face, safetensors |
| google/gemma-4-12b-it (modelo base) | 12B segun el autor | no disponible | Instrucciones generales, multilingue | Terminos de uso de Gemma | Hugging Face |
| Modelos generalistas de 12B (por ejemplo, la clase de modelos open weight comparables) | ~12B | no disponible | Proposito general | Variable segun autor | Hugging Face |

No hay datos de benchmarks ni de contexto que permitan una comparativa cuantitativa; la comparacion se limita a descripcion y licencia.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos evaluados. Al estar especializado en pastun y en una persona concreta, puede sesgar el tono hacia esa formulacion si no se controla el mensaje de sistema.
- Alucinacion: la propia model card advierte de posibles imprecisiones o detalles inventados en temas poco frecuentes, como en cualquier modelo de 12B, y de la necesidad de verificacion en contextos academicos, medicos o legales.
- Idioma: el entrenamiento declarado cubre ps y en; el resto de idiomas no esta respaldado. El campo de idiomas del repositorio solo lista en, lo que supone una inconsistencia con la model card.
- Contexto: se desconoce la longitud de contexto efectiva tras el ajuste; no conviene asumir ventanas largas sin medirlo.
- Licencia: el repositorio es Apache 2.0, pero los pesos derivan de google/gemma-4-12b-it y quedan sujetos a los terminos de uso de Gemma de Google, cuyo cumplimiento debe revisarse antes de uso comercial.
- Reproducibilidad: no se publican el dataset de entrenamiento, la distribucion de hiperparametros LoRA (r, alpha, modulos) ni el plan de evaluacion. No hay hardware de referencia ni metricas publicadas.
- Compatibilidad: existe una discrepancia de identificadores entre la model card (Breshna-ABI-12B) y el repositorio (nassimjp/ABI); conviene verificar la ruta real al cargar el modelo en transformadores.
- Multimodalidad: el tag image-text-to-text no esta respaldado por documentacion operativa de vision; no debe asumirse soporte de imagenes en produccion.
- Advertencia de uso: antes de desplegar, conviene realizar una evaluacion propia de ortografia, coherencia y alucinacion sobre tu dominio y con tus propios prompts.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nassimjp/ABI
- Perfil del autor: https://huggingface.co/nassimjp
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Unsloth: https://github.com/unslothai/unsloth
