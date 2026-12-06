# FINAL-Bench/ZTC-Judge-4B

## Resumen

ZTC-Judge-4B es un modelo juez de 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) desarrollado por FINAL-Bench, diseñado para verificar respuestas generadas por otros modelos sin generar ni un solo token. A partir de un par pregunta-respuesta, el modelo realiza un único forward pass, extrae el estado oculto de la última capa en la posición final (2560 dimensiones) y lo pasa por una sonda lineal que produce una puntuación de confianza sobre si la respuesta es fiable. La arquitectura es un transformer de la familia Qwen 3.5 (etiqueta `qwen3_5`), con pipeline declarado de clasificación de texto y soporte de entrada imagen-texto.

El modelo forma parte de una escala de cuatro tamaños evaluados bajo un protocolo idéntico, y su publicación responde al objetivo explícito de hacer verificable la forma de esa escala en lugar de simplemente afirmarla. Es relevante porque ofrece verificación de respuestas en entornos sin conectividad, sobre CPU y en redes aisladas, donde una API alojada no puede llegar, y porque su coste de inferencia es un solo forward pass, sin decodificación autoregresiva.

No obstante, el propio autor advierte de que no es el miembro más potente de la familia: su AUC en el leaderboard es 0.6360, frente a 0.6506 del 9B, 0.7289 del 27B y 0.7272 de Darwin-397B-ZTC. La ventaja del 4B aparece concentrada en contenido de exámenes profesionales, donde supera al baseline de superficie en +0.0649.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, etiqueta `qwen3_5`), con sonda lineal sobre estado oculto |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuración define `max_length` para truncado, sin valor publicado) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo de uso carga en bfloat16) |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen 3.5 con capacidad de entrada imagen-texto, utilizado aquí como extractor de representaciones más que como generador. El mecanismo de verificación consiste en aplicar una plantilla que concatena pregunta y respuesta, truncar a `max_length`, ejecutar un forward pass y tomar el estado oculto de la capa final en la última posición con máscara de atención. Ese vector de 2560 dimensiones se pasa por una sonda lineal (un producto escalar) que devuelve la puntuación. No se generan tokens y no se requiere acceso a los pesos ni a los logits del modelo que produjo la respuesta: solo el texto.

El entrenamiento del componente de verificación se materializa en dos ficheros de sonda publicados. `ztc_curve_probe.npz` es la sonda de referencia que reproduce la cifra del benchmark (AUC 0.6360) y está ajustada sobre un conjunto donde el 79 % de las respuestas provienen de una única familia de modelos. `ztc_curve_probe_v2.npz` (10,5 MB, 1024 anclas) se ajusta sobre respuestas de varios modelos y está pensada para respuestas de modelos no vistos: alcanza AUC 0.6932 frente a 0.6590 de la sonda original en ese escenario, con z = 8,41 frente a 8 ejecuciones de permutación de etiquetas. El autor no detalla el número de tokens de entrenamiento ni la composición completa del dataset más allá de la distribución por dominios.

## Capacidades

- Verificación de respuestas: puntúa si una respuesta de cualquier modelo es fiable, a partir únicamente del texto de pregunta y respuesta.
- Detección de alucinaciones: la puntuación de confianza está orientada a identificar respuestas no sustentadas.
- Estimación de confianza sin generación: cero tokens generados, latencia de un único forward pass.
- Clasificación de texto: pipeline declarado `text-classification`.
- Procesamiento imagen-texto: la arquitectura base admite entradas de imagen y texto, aunque la función documentada es la verificación textual.
- Multilingüe limitado: inglés y coreano.
- Despliegue en CPU y en redes aisladas: no requiere API externa ni conectividad.
- Procesamiento por lotes: el batching se traduce directamente en throughput al no haber decodificación secuencial.

## Casos de uso

- Verificación de respuestas en exámenes profesionales (derecho, matemáticas, biología): es el dominio donde el modelo supera con claridad al baseline de superficie (0.7787 frente a 0.7138, margen +0.0649). Se usaría como filtro previo a la entrega de una respuesta generada, puntuando cada par pregunta-respuesta antes de mostrarla al usuario.
- Despliegue en redes aisladas o sin salida a internet: al ejecutarse en CPU y no depender de servicios externos, encaja en infraestructuras de defensa, administración o industria donde una API alojada no es viable.
- Filtrado de salidas en pipelines de generación aumentada: colocado tras un modelo generador, descarta respuestas con baja puntuación antes de que lleguen al usuario final, con coste de un forward pass por candidata.
- Evaluación de contenido de razonamiento multi-step general: con margen positivo de +0.0318 sobre el baseline, sirve para priorizar respuestas en flujos de razonamiento encadenado.
- Control de calidad en bases de conocimiento de biología y medicina: margen de +0.0315 sobre el baseline, útil para marcar respuestas dudosas en repositorios de preguntas y respuestas técnicas.
- Ejecución en portátil para prototipado y auditoría: el autor indica explícitamente que funciona en portátil y en CPU, lo que permite validar el comportamiento del juez antes de integrarlo en producción.
- Verificación sobre respuestas de modelos no vistos: usando `ztc_curve_probe_v2.npz`, se aplica a salidas de modelos fuera del conjunto de ajuste, que es el caso habitual en producción (AUC 0.6932).

## Benchmarks y rendimiento

