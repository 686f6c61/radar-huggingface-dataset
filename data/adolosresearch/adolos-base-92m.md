# adolosresearch/adolos-base-92m

## Resumen

Adolos Base es un modelo de clasificación de texto entrenado desde cero para detectar páginas web de phishing a partir de su URL y su HTML. Lo desarrolla Rodrigo Simon bajo el paraguas del proyecto personal Adolos, y se distribuye con licencia Apache-2.0 a través de la organización adolosresearch en Hugging Face. El modelo resuelve un problema concreto de ciberseguridad: estimar, con una única salida logit, la probabilidad de que una página sea fraudulenta antes de que el usuario interactúe con ella.

Con 91.741.441 parámetros (91,7 M), el modelo se sitúa en la gama media dentro de la familia Adolos, por encima de Adolos Small (8,5 M) y con mayor precisión que este. Se distribuye exclusivamente en formato ONNX en tres cuantizaciones (int8, fp16 y fp32), lo que permite ejecutarlo en CPU, en GPU y dentro de un navegador web mediante ONNX Runtime Web. Su tokenizador es un BPE a nivel de byte con vocabulario de 8.192 y una ventana máxima de 512 tokens.

La relevancia actual del modelo reside en su enfoque de despliegue local y ligero: no requiere infraestructura de servidor ni llamadas a API externas, y puede integrarse en un navegador o en un endpoint de CPU con latencias de entre 1,2 y 1,7 segundos por página en int8. Frente a alternativas genéricas como Gemini 2.5 Pro en modo zero-shot, los resultados publicados en los benchmarks de PhreshPhish muestran una ventaja clara en precisión media (AP) a tasas de phishing bajas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (entrenado desde cero); detalles de capas y dimensiones no disponibles |
| Parametros totales | 91.741.441 (91,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrada truncada a 511 ids más [CLS]) |
| Tipos de cuantizacion | int8 (94 MB), fp16 (184 MB), fp32 (367 MB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`detector_int8.onnx`, `detector_fp16.onnx`, `detector_fp32.onnx`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder entrenado desde cero, no un fine-tuning de un modelo preexistente. La entrada no es texto libre sino la representación textual que produce la función `pagina_a_texto(url, html)`, que convierte la URL y el HTML de una página (sin ejecutar JavaScript) en la secuencia que el modelo consume. El tokenizador es un BPE a nivel de byte con vocabulario de 8.192, propiedad del proyecto, y la secuencia se prefija con un token [CLS] y se trunca a 511 ids. La salida es un único logit, del que se deriva la probabilidad de phishing mediante la función sigmoide.

El entrenamiento se realizó sobre el dataset PhreshPhish v1.0.1, complementado con páginas legítimas difíciles recopiladas por el autor. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en un clasificador binario de este tipo). Tampoco se especifican innovaciones arquitectónicas adicionales como atención lineal o decodificación especulativa. El modelo incluye dos umbrales operativos calibrados en validación: `umbral_aviso` (0,058, con 1 % de falsas alarmas) y `umbral_bloqueo` (0,9997, con 0,1 % de falsas alarmas).

## Capacidades

- Clasificación binaria de páginas web como phishing o legítimas a partir de URL y HTML.
- Detección basada en señales textuales del HTML y de la URL, sin ejecución de JavaScript.
- Salida de un logit calibrado que permite ajustar el punto de operación según el coste de falsos positivos y falsos negativos.
- Dos umbrales predefinidos (aviso y bloqueo) listos para usar en producción.
- Ejecución local en CPU, GPU y navegador mediante ONNX Runtime y ONNX Runtime Web.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).
- No se documentan capacidades multilingües específicas; el modelo opera sobre representaciones de URL y HTML, que son en gran medida independientes del idioma de la página, pero no hay datos publicados al respecto.

## Casos de uso

- Filtrado de phishing en pasarelas web corporativas: el modelo se ejecuta en un proxy o gateway que intercepta la URL y el HTML de cada página solicitada y aplica el umbral de bloqueo (0,9997) para denegar el acceso con una tasa de falsos positivos del 0,1 %.
- Extensión de navegador de seguridad: gracias a la variante fp16 y a ONNX Runtime Web, el modelo puede ejecutarse en el propio navegador con WebGPU, evaluando la página antes de que el usuario introduzca credenciales.
- Enriquecimiento de alertas en un SOC: integrado en un pipeline de análisis, el logit del modelo se usa como señal adicional junto a blocklists y antivirus para priorizar alertas de phishing.
- Protección de clientes en banca online: el modelo evalúa páginas de inicio de sesión sospechosas en el backend, con la variante int8 en CPU, para detectar campañas de phishing dirigidas antes de que el usuario complete el formulario.
- Análisis de corpus de URLs para investigación: procesamiento por lotes de grandes conjuntos de páginas (por ejemplo, feeds de threat intelligence) para clasificar y priorizar las candidatas a inspección manual.
- Filtrado en entornos con recursos limitados: la variante int8 (94 MB) cabe en contenedores pequeños y en dispositivos de borde, con latencias estimadas de 1,2 a 1,7 s por página en CPU, lo que permite desplegarlo sin GPU.
- Módulo de defensa en correo electrónico: análisis del HTML de los enlaces recibidos en un gateway de correo para marcar mensajes con enlaces sospechosos antes de la entrega.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test completo y sobre los benchmarks de PhreshPhish (dataset v1.0.1). La métrica AP (average precision) se mide a distintas tasas de phishing; el símbolo ± indica la mayor distancia entre la media y los extremos de su intervalo de confianza bootstrap del 95 %.

