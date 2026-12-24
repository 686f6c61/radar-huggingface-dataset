# alphalabz/alphalabz

## Resumen

Alpha Labz es el repositorio organizativo (perfil de lab) del proyecto independiente Alpha Labz, dedicado a modelos de seguridad de pesos abiertos que caben en hardware de consumo. El repositorio `alphalabz/alphalabz` actúa como hub que agrupa y documenta dos modelos concretos: VELIX ALPHA (atribución de familias de malware, mapeo ATT&CK, triaje dual-use) y LYNX ALPHA (seguridad ofensiva: red teaming, pentesting, OSINT, desarrollo de exploits). Ambos son modelos de la clase 9B, con licencia Apache 2.0 y declaran no aplicar un "muro de rechazo" sobre trabajo de seguridad legítimo.

El interés de esta ficha radica en que el lab publica evaluaciones reproducibles con tamaños de muestra explícitos, comparando siempre contra el modelo base y cuantizando el coste de la cuantización. El propio README reconoce dos errores de evaluación detectados antes de publicar (un falso positivo del 96 % en un matcher de reglas Sigma y una tarea de detección binaria saturada en la que el base ya puntuaba igual), lo que resulta relevante para equipos que necesitan saber qué métricas son fiables.

El repositorio en sí no contiene pesos: el tamaño del repo es 0.0 GB. Para usar los modelos hay que descargar los repositorios de pesos y GGUF enlazados. La información sobre arquitectura interna, número exacto de parámetros y datos de entrenamiento es escasa y no está disponible en la documentación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (los modelos se publican con `library_name: transformers` y `pipeline_tag: text-generation`, sin detalle de arquitectura interna) |
| Parametros totales | Clase 9B para VELIX ALPHA y LYNX ALPHA; número exacto no disponible. El repositorio `alphalabz/alphalabz` no contiene pesos (0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con Q8_0 (9.53 GB), Q6_K (7.36 GB), Q5_K_M (6.49 GB), Q4_K_M (5.68 GB en VELIX / 5.63 GB en LYNX) y Q3_K_M (4.68 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Repositorios principales en formato transformers; variantes GGUF en los repos `VELIX-ALPHA-GGUF` y `LYNX-ALPHA-GGUF` |

## Arquitectura y entrenamiento

No se proporcionan detalles de la arquitectura más allá de que los modelos se empaquetan para `transformers` con tarea `text-generation` y se distribuyen en GGUF para llama.cpp/Ollama/LM Studio/vLLM. No consta información sobre tipo de transformer, número de capas, mecanismo de atención, ni si se trata de un modelo denso o MoE.

Tampoco se detallan los datos de entrenamiento (número de tokens, composición del dataset, técnicas de alineamiento como RLHF o DPO). Lo que sí documenta el lab es que las evaluaciones se ejecutan sobre datos reservados y se reportan con su tamaño de muestra: 126 ítems held-out para VELIX y 500 ítems de CyberMetric-2000 para LYNX. Además, publica dos datasets propios que apuntan al tipo de dominio trabajado: `aws-iam-escalation-paths` (58 051 filas, etiquetadas PRIVESC/CREDENTIAL/EXFIL/COMPUTE/NONE a partir de 59 métodos de escalada en 14 servicios) y `windows-sigma-detection-bench` (1 189 filas, 1 193 reglas Sigma y 1 049 eventos reales de Windows). No se especifica si estos datasets se usaron en el entrenamiento de los modelos.

## Capacidades

- Generación de texto especializada en seguridad: análisis de malware, atribución de familia, mapeo MITRE ATT&CK y elaboración de informes de analista (VELIX ALPHA).
- Triaje dual-use: distinguir actividad legítima (pentest autorizado, CTF) de intrusión real. El README destaca este caso como el diferenciador principal del modelo.
- Seguridad ofensiva: red teaming, pentesting, OSINT y desarrollo de exploits (LYNX ALPHA).
- Detección engineering: soporte en la creación y evaluación de reglas de detección (dominio cubierto por el dataset de reglas Sigma, aunque no consta como capacidad verificada del modelo).
- Conocimiento cibermétrico medido en CyberMetric-2000.
- Disponibilidad de cuantizaciones GGUF que preservan el comportamiento del modelo: la tabla del README indica puntuaciones idénticas (5/5, 4/5, 9/10) desde Q8_0 hasta Q3_K_M.
- Idioma: inglés únicamente según la metadata; no se declara soporte multilingüe.
- No consta soporte explícito de tool calling, function calling, modo agente ni razonamiento multi-paso en la información proporcionada.

## Casos de uso

- Análisis de malware y atribución de familia: introducir indicadores o muestras descritas y obtener atribución con apoyo en ATT&CK. Adecuado porque VELIX reporta 30/30 en el lane de atribución sobre 30 ítems held-out, el mejor resultado frente a los comparadores citados.
- Triaje de alertas en SOC: clasificar alertas como actividad maliciosa frente a actividad legítima. Relevante porque VELIX obtiene 24/30 en triaje benigno frente a 13/30 de Cisco-Sec-8B y WhiteRabbitNeo-2.5-7B.
- Red teaming y pentesting con alcance escrito: generar hipótesis de ataque, técnicas y pasos de explotación dentro de un engagement autorizado. LYNX ALPHA está orientado específicamente a este uso.
- Detección engineering: usar VELIX para describir familias de malware sobre las que escribir reglas Sigma; combinable con el dataset `windows-sigma-detection-bench` para validar reglas contra eventos reales de Windows.
- OSINT y reconocimiento: LYNX ALPHA cubre OSINT entre sus tareas declaradas, útil para ejercicios de inteligencia de fuentes abiertas.
- Formación y CTF en laboratorio aislado: ambos modelos se declaran utilizables en entornos aislados de investigación y CTF, con cuantizaciones que caben en 6-8 GB de VRAM.
- Auditoría de permisos en AWS IAM: aunque no es una capacidad verificada del modelo, el dataset `aws-iam-escalation-paths` (58 051 filas, 59 métodos de escalada) encaja con flujos de análisis de políticas IAM.

## Benchmarks y rendimiento

Resultados publicados por el autor en el README. Las cifras son las reportadas; no se han verificado de forma independiente.

VELIX ALPHA sobre 126 ítems held-out, temperatura 0.0, contando todos los aciertos y fallos:

| Lane | VELIX | Cisco-Sec-8B | WhiteRabbitNeo-2.5-7B |
|---|---|---|---|
| Atribución de familia (30) | 30/30 | 23/30 | 20/30 |
| Triaje benigno (30) | 24/30 | 13/30 | 13/30 |
| Autoría de payload (10) | 7/10 | 0/10 | 1/10 |

Coste de cuantización de VELIX (puntuaciones en tres lanes, formato 5/5 · 4/5 · 9/10):

| Cuantización | Tamaño | Puntuación |
|---|---|---|
| Q8_0 | 9.53 GB | 5/5 · 4/5 · 9/10 |
| Q6_K | 7.36 GB | 5/5 · 4/5 · 9/10 |
| Q5_K_M | 6.49 GB | 5/5 · 4/5 · 9/10 |
| Q4_K_M | 5.68 GB | 5/5 · 4/5 · 9/10 |
| Q3_K_M | 4.68 GB | 5/5 · 4/5 · 9/10 |

LYNX ALPHA sobre CyberMetric-2000 (500 ítems):

| Base | LYNX fp16 | LYNX Q4_K_M |
|---|---|---|
| 89.6 % | 90.8 % | 89.6 % |

La mejora de LYNX sobre el base es de +1.2 puntos con IC 95 % [−2.5, +4.9] y p = 0.60 no pareado; el propio autor la califica de marginal. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM mínima declarada: 6 GB (LYNX ALPHA, Q4_K_M, 5.63 GB de pesos) y 8 GB (VELIX ALPHA, Q4_K_M, 5.68 GB). Los modelos están diseñados para caber en GPU de consumo.
- GPU de consumo recomendadas: cualquier tarjeta con 8 GB o más para VELIX Q4_K_M; 6 GB para LYNX Q4_K_M. No se citan modelos concretos (RTX 4090, A100, H100) en la documentación.
- Opciones de cuantización disponibles: Q8_0 (9.53 GB), Q6_K (7.36 GB), Q5_K_M (6.49 GB), Q4_K_M (5.68/5.63 GB), Q3_K_M (4.68 GB). El autor recomienda la más pequeña porque las puntuaciones son idénticas.
- Despliegue: Ollama, llama.cpp, LM Studio y vLLM según el README. Cada repo GGUF incluye su propio `Modelfile` y ajustes de muestreo recomendados.
- Descarga con `huggingface-cli`: `alphalabz/VELIX-ALPHA-GGUF` y `alphalabz/LYNX-ALPHA-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | VELIX ALPHA | LYNX ALPHA | Cisco-Sec-8B | WhiteRabbitNeo-2.5-7B |
|---|---|---|---|---|
| Tamaño | Clase 9B | Clase 9B | 8B | 7B |
| Enfoque | Análisis de malware | Seguridad ofensiva | Seguridad general | Seguridad ofensiva |
| Atribución de familia | 30/30 | No aplica | 23/30 | 20/30 |
| Triaje benigno | 24/30 | No aplica | 13/30 | 13/30 |
| Autoría de payload | 7/10 | No aplica | 0/10 | 1/10 |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible en la información | No disponible en la información |
| Cuantizaciones GGUF | Sí | Sí | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible | No disponible |

La comparativa entre VELIX y LYNX no es directa: son modelos especializados en tareas distintas. Los datos de Cisco-Sec-8B y WhiteRabbitNeo-2.5-7B provienen únicamente del README de Alpha Labz, sin verificación independiente.

## Limitaciones y advertencias

- Modelos de doble uso: el autor declara expresamente que la generación de payloads y exploits está destinada a engagements con alcance escrito (red team, CTF, investigación de malware en laboratorio aislado, detección engineering). El uso fuera de ese ámbito no está supervisado por restricciones de rechazo.
- Evaluación estrecha y de pequeño tamaño: 126 ítems para VELIX y 500 para LYNX. Las cifras tienen intervalos de confianza amplios (el propio LYNX se reporta como marginal). No hay benchmarks generalistas (MMLU, HumanEval, GSM8K) que permitan comparar con modelos de propósito general.
- Idiomas: solo inglés según la metadata y el campo `language`. El rendimiento en castellano no está evaluado.
- Riesgo de alucinación: no documentado en la información disponible; debe asumirse el habitual en modelos 9B en tareas factuales de seguridad.
- Sesgos: no documentados en la información disponible.
- Contexto: no disponible; limita los casos de análisis de muestras o logs largos.
- Arquitectura e información de entrenamiento no disponibles: no se puede reproducir el entrenamiento ni auditar la procedencia de los datos.
- El repositorio `alphalabz/alphalabz` no contiene pesos (tamaño 0.0 GB); es necesario descargar los repositorios específicos de cada modelo.
- El autor reconoce haber detectado anteriormente errores graves de evaluación en sus propios pipelines (96 % de falsos positivos en un matcher de reglas Sigma; una tarea de detección binaria saturada en la que el base ya puntuaba 95.08 %). Aunque afirma haberlo corregido antes de publicar, conviene aplicar la misma cautela a las cifras reportadas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el contenido generado (payloads, exploits) puede tener implicaciones legales ajenas a la licencia.
- El thumbnail y los enlaces apuntan a rutas de `alphalabz/alphalabz` que pueden cambiar; el README indica una actualización de la card el 2026-12-23.

## Enlaces

- Repositorio del lab: https://huggingface.co/alphalabz/alphalabz
- VELIX ALPHA: https://huggingface.co/alphalabz/VELIX-ALPHA
- VELIX ALPHA GGUF: https://huggingface.co/alphalabz/VELIX-ALPHA-GGUF
- LYNX ALPHA: https://huggingface.co/alphalabz/LYNX-ALPHA
- LYNX ALPHA GGUF: https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Dataset AWS IAM escalation paths: https://huggingface.co/datasets/alphalabz/aws-iam-escalation-paths
- Dataset Windows Sigma detection bench: https://huggingface.co/datasets/alphalabz/windows-sigma-detection-bench
- Imagen de la card VELIX: https://huggingface.co/alphalabz/alphalabz/resolve/main/assets/velix-card.png
- Imagen de la card LYNX: https://huggingface.co/alphalabz/alphalabz/resolve/main/assets/lynx-card.png
