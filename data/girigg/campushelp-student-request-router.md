# girigg/campushelp-student-request-router

## Resumen

CampusHelp Student Request Router es un adaptador LoRA (PEFT) construido sobre el modelo base mistralai/Mixtral-8x7B-Instruct-v0.1, desarrollado por el usuario girigg. Su proposito es clasificar mensajes cortos de un servicio de ayuda universitaria ficticio en una de seis categorias: admissions, fees, exams, it_access, hostel_transport y certificates. No es un modelo completo, sino un adaptador de aproximadamente 0,2 GB que debe cargarse junto a los pesos del modelo base para funcionar.

El adaptador se entrena mediante ajuste supervisado de instrucciones con la herramienta Adaption AutoScientist, con un recetario de 7 epocas, rango LoRA 64 y alpha 128 sobre los modulos de atencion q_proj, k_proj, v_proj y o_proj. El conjunto de datos inicial consta de 1.000 ejemplos sinteticos de soporte universitario generados con la herramienta Invent a Dataset de Adaption, posteriormente ampliados en dominio y diversidad durante la ejecucion.

Es relevante como ejemplo de adaptacion ligera de un modelo MoE de gran tamano para una tarea de enrutamiento acotada, pero su caracter es claramente prototipico: los datos son sinteticos, no hay evaluacion independiente y el propio autor advierte que no debe usarse con informacion personal real ni como autoridad en decisiones academicas o financieras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (Mixtral-8x7B-Instruct-v0.1) |
| Parametros totales | no disponible (adaptador de 0,2 GB; el modelo base tiene 46,7 B) |
| Parametros activos | no disponible (el modelo base activa ~12,9 B por token) |
| Longitud de contexto | no disponible (heredada del modelo base, 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (el modelo base es Apache-2.0; la licencia del adaptador debe seleccionarse segun los terminos de Adaption) |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT aplicado sobre Mixtral-8x7B-Instruct-v0.1, un transformer de mezcla de expertos con 8 expertos por capa y 2 activos por token. El ajuste se realiza sobre las proyecciones de atencion q_proj, k_proj, v_proj y o_proj con rango 64 y alpha 128, durante 7 epocas. La tecnica de entrenamiento es ajuste supervisado de instrucciones gestionado por Adaption AutoScientist, que aplico expansion de datos de dominio y diversidad sobre el conjunto inicial de 1.000 ejemplos ficticios.

No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset final ni si hubo etapas de RLHF o DPO. El autor indica que los datos finales no fueron auditados de forma independiente para cada etiqueta ni para detectar duplicados. No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el interes tecnico reside en el uso de un adaptador ligero sobre un MoE grande para una tarea de clasificacion de seis clases.

## Capacidades

- Enrutamiento de mensajes cortos de soporte universitario a una de seis categorias fijas: admissions, fees, exams, it_access, hostel_transport y certificates.
- Generacion de una unica etiqueta de categoria como salida prevista.
- Ajuste de instrucciones sobre el modelo base, por lo que conserva las capacidades generales de Mixtral-8x7B-Instruct-v0.1 cuando se carga junto a el.
- Soporte de tool calling y function calling: no disponible de forma especifica para el adaptador; heredado del modelo base en la medida en que este lo ofrezca.
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades multilingues: no documentadas; el modelo base soporta varios idiomas, pero el adaptador no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Triaje de tickets en un servicio de ayuda universitario: el adaptador asigna una etiqueta de categoria a cada mensaje entrante para enrutarlo al equipo correspondiente, con revision humana obligatoria antes de cualquier accion.
- Prototipo de clasificacion para pruebas de concepto: util para validar un flujo de enrutamiento con datos ficticios antes de invertir en un modelo entrenado con datos reales.
- Generacion de datos etiquetados de apoyo: puede emplearse como etiquetador preliminar en un corpus sintetico para comparar con reglas heuristicas o con un clasificador supervisado clasico.
- Demostracion tecnica de LoRA sobre MoE: sirve como ejemplo reproducible de como adaptar Mixtral-8x7B a una tarea de clasificacion acotada con PEFT.
- Evaluacion de plataformas de ajuste: permite comparar el recetario de Adaption AutoScientist frente a otros pipelines de entrenamiento en una tarea de seis clases.
- Formacion y documentacion interna: adecuado para ilustrar en un entorno controlado como se comporta un adaptador ligero sobre un modelo grande en una tarea de enrutamiento, siempre con datos ficticios o debidamente autorizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales en la informacion disponible. El autor reporta unicamente una comparacion de win-rate de la plataforma Adaption AutoScientist: 18 para el modelo base frente a 82 para el modelo adaptado, con una ganancia de ejecucion mostrada del 82,1 %. Se trata de una comparacion de win-rate sobre los datos de evaluacion de la plataforma, no de una exactitud de clasificacion ni de un macro-F1, y no constituye una evaluacion independiente en el mundo real.

| Metrica | Modelo base | Modelo adaptado |
|---|---|---|
| Win-rate (plataforma Adaption) | 18 | 82 |
| Ganancia de ejecucion mostrada | no aplica | 82,1 % |
| Exactitud de clasificacion | no disponible | no disponible |
| Macro-F1 | no disponible | no disponible |

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,2 GB, pero requiere cargar el modelo base Mixtral-8x7B-Instruct-v0.1, de 46,7 B parametros, para funcionar.
- VRAM estimada para inferencia en precision completa (bf16/fp16): en torno a 90-100 GB, lo que exige multiples GPU o una GPU de gran memoria.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 25-30 GB, viable en una sola A100 40 GB, H100 o en configuraciones consumer de 24 GB con margen ajustado.
- GPU recomendadas: A100 80 GB, H100 80 GB, o varias RTX 4090/3090 en paralelo para cuantizaciones agresivas.
- Cabe en GPU consumer: solo con cuantizacion de 4 bits o inferior y en tarjetas de 24 GB o mas, con riesgo de falta de memoria segun la longitud de contexto.
- Opciones de despliegue: Transformers + PEFT para cargar el adaptador, vLLM o TGI para servir el modelo base con el adaptador fusionado, y llama.cpp/Ollama si se convierte a GGUF con el adaptador aplicado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CampusHelp Student Request Router (este) | Adaptador sobre 46,7 B | no disponible (base 32.768) | LoRA sobre MoE | no disponible | Hugging Face, 0 descargas |
| Mixtral-8x7B-Instruct-v0.1 | 46,7 B (12,9 B activos) | 32.768 | MoE | Apache-2.0 | Ampliamente disponible |
| Mistral-7B-Instruct-v0.2 | 7,2 B | 32.768 | Transformer denso | Apache-2.0 | Ampliamente disponible |
| Clasificador supervisado dedicado (p. ej. encoder tipo BERT) | 0,1-0,3 B | 512 | Transformer encoder | variable | Depende del modelo |

La comparacion con un clasificador encoder dedicado es la mas relevante en coste: para una tarea de seis clases sobre mensajes cortos, un modelo encoder de 0,1-0,3 B puede ofrecer una exactitud comparable con una fraccion del coste de inferencia, aunque no se dispone de datos para confirmarlo en este caso.

## Limitaciones y advertencias

- Solo cubre las seis etiquetas declaradas; cualquier otra solicitud puede enrutarse de forma incorrecta.
- Los datos de entrenamiento son sinteticos y pueden no reflejar como escriben los estudiantes de una institucion concreta.
- El win-rate reportado por la plataforma no establece exactitud sobre mensajes reales de estudiantes.
- No debe enviarse informacion personal, confidencial o sensible de estudiantes al modelo.
- El adaptador no es una autoridad para decisiones academicas, financieras o de estudiantes; se requiere revision humana de cada prediccion.
- La licencia del adaptador y de los datos generados no esta definida; debe comprobarse los terminos de Adaption y del modelo base antes de cualquier uso comercial.
- No se han auditado de forma independiente las etiquetas ni los duplicados del conjunto de datos final.
- No hay evaluacion independiente ni benchmarks convencionales publicados.
- El modelo base es grande y puede requerir una cantidad sustancial de memoria GPU, lo que limita su despliegue en entornos con recursos modestos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/girigg/campushelp-student-request-router
- Modelo base Mixtral-8x7B-Instruct-v0.1: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
