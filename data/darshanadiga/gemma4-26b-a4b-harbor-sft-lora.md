# DarshanAdiga/gemma4-26b-a4b-harbor-sft-lora

## Resumen

El modelo `DarshanAdiga/gemma4-26b-a4b-harbor-sft-lora` es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base `google/gemma-4-26B-A4B-it`. Lo desarrolla DarshanAdiga como checkpoint de presentación del equipo MenInBlack para la competición White Circle Halo, en la pista `ft-gemma`. El objetivo concreto es especializar al modelo base como agente de terminal multi-turno capaz de resolver tareas de corrección de bugs sobre el entorno UltraTerminal/Harbor, con cuatro herramientas disponibles: bash, read, write y edit.

La relevancia del adaptador no reside en una mejora de la tasa de resolución —que se mantiene estadísticamente plana—, sino en un cambio medible de comportamiento: el modelo ajustado ejecuta más llamadas a herramientas y más ejecuciones de tests por episodio, y reduce en un 21% las afirmaciones falsas de éxito. Es, por tanto, un ejemplo de ajuste orientado a la fiabilidad del agente más que a la capacidad bruta.

El adaptador tiene 148,7M parámetros entrenables sobre un modelo base de 26B con arquitectura MoE (A4B indica aproximadamente 4B de parámetros activos), LoRA de rango 128 sobre atención y MLP denso, con los expertos MoE congelados. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Gemma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parámetros totales | 148,7M entrenables en el adaptador; base de 26B |
| Parámetros activos | no disponible (el modelo base es MoE con ~4B activos según nomenclatura A4B) |
| Longitud de contexto | 16.384 tokens (longitud máxima de entrenamiento); contexto del base no disponible |
| Tipos de cuantización | no disponible (adaptador en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 128 y alpha 256 sobre las proyecciones de atención q/k/v/o y sobre el MLP denso del modelo base; los expertos MoE permanecen congelados. Se entrenó con Halo 1.3.0 sobre 606 filas por turno extraídas de 35 tareas de entrenamiento, generadas mediante rejection sampling: se seleccionaron las resoluciones más cortas que pasaban los tests de cada tarea. La receta emplea learning rate 3e-5 con scheduler coseno, 2 épocas, longitud máxima de 16.384, semilla 42, y se completó en 16,8 minutos sobre una H200. El checkpoint final es el paso 66, con pérdida de evaluación de 0,142.

La innovación metodológica es el bucle de agente sobre entorno real: cada episodio se ejecuta en un sandbox por tarea y se califica con los tests propios de esa tarea, de modo que los datos de entrenamiento reflejan ejecuciones verificadas y no solo texto generado. El adaptador se sirve con vLLM como LoRA (`--enable-lora --max-lora-rank 128`) usando la plantilla de chat de Gemma 4 que acompaña a Halo (`jinja-templates/gemma4/gemma4-reasoning-effort.jinja`).

## Capacidades

- Agente de terminal multi-turno con cuatro herramientas: bash, read, write y edit.
- Resolución de tareas de corrección de bugs sobre repositorios de código en un entorno sandbox.
- Ejecución y lectura de tests para validar cambios antes de declarar éxito.
- Razonamiento multi-paso con tope de pensamiento configurable (2.048 tokens en la evaluación).
- Tool calling / function calling en el bucle de agente de Halo.
- Generación de código y edición de ficheros en el contexto de un repositorio.
- No se documentan capacidades de visión, audio ni multilingüismo específicas del adaptador.

## Casos de uso

- Reparación automática de bugs en CI: el adaptador puede recibir un fallo de tests en un repositorio y ejecutar un bucle de lectura, edición y reejecución de tests hasta corregirlo, aprovechando su tendencia medida a ejecutar más tests por episodio.
- Agente de terminal para tareas de mantenimiento: automatiza cambios acotados en ficheros de un repo mediante bash, read, write y edit, con verificación por tests propia de cada tarea.
- Triaje de issues con reproducción: el modelo puede leer el issue, escribir un test que reproduzca el fallo y proponer un parche, reduciendo el trabajo manual de reproducción.
- Asistente de desarrollo en sandbox: se integra en entornos aislados donde el agente opera sobre un checkout y valida sus cambios sin intervención humana.
- Evaluación de fiabilidad de agentes: sirve como referencia para estudiar el efecto del SFT por rejection sampling en la tasa de afirmaciones falsas de éxito (−21% en la evaluación del autor).
- Pipeline de refactorización guiada por tests: el agente aplica cambios incrementales y confirma cada paso con la suite de tests del proyecto, adecuado por su mayor número de ejecuciones de test por episodio (2,76 frente a 1,94 del base).

## Benchmarks y rendimiento

Evaluación sobre 45 tareas retenidas de 4 repositorios no vistos, 4 semillas, mismo servidor vLLM que el base, tope de pensamiento 2.048. Diferencias pareadas por tarea con intervalos de confianza bootstrap al 95%:

| Métrica | Base | Adaptador | Diferencia pareada |
|---|---|---|---|
| Tasa de resolución (estricta) | 40,0% (34,4%) | 43,6% (34,1%) | +3,6 [−2, +11] (estricta +0 [−6, +6]) |
| Llamadas a herramientas / episodio | 16,8 | 20,8 | +3,9 [+3,0, +4,8] |
| Ejecuciones de test / episodio | 1,94 | 2,76 | +0,8 [+0,4, +1,2] |
| Tokens / episodio | 12,2K | 13,2K | +880 [+60, +1.790] |
| Afirmaciones falsas de éxito | 52 | 41 | −21% |

La tasa de resolución no mejora de forma significativa; el cambio se concentra en el comportamiento (más tests, menos afirmaciones falsas de éxito).

## Requisitos de hardware

- El adaptador en sí ocupa 0,3 GB; los requisitos reales vienen del modelo base de 26B.
- VRAM estimada para el base en BF16: en torno a 52 GB de pesos, más caché KV; se recomienda GPU de 80 GB o superior.
- GPU recomendadas: H100 o H200 para servicio con vLLM; A100 80 GB como mínimo práctico.
- En GPU de consumo (RTX 4090, 24 GB) no cabe el base en BF16; requeriría cuantización del base, no documentada para este adaptador.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 128`; el autor no documenta llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles; el entrenamiento se completó en 16,8 minutos sobre 1× H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador | 148,7M entrenables sobre 26B | 16.384 (entrenamiento) | Agente de terminal, SFT por rejection sampling | Gemma | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | 26B (MoE, ~4B activos) | no disponible | Modelo generalista instruct | Gemma | Hugging Face |
| Alternativas de agente de código | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La mejora en tasa de resolución no es estadísticamente significativa; el adaptador no hace al modelo base más capaz en términos absolutos.
- El ajuste se entrenó sobre solo 35 tareas y 606 filas; el riesgo de sobreajuste al dominio UltraTerminal/Harbor es alto.
- El adaptador está especializado en un bucle de agente concreto (cuatro herramientas y plantilla de chat de Halo); fuera de ese entorno su comportamiento puede degradarse.
- Los expertos MoE están congelados, por lo que el ajuste solo afecta a atención y MLP denso.
- Riesgo de alucinación persistente: aunque las afirmaciones falsas de éxito bajan un 21%, siguen produciéndose (41 frente a 52).
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe específico.
- Uso comercial sujeto a los Gemma Terms of Use; conviene revisar sus restricciones antes de desplegar en producción.
- No se han publicado cuantizaciones ni datos de latencia/throughput, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/DarshanAdiga/gemma4-26b-a4b-harbor-sft-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/DarshanAdiga/halo-ftgemma-sft-rows
- Repositorio del entorno y receta (`halo-harbor-env`): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
