# ERASER778123/kisanmitra

## Resumen

KisanMitra es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-2B, desarrollado por ERASER778123 en el marco de la Adaptive Intelligence Challenge de Adaption Labs. Su objetivo es actuar como asesor agrícola para pequeños agricultores de la India, respondiendo en ingles sencillo o hinglish con recomendaciones practicas, de bajo coste y con dosis seguras de productos quimicos. El modelo cubre seleccion de cultivos por temporada (kharif, rabi, zaid), salud del suelo, fertilizacion, diagnostico de plagas y enfermedades, irrigacion, riesgos meteorologicos, almacenamiento postcosecha, precios de mercado y esquemas gubernamentales.

El modelo se distribuye como adaptador PEFT (LoRA) sobre el checkpoint Qwen3.5-2B, con un tamano de repositorio de 0,2 GB y licencia Apache 2.0. La relevancia actual radica en su enfoque de dominio muy especifico: el autor construyo un dataset sintetico de 19.994 filas generado con herramientas de Adaption (Adaptive Data, Visualize y AutoScientist) para entrenar el adaptador, y reporta una tasa de victoria del 74% frente al modelo base en preguntas agricolas retenidas. Es un ejemplo de adaptacion de bajo coste de un modelo pequeno a un nicho concreto con datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B |
| Parametros totales | Modelo base de 2B (aproximadamente); adaptador LoRA: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base cargado) |
| Idiomas soportados | Ingles (en) e hindi en escritura romana / hinglish (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA); requiere cargar el modelo base Qwen/Qwen3.5-2B |

## Arquitectura y entrenamiento

KisanMitra es un adaptador LoRA (r=48, alpha=96, dropout 0.05) aplicado sobre las proyecciones q/k/v/o y gate/up/down del modelo Qwen3.5-2B. El entrenamiento se realizo con SFT sobre solo las respuestas (train_on_inputs: false), durante 4 epocas (604 pasos), con learning rate 1e-4, scheduler coseno con ratio minimo de 0.1, warmup del 5%, weight decay 0.01 y max grad norm 1.0. La receta fue seleccionada automaticamente por Adaption AutoScientist.

Los datos de entrenamiento son sinteticos: partieron de un seed de 1.000 pares de instruccion inventados con Adaptive Data a partir de una especificacion de comportamiento, y se ampliaron a 19.994 filas mediante aumentacion de dominio y diversidad de AutoScientist. Los subdominios cubiertos son cultivo, ciencia del suelo, gestion de plagas y enfermedades, irrigacion y agua, y agronegocios. La longitud media es de aproximadamente 129 palabras por prompt y 477 por respuesta. El analisis con Visualize sobre una muestra de 2.630 filas indica que el tema dominante es plagas y enfermedades (alrededor del 39% de las preguntas clasificadas), y que solo un 7,5% de los prompts son hinglish tras la aumentacion, lo que el autor senala como una brecha a corregir en futuras iteraciones.

## Capacidades

- Generacion de texto conversacional en ingles sencillo y hinglish (hindi en escritura romana).
- Asesoramiento agricola por dominio: seleccion de cultivos, salud del suelo, fertilizacion (NPK, urea, DAP, estiercol organico), diagnostico de plagas y enfermedades, irrigacion (goteo, aspersion), riesgos meteorologicos, almacenamiento postcosecha, precios de mandi, e-NAM y MSP, y esquemas gubernamentales (PM-KISAN, PMFBY, Kisan Credit Card, Soil Health Card).
- Respuesta en el idioma de la pregunta.
- Priorizacion de opciones de bajo coste con cantidades especificas.
- Inclusion de avisos de seguridad sobre pesticidas cuando corresponde.
- Derivacion al Krishi Vigyan Kendra (KVK) o al Kisan Call Centre (1800-180-1551) cuando se requiere asistencia presencial.
- No se documenta soporte de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Atencion al cliente agricola por telefono o chat: el modelo responde en hinglish o ingles sencillo a preguntas de agricultores sobre plagas, fertilizantes o esquemas, con dosis concretas y derivacion a la linea de ayuda cuando el caso lo requiere.
- Asistente de extension agraria: los tecnicos de KVK pueden usar el modelo para generar borradores de recomendaciones estandarizadas antes de revisarlas, reduciendo el tiempo de respuesta en consultas repetitivas.
- Bot de mensajeria para cooperativas: integrado en un chatbot de WhatsApp o SMS, el modelo gestiona consultas multi-turno sobre precios de mandi, almacenamiento y calendario de cultivos.
- Formacion y alfabetizacion digital: el modelo puede explicar esquemas como PM-KISAN o Kisan Credit Card en pasos concretos, adaptado a un lenguaje sencillo accesible para pequenos propietarios.
- Soporte en centros de llamadas (Kisan Call Centre): como primera capa de triaje, clasifica y responde consultas frecuentes sobre plagas y clima, derivando los casos complejos a un agronomo.
- Generacion de material divulgativo: a partir de una pregunta o tema, el modelo produce borradores de fichas tecnicas sobre manejo de cultivos o seguridad en pesticidas que luego se revisan y publican.
- Evaluacion de riesgos meteorologicos: ante consultas sobre olas de calor, lluvia no estacional o heladas, el modelo ofrece recomendaciones de mitigacion de bajo coste.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Evaluacion | Base Qwen3.5-2B | KisanMitra |
|---|---|---|
| Tasa de victoria en prompts agricolas retenidos (juez LLM AutoScientist) | 26% | 74% |
| Tasa de victoria en tareas de la categoria Agriculture de Adaption | 40% | 70% |
| Perdida de validacion (inicio a fin de entrenamiento) | 1,108 (paso 124) | 1,048 (paso 604) |

