# jiangfeng9850/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated

## Resumen

Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal Mistral Small 3.2 24B Instruct 2506, publicado por el usuario jiangfeng9850 en Hugging Face. El modelo base lo desarrolla Mistral AI y combina comprensión de texto e imagen con una arquitectura Mistral3 de tipo transformer denso de 24.011.361.280 parámetros. La modificacion consiste en aplicar tecnicas de abliteration (eliminacion de direcciones de activacion asociadas a rechazos) sobre la parte de texto, dejando la parte de vision sin procesar.

El modelo resuelve tareas de generacion de texto, razonamiento y vision-lenguaje (image-text-to-text) con una ventana de contexto amplia y soporte para 24 idiomas, entre ellos espanol, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, persa, indonesio, malayo, nepalí, polaco, rumano, serbio, sueco, turco, ucraniano, vietnamita, hindi y bengali. Es relevante porque ofrece una alternativa sin filtros de seguridad para investigacion sobre alineacion, evaluacion de sesgos y estudios de robustez, aunque con advertencias serias de uso responsable.

Al estar publicado bajo licencia Apache 2.0 y en formato safetensors con integracion para vLLM, es facil de desplegar en infraestructura propia. El repositorio ocupa 48 GB, coherente con pesos en precision bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (transformer denso multimodal, clase Mistral3ForConditionalGeneration) |
| Parametros totales | 24.011.361.280 (~24B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mistral3 del Mistral Small 3.2 24B Instruct 2506, un transformer denso multimodal que procesa entradas de texto e imagen y genera texto. La clase de implementacion es Mistral3ForConditionalGeneration, y el pipeline declarado es image-text-to-text. La parte de vision se mantiene intacta respecto al modelo base; la modificacion de abliteration se aplico unicamente al componente de texto.

La abliteration se realizo con la herramienta remove-refusals-with-transformers (Sumandora), una implementacion que elimina direcciones de rechazo sin emplear TransformerLens. El autor la describe como una implementacion cruda y de prueba de concepto. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en el modelo base. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en 24 idiomas.
- Comprension de imagen y texto combinados (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y analisis de escenas.
- Razonamiento y analisis de situaciones a partir de entradas visuales y textuales.
- Capacidad de seguir instrucciones complejas con system prompt personalizable (el repositorio incluye SYSTEM_PROMPT.txt).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.
- Comportamiento sin filtros de rechazo en la parte de texto (abliterated), orientado a investigacion sobre alineacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un LLM sin mecanismos de rechazo, comparando respuestas frente al modelo base Mistral Small 3.2 para analizar direcciones de activacion y sesgos.
- Evaluacion de robustez y red-teaming: util para generar respuestas a prompts adversarios en entornos controlados de laboratorio y medir la eficacia de filtros externos.
- Analisis de imagenes en investigacion: al conservar intacta la parte de vision, sirve para estudiar como la abliteration del texto afecta a tareas image-text-to-text.
- Generacion de texto en idiomas de baja representacion: con 24 idiomas soportados (incluidos nepalí, serbio, ucraniano, vietnamita, hindi y bengali) puede usarse en estudios comparativos de calidad multilingue.
- Experimentos de destilacion y ajuste fino: al estar bajo Apache 2.0 y en safetensors, se puede usar como punto de partida para fine-tuning en investigacion academica.
- Despliegue en entornos de investigacion con vLLM: el repositorio declara library_name vllm, lo que facilita servir el modelo en infraestructura propia para experimentos de throughput y latencia.
- Analisis de escenas visuales en prototipos: el ejemplo de la model card muestra analisis de una captura de juego con recomendaciones de accion, aplicable a prototipos de asistencia visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 24B parametros en bfloat16 se requieren aproximadamente 48 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache. En cuantizacion de 8 bits rondaria 24-26 GB; en 4 bits, 12-14 GB (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: A100 80GB, H100 80GB o H200 para bfloat16 completo; A100 40GB o L40S 48GB con cuantizacion 8 bits.
- GPU consumer: no cabe en RTX 4090 (24 GB) en bfloat16; podria caber en cuantizacion 4 bits con overhead ajustado, aunque no esta confirmado.
- Opciones de despliegue: vLLM (declarado en el repositorio), transformers con Mistral3ForConditionalGeneration y mistral_common para tokenizacion. Soporte de llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated | 24B | no disponible | texto + imagen | Apache 2.0 | Variante sin filtros de rechazo en texto |
| mistralai/Mistral-Small-3.2-24B-Instruct-2506 | 24B | no disponible | texto + imagen | Apache 2.0 | Modelo base con alineacion de seguridad |
| Otras variantes abliterated de Mistral Small | no disponible | no disponible | texto + imagen | no disponible | No se dispone de datos en la informacion |

La comparativa directa mas relevante es frente al modelo base Mistral Small 3.2 24B Instruct 2506, del que hereda arquitectura, tamano y capacidades multimodales, diferenciandose unicamente por la eliminacion de rechazos en el componente de texto.

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: el filtrado de seguridad se ha reducido significativamente, por lo que puede generar contenido inapropiado, ofensivo o peligroso. El propio autor advierte de que no es apto para todas las audiencias.
- No apto para entornos publicos, menores de edad ni aplicaciones que requieran alta seguridad.
- La abliteration solo se aplico a la parte de texto; la parte de vision no fue procesada, lo que puede generar comportamientos inconsistentes entre modalidades.
- Implementacion descrita por el autor como cruda y de prueba de concepto, sin garantias de calidad frente al modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las salidas sin filtros pueden incurrir en responsabilidades legales segun la jurisdiccion y el caso de uso.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- Longitud de contexto no disponible en la informacion proporcionada; conviene verificarla en la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jiangfeng9850/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Herramienta de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Politica de privacidad de Mistral: https://mistral.ai/terms/
