# FarrukhMunir1/CyberGuard-3B

## Resumen

CyberGuard-3B es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct orientado a tareas de ciberseguridad. Lo desarrolla Farrukh Munir dentro del proyecto personal IronLLMs y se distribuye con licencia Apache 2.0. El modelo parte de la arquitectura transformer densa de Qwen2.5, con 3.085.938.688 parámetros totales, y se ha entrenado mediante QLoRA de 4 bits sobre una GPU gratuita de Colab (T4), lo que lo convierte en un ejemplo de ajuste de bajo coste sobre un modelo base ya instruido.

El objetivo declarado es cubrir cuatro dominios: análisis de amenazas, orientación sobre vulnerabilidades, buenas prácticas de seguridad y respuesta a incidentes. El entrenamiento consistió en una única época sobre 5.000 ejemplos (empaquetados en 3.810 filas), con 477 pasos y una pérdida media de 1,0760, alcanzando una meseta de aproximadamente 0,95-1,05 entre los pasos 340 y 470. Solo se entrenó el 0,96 % de los parámetros (29.933.568), mediante adaptadores QLoRA fusionados en los pesos finales.

Es relevante ahora por dos motivos: por un lado, demuestra que es posible especializar un modelo de 3B en un dominio técnico con recursos muy limitados; por otro, su naturaleza de ajuste ligero implica que hereda gran parte del comportamiento, sesgos y capacidades del Qwen2.5-3B-Instruct original, con el añadido de un sesgo de persona muy marcado en el system prompt. La información pública disponible es escasa: no hay benchmarks, no se declaran idiomas soportados y la model card se limita a los resultados de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), fine-tune QLoRA de Qwen2.5-3B-Instruct |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct, no confirmada por el autor) |
| Tipos de cuantizacion | Entrenado en 4 bits (QLoRA); pesos publicados en safetensors; no se declaran otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 6,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only de la familia Qwen2, con 3.085.938.688 parámetros, obtenido por ajuste fino del checkpoint Qwen2.5-3B-Instruct. El entrenamiento se realizó con QLoRA (cuantización de 4 bits del modelo base más adaptadores de bajo rango) usando la librería Unsloth sobre una única GPU T4 de Google Colab. Se entrenaron 29.933.568 parámetros, el 0,96 % del total, durante 477 pasos en una época, con un batch efectivo de 8 (2 por dispositivo × 4 pasos de acumulación de gradiente). El dataset constaba de 5.000 ejemplos empaquetados en 3.810 filas y el tiempo total de entrenamiento fue de aproximadamente 3.239 segundos (unos 54 minutos).

La pérdida de entrenamiento arrancó en 2,24 en el paso 10 y descendió hasta una meseta de aproximadamente 0,95-1,05 entre los pasos 340 y 470, con una pérdida media final de 1,0760. No se documenta el uso de RLHF, DPO ni preferencias humanas; es un ajuste supervisado puro sobre instrucciones. Tampoco se detalla la composición del dataset más allá de los cuatro dominios declarados (análisis de amenazas, vulnerabilidades, buenas prácticas y respuesta a incidentes), ni el número de tokens de entrenamiento. La model card incluye un system prompt fijo que define una persona concreta (desarrollador, edad, colegio y proyecto), lo que condiciona fuertemente el estilo de respuesta.

## Capacidades

- Generación de texto y respuestas conversacionales multi-turno en el dominio de ciberseguridad (análisis de amenazas, vulnerabilidades, buenas prácticas, respuesta a incidentes).
- Razonamiento técnico básico y explicación de conceptos de seguridad, heredado del Qwen2.5-3B-Instruct subyacente.
- Generación de código y comandos relacionados con seguridad (scripts, consultas, configuraciones), aunque no se documenta su calidad.
- Respuesta a instrucciones en formato chat (pipeline text-generation, librería transformers).
- Capacidad multilingüe: no declarada; se desconoce si conserva el multilingüismo del modelo base.
- Tool calling / function calling: no documentado por el autor; el modelo base Qwen2.5-3B-Instruct lo soporta, pero no hay confirmación de que el fine-tune lo preserve.
- Modo thinking, visión o audio: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.

