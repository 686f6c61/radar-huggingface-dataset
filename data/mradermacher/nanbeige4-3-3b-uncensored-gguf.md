# mradermacher/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es una distribucion de cuantizaciones estaticas en formato GGUF del modelo Nanbeige4.3-3B-Uncensored, publicado por el usuario mradermacher en Hugging Face. No se trata de un modelo entrenado desde cero por este autor, sino de una conversion y cuantizacion del checkpoint original alojado en el repositorio master-is-six/Nanbeige4.3-3B-Uncensored, pensada para su uso con motores de inferencia basados en GGUF como llama.cpp u Ollama.

El modelo base pertenece a la familia Nanbeige 4.3, de la que se infiere un tamano de aproximadamente 3.000 millones de parametros, y la variante "Uncensored" sugiere un ajuste fino orientado a reducir los rechazos y filtros de seguridad del modelo original. La model card del repositorio no aporta informacion sobre arquitectura, datos de entrenamiento, licencia ni idiomas, por lo que la mayor parte de las especificaciones tecnicas de esta ficha no estan disponibles.

La relevancia de esta publicacion es practica: ofrece el modelo en multiples niveles de cuantizacion (desde Q2_K hasta F16, incluyendo IQ4_XS) para facilitar su despliegue en hardware modesto, incluidas GPU de consumo. El repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige 4.3, transformer presumiblemente; no confirmado en la informacion) |
| Parametros totales | aproximadamente 3B (inferido del nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el repositorio original se distribuye presumiblemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base. Por la denominacion Nanbeige 4.3 y el tamano de 3B, se trata de un modelo de lenguaje de la familia Nanbeige, pero no se confirma en la model card si emplea un transformer denso convencional, atencion lineal u otra variante. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste fino supervisado.

Respecto al proceso de cuantizacion, la model card incluye metadatos de la herramienta de conversion (quantize_version 2, output_tensor_quantised 1, convert_type hf) que indican una conversion desde formato Hugging Face a GGUF con cuantizacion estatica de tensores. La variante "Uncensored" del modelo original sugiere un ajuste fino adicional para reducir comportamientos de rechazo, pero no se documentan los datos ni la metodologia empleados.

## Capacidades

- Generacion de texto en el idioma o idiomas para los que fue entrenado el modelo base (no especificados).
- Razonamiento y respuesta a instrucciones, presumiblemente en formato chat, aunque no se documenta la plantilla de prompt.
- La variante "Uncensored" esta disenada para reducir los rechazos ante peticiones que el modelo original declinaria.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Despliegue local en equipos de desarrollo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse en llama.cpp u Ollama en portatiles con 8-16 GB de RAM, lo que permite experimentar con generacion de texto sin conexion.
- Prototipado rapido de aplicaciones de chat: las cuantizaciones ligeras (Q3_K_M, Q2_K) permiten levantar un servidor de inferencia en hardware de gama baja para validar flujos conversacionales antes de migrar a un modelo mayor.
- Generacion de texto creativo sin filtros: la naturaleza "Uncensored" del ajuste lo hace adecuado para entornos de escritura creativa o investigacion donde se necesita explorar respuestas que los modelos alineados rechazan, siempre con supervision humana.
- Investigacion sobre alineacion y seguridad: disponer de una variante sin censura del mismo modelo base permite comparar comportamientos y estudiar el efecto de los filtros de seguridad en las respuestas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce niveles de cuantizacion del mismo checkpoint, lo que facilita medir el impacto de la compresion en la calidad de las respuestas dentro de un pipeline de evaluacion.
- Educacion y docencia: un modelo de 3B en GGUF es manejable para demostraciones en aula sobre inferencia local, cuantizacion y despliegue de LLM sin depender de servicios en la nube.
- Integracion en herramientas de escritorio: al ser GGUF, puede embeberse en aplicaciones de escritorio mediante bindings de llama.cpp, ofreciendo generacion de texto offline con baja latencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 3B en GGUF: F16 requiere aproximadamente 6-7 GB, Q8_0 en torno a 3,5 GB, Q5_K_M alrededor de 2,5 GB, Q4_K_M cerca de 2 GB y Q2_K aproximadamente 1,5 GB (estimaciones basadas en el tamano del modelo, no confirmadas por el autor).
- GPU recomendadas: no especificadas. Para F16 seria necesaria una GPU con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4090, A100, H100); las cuantizaciones Q4 y Q5 caben en GPU de consumo con 4-6 GB.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones (Q4_K_M y superiores) en tarjetas con 6-8 GB de VRAM; las variantes mas ligeras pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier motor compatible con GGUF. No se confirma soporte para vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-GGUF | ~3B | no disponible | no disponible | GGUF | Cuantizaciones estaticas de un ajuste sin censura |
| Modelos de ~3B en GGUF (p. ej. Llama 3.2 3B Instruct) | 3B | 128K (segun modelo) | licencia del modelo base | GGUF | Alternativa ampliamente documentada y con soporte en Ollama |
| Qwen2.5 3B Instruct | 3B | 32K (segun modelo) | licencia del modelo base | GGUF, safetensors | Buena cobertura multilingue y tool calling documentado |

La comparacion cuantitativa con alternativas no esta disponible porque el repositorio no publica benchmarks ni especificaciones del modelo base.

## Limitaciones y advertencias

- La model card no documenta la licencia, lo que impide confirmar si el uso comercial esta permitido; debe consultarse el repositorio original antes de cualquier despliegue en produccion.
- La variante "Uncensored" elimina o reduce los filtros de seguridad, por lo que puede generar contenido inapropiado, ofensivo o danino; requiere supervision y politicas de uso claras.
- No se especifican los idiomas soportados ni la calidad del modelo en castellano.
- No se documenta la longitud de contexto, lo que dificulta planificar aplicaciones con conversaciones largas o documentos extensos.
- Riesgo de alucinacion inherente a los modelos de 3B, agravado por la falta de datos de evaluacion publicados.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de comunidad ni de mantenimiento.
- Las cuantizaciones muy agresivas (Q2_K, Q3_K_S) degradan la calidad de forma notable; para uso serio se recomienda Q4_K_M o superior.
- No se confirma la plantilla de prompt ni el formato de chat, lo que puede provocar respuestas de peor calidad si se usa un formato incorrecto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo original: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
