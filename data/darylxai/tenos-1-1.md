# DarylxAi/tenos-1.1

## Resumen

Tenos 1.1 es un paquete de configuración y ajuste fino ligero sobre Qwen3-8B, publicado por DarylxAi. No se trata de un modelo base nuevo ni de un entrenamiento a gran escala: el repositorio contiene un `Modelfile` para Ollama que define persona, parámetros de muestreo, convención de tool calling y una ventana de contexto de 16K, junto con un kit de entrenamiento opcional basado en QLoRA. El modelo subyacente, por tanto, es Qwen3-8B, un transformer denso de 8 mil millones de parámetros desarrollado por Alibaba Qwen.

El objetivo declarado es mejorar la consistencia, la honestidad y los hábitos de uso de herramientas de Qwen3-8B mediante instrucciones de sistema cuidadas y un conjunto pequeño de ejemplos de entrenamiento (62 ejemplos JSONL escritos a mano). El autor es explícito sobre las limitaciones: el paquete no mejora el razonamiento difícil del modelo base, y los scripts de entrenamiento y evaluación no se han ejecutado contra un modelo en vivo, solo se ha verificado su sintaxis.

Es relevante como ejemplo de patrón de empaquetado reproducible (persona + sampling + herramientas + dataset + script de evaluación) para quien quiera replicar un asistente con tool calling sobre un modelo abierto con licencia Apache 2.0, y como caso de estudio de las advertencias que un autor debe incluir cuando los artefactos no han sido validados de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8 mil millones (modelo base Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K tokens (configurada en el Modelfile) |
| Tipos de cuantizacion | no disponible en el repositorio; el fine-tune opcional usa QLoRA (cuantizacion de 4 bits para entrenamiento) |
| Idiomas soportados | ingles, espanol, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | no se publican pesos nuevos; el repo contiene Modelfile, JSONL y scripts Python. El modelo base Qwen3-8B se distribuye en safetensors y GGUF a traves de sus propios repositorios |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B: un transformer denso de 8B parámetros con atención estándar y soporte nativo de modo de razonamiento mediante etiquetas think. Tenos 1.1 no modifica esa arquitectura; añade una capa de configuración (system prompt, temperatura y demás parámetros de muestreo, reglas de tool use) y, opcionalmente, un ajuste fino QLoRA sobre el modelo base.

El conjunto de datos propio son 62 ejemplos JSONL: 27 semilla escritos a mano y 35 generados por `make_dataset.py`, que cubren identidad, razonamiento, código, uso de herramientas y honestidad. El script `finetune_tenos.py` permite ejecutar un QLoRA sobre Qwen3-8B con aproximadamente 16 GB de VRAM NVIDIA. No se documenta el número de tokens de entrenamiento del modelo base, la composición de su dataset original ni si hubo RLHF o DPO; esa información corresponde a la model card de Qwen3-8B, no a este repositorio. El autor advierte que 62 ejemplos solo enseñan identidad y estilo, y que mejoras sustanciales requerirían cientos o miles de ejemplos de calidad. Tampoco se han ejecutado el script de entrenamiento ni la evaluación contra un modelo en vivo: solo se ha comprobado la sintaxis de los ficheros de datos y de las comprobaciones.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen3-8B, incluyendo modo de razonamiento con etiquetas think.
- Generación de código y matemáticas a nivel del modelo base.
- Tool calling mediante un esquema propio (`tools_schema.json`) con cinco herramientas: calculadora, Wikipedia, DuckDuckGo, encode y decode.
- Convención de uso de herramientas definida en el `Modelfile`, pensada para que el modelo emita llamadas estructuradas de forma consistente.
- Soporte multilingüe en inglés, español y francés.
- Persona e identidad definidas explícitamente (asistente llamado Tenos), con reglas de honestidad y de admisión de incertidumbre.
- Despliegue sencillo en Ollama mediante `create.sh` o `create.bat`.
- Kit de personalización: scripts para reconstruir el dataset, hacer fine-tune QLoRA y ejecutar 16 comprobaciones automáticas comparando `qwen3:8b` con `tenos`.

## Casos de uso

- Asistente local con tool calling: desplegar `tenos:1.1` en Ollama permite tener un asistente que consulta Wikipedia o DuckDuckGo y hace cálculos, con una convención de herramientas ya definida y sin necesidad de escribir el prompt de sistema desde cero.
- Prototipado rápido de agentes: el esquema de herramientas y las reglas del `Modelfile` sirven como plantilla para construir agentes de varios pasos sobre Qwen3-8B, sustituyendo las herramientas de ejemplo por APIs propias.
- Base para ajuste fino con datos propios: `make_dataset.py` y `finetune_tenos.py` permiten partir de los 62 ejemplos y añadir cientos o miles de casos propios con un QLoRA en una GPU de 16 GB.
- Evaluación comparativa de configuraciones: `eval_tenos.py` ofrece 16 comprobaciones automáticas para contrastar el comportamiento de `qwen3:8b` frente a `tenos`, útil como esqueleto de una batería de evaluación interna.
- Atención al cliente en inglés, español o francés: con 16K de contexto puede mantener conversaciones multi-turno moderadamente largas, aunque la calidad en razonamiento difícil será la del modelo base.
- Entornos con requisitos de licencia permisiva: al ser Apache 2.0 y ejecutarse en local, encaja en despliegues donde no se quiere depender de APIs externas ni de licencias restrictivas.
- Educación y documentación interna: la persona y las reglas de honestidad configuradas pueden adaptarse para asistentes que deban admitir incertidumbre en lugar de inventar respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye 16 comprobaciones automáticas en `eval_tenos.py`, pero el autor indica que no se han ejecutado contra un modelo en vivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio. Como referencia del modelo base Qwen3-8B, en cuantización de 4 bits suele requerir del orden de 5-6 GB de VRAM, y en FP16 alrededor de 16 GB; estas cifras no las aporta la información proporcionada y deben verificarse en la model card de Qwen3-8B.
- Fine-tune QLoRA: aproximadamente 16 GB de VRAM NVIDIA según el autor.
- GPU recomendadas: no especificadas. Para el fine-tune, cualquier GPU NVIDIA con 16 GB o más; para inferencia, no disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible; depende de la cuantización elegida para el modelo base.
- Opciones de despliegue: Ollama (soporte principal, con `create.sh` y `create.bat`); al ser compatible con transformers, también podría servirse con vLLM o TGI usando el modelo base, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenos 1.1 | 8B (base Qwen3-8B) | 16K configurados | Configuracion + QLoRA ligero sobre Qwen3-8B | Apache 2.0 | Repo de configuracion y scripts; sin pesos nuevos |
| Qwen3-8B | 8B | No disponible en esta ficha | Modelo base denso con modo de razonamiento | Apache 2.0 | Pesos en safetensors y GGUF |
| Qwen3-8B ajustado con datos propios | 8B | Segun configuracion | Fine-tune completo o LoRA | Apache 2.0 | Depende del autor del ajuste |

La comparación relevante es con el propio Qwen3-8B: Tenos 1.1 no cambia los pesos salvo que el usuario ejecute el QLoRA, por lo que sus diferencias prácticas se limitan al prompt de sistema, los parámetros de muestreo y la convención de herramientas. Frente a otros asistentes de 8B con tool calling, no hay datos de rendimiento publicados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo nuevo: el repositorio no contiene pesos entrenados; sin ejecutar el fine-tune, el comportamiento es el de Qwen3-8B con otro prompt.
- El autor reconoce que el paquete no mejora el razonamiento difícil del modelo base.
- Los 62 ejemplos de entrenamiento solo enseñan identidad y estilo; son insuficientes para cambios de comportamiento sustanciales.
- El script de entrenamiento y la evaluación no se han ejecutado contra un modelo en vivo; solo se ha verificado la sintaxis. No hay garantía de que funcionen de extremo a extremo.
- Los resultados de herramientas en los ejemplos de entrenamiento son ilustrativos, no consultas reales, lo que puede enseñar al modelo a imitar salidas ficticias.
- Riesgo de alucinación inherente al modelo base, no mitigado por este paquete más allá de las reglas de honestidad del prompt.
- Cobertura lingüística declarada limitada a inglés, español y francés; el rendimiento en otros idiomas no está documentado.
- Ventana de contexto de 16K, inferior a la máxima del modelo base; conversaciones más largas requerirán truncado o resumen.
- Sin datos de benchmarks, no es posible verificar mejoras frente a Qwen3-8B ni frente a alternativas.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse también los términos del modelo base Qwen3-8B.
- Repositorio sin descargas ni valoraciones en el momento de la consulta; madurez y mantenimiento no verificables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DarylxAi/tenos-1.1
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