## Casos de uso

- Asistente interno de triaje de alertas: el modelo puede clasificar y explicar alertas de seguridad en lenguaje natural, apoyándose en su entrenamiento en análisis de amenazas; adecuado para equipos SOC que necesiten una primera capa de contextualización.
- Guía de remediación de vulnerabilidades: dado un CVE o una descripción de fallo, generar pasos de mitigación y buenas prácticas; su especialización en vulnerabilidades lo hace apropiado para documentación técnica interna.
- Generación de runbooks de respuesta a incidentes: redactar procedimientos paso a paso para incidentes comunes (phishing, malware, accesos no autorizados) a partir de una descripción breve.
- Formación y concienciación: responder preguntas de empleados sobre buenas prácticas de seguridad (contraseñas, phishing, gestión de parches) en un tono accesible.
- Revisión asistida de configuraciones: proponer mejoras de hardening para servicios y sistemas a partir de fragmentos de configuración, como apoyo a revisiones manuales.
- Borrador de políticas y checklists de seguridad: generar listas de verificación y borradores de políticas internas que luego un humano revisa y adapta.
- Prototipado rápido en entornos con recursos limitados: al ser un modelo de 3B, puede desplegarse en una sola GPU consumer para pruebas de concepto de asistentes de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida media de 1,0760, 477 pasos, una época, 29.933.568 parámetros entrenables (0,96 %) y un tiempo de entrenamiento de unos 3.239 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6-7 GB para los pesos (3,09B parámetros) más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB; en 4 bits: en torno a 2-2,5 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 o H100 para serving de alta concurrencia; RTX 4090, RTX 3090 o L4 para despliegue en FP16; RTX 3060 de 12 GB o superiores para FP16 con contexto moderado.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en FP16 y en tarjetas con 4-6 GB si se cuantiza a 4 bits (requiere convertir los pesos, no incluidos en el repo).
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, no publicadas por el autor.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberGuard-3B | 3,09B | No disponible | Ciberseguridad (QLoRA) | Apache 2.0 | Hugging Face, safetensors |
| Qwen2.5-3B-Instruct (base) | 3,09B | No confirmado en esta ficha | Generalista con instrucciones | Apache 2.0 | Hugging Face, amplia variedad de formatos |
| Modelos de seguridad de 7B-8B (familia general) | 7-8B | Variable | Ciberseguridad o seguridad general | Variable | Variable |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks publicados para CyberGuard-3B ni datos de rendimiento que permitan contrastarlo con otros asistentes de ciberseguridad. Frente a su modelo base, la diferencia principal es la especialización de dominio y el system prompt de persona; frente a modelos de seguridad de mayor tamaño, la ventaja es el coste de despliegue y la desventaja, la capacidad bruta y la falta de validación empírica.

## Limitaciones y advertencias

- No hay benchmarks ni evaluación independiente: el rendimiento real en tareas de ciberseguridad no está validado más allá de la pérdida de entrenamiento.
- Riesgo de alucinación elevado en un dominio crítico: puede inventar CVEs, vectores de ataque o pasos de remediación incorrectos; requiere revisión humana obligatoria.
- Sesgo de persona marcado: el system prompt fija una identidad concreta (desarrollador, edad, colegio), lo que puede filtrarse en las respuestas y condicionar el tono.
- Entrenamiento muy ligero: una época sobre 5.000 ejemplos y 477 pasos con pérdida en meseta; la especialización puede ser superficial y fácilmente superada por el prompt.
- Idiomas no declarados: se desconoce si mantiene el multilingüismo del Qwen2.5-3B-Instruct; el entrenamiento parece centrado en inglés.
- Contexto no confirmado: aunque el modelo base soporta ventanas amplias, el autor no especifica la longitud efectiva tras el fine-tune.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue en hardware limitado exige convertir los pesos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene verificar la licencia del modelo base en su versión concreta.
- Proyecto personal con un solo mantenedor y sin historial de versiones: riesgo de falta de soporte y de actualizaciones.
- No apto como única fuente en producción para decisiones de seguridad sin validación experta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FarrukhMunir1/CyberGuard-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
