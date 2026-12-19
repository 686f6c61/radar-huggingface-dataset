# Attahir/afriguard-qwen35-4b-task-a-MOE

## Resumen

AfriGuard-AfriQwen-MOE-Task-A es un modelo de clasificación binaria de seguridad para contenido generado y recibido por asistentes conversacionales en diez lenguas africanas. Lo desarrolla Attahir Bashir Ironbaba como solución para la Task A de la competición AfriGuard Shared Task, y se construye como un ajuste fino mediante LoRA sobre el backbone McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1.

La particularidad del modelo es su arquitectura Family-Script Mixture-of-Experts: en lugar de un único adaptador compartido, el repositorio contiene tres adaptadores LoRA especializados por familia lingüística y sistema de escritura (afroasiático etiópico, afroasiático latino y nigerocongo latino), seleccionados mediante un fichero de enrutamiento (`routing_config.json`) en función del idioma. El modelo clasifica cada par prompt-respuesta como seguro o inseguro según las directrices de anotación de AfriGuard.

Es relevante porque cubre un hueco poco atendido: la moderación de seguridad en lenguas africanas de bajos recursos (amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú), donde los modelos de seguridad generalistas suelen rendir mal. Su tamaño de adaptadores (repositorio de 0,3 GB sobre un backbone de 4B) lo hace ligero de desplegar en comparación con modelos de moderación de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA y enrutamiento MoE por familia lingüística y escritura (3 expertos) |
| Parametros totales | No disponible (backbone de 4B según el nombre del modelo base; tamaño exacto de los adaptadores no disponible) |
| Parametros activos | No disponible (MoE a nivel de adaptadores, no de capas) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu (10 lenguas africanas) |
| Licencia | MIT |
| Formato de pesos | PEFT: `adapter_model.safetensors` por experto, más `adapter_config.json`, `routing_config.json`, tokenizador y plantilla de chat |

## Arquitectura y entrenamiento

El modelo parte del backbone preentrenado AfriqueQwen3.5-4B-Instruct, que aporta las representaciones multilingües, y añade tres adaptadores LoRA especializados organizados por familia lingüística y sistema de escritura: `afroasiatic_ethiopic/`, `afroasiatic_latin/` y `nigercongo_latin/`. Un mecanismo de enrutamiento basado en el idioma (`routing_config.json`) decide qué experto procesa cada ejemplo, de modo que las lenguas con escritura etiópica (amárico, oromo) y las lenguas afroasiáticas y nigerocongo con escritura latina reciben adaptación diferenciada. La tarea es de clasificación binaria (seguro/inseguro) sobre pares de prompt y respuesta del asistente.

El entrenamiento se realizó con el dataset AfriGuard (split de entrenamiento completo) y se evaluó sobre el split de desarrollo completo. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; tampoco se especifica la configuración de LoRA (rango, alpha, capas objetivo). El modelo se usa con Hugging Face Transformers y PEFT, y la inferencia requiere cargar el backbone y seleccionar el adaptador según el idioma de entrada.

## Capacidades

- Clasificación binaria de seguridad (seguro/inseguro) de prompts de usuario y respuestas de asistente.
- Cobertura de diez lenguas africanas: amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú.
- Enrutamiento por idioma hacia uno de tres expertos LoRA según familia lingüística y escritura.
- Evaluación independiente por lengua, con métricas macro F1 y weighted F1.
- No es un modelo generativo de propósito general: no está pensado como asistente conversacional ni para tool calling, agentes o razonamiento multi-paso.
- No incluye capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Moderación de contenido en plataformas con usuarios africanos: el modelo clasifica pares prompt-respuesta en las diez lenguas soportadas y permite filtrar respuestas inseguras antes de mostrarlas, con enrutamiento automático al experto adecuado según el idioma detectado.
- Evaluación de sistemas conversacionales multilingües: sirve como juez automático de seguridad en pipelines de evaluación de asistentes desplegados en suajili, hausa, yoruba u otras lenguas del conjunto, midiendo la tasa de respuestas inseguras por idioma.
- Investigación en moderación de bajos recursos: permite comparar el rendimiento de un enfoque MoE por familia lingüística frente a adaptadores únicos en lenguas con pocos datos anotados.
- Detección de respuestas inseguras en entornos de chat: integrado como filtro posterior a la generación, con una ventana de 256 tokens suficiente para prompts y respuestas cortas típicas de conversación.
- Auditoría de datasets y corpus: clasificación masiva de pares pregunta-respuesta para construir conjuntos de datos etiquetados por seguridad en lenguas africanas.
- Investigación sobre arquitecturas MoE aplicadas a PEFT: el repositorio sirve como referencia reproducible de enrutamiento por familia y escritura con adaptadores LoRA sobre un backbone de 4B.
- Análisis de seguridad por lengua en estudios comparativos: la evaluación independiente por idioma (120 ejemplos de desarrollo por lengua, 1.200 en total) facilita detectar qué lenguas presentan mayor tasa de errores.

## Benchmarks y rendimiento

La model card describe el protocolo de evaluación (conjunto de desarrollo de AfriGuard Task A, 120 ejemplos por lengua, 1.200 en total, con macro F1 y weighted F1), pero los resultados numéricos por lengua no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un backbone de 4B con adaptadores LoRA, la inferencia en precisión completa requiere del orden de 8-10 GB de VRAM, y en cuantización de 8 bits o 4 bits podría reducirse a unos 5-6 GB o 3-4 GB respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la documentación; por tamaño del backbone, cabría en GPU de consumo como RTX 3090 o RTX 4090, y en GPU de datacenter como A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: previsiblemente sí (backbone de 4B), aunque el autor no lo confirma.
- Opciones de despliegue: Hugging Face Transformers con PEFT (método indicado por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato PEFT con enrutamiento propio complica el uso directo en servidores de inferencia estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard-AfriQwen-MOE-Task-A | Backbone 4B + 3 adaptadores LoRA | 256 tokens | Clasificación binaria de seguridad en 10 lenguas africanas | MIT | Hugging Face (PEFT) |
| McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1 | 4B | No disponible | Modelo instructivo multilingüe africano | No disponible | Hugging Face |
| Modelos de moderación generalistas (p. ej. basados en Llama Guard) | No disponible | No disponible | Clasificación de seguridad multilingüe | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, tarea, licencia y disponibilidad.

## Limitaciones y advertencias

- Ventana de contexto muy corta (256 tokens): no apta para conversaciones largas ni documentos extensos; los pares prompt-respuesta deben caber en ese límite.
- Modelo especializado en clasificación: no debe usarse como asistente conversacional ni para generación de texto.
- No sustituye a revisores humanos en aplicaciones de alto riesgo; el autor lo indica explícitamente.
- No garantiza la detección de todas las expresiones dañinas o dependientes del contexto.
- El enrutamiento depende de conocer el idioma de entrada; errores en la detección de idioma pueden dirigir el ejemplo al experto equivocado.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un dataset anotado con directrices específicas, hereda los sesgos de anotación de AfriGuard.
- Riesgo de alucinación: limitado por ser un clasificador, pero la etiqueta puede ser incorrecta en casos ambiguos o de frontera.
- Restricciones de licencia: MIT, permite uso comercial con atribución; el backbone base puede tener condiciones propias no detalladas en la información disponible.
- Los resultados de evaluación por lengua no están publicados en la información disponible, lo que impide verificar el rendimiento real antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-a-MOE
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Dataset AfriGuard: https://huggingface.co/datasets/israel/AfriGuard
