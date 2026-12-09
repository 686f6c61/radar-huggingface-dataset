# alfaplus/tegami-27B-qw38

## Resumen

Tegami-27B es un adaptador LoRA entrenado con QLoRA sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario alfaplus. Su propósito es especializar al modelo en la redacción de correos electrónicos de negocios en japonés con registro formal correcto (keigo o 敬語), incluyendo bloque de destinatario (宛名), distinción de registro interno frente a externo, ajuste de línea a unos 30 caracteres de ancho completo y firma (署名). El adaptador busca resolver un problema concreto: que el modelo no convierta en exceso de formalidad mensajes casuales cuando no se requiere cortesía empresarial.

La relevancia del proyecto reside en su enfoque de evaluación mecánica: el autor publica el arnés de evaluación que produjo cada métrica, basado en comprobaciones de expresiones regulares y análisis sintáctico (doble keigo, formato de dirección, desajuste de registro, ancho de línea, contaminación markdown), sin juez LLM ni valoraciones subjetivas. El adaptador se distribuye bajo licencia Apache 2.0 y está pensado para ser utilizado con indicaciones en japonés, idioma en el que se entrenó íntegramente.

El repositorio ocupa 0,5 GB y contiene únicamente los pesos del adaptador PEFT en formato safetensors, no el modelo base completo. El modelo base, Qwen3.8-27B, es un transformer de 27.000 millones de parámetros; el adaptador añade un delta de bajo rango sobre él. La fecha de creación del repositorio es el 30 de agosto de 2026 y la última actualización el 23 de octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer Qwen3.8-27B |
| Parametros totales | no disponible (adaptador PEFT; el modelo base declara 27B en su nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | no disponible (el adaptador se entrenó con QLoRA; el repo no detalla cuantizaciones de inferencia) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo PEFT entrenado mediante QLoRA sobre Qwen/Qwen3.8-27B. No se especifican en la información disponible el rango del adaptador, los módulos objetivo, la tasa de aprendizaje ni el número exacto de pasos de entrenamiento. El conjunto de datos de entrenamiento es enteramente en japonés y está compuesto por escenas de correo empresarial con pools de identidades (remitente y destinatario) separados entre entrenamiento, evaluación y conjuntos de prueba retenidos.

La innovación técnica principal no está en la arquitectura sino en el diseño de los datos y en el protocolo de evaluación. El autor documenta tres versiones del adaptador (v1.1, v1.2 y v1.3, esta última la publicada) y describe que el salto de calidad se logró corrigiendo los datos, no aumentando el rango del adaptador. Se introdujo un mecanismo para evitar la fabricación de identidades: el remitente se toma de un mensaje de sistema y, si no se proporciona, el modelo escribe 〇〇 como marcador de relleno; el destinatario recurre a fórmulas genéricas como 「ご担当者様」, 「各位」 o 「御中」 cuando no se da un nombre. Además, se entrenó una "axis negativa" explícita para que un mensaje casual no salga sobreformalizado. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre datos de correo.

## Capacidades

- Generación de correos electrónicos de negocios en japonés con estructura completa: asunto (件名), bloque de destinatario (宛名), cuerpo, lista de puntos y firma (署名).
- Uso correcto de keigo (敬語), incluyendo la distinción entre lenguaje honorífico (尊敬語), humilde (謙譲語) y cortés (丁寧語).
- Detección y corrección de doble keigo (二重敬語) en textos proporcionados por el usuario, con explicación de la corrección y propuesta de versión revisada.
- Diferenciación de registro interno frente a externo (社内/社外), adaptando el grado de formalidad según el destinatario.
- Ajuste de línea a aproximadamente 30 caracteres de ancho completo, adecuado para correo electrónico japonés.
- No sobreformaliza mensajes casuales: la axis negativa mide que una comunicación informal no reciba tratamiento empresarial.
- Conservación de capacidades generales: el autor reporta un 100% en la axis de preservación (preguntas y respuestas generales y razonamiento) tanto en el modelo base como con el adaptador.
- Capacidad multilingüe limitada a japonés e inglés; el rendimiento declarado se centra en japonés.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Redacción de correos internos de escalado: el adaptador genera un mensaje a un superior para reportar una solicitud de un cliente y pedir decisión, con asunto, contexto, puntos clave y fecha límite, como se muestra en el ejemplo de la model card con la solicitud de adelanto de entrega del equipo QC-70.
- Corrección de keigo en comunicaciones externas: se le pasa un borrador y devuelve las correcciones de doble keigo con explicación gramatical y el texto revisado, útil para departamentos sin revisores nativos.
- Comunicaciones con clientes y proveedores: redacción de correos de respuesta a solicitudes comerciales manteniendo el registro externo y las fórmulas de cortesía adecuadas (お世話になっております, 恐れ入りますが).
- Plantillas de correo para equipos de ventas: generación de mensajes con bloque de destinatario y firma consistentes, reduciendo la variabilidad entre empleados.
- Formación lingüística interna: uso del adaptador como herramienta didáctica para mostrar la diferencia entre un mensaje casual y uno empresarial, aprovechando la axis negativa que impide sobreformalizar.
- Automatización de notificaciones internas: generación de avisos y reportes internos con formato de correo japonés a partir de datos estructurados, siempre que se proporcione el remitente mediante mensaje de sistema.
- Localización de comunicaciones corporativas: adaptación de mensajes en inglés a correo empresarial japonés con registro correcto, dado el soporte declarado de ambos idiomas.

## Benchmarks y rendimiento

Resultados publicados por el autor, con decodificación greedy y evaluación mediante `eval/jp_bizmail_check.py`, que incluye una comprobación de fabricación de identidades (cualquier nombre de persona o empresa que no aparezca en la entrada cuenta como fallo).

| Eje | Qué comprueba | Qwen3.8-27B base | + LoRA Tegami |
|---|---|---:|---:|
| Positivo, en distribución | keigo y formato de correo correctos, sin nombres inventados | 15,6% | 86,7% |
| Positivo, escenarios nuevos | igual, sobre escenas no vistas | 0,0% | 76,5% |
| Negativo (veto) | un mensaje casual no se sobreformaliza | 80–94% | 100% |
| Preservación | preguntas generales y razonamiento siguen funcionando | 100% | 100% |
| Identidades fabricadas | nombres de empresa o persona inventados (menor es mejor) | 0 | 2/45 y 1/24 |

Evolución entre versiones del adaptador (fabricaciones contadas como fallos):

| Métrica | v1.1 | v1.2 | v1.3 (esta versión) |
|---|---:|---:|---:|
| Positivo en distribución | 55,6% | 73,3% | 86,7% |
| Identidades fabricadas (en distribución / wild2) | 23 / 11 | 13 / 5 | 2 / 1 |

Los conjuntos de prueba son `eval_probes` (72 casos) y `eval_disjoint` para el eje en distribución, y `wild2_probes` (24 casos) para escenarios nuevos, disjuntos del entrenamiento, de la evaluación y del primer conjunto retenido. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB en disco; requiere cargar además el modelo base Qwen3.8-27B, por lo que la VRAM necesaria es la del modelo base, no la del adaptador.
- VRAM estimada para inferencia del modelo base: no disponible en la información proporcionada; depende de la cuantización elegida y del backend.
- GPU recomendadas: no disponible; al tratarse de un modelo de 27B, se requiere hardware de gama alta o cuantización agresiva para GPU de consumo, pero la información no detalla modelos concretos.
- No se confirma que quepa en GPU de consumo con las cuantizaciones habituales; el autor no publica estimaciones de VRAM.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores LoRA comparables de correo empresarial japonés en la documentación proporcionada. La comparación más directa disponible es con el propio modelo base sin adaptador, que se incluye en la tabla de benchmarks anterior.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tegami-27B (adaptador) | no disponible (base 27B) | no disponible | Apache 2.0 | Hugging Face, 32 descargas |
| Qwen3.8-27B (base) | 27B (según nombre) | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Fabricación residual de nombres de empresa: si la indicación no nombra al cliente, el modelo puede inventar uno. El autor lo reconoce como límite conocido y recomienda nombrar siempre la empresa. Se midieron 2 fabricaciones en 45 casos en distribución y 1 en 24 en el conjunto wild2.
- El rendimiento está medido exclusivamente en japonés; el soporte de inglés se declara pero no se cuantifica.
- Los resultados proceden del arnés de evaluación del propio autor, con comprobaciones mecánicas de expresiones regulares y análisis sintáctico; no hay evaluación por jueces LLM ni benchmarks estándar independientes.
- Las métricas de la axis positiva en escenarios nuevos (76,5%) son inferiores a las de en distribución (86,7%), lo que indica degradación ante escenas no vistas.
- Riesgo de alucinación en contenido factual del correo (fechas, cifras, nombres de productos) no evaluado por el arnés, que solo comprueba formato, keigo y fabricación de identidades.
- El adaptador requiere el modelo base Qwen3.8-27B; la licencia Apache 2.0 del adaptador no exime de verificar la licencia del modelo base para uso comercial.
- El número de descargas (32) y de likes (0) es bajo, por lo que no hay validación comunitaria amplia del comportamiento en producción.
- No se documentan sesgos específicos más allá de los derivados de los datos de entrenamiento en japonés empresarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfaplus/tegami-27B-qw38
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Figura de anatomía del correo: https://huggingface.co/alfaplus/tegami-27B-qw38/resolve/main/assets/fig1-anatomy.png
- Figura de evaluación: https://huggingface.co/alfaplus/tegami-27B-qw38/resolve/main/assets/fig2-evaluation.png