El autor indica que, en comparaciones por pares juzgadas por AutoScientist, la respuesta de KisanMitra fue preferida aproximadamente tres veces mas a menudo que la del modelo base en preguntas de agricultores, y que la mejora tambien se observa en tareas agricolas mas amplias de Adaption, lo que sugiere que la ganancia no se limita a la distribucion de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-2B cargado; el adaptador LoRA anade una sobrecarga minima (repositorio de 0,2 GB). El modelo base de 2B en precision completa ocupa aproximadamente 4-5 GB, y en cuantizacion de 4 bits alrededor de 1,5-2 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el modelo base en fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son opciones validas segun el presupuesto y el throughput requerido.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas de VRAM en fp16, o en 4 GB o mas con cuantizacion de 4 bits.
- Opciones de despliegue: la model card muestra uso con transformers y peft (PeftModel.from_pretrained). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA, el despliegue depende del soporte del runtime para adaptadores PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KisanMitra (adaptador LoRA sobre Qwen3.5-2B) | Base 2B + LoRA | No disponible | 74% win rate vs base en prompts agricolas retenidos (datos del autor) | Apache 2.0 | Hugging Face y Kaggle |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | 26% win rate en la misma evaluacion (datos del autor) | No disponible en la informacion proporcionada | Hugging Face |
| Otros asistentes agricolas especializados | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa con alternativas especializadas en agricultura o con otros modelos del mismo tamano.

## Limitaciones y advertencias

- Sesgos y cobertura: el dataset de entrenamiento es sintetico y generado por herramientas de Adaption, por lo que puede no reflejar la diversidad real de practicas agricolas de la India.
- Desequilibrio linguistico: solo alrededor del 7,5% de los prompts de entrenamiento son hinglish, y no se cubren idiomas como devanagari hindi, marathi o telugu, lo que limita la utilidad para agricultores que no leen ingles ni hindi romanizado.
- Riesgo de alucinacion: al ser un modelo de 2B ajustado con datos sinteticos, puede generar dosis, productos o esquemas inexactos; las recomendaciones sobre pesticidas y productos quimicos requieren verificacion por un experto.
- Dominio limitado: fuera del ambito agricola, el comportamiento es el del modelo base Qwen3.5-2B sin ajuste adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse antes de desplegar en produccion.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Caveat de produccion: el modelo no sustituye la asistencia de un agronomo ni de un KVK; la model card recomienda derivar a los servicios de extension cuando sea necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ERASER778123/kisanmitra
- Modelo en Kaggle: https://www.kaggle.com/models/prashant778123/kisanmitra
- Dataset en Kaggle: https://www.kaggle.com/datasets/prashant778123/kisanmitra-indian-farmer-advisory-instructions
- Codigo en GitHub: https://github.com/SINGH1263/kisanmitra
- Configuracion de entrenamiento: https://github.com/SINGH1263/kisanmitra/blob/main/training/autoscientist_sft_config.json
- Log de entrenamiento: https://github.com/SINGH1263/kisanmitra/blob/main/training/trainer_state.json
- Plataforma Adaption: https://adaptionlabs.ai