| Modelo | AUC en leaderboard |
|---|---|
| Darwin-397B-ZTC | 0.7272 |
| ZTC-Judge-27B | 0.7289 |
| ZTC-Judge-9B | 0.6506 |
| ZTC-Judge-4B | 0.6360 |
| Solo longitud y formato de respuesta (baseline) | 0.6223 |

Rendimiento por dominio del 4B frente al baseline de superficie:

| Dominio | Baseline de superficie | ZTC-Judge-4B | Margen |
|---|---|---|---|
| Exámenes profesionales (derecho, matemáticas, biología) | 0.7138 | 0.7787 | +0.0649 |
| Razonamiento científico | 0.7272 | 0.5576 | -0.1696 |
| Biología y medicina | 0.5908 | 0.6223 | +0.0315 |
| Procedimientos de desastre y seguridad | 0.5949 | 0.5842 | -0.0107 |
| Razonamiento multi-step general | 0.5420 | 0.5738 | +0.0318 |
| Media ponderada por tamaño | 0.6223 | 0.6360 | +0.0137 |

Rendimiento sobre respuestas de un modelo no visto (Claude Haiku 4.5, 1.939 respuestas sobre 2.018 preguntas):

| Sonda | AUC |
|---|---|
| `ztc_curve_probe_v2.npz` | 0.6932 |
| `ztc_curve_probe.npz` | 0.6590 |
| Solo longitud y formato de respuesta | 0.4334 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman 4,66 mil millones de parámetros; en bfloat16 el modelo ocupa aproximadamente 9,3 GB, coherente con el tamaño del repo. En cuantización de 8 bits bajaría a unos 4,7 GB y en 4 bits a unos 2,4 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: no hay recomendaciones publicadas. Por tamaño, una RTX 4090 (24 GB) o una A100/H100 alojan el modelo en bfloat16 sin problema; una GPU consumer de 12 GB lo aloja en 8 bits y una de 8 GB en 4 bits.
- Cabe en GPU consumer: sí, en tarjetas de 12 GB o más en bfloat16 y en tarjetas de 8 GB con cuantización.
- Ejecución en CPU: el autor afirma explícitamente que funciona en portátil y en CPU, lo que constituye el caso de despliegue diferencial.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `AutoModel` y `AutoTokenizer`, más `huggingface_hub` para descargar configuración y sonda. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras. La latencia equivale a un único forward pass y el batching se convierte directamente en throughput, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AUC leaderboard | AUC en modelo no visto (v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ZTC-Judge-4B | 4,66 B | No disponible | 0.6360 | 0.6932 | Apache 2.0 | Hugging Face |
| ZTC-Judge-9B | 9 B (aprox.) | No disponible | 0.6506 | 0.6931 | No disponible | Hugging Face |
| ZTC-Judge-27B | 27 B (aprox.) | No disponible | 0.7289 | No disponible | No disponible | Hugging Face |
| Darwin-397B-ZTC | 397 B (aprox.) | No disponible | 0.7272 | No disponible | No disponible | Hugging Face |

El dato relevante de la comparativa es que 9B y 4B empatan en la métrica v2 (0.6931 y 0.6932), de modo que duplicar el número de parámetros no aporta nada en ese eje. La escala no desciende de forma suave: entre 9B y 27B la puntuación sube 0.078, mientras que entre 4B y 9B solo sube 0.015.

## Limitaciones y advertencias

- No es el modelo más potente de su familia: su AUC de 0.6360 queda por debajo del 9B, el 27B y Darwin-397B-ZTC.
- No debe usarse para contenido de desastres y seguridad: en ese dominio no supera al baseline de superficie (0.5842 frente a 0.5949), lo que indica que lee la forma de la respuesta y no su corrección.
- Rendimiento negativo en razonamiento científico: 0.5576 frente a 0.7272 del baseline, una caída de 0.1696.
- Riesgo de especialización de la sonda: la sonda de referencia se ajustó sobre un conjunto con el 79 % de respuestas de una sola familia de modelos; para respuestas de modelos no vistos debe usarse `ztc_curve_probe_v2.npz`.
- El compromiso entre especialización y generalización se repite en todos los tamaños de la escala: especializar ayuda en la distribución de ajuste y penaliza fuera de ella.
- Idiomas limitados a inglés y coreano; no hay soporte declarado de castellano.
- Riesgo de alucinación del propio juez: al ser un modelo de lenguaje subyacente, la puntuación puede verse influida por la forma y longitud de la respuesta, como demuestra el baseline de superficie.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no documenta garantías ni condiciones adicionales para producción.
- Cifras revisadas: las versiones anteriores de la model card reportaban 0.7364 para Darwin-397B-ZTC y 0.7282 para el 27B; esas cifras procedían de un cálculo con estadísticas de estandarización que filtraban el dominio de evaluación. Deben citarse los valores actuales.
- No se publican datos de contexto máximo, cuantizaciones oficiales ni latencias medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/ZTC-Judge-4B
- Fichero de sonda de referencia: `ztc_curve_probe.npz` (incluido en el repo)
- Fichero de sonda para modelos no vistos: `ztc_curve_probe_v2.npz` (incluido en el repo)
- Configuración del modelo: `ztc_config.json` (incluido en el repo)
- Paper, blog, repositorio o demo adicionales: no disponible
