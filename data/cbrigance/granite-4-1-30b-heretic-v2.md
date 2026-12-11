# cbrigance/granite-4.1-30b-heretic-v2

## Resumen

Granite-4.1-30b-heretic-v2 es un ajuste fino (fine-tune) del modelo IBM Granite 4.1 de 30 mil millones de parametros, publicado por el usuario cbrigance en Hugging Face. Se trata de una variante "abliterated" y "heretic": es decir, un modelo al que se le ha aplicado una tecnica de modificacion de pesos orientada a eliminar el comportamiento de rechazo (refusal) aprendido durante el alineamiento, de modo que responda a peticiones que el modelo original declinaria. El resultado es un modelo conversacional sin las salvaguardas tipicas, etiquetado explicitamente como "not-for-all-audiences".

El modelo hereda la arquitectura y el conocimiento del Granite 4.1 de IBM, un transformer denso de aproximadamente 28.900 millones de parametros con pesos en formato safetensors. El repositorio ocupa 57,7 GB, lo que corresponde a los pesos en precision completa o semi-precision. La licencia declarada es Apache 2.0, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia es acotada y muy especifica: interesa a investigadores que estudian el alineamiento, la supresion de rechazos y el comportamiento de modelos "sin censura", asi como a desarrolladores que necesitan un modelo base potente sin filtros para tareas de generacion creativa o de investigacion controlada. No es un modelo recomendado para produccion general ni para aplicaciones orientadas al usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de IBM Granite 4.1) |
| Parametros totales | 28.865.728.512 (~28,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.1-30b, un transformer denso de unos 28,9 mil millones de parametros. Sobre esa base se ha aplicado una intervencion de tipo "abliteration" (modificacion de direcciones de rechazo en el espacio de activaciones o pesos) combinada con el enfoque "heretic", orientado a reducir sistematicamente las respuestas de negativa sin reentrenar desde cero. No se dispone de informacion detallada sobre el dataset de ajuste, el numero de tokens empleados ni si hubo una fase de RLHF o DPO posterior; estos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica relevante no esta en la arquitectura, sino en la metodologia de supresion del alineamiento: se elimina o atenua la direccion de rechazo aprendida, preservando en teoria las capacidades genericas del modelo base. El resultado es un modelo conversacional que mantiene el conocimiento del Granite original pero con un sesgo claro hacia la ausencia de filtros. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general y respuesta a instrucciones heredadas del modelo base Granite 4.1.
- Generacion de codigo y matematicas (capacidades del base, no verificadas en esta variante).
- Comportamiento sin rechazo: responde a peticiones que el modelo original declinaria, incluyendo contenido sensible o para adultos.
- Soporte de tool calling / function calling: no confirmado en esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: el modelo permite estudiar como la abliteration afecta a la distribucion de respuestas y a la calidad general, comparandolo con el Granite 4.1 original en tareas controladas.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa adulta donde el modelo base aplicaria filtros de contenido.
- Evaluacion de robustez de filtros: usar el modelo como caso de prueba para medir la eficacia de clasificadores de seguridad y sistemas de moderacion.
- Red teaming y pruebas de seguridad: generar respuestas adversarias para entrenar y validar detectores de contenido danino en pipelines de moderacion.
- Analisis de sesgos y comportamiento: comparar las respuestas del modelo abliterated frente al base para cuantificar el efecto de la intervencion sobre sesgos y tono.
- Prototipado de chatbots de nicho: entornos controlados y con usuarios informados donde se requiere un tono sin restricciones, siempre con supervision humana y sin exposicion publica.
- Experimentacion academica con modelos de 30 B: servir como base para estudios que requieren un modelo denso de gran tamano sin capa de rechazo, en infraestructura de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 58 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 30-32 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 16-18 GB (cuantizaciones no confirmadas en el repo).
- GPU recomendadas: A100 80 GB, H100 80 GB, o multiples GPU consumer en paralelo.
- Cabe en GPU consumer: en 4 bits podria caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB), con contexto limitado; en precision completa no.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI para precision completa o semi-precision; llama.cpp u Ollama solo si se generan cuantizaciones GGUF (no confirmadas).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| cbrigance/granite-4.1-30b-heretic-v2 | ~28,9 B | no disponible | Apache 2.0 | Restringido (gated) | Fine-tune abliterated del Granite 4.1 |
| ibm-granite/granite-4.1-30b | ~28,9 B | no disponible | Apache 2.0 | Publico | Modelo base original con alineamiento |
| Otras variantes abliterated de 30 B | variable | variable | variable | variable | No disponible en la informacion proporcionada |

La comparacion directa mas relevante es con el propio modelo base: esta variante sacrifica las salvaguardas de alineamiento a cambio de eliminar rechazos, manteniendo en teoria el mismo tamano y licencia. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin salvaguardas: la abliteration elimina el comportamiento de rechazo, por lo que puede generar contenido danino, ofensivo o para adultos sin filtro.
- Etiquetado como "not-for-all-audiences": no apto para exposicion publica ni para aplicaciones orientadas a menores.
- Riesgo elevado de alucinacion y de respuestas inseguras al no existir capa de rechazo que frene peticiones problematicas.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es de descarga libre inmediata.
- Licencia Apache 2.0 declarada, pero el uso comercial conlleva responsabilidad legal sobre el contenido generado; conviene revisar las condiciones del acceso gated.
- Sin benchmarks publicados: no hay evidencia documentada de que las capacidades del base se preserven tras la intervencion.
- Comunidad minima: 4 descargas y 0 likes en el momento de la consulta, sin validacion externa.
- No recomendado para produccion general, atencion al cliente ni entornos donde se exija moderacion automatica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbrigance/granite-4.1-30b-heretic-v2
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-30b
- Paper de referencia citado (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