Conjunto de test completo:
- ROC-AUC de 0,995.
- Detecta el 86,1 % del phishing con un 0,1 % de falsas alarmas.
- Detecta el 53,6 % del phishing con un 0,01 % de falsas alarmas.

Average precision (AP) en los benchmarks de PhreshPhish:

| Modelo | Parametros | 0,05% | 0,1% | 0,5% | 1% | 5% |
|---|---:|---:|---:|---:|---:|---:|
| Adolos Base | 91,7M | 0,638 ± 0,004 | 0,744 ± 0,004 | 0,894 ± 0,003 | 0,928 ± 0,002 | 0,971 ± 0,001 |
| GTE-large | 335M | 0,605 ± 0,005 | 0,688 ± 0,004 | 0,835 ± 0,004 | 0,876 ± 0,003 | 0,938 ± 0,002 |
| Adolos Small | 8,5M | 0,383 ± 0,005 | 0,486 ± 0,006 | 0,709 ± 0,005 | 0,786 ± 0,005 | 0,912 ± 0,002 |
| FFN | no disponible | 0,251 ± 0,005 | 0,337 ± 0,005 | 0,580 ± 0,006 | 0,681 ± 0,005 | 0,864 ± 0,003 |
| Linear (SVM) | no disponible | 0,223 ± 0,004 | 0,319 ± 0,005 | 0,583 ± 0,005 | 0,684 ± 0,005 | 0,861 ± 0,005 |
| Gemini 2.5 Pro, zero-shot | no disponible | 0,100 ± 0,001 | 0,178 ± 0,002 | 0,484 ± 0,004 | 0,625 ± 0,004 | 0,838 ± 0,003 |

Precisión al detectar el 90 % del phishing (medias):

| Modelo | 0,05% | 0,1% | 0,5% | 1% | 5% |
|---|---:|---:|---:|---:|---:|
| Adolos Base | 0,236 | 0,367 | 0,719 | 0,839 | 0,964 |
| GTE-large | 0,089 | 0,156 | 0,374 | 0,543 | 0,858 |
| Gemini 2.5 Pro, zero-shot | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU. En GPU, la variante fp16 ocupa 184 MB de pesos y la fp32 367 MB, por lo que la VRAM necesaria es mínima (inferior a 1 GB en cualquier caso).
- GPU recomendadas: cualquier GPU con soporte de WebGPU para la variante fp16 en navegador; en servidor, GPU de gama baja o incluso integradas son suficientes. No se requiere A100 ni H100.
- Cabe en cualquier GPU de consumo: la variante int8 (94 MB) y la fp16 (184 MB) son compatibles con portátiles y equipos de gama baja.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), ONNX Runtime Web (WebGPU o CPU), y cualquier runtime compatible con ONNX. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: entre 1,2 y 1,7 s por página en CPU con la variante int8 (estimación del autor). No se publican datos de throughput en GPU ni en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AP a 0,1% (PhreshPhish) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Adolos Base | 91,7M | 512 tokens | 0,744 | Apache-2.0 | ONNX en Hugging Face |
| Adolos Small | 8,5M | no disponible | 0,486 | no disponible | ONNX en Hugging Face |
| GTE-large | 335M | no disponible | 0,688 | no disponible | Hugging Face |
| Gemini 2.5 Pro (zero-shot) | no disponible | no disponible | 0,178 | propietaria | API de Google |

Adolos Base supera a GTE-large (335M) en AP en todas las tasas evaluadas pese a tener menos de un tercio de sus parámetros, y supera ampliamente a Adolos Small y a Gemini 2.5 Pro en modo zero-shot. La comparativa se limita a los modelos incluidos en los benchmarks de la model card; no se dispone de datos de otros detectores de phishing comparables.

## Limitaciones y advertencias

- El modelo no garantiza seguridad y no sustituye a un antivirus ni a las blocklists; debe usarse como una señal más dentro de una defensa en capas.
- La entrada debe construirse exactamente con la función `pagina_a_texto`; cualquier desviación en el preprocesado (por ejemplo, ejecutar JavaScript o alterar el HTML) puede degradar la precisión.
- El HTML se procesa sin ejecutar JavaScript, por lo que las páginas que generan su contenido dinámicamente pueden quedar mal representadas.
- La ventana de 512 tokens trunca páginas largas; el contenido relevante más allá de ese límite no se tiene en cuenta.
- Los umbrales están calibrados sobre el conjunto de validación del autor; en dominios distintos pueden requerir recalibración.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador binario), pero sí existe riesgo de falsos positivos y falsos negativos, cuantificados en la model card (1 % de falsas alarmas con el umbral de aviso y 0,1 % con el de bloqueo).
- No se documentan sesgos conocidos ni el comportamiento del modelo por idioma o región.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El proyecto es un trabajo personal de Rodrigo Simon; no hay un equipo de mantenimiento ni un SLA asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adolosresearch/adolos-base-92m
- Modelo pequeño de la familia: https://huggingface.co/adolosresearch/adolos-small-10m
- Proyecto Adolos: https://adolos.dev
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
- Paper de referencia (arXiv:2507.10854): https://arxiv.org/abs/2507.10854
