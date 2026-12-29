# ayyoubsg/idara-qwen3.6-35b-a3b-lora

## Resumen

IDARA es un adaptador LoRA (PEFT) para el modelo base Qwen/Qwen3.6-35B-A3B, desarrollado por el usuario ayyoubsg. Su proposito es especifico: ensenar al modelo a seleccionar correctamente cual de las 107 herramientas de la aplicacion de escritorio IDARA debe invocar ante peticiones escritas en arabe, dariya marroqui (en alfabeto arabe o latino), frances e ingles. El adaptador se distribuye en dos formatos: safetensors para PEFT/Unsloth y GGUF para llama.cpp.

La relevancia de este adaptador radica en que mejora el enrutamiento de tool calling sin necesidad de mostrar la lista completa de herramientas en el prompt. Segun la model card, antes del entrenamiento el modelo base acertaba 0 de 11 peticiones sin lista de herramientas; tras el entrenamiento acierta 88 de 107. Con la lista visible, el modelo base ya rendia bien (14/14) y el adaptador mantiene el nivel (106/107).

El adaptador es pequeno (38 MB en GGUF, 77 MB en safetensors), se entrena sobre un modelo MoE de 35B parametros totales con 3B activos, y se publica bajo licencia Apache-2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.6-35B-A3B (transformer MoE) |
| Parametros totales | No disponible (adaptador LoRA de rango 16; el modelo base tiene 35B totales) |
| Parametros activos | No disponible (modelo base: 3B activos, segun nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (probado con UD-IQ4_XS del modelo base); safetensors sin cuantizar |
| Idiomas soportados | Arabe (ar), frances (fr), ingles (en), dariya marroqui (ary) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF (idara-qwen3.6-35b-a3b-lora.gguf) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atencion y el experto compartido del modelo base Qwen3.6-35B-A3B, sin tocar los 256 expertos del MoE. Se entreno con Unsloth sobre dos Tesla T4 durante 937 pasos y 3.748 lecciones, en aproximadamente 5 horas. Los datos de entrenamiento son ejemplos sinteticos generados por un modelo abierto (Gemma 4 26B-A4B, Apache-2.0); no se usaron conversaciones ni archivos de personas reales.

El modelo base Qwen3.6-35B-A3B es un transformer con arquitectura Mixture of Experts de 35B parametros totales y 3B activos. El adaptador no modifica la arquitectura del modelo base, solo ajusta los pesos de atencion y del experto compartido para especializar el comportamiento de seleccion de herramientas.

## Capacidades

- Seleccion de herramientas (tool calling / function calling) entre 107 herramientas predefinidas de la aplicacion IDARA.
- Funciona en cuatro idiomas: arabe, dariya marroqui (en alfabeto arabe y latino), frances e ingles.
- Capacidad de abstenerse de invocar herramienta cuando la peticion no la requiere (7/8 sin lista visible, 8/8 con lista visible).
- Capacidad de seleccionar la herramienta correcta sin que la lista de herramientas aparezca en el prompt (88/107).
- Capacidad de seleccionar la herramienta correcta con la lista visible (106/107).
- Entrenado y probado con el modo de pensamiento (thinking) desactivado; no se ha evaluado con thinking activado.
- No se han medido capacidades de vision, conocimiento general, redaccion ni tareas largas de multiples pasos.

## Casos de uso

- Asistente de escritorio con enrutamiento de herramientas: el adaptador permite que el modelo identifique cual de las 107 herramientas de IDARA invocar a partir de una peticion del usuario, sin necesidad de incluir la lista completa de herramientas en cada prompt, lo que reduce el consumo de tokens de contexto.
- Atencion al usuario en dariya marroqui: el adaptador esta entrenado especificamente para peticiones en dariya (tanto en alfabeto arabe como latino), un idioma poco cubierto por modelos generales, lo que lo hace adecuado para aplicaciones dirigidas a usuarios marroquies.
- Integracion en pipelines de agentes con llama.cpp: el archivo GGUF de 38 MB se carga con `--lora` en llama-server junto al modelo base cuantizado UD-IQ4_XS, permitiendo desplegar el asistente en entornos con recursos limitados.
- Clasificacion de intenciones en aplicaciones multilingues: el modelo puede determinar si una peticion requiere accion (invocar herramienta) o es conversacional, en cuatro idiomas, como paso previo a un router de agentes.
- Automatizacion de tareas de escritorio con confirmacion: el adaptador identifica la herramienta adecuada y el programa anfitrion ejecuta la accion; la model card recomienda pedir confirmacion al usuario antes de acciones destructivas o de envio.
- Prototipado rapido con PEFT/Unsloth: el formato safetensors permite cargar el adaptador sobre el modelo base en entornos de investigacion para experimentar con el enrutamiento de herramientas sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a un examen propio del proyecto: 107 peticiones que requieren herramienta (una por cada herramienta) y 8 mensajes que no requieren ninguna. La columna "antes" se evaluo sobre una muestra, por lo que los tamanos no son comparables.

| Metrica | Antes (muestra) | Despues (examen completo) |
|---|---|---|
| Herramienta correcta, sin lista de herramientas | 0 / 11 | 88 / 107 |
| Igual con adaptador GGUF en llama.cpp | 0 / 14 | 88 / 107 |
| Herramienta correcta, con lista visible | 14 / 14 | 106 / 107 |
| Sin herramienta cuando no se necesita, con lista | 1 / 1 | 8 / 8 |
| Sin herramienta cuando no se necesita, sin lista | No evaluado | 7 / 8 |

De las 106 respuestas correctas con lista visible, cuatro nombraron la herramienta correcta pero fueron truncadas por el limite de 160 tokens del examen. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Qwen3.6-35B-A3B (35B parametros totales, 3B activos) y de la cuantizacion elegida (probado con UD-IQ4_XS).
- GPU recomendadas: no disponible. El entrenamiento se realizo en dos Tesla T4.
- Cabe en GPU de consumo: no disponible; depende del modelo base y su cuantizacion.
- Opciones de despliegue: llama.cpp (llama-server con `--lora`), Unsloth/PEFT. Ollama no acepta adaptadores en la version probada (0.40.26) y requiere un archivo de modelo completo con el adaptador fusionado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador es especifico para el modelo base Qwen3.6-35B-A3B y para el conjunto de 107 herramientas de IDARA, por lo que no hay alternativas directamente equivalentes documentadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IDARA LoRA (sobre Qwen3.6-35B-A3B) | Adaptador LoRA rango 16; base 35B/3B activos | No disponible | Apache-2.0 | Hugging Face (ayyoubsg) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador solo nombra la herramienta; el programa anfitrion debe ejecutarla.
- Sin la lista de herramientas visible, el modelo elige una herramienta incorrecta o inventa un nombre aproximadamente 1 de cada 6 veces (88/107 correctas). Se recomienda mostrar la lista cuando sea posible y pedir confirmacion al usuario antes de acciones que borren o envien.
- No se han medido capacidades de vision, conocimiento general, redaccion ni tareas largas de multiples pasos.
- Entrenado y probado solo con thinking desactivado y con la cuantizacion UD-IQ4_XS; otros tamanos y el modo thinking no se han evaluado.
- Los datos de entrenamiento son sinteticos (generados por Gemma 4 26B-A4B); no se usaron conversaciones ni archivos reales, lo que puede limitar la generalizacion a distribuciones reales de peticiones.
- Ollama no acepta adaptadores en la version probada (0.40.26); es necesario fusionar el adaptador con el modelo base.
- Riesgo de alucinacion en nombres de herramientas cuando no se muestra la lista (aproximadamente 1 de cada 6 casos).
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.6-35B-A3B tiene su propia licencia Apache-2.0 segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ayyoubsg/idara-qwen3.6-35b-a3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GGUF del modelo base: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
