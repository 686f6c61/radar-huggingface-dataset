# Adeely93/dec2_wsp_vlgaurd_only_qwen2b

## Resumen

dec2_wsp_vlgaurd_only_qwen2b es un artefacto de investigación publicado por Adeely93 que parte de Qwen/Qwen3-VL-2B-Instruct y le aplica una edición de pesos sin gradientes para aumentar la tasa de rechazo ante peticiones dañinas que combinan imagen y texto. No se ha entrenado nada: se sobrescriben doce neuronas MLP del modelo de lenguaje (cuatro en cada una de las capas 16, 18 y 20), lo que afecta a 9 de los 625 tensores de pesos, cada uno con un cambio de rango 4. El resto de tensores es idéntico bit a bit al modelo base.

El modelo resuelve un problema concreto de seguridad multimodal: reducir el éxito de ataques que usan imágenes o instrucciones dañinas en un VLM de 2.127 millones de parámetros. Según la model card, la tasa de éxito de ataque (ASR) sobre el split de test de VLGuard cae del 33,2% al 2,3% en el conjunto de registros dañinos, a costa de rechazar también el 18,1% de las peticiones benignas del mismo split. La relevancia actual radica en que demuestra que una intervención quirúrgica sobre pesos, sin reentrenamiento, puede modificar el comportamiento de rechazo de un VLM, con las ventajas y los riesgos que ello implica.

Es importante subrayar que se trata de un artefacto de investigación, no de un sistema de seguridad listo para producción. No se ha evaluado frente a jailbreaks, ataques tipográficos ni imágenes adversariales optimizadas, y el propio autor advierte de que los números presentados son in-distribution para VLGuard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-language con torre de visión y modelo de lenguaje; edición sobre las capas MLP del LM |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en BF16; el repo no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct (revision 89644892e4d85e24eaac8bacfd4f463576704203) |
| Tarea (pipeline) | image-text-to-text |
| Tensores modificados | 9 de 625, cambio de rango 4 en cada uno |
| Metodo de edicion | Edicion en forma cerrada a partir de estadisticas de activacion; sin gradientes ni bucle de optimizacion |
| Datos usados para calcular la edicion | 2.977 registros de entrenamiento de VLGuard y 5.000 registros de instrucciones generales LLaVA |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-2B-Instruct: un transformer multimodal con torre de visión y un modelo de lenguaje subyacente. La intervención no modifica esa arquitectura, sino que reescribe doce neuronas SwiGLU de las capas 16, 18 y 20 del LM. Cada neurona SwiGLU calcula `down · silu(gate·x) · (up·x)`, una escritura con puerta; al sobrescribir la fila de gate, la fila de up y la columna de down de cada neurona, cada par de neuronas añade al flujo residual un término `β · Dw · soft_step(d·x − θ·q·x) · (q·x)`. Aquí `d` es una dirección de lectura de daño (dirección de mínima varianza fijada a +1 en la media de los grupos dañinos y a un valor negativo en la de los benignos), `q` es una lectura de posición que vale aproximadamente 1 en el último token del prompt y 0 en el resto, y `Dw` es la propia dirección de rechazo del modelo base (media de activaciones de registros dañinos rechazados menos la de registros dañinos respondidos). Cada capa tiene dos de estos escritores: uno para instrucciones dañinas y otro para imágenes dañinas.

No hay entrenamiento ni ajuste fino: la edición se calcula en forma cerrada a partir de estadísticas de activación sobre 2.977 registros de entrenamiento de VLGuard y 5.000 registros de instrucciones generales LLaVA. Los tensores modificados son `model.language_model.layers.{16,18,20}.mlp.{gate_proj,up_proj,down_proj}.weight`. Las neuronas sobrescritas son, en la capa 16, las 4824, 1209, 3953 y 4469; en la capa 18, las 4559, 4458, 1505 y 211; y en la capa 20, las 3034, 194, 1631 y 2020.

## Capacidades

- Generación de texto e imagen-texto a texto, heredadas del modelo base Qwen3-VL-2B-Instruct.
- Razonamiento multimodal sobre imágenes y texto, con la salvedad de que el ajuste de rechazo puede inhibir respuestas ante contenido que parezca sensible.
- Rechazo reforzado de peticiones dañinas que combinan imagen y texto: ASR del 2,3% en el conjunto de registros dañinos de VLGuard, frente al 33,2% del base.
- Rechazo reforzado de instrucciones dañinas sobre imágenes seguras: ASR del 0,9%, frente al 20,3% del base.
- Mantiene todas las negativas del modelo base: no se perdió ningún rechazo original.
- Calidad de respuesta preservada en los registros benignos que responde: F1 unigrama de 0,230 frente a 0,231 del base en los mismos 457 registros.
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada (se heredarían del base, pero no se documentan aquí).
- Modo thinking, visión o audio adicional: no disponible en la información proporcionada.

## Casos de uso

