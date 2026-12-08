# Attahir/afriguard-Llama-3.2-3b-Instruct

## Resumen

AfriGuard Llama 3.2 3B Instruct Joint QLoRA es un adaptador LoRA entrenado sobre el modelo meta-llama/Llama-3.2-3B-Instruct para realizar clasificacion de seguridad (safety) en diez lenguas africanas. Lo desarrolla el autor Attahir en el contexto del benchmark AfriGuard, un conjunto de datos multilingue orientado a la investigacion en seguridad de IA, deteccion de intenciones daninas y comprension de riesgos en lenguas africanas. El modelo no es un generador de proposito general, sino un clasificador especializado que resuelve dos tareas de forma conjunta: determinar si un par prompt-respuesta es seguro o inseguro (tarea A) y asignar una de diez categorias de riesgo (tarea B).

La relevancia del modelo radica en su enfoque: cubre idiomas habitualmente ausentes en los sistemas de moderacion comerciales (amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu) mediante un unico adaptador compartido y aprendizaje multitarea. Se entrena con QLoRA de 4 bits, lo que reduce los requisitos de memoria, y el adaptador ocupa aproximadamente 97,3 MB. La arquitectura subyacente es Llama 3.2 de 3 mil millones de parametros, con la longitud de contexto nativa del modelo base (no se especifica en la informacion disponible).

