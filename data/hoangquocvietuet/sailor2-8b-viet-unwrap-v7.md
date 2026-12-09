# hoangquocvietuet/sailor2-8b-viet-unwrap-v7

## Resumen

sailor2-8b-viet-unwrap-v7 es un adaptador QLoRA de investigación sobre el modelo base sail/Sailor2-8B-Chat, desarrollado por el usuario hoangquocvietuet dentro de una línea de trabajo denominada "White Circle Halo". Su propósito es reescribir texto en vietnamita que suena generado por máquina para que lea como escrito por una persona nativa, preservando íntegramente hechos, cifras, nombres propios y citas.

El adaptador implementa dos contratos de prompt sobre un mismo conjunto de pesos: un modo de reparación (repair) que edita únicamente los fragmentos con tono artificial y mantiene la estructura del párrafo, y un modo de reescritura (rewrite) que puede reestructurar libremente frases, fusionar o dividir oraciones y eliminar fórmulas de relleno. Cubre seis registros: narrativo, noticias, blog, foro, publicación en redes sociales y comentario en redes sociales.

Es relevante por su enfoque especializado: en lugar de un modelo generalista, se trata de un adaptador ligero (0,4 GB de repositorio) que se acopla a un modelo de 8B y resuelve una tarea muy concreta de posedición estilística para vietnamita, un idioma con menor cobertura en herramientas de calidad de texto. No está pensado para traducción, resumen, verificación de hechos ni generación desde cero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QLoRA) sobre transformer decoder-only (base Sailor2-8B-Chat) |
| Parámetros totales | No disponible (adaptador; el modelo base es de 8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Carga en 4 bits con bitsandbytes (nf4, compute bfloat16); el adaptador se entrena con QLoRA |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en bfloat16 o cuantizado |

## Arquitectura y entrenamiento

El adaptador se construye mediante QLoRA sobre sail/Sailor2-8B-Chat, un modelo conversacional de 8B parámetros. El repositorio contiene únicamente los pesos del adaptador (0,4 GB), que se cargan con la librería peft junto al modelo base. La innovación principal no es arquitectónica sino de diseño de datos y de contratos de prompt: un mismo adaptador se entrena con dos plantillas de instrucción distintas (reparación y reescritura) que comparten pesos, de modo que el modo se selecciona en tiempo de inferencia cambiando el turno de usuario.

El entrenamiento utiliza dos contratos de prompt definidos en los ficheros prompt.py y prompt_rewrite.py del autor, con delimitadores literales para el borrador de entrada. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información no está disponible. La evaluación se realizó con decodificación greedy y max_new_tokens=400.

## Capacidades

- Reescritura estilística de texto en vietnamita para eliminar el tono "de máquina".
- Modo repair: edita solo los fragmentos artificiales y conserva estructura, hechos, cifras y nombres; devuelve sin cambios el texto que ya es natural.
- Modo rewrite: reestructura libremente (fusiona, divide, elimina saludos y relleno) manteniendo todo el contenido factual.
- Cobertura de seis registros: văn kể (narrativo), tin báo (noticias), blog chia sẻ, diễn đàn (foro), bài đăng mạng xã hội (publicación social) y bình luận mạng xã hội (comentario social).
- Preservación de coloquialismos, jerga de red y abreviaturas en los registros sociales.
- Generación de texto conversacional (pipeline text-generation) heredada del modelo base.
- No soporta de forma declarada tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Posedición de borradores generados por LLM: se pasa un párrafo redactado por otro modelo en vietnamita al modo repair para humanizar solo las partes artificiales, manteniendo intactos datos y estructura; adecuado porque el adaptador fue entrenado explícitamente para no alterar hechos.
- Limpieza de contenido editorial en medios: el modo rewrite permite eliminar preámbulos, saludos y frases huecas de textos de tipo tin báo antes de publicación, conservando cifras y citas.
- Moderación de calidad en plataformas de contenido: detectar y corregir automáticamente publicaciones y comentarios que suenan generados por máquina, con el registro social-comment que preserva jerga y abreviaturas.
- Generación de contenido para blogs y foros: reescribir aportaciones de usuarios o textos de comunidad para que suenen naturales sin cambiar la opinión del autor, gracias a la nota de registro que instruye mantener el punto de vista.
- Integración en pipelines de publicación: el adaptador se carga en 4 bits junto al modelo base y puede insertarse como paso de posprocesado en un flujo de generación de contenido en vietnamita.
- Normalización de voz de marca: unificar el estilo de textos producidos por distintos generadores cuyo tono no se controla, aplicando el modo repair sobre cada borrador.
- Investigación sobre calidad de texto en vietnamita: servir como componente de referencia para estudiar la frontera entre texto natural y texto generado en un idioma de recursos medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que la evaluación se realizó con decodificación greedy y max_new_tokens=400, sin cifras de MMLU, HumanEval, GSM8K ni métricas específicas de reescritura.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa 0,4 GB; con el modelo base de 8B en bfloat16 se requieren aproximadamente 16 GB, y en 4 bits (nf4) alrededor de 5-6 GB.
- GPU recomendadas: A100, H100 o L40S para bfloat16 con margen; RTX 4090 (24 GB) para bfloat16; RTX 3090/4080 para carga en 4 bits.
- Cabe en GPU de consumo: sí, con cuantización 4 bits en tarjetas de 8 GB o más; en bfloat16 requiere 16 GB o más.
- Opciones de despliegue: transformers + peft (soporte oficial en la model card), con posibilidad de fusión del adaptador para usar vLLM o TGI; llama.cpp y Ollama requerirían conversión a GGUF del modelo fusionado, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sailor2-8b-viet-unwrap-v7 | Adaptador QLoRA sobre Sailor2-8B-Chat | 8B (base) | No disponible | Apache 2.0 | Hugging Face |
| sail/Sailor2-8B-Chat | Modelo base conversacional | 8B | No disponible | No disponible en la información | Hugging Face |
| Modelos generalistas de reescritura en vietnamita | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Solo admite vietnamita; no es multilingüe.
- No sirve para traducción, resumen, verificación de hechos ni redacción de contenido nuevo desde un brief: edita o reestructura un borrador, no lo valida.
- Riesgo de alteración inadvertida de hechos, cifras o nombres si el prompt no respeta el contrato de entrenamiento; se recomienda usar exactamente las plantillas prompt.py y prompt_rewrite.py.
- Es un adaptador de investigación de la línea "White Circle Halo", no la entrada evaluada en competición (que es la versión 3b); su robustez en producción no está validada.
- Cero descargas y cero likes en el momento de la consulta, sin evidencia de uso comunitario.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Sailor2-8B-Chat, no indicada en la información disponible.
- Sin datos publicados sobre sesgos, alucinación o comportamiento fuera de distribución.
- El repositorio no incluye pesos del modelo base; es necesario descargarlo por separado.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/hoangquocvietuet/sailor2-8b-viet-unwrap-v7
- Modelo base: https://huggingface.co/sail/Sailor2-8B-Chat
