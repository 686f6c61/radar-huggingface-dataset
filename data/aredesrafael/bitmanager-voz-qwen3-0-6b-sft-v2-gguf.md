# aredesrafael/bitmanager-voz-qwen3-0.6b-sft-v2-gguf

## Resumen

Bitmanager-voz-qwen3-0.6b-sft-v2-gguf es un ajuste fino supervisado (SFT) del modelo Qwen3-0.6B de Alibaba, publicado por el usuario aredesrafael. El modelo está especializado en sugerir o rellenar formularios a partir de relatos hablados o escritos en portugués (brasileño), y sus respuestas se plantean explícitamente como sugerencias que una persona debe revisar antes de usarlas. Está pensado para ejecutarse en el propio dispositivo mediante llama.cpp o llama.rn, lo que lo orienta a aplicaciones móviles o de borde.

El modelo conserva la arquitectura del Qwen3-0.6B original, un transformer denso de aproximadamente 596 millones de parámetros, pero se distribuye únicamente en formato GGUF cuantizado Q8_0 (un único archivo de unos 0,6 GB). La licencia es Apache-2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es acotada: se trata de un modelo de nicho, con 198 descargas y 1 like en el momento de la consulta, orientado a un caso de uso muy concreto (extracción y estructuración de datos de formularios a partir de lenguaje natural en portugués) y a un despliegue local de bajos recursos. No sustituye a modelos generalistas de mayor tamaño, sino que cubre una tarea específica en el dominio de la voz y la captura de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | Portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 596 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) orientado a la tarea de sugerir o rellenar formularios a partir de relatos en portugués, según indica la model card. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset de SFT ni si se emplearon técnicas adicionales como RLHF o DPO.

La model card no documenta innovaciones técnicas específicas del ajuste (por ejemplo, decodificación especulativa, atención lineal o modos de razonamiento). El único artefacto publicado es el archivo GGUF cuantizado en Q8_0, con SHA-256 `fe67fa35fe4e794e9f729d701a22e27ef7a783bb5ed129e65d8bd635494f9005`, preparado para inferencia con llama.cpp o llama.rn.

## Capacidades

- Generación de texto conversacional en portugués, orientada a la tarea de formularios.
- Sugerencia y rellenado de campos de formulario a partir de relatos hablados o escritos.
- Salida planteada como propuesta para revisión humana, no como dato definitivo.
- Ejecución local en dispositivo mediante llama.cpp o llama.rn.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas al portugués según la metadata del modelo.

## Casos de uso

- Captura de datos en aplicaciones móviles: el modelo recibe la transcripción de un relato oral del usuario y propone valores para los campos de un formulario, que la persona revisa y confirma antes de guardar.
- Triaje de admisión en servicios públicos o sanitarios: a partir de la descripción libre del usuario en portugués, se sugieren campos como motivo de consulta o datos de contacto para su validación por el personal.
- Asistentes de voz en el borde: al ejecutarse con llama.rn en el propio dispositivo, permite rellenar formularios sin enviar datos personales a un servidor.
- Digitalización de encuestas de campo: el encuestador dicta las respuestas y el modelo las estructura en los campos correspondientes para revisión posterior.
- Prellenado de solicitudes en banca o seguros: el cliente describe su caso por voz y el modelo propone los campos del formulario, reduciendo la introducción manual.
- Prototipado de pipelines de extracción de información: sirve como componente ligero en pruebas de concepto de captura estructurada de datos en portugués con recursos mínimos.
- Aplicaciones offline de bajo consumo: su tamaño (0,6 GB en Q8_0) permite desplegarlo en dispositivos con poca memoria, útil en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa aproximadamente 0,6 GB, por lo que la inferencia requiere del orden de 1 GB de memoria, incluyendo overhead de contexto y runtime (estimación, no dato publicado).
- GPU recomendadas: al ser un modelo de 0,6 mil millones de parámetros, puede ejecutarse en CPU y en GPUs de consumo; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, por su tamaño reducido, aunque no se detallan modelos concretos ni requisitos mínimos.
- Opciones de despliegue: llama.cpp y llama.rn (indicados en la model card); también es compatible con endpoints según los tags.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| bitmanager-voz-qwen3-0.6b-sft-v2-gguf | 596 M | no disponible | Apache-2.0 | GGUF (Q8_0) | SFT para formularios en portugués |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible | Apache-2.0 | safetensors, GGUF | Modelo generalista multilingüe del que deriva |
| Alternativas de 0,5-1 B para extracción de datos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos publicados |

## Limitaciones y advertencias

- Modelo de nicho: entrenado para una tarea concreta (formularios en portugués) y no para uso generalista.
- Idioma limitado al portugués; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación: al proponer valores de formulario, puede generar datos inexistentes o incorrectos; la propia model card indica que las respuestas son sugerencias para revisión humana.
- No se documentan sesgos conocidos, pero al derivar de un modelo base generalista puede heredar sesgos de Qwen3-0.6B.
- Longitud de contexto no disponible; no se recomienda su uso en conversaciones o documentos largos sin verificación previa.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar la atribución y cumplir las condiciones de la licencia.
- Para producción: requiere validación humana obligatoria de las salidas y pruebas específicas en el dominio de formularios objetivo.
- No se documentan garantías de precisión, calibración ni robustez ante entradas ruidosas (por ejemplo, transcripciones ASR con errores).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aredesrafael/bitmanager-voz-qwen3-0.6b-sft-v2-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