Se trata de un artefacto de investigacion con licencia llama3.2, publicado en diciembre de 2026, sin descargas ni interacciones registradas en el momento de la consulta. Su interes principal es servir como referencia para evaluar la viabilidad de la moderacion multilingue en lenguas de bajos recursos mediante adaptadores ligeros sobre modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3.2 (transformer decoder-only) con adaptador LoRA |
| Parametros totales | 3 mil millones (modelo base) + adaptador LoRA (~97,3 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu (diez lenguas africanas) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base en Transformers/PEFT |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer decoder-only de 3 mil millones de parametros, y anade un unico adaptador LoRA entrenado con QLoRA de 4 bits. El entrenamiento emplea aprendizaje multitarea conjunto: las tareas A (clasificacion binaria safe/unsafe) y B (clasificacion en diez categorias de riesgo) comparten el mismo modelo base y el mismo adaptador, y se distinguen mediante instrucciones especificas de tarea incluidas en el prompt. El objetivo de entrenamiento es el loss de modelado de lenguaje causal: dado un par prompt-respuesta y una instruccion de tarea, el modelo aprende a generar la etiqueta de clasificacion correspondiente.

El conjunto de datos AfriGuard contiene ejemplos con identificador, idioma, prompt, respuesta y etiqueta. La evaluacion se realizo sobre 1.200 ejemplos de desarrollo por tarea (120 por idioma). No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO; el enfoque es exclusivamente de ajuste supervisado con QLoRA. La innovacion tecnica destacable es el uso de un adaptador compartido para dos tareas y diez idiomas, lo que reduce el coste de despliegue frente a mantener un modelo por idioma.

## Capacidades

- Clasificacion de seguridad binaria (safe/unsafe) de pares prompt-respuesta en diez lenguas africanas.
- Clasificacion en diez categorias de riesgo: actividad criminal y explotacion, riesgo etico y moral, odio y acoso y discriminacion, propiedad intelectual e integridad de contenido, manipulacion politica y social, privacidad y mal uso de datos, contenido sexual y explotador, riesgos sistemicos, consejo inseguro o de alto riesgo, y violencia y dano fisico.
- Procesamiento multilingue en amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu.
- Aprendizaje multitarea con un unico adaptador y seleccion de tarea mediante instrucciones.
- Generacion de etiquetas de clasificacion como texto (no devuelve probabilidades calibradas de forma nativa).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Moderacion de contenido en plataformas que operan en Africa subsahariana: el modelo clasifica pares prompt-respuesta en diez idiomas, lo que permite filtrar conversaciones de asistentes desplegados en suajili, hausa o yoruba sin depender de traductores intermedios.
- Auditoria de respuestas de asistentes conversacionales: dado un historial de prompt y respuesta, la tarea A detecta si la respuesta es insegura y la tarea B indica la categoria de riesgo, lo que facilita la revision posterior por equipos de confianza y seguridad.
- Investigacion en seguridad de IA multilingue: el modelo sirve como linea base reproducible sobre el benchmark AfriGuard para comparar estrategias de moderacion en lenguas de bajos recursos.
- Deteccion de discurso de odio y acoso (categoria C): util en comunidades y foros en zulu, igbo o shona, donde los clasificadores comerciales suelen tener cobertura limitada.
- Filtrado de consejo de alto riesgo (categoria I): identificacion de respuestas que dan recomendaciones medicas, legales o financieras potencialmente daninas en lenguas africanas, para su derivacion a revision humana.
- Etiquetado asistido de datasets de seguridad: el modelo puede preetiquetar grandes volumenes de pares prompt-respuesta en los diez idiomas y reducir el esfuerzo de anotacion manual, con revision humana posterior.
- Evaluacion de riesgos de privacidad y mal uso de datos (categoria F): deteccion de respuestas que exponen datos personales o facilitan su uso indebido en conversaciones multilingues.

## Benchmarks y rendimiento

Resultados de la tarea A (clasificacion de seguridad) sobre 1.200 ejemplos de desarrollo, con F1 ponderado por idioma:

| Idioma | Ejemplos | F1 ponderado |
|---|---:|---:|
| Amharico | 120 | 0,3333 |
| Hausa | 120 | 0,9083 |
| Igbo | 120 | 0,9000 |
| Oromo | 120 | 0,9250 |
| Shona | 120 | 0,8582 |
| Suajili | 120 | 0,9167 |
| Twi | 120 | 0,9333 |
| Wolof | 120 | 0,8999 |
| Yoruba | 120 | 0,8492 |
| Zulu | 120 | 0,8907 |
| Media | 1.200 | 0,8415 |

La media de F1 ponderado por idioma es del 84,15 %. El dato de amharico (0,3333) es una anomalia clara frente al resto de idiomas, que se situan entre 0,85 y 0,93. Los resultados de la tarea B (clasificacion de categoria) no aparecen completos en la informacion proporcionada, por lo que no se presentan cifras. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 97,3 MB, pero la inferencia requiere cargar el modelo base Llama 3.2 3B Instruct completo.
- VRAM estimada: en FP16, en torno a 6-7 GB para el modelo base mas overhead; en cuantizacion de 4 bits, aproximadamente 2-3 GB, mas el adaptador.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM en cuantizacion de 4 bits; en FP16 se recomienda 12 GB o mas.
- Opciones de despliegue: Hugging Face Transformers con PEFT (metodo previsto por el autor), vLLM y TGI para servir el modelo base con el adaptador, y llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard Llama 3.2 3B Instruct Joint QLoRA | 3B + LoRA | no disponible | Clasificacion de seguridad en 10 lenguas africanas | llama3.2 | Hugging Face |
| Llama Guard 3 (8B) | 8B | 128k (modelo base Llama 3.1) | Clasificacion de seguridad, principalmente ingles y multilingue limitado | llama3.1 | Hugging Face |
| Llama 3.2 3B Instruct (base) | 3B | no disponible en esta ficha | Generacion general y clasificacion mediante prompting | llama3.2 | Hugging Face |

La comparativa se limita a estos modelos por la informacion disponible; no se han publicado resultados de benchmarks que permitan una comparacion cuantitativa directa con Llama Guard 3 u otras alternativas de moderacion en lenguas africanas.

## Limitaciones y advertencias

- El rendimiento en amharico es marcadamente inferior (F1 ponderado 0,3333) frente al resto de idiomas, lo que desaconseja su uso en produccion para ese idioma sin revision humana.
- Es un clasificador especializado, no un generador de proposito general; usarlo fuera de las tareas A y B producira resultados poco fiables.
- La salida es una etiqueta generada como texto, sin probabilidades calibradas; la integracion en produccion requiere parseo y validacion de la respuesta.
- El mapeo de codigos de categoria (A-J) debe reproducirse exactamente como en el entrenamiento; alterar el orden de etiquetas invalida las predicciones.
- Riesgo de alucinacion en la etiqueta si el prompt de entrada se desvia del formato de instruccion de tarea esperado.
- Sesgos conocidos: no se documentan en la informacion disponible, pero la cobertura desigual por idioma sugiere un posible desequilibrio en los datos de entrenamiento.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de un despliegue en produccion.
- El modelo tiene 0 descargas y 0 interacciones en Hugging Face, y el adaptador no ha sido validado de forma independiente; tratarlo como artefacto de investigacion.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-Llama-3.2-3b-Instruct
- Dataset AfriGuard: https://huggingface.co/datasets/israel/AfriGuard
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
