# mostwanted002/inkling-2-mini-uncensored-iq4r

## Resumen

Inkling-2-Mini-Uncensored-IQ4R es una cuantización en formato RAD (Radiance) del modelo OpenUncensored/Inkling-2-Mini-Uncensored, publicada por el usuario mostwanted002. No se trata de un modelo entrenado desde cero, sino de un artefacto de pesos cuantizados destinado al motor de inferencia Radiance. La model card es extremadamente escueta: únicamente declara la licencia Apache 2.0 y el modelo base, sin aportar información sobre arquitectura, tamaño, contexto ni datos de entrenamiento.

El modelo base pertenece a la familia "Inkling-2-Mini-Uncensored", orientada a la generación de texto sin los filtros de alineación habituales. El sufijo IQ4R sugiere una cuantización de 4 bits del tipo IQ (importante para el despliegue en hardware con VRAM limitada), aunque el autor no documenta el esquema exacto ni el tamaño resultante.

La relevancia de esta ficha es limitada y fundamentalmente práctica: sirve para identificar el artefacto, su licencia y su formato, pero no permite evaluar capacidades reales. Cualquier decisión de producción debería basarse en la ficha del modelo base, no en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base OpenUncensored/Inkling-2-Mini-Uncensored) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4R (4 bits, formato RAD para el motor Radiance) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RAD (Radiance inference engine containers) |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura del modelo base en la documentación disponible. Por la denominación "Mini" y el sufijo de cuantización de 4 bits, se infiere un modelo de tamaño reducido, pero no se confirma ni el número de parámetros, ni si emplea un transformer denso o una arquitectura MoE, ni la longitud de contexto nativa.

Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. El único dato técnico verificable es el proceso de cuantización: el repositorio contiene contenedores RAD para el motor Radiance, un formato propietario de ese runtime que no es directamente compatible con llama.cpp, vLLM o Transformers sin conversión previa.

## Capacidades

- Generación de texto: capacidad esperada por herencia del modelo base, sin verificación independiente.
- Modo sin censura: el nombre del modelo base indica un ajuste orientado a reducir rechazos y filtros de alineación.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingües: no disponible.
- Visión, audio o modo thinking: no disponible.

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar el comportamiento de un modelo "uncensored" frente a uno alineado, comparando tasas de rechazo y sesgos en respuestas.
- Evaluación de cuantización IQ4R: sirve para medir la degradación de calidad de una cuantización de 4 bits frente a los pesos originales en tareas de generación libre.
- Pruebas del motor Radiance: al ser un contenedor específico de ese runtime, es útil para validar el pipeline de carga, inferencia y throughput de Radiance antes de desplegar modelos mayores.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo donde los filtros de seguridad del modelo base resultan limitantes.
- Experimentación con prompts adversarios: análisis de robustez y de fronteras de seguridad en entornos controlados de red teaming.
- Prototipado local en hardware modesto: una cuantización de 4 bits facilita ejecutar el modelo en GPU de consumo, siempre que el runtime Radiance esté disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; una cuantización de 4 bits de un modelo "Mini" suele requerir entre 4 y 8 GB, pero el número de parámetros no está documentado.
- GPU recomendadas: no disponible.
- GPU de consumo: probablemente compatible con tarjetas de 8-12 GB (RTX 3060, 4060, 4070), sin confirmación oficial.
- Opciones de despliegue: exclusivamente el motor Radiance, dado el formato RAD de los pesos; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-IQ4R | no disponible | no disponible | Apache 2.0 | RAD | Cuantización 4 bits para Radiance |
| OpenUncensored/Inkling-2-Mini-Uncensored | no disponible | no disponible | no disponible | no disponible | Modelo base sin cuantizar |
| Alternativas equivalentes | no disponible | no disponible | no disponible | no disponible | No se identifican modelos comparables en la información disponible |

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe arquitectura, datos, contexto ni evaluación, lo que impide validar su comportamiento en producción.
- Riesgo de alucinación elevado: al ser un ajuste "uncensored", la ausencia de alineación puede aumentar la generación de contenido falso presentado con seguridad.
- Sesgos no auditados: no hay información sobre el dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Contenido potencialmente dañino: la orientación sin censura implica que el modelo puede producir respuestas ofensivas, ilegales o peligrosas sin rechazo.
- Licencia Apache 2.0 declarada, pero el modelo base no documenta su propia licencia; conviene verificar la cadena de licencias antes de uso comercial.
- Dependencia de un runtime específico: los pesos RAD solo funcionan con Radiance, lo que limita la portabilidad y la integración en stacks estándar.
- Sin señales de adopción: cero descargas y cero likes en el momento de la consulta, sin comunidad que valide su calidad.
- Idiomas soportados desconocidos: no se puede garantizar un rendimiento aceptable en castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mostwanted002/inkling-2-mini-uncensored-iq4r
- Modelo base: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