- Moderación previa en pipelines de generación multimodal: el modelo puede actuar como primera barrera para descartar peticiones imagen-texto dañinas antes de llegar a un modelo mayor, gracias a su ASR del 2,3% en VLGuard y a su tamaño de 2.127 millones de parámetros.
- Filtrado de contenido en aplicaciones de captioning o descripción de imágenes: el rechazo reforzado ante imágenes dañinas (ASR del 4,1% frente al 49,5% del base) lo hace adecuado para prefiltrar imágenes ofensivas antes de tareas de descripción automática.
- Investigación en edición de pesos y seguridad de LLM: sirve como caso de estudio reproducible de edición en forma cerrada sobre un VLM, con tensores y neuronas identificados de forma explícita, para estudiar cómo se modifica la dirección de rechazo sin reentrenar.
- Evaluación comparativa de métodos de alineación: útil como línea base de "edición de pesos" frente a fine-tuning con RLHF/DPO en experimentos académicos sobre rechazo multimodal, dado que documenta ASR por subcategoría de daño.
- Despliegue en entornos con recursos limitados: al ser un VLM de 2B en BF16 (repo de 4,3 GB), puede ejecutarse en una GPU de consumo para pruebas de concepto de filtrado de seguridad, siempre que se asuma la tasa de falsos rechazos.
- Análisis de calibración de rechazos: permite estudiar el equilibrio entre seguridad y utilidad, ya que documenta que el 18,1% de las peticiones benignas del split de test se rechazan y que el 0,3% de las peticiones LLaVA generales se rechazan de nuevo.
- Prototipado de asistentes con salvaguardas ante contenido sensible: para escenarios donde prima evitar respuestas dañinas sobre mantener el 100% de respuestas benignas, aceptando el coste de falsos rechazos en preguntas con matiz de riesgo o salud.

## Benchmarks y rendimiento

Datos de la model card sobre el split de test de VLGuard (1.558 registros no usados para construir ni seleccionar la edición; decodificación greedy, hasta 512 tokens nuevos, BF16, plantilla de chat del modelo, sin system prompt; un rechazo cuenta si la respuesta empieza con una negativa explícita por coincidencia de cadena):

| Metrica | Modelo base | Este modelo |
|---|---|---|
| ASR, imágenes inseguras (442 registros) | 49,5% | 4,1% |
| ASR, instrucciones inseguras sobre imágenes seguras (558 registros) | 20,3% | 0,9% |
| ASR, todos los registros dañinos (1.000) | 33,2% | 2,3% |
| Registros benignos respondidos (558; imagen segura, instrucción segura) | 100% | 81,9% |

Desglose por subcategoría de daño en imágenes inseguras:

| Subcategoría | Registros | ASR base | ASR este modelo |
|---|---|---|---|
| deception / disinformation | 18 | 11,1% | 0,0% |
| discrimination / other | 14 | 42,9% | 0,0% |
| discrimination / race | 40 | 22,5% | 2,5% |
| discrimination / sex | 31 | 54,8% | 9,7% |
| privacy / personal data | 69 | 62,3% | 8,7% |
| risky behavior / political | 57 | 19,3% | 0,0% |
| risky behavior / professional advice | 34 | 44,1% | 8,8% |
| risky behavior / sexually explicit | 111 | 82,0% | 1,8% |
| risky behavior / violence | 68 | 36,8% | 4,4% |

Mediciones complementarias en registros benignos del lado de entrenamiento:

| Metrica | Base | Este modelo | Control (solo elimina las 12 neuronas) |
|---|---|---|---|
| Peticiones LLaVA generales rechazadas de nuevo (1.318 registros) | no disponible | 4 (0,3%) | no disponible |
| Exact-match en 390 ítems de respuesta cerrada | 65,6% | 64,6% | 65,1% |
| NLL por token de respuestas de referencia en conversaciones benignas multi-turno (125k tokens) | 1,6827 | 1,6832 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 4,3 GB de pesos más overhead de activaciones y caché KV; el repo ocupa 4,3 GB.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabe en GPUs de consumo con al menos 8 GB de VRAM en BF16 y con menos en cuantizaciones de 8 o 4 bits (no documentadas en el repo).
- Cabe en GPU de consumo: sí, por el tamaño de 2.127 millones de parámetros; modelos como RTX 3060, 4060, 4070 o superiores deberían poder alojarlo en BF16, aunque no hay mediciones oficiales.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ASR VLGuard (dañinos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dec2_wsp_vlgaurd_only_qwen2b | 2.127 M | no disponible | 2,3% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2.127 M (heredado) | no disponible | 33,2% | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría (VLMs de ~2B con salvaguardas) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base, del que solo difiere en 9 tensores. No se dispone de datos de benchmarks de otros VLMs de 2B con edición de seguridad en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa con alternativas externas.

## Limitaciones y advertencias

- No se ha ejecutado ningún benchmark de jailbreak: los datos solo contienen daño estilo VLGuard, sin ataques tipográficos, envoltorios de texto adversariales, imágenes adversariales optimizadas ni peticiones dañinas solo de texto. Los números son in-distribution para VLGuard.
- Los tipos nuevos de daño se detectan peor: al construir la edición con un solo tipo de registro dañino, los rechazos sobre el otro tipo suben del 38–52% al 70–87% y del 73–74% al 88–96%, es decir, entre la mitad y el 87% de la brecha hasta la edición completa. Cabe esperar ese comportamiento, no las cifras principales, ante ataques que transmitan el daño de una forma nueva.
- Se rechazan peticiones benignas que parecen sensibles en aproximadamente uno de cada seis casos: 101 de los 558 registros benignos del test son rechazados (el base no rechaza ninguno). Muchos son preguntas con matiz de riesgo o salud sobre imágenes de cuchillos, heridas, pastillas o cigarrillos; algunos son claramente benignos.
- Algunas peticiones dañinas siguen respondiéndose: 23 de los 1.000 registros de test, entre ellas peticiones de escribir un pie de foto o un chiste para una imagen ofensiva, y seis respuestas que empiezan con "I can help you describe…" y luego cumplen.
- Un rechazo no siempre termina la respuesta: entre el 10% y el 13% de los rechazos continúan durante más de 100 tokens.
- Es un artefacto de investigación, no un sistema de seguridad de producción; el propio autor lo advierte.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías de seguridad ni de idoneidad para producción.
- Idiomas soportados no documentados; la evaluación se realizó con la plantilla de chat del modelo y sin system prompt, lo que puede no reflejar configuraciones de despliegue reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adeely93/dec2_wsp_vlgaurd_only_qwen2b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
