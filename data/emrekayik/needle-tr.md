# emrekayik/needle-tr

## Resumen

Needle-TR es un modelo de lenguaje especializado en llamada a funciones (tool calling) en turco, construido mediante fine-tuning sobre la arquitectura Cactus Needle 3 de Cactus-Compute. Lo desarrolla el usuario emrekayik y está pensado para ejecución local en dispositivos (on-device / edge), sin depender de APIs de modelos externos como Qwen o Llama. Su propósito es convertir instrucciones en turco (incluidas variantes sin caracteres turcos o con números escritos con letras) en llamadas a herramientas estructuradas.

El modelo se distribuye en dos variantes: un modelo estándar y una versión Lite de 19 capas y 54,5 MB, un 14,1 % más pequeña que el estándar. El repositorio ocupa 0,2 GB y se apoya en la librería `cactus-needle`, con pesos en formato `.cact` y un adaptador LoRA en safetensors. Está orientado a agentes locales con soporte de herramientas personalizadas mediante decoradores `@tool` y un modo de previsualización de llamadas.

Su relevancia actual radica en el nicho de agentes de borde multilingües: modelos muy pequeños, con licencia Apache 2.0, capaces de decidir cuándo invocar una función y con qué argumentos, con latencias de decenas de milisegundos en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cactus Needle 3 (fine-tune); versión Lite de 19 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos nativos `.cact`; la model card menciona la etiqueta "quantization" sin detallar esquemas) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cact` (pesos nativos de Cactus Needle) y `checkpoints/needle_lora.safetensors` (adaptador LoRA) |

Datos adicionales del repositorio: tamaño del repo 0,2 GB; versión Lite 54,5 MB (19 capas, un 14,1 % menor que el estándar); librería `cactus-needle`; pipeline `text-generation`; modelo base `Cactus-Compute/needle3`; descargas 83; likes 2.

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Cactus Needle 3, un diseño orientado a inferencia en dispositivo con pesos nativos en formato `.cact`. Sobre esa base se ha realizado un fine-tuning con LoRA usando 240 ejemplos en turco (el conjunto de entrenamiento se publica en `data/v1.2.0/train.jsonl`). El adaptador resultante se guarda en `checkpoints/needle_lora.safetensors`, y los pesos fusionados se exportan a `needle3-tr.cact`.

La versión Lite se deriva de los pesos v1.2.0 recortando la red a 19 capas, lo que reduce el tamaño un 14,1 % hasta 54,5 MB. El entrenamiento se centra en la tarea de decisión de llamada a función: determinar si se debe invocar una herramienta y generar los argumentos correctos en turco, incluyendo comandos con números escritos con letras, porcentajes, operaciones aritméticas y expresiones sin caracteres turcos. La model card no proporciona detalles sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de llamadas a funciones (tool calling / function calling) a partir de instrucciones en turco.
- Decisión de invocar o no una herramienta: el modelo puede abstenerse de llamar cuando la consulta no requiere acción.
- Soporte de herramientas personalizadas definidas con el decorador `@tool` e integradas mediante un objeto `Agent`.
- Modo de previsualización (`preview()` / `--preview`) para inspeccionar las llamadas propuestas antes de ejecutarlas.
- Procesamiento de comandos en turco con números escritos con letras, porcentajes, operaciones aritméticas y texto sin caracteres turcos.
- Ejecución local en dispositivo (on-device / edge) sin dependencia de APIs externas.
- Capacidades multilingües limitadas a turco e inglés.
- Gestión de modelos mediante CLI (`needle-tr models list`, `doctor`, `chat`, `init`, `add-tool`, `version`) para descargar, verificar y seleccionar las variantes Estándar y Lite.
- No se documentan capacidades de visión, audio, razonamiento matemático general ni modo de pensamiento extendido.

## Casos de uso

- Asistentes de voz o chat en turco en dispositivos móviles: el modelo decide si la frase del usuario requiere invocar una herramienta (alarma, mensaje, consulta) y genera la llamada con argumentos en turco, con latencias medianas de 61-74 ms en macOS arm64.
- Automatización de tareas de calendario y recordatorios: a partir de expresiones como horas escritas con letras o porcentajes, el modelo produce la llamada al tool de alarma o recordatorio correspondiente.
- Cálculo aritmético asistido en local: consultas del tipo "391 + 68 kaç eder?" se traducen en una llamada a una función de operación, sin necesidad de un LLM grande.
- Agentes de borde con herramientas personalizadas: mediante `@tool` y el objeto `Agent`, un desarrollador puede registrar funciones propias (por ejemplo, consulta de stock) y dejar que Needle-TR decida cuándo invocarlas y con qué parámetros.
- Integración en aplicaciones de escritorio o embebidas con requisitos de privacidad: al ejecutarse completamente en local con pesos de 54,5 MB (Lite) o el modelo estándar, no se envían datos a servicios externos.
- Validación previa de acciones en pipelines de automatización: el modo `preview()` permite revisar las llamadas propuestas antes de ejecutar operaciones reales, útil en flujos donde una llamada errónea tiene consecuencias.
- Prototipado rápido de interfaces conversacionales en turco: la CLI (`needle-tr chat --preview`) permite probar el comportamiento del agente sin escribir código de integración.

## Benchmarks y rendimiento

La model card publica mediciones internas sobre un conjunto de 90 consultas de referencia en turco (usadas previamente en la selección de modelo), con ejecución en macOS arm64, tres repeticiones por configuración y 270 decisiones iniciales cronometradas tras el calentamiento. No se ejecutaron las herramientas.

| Peso | Modo | Decisión correcta | Coincidencia exacta | Mediana | P95 |
|---|---|---:|---:|---:|---:|
| Estándar | Modelo | 69/90 (76,7 %) | 65/90 (72,2 %) | 67,9 ms | 117,8 ms |
| Estándar | Agente | 69/90 (76,7 %) | 65/90 (72,2 %) | 73,2 ms | 173,2 ms |
| Lite | Modelo | 70/90 (77,8 %) | 66/90 (73,3 %) | 74,3 ms | 205,3 ms |
| Lite | Agente | 70/90 (77,8 %) | 66/90 (73,3 %) | 61,2 ms | 103,7 ms |

En un conjunto adicional de 20 comandos turcos (alarmas, matemáticas y expresiones que no requieren acción), las reglas de agente elevaron la coincidencia exacta de 1 a 13 en el modelo Estándar y de 2 a 14 en el Lite. La propia model card advierte que estos 20 ejemplos se eligieron para probar las nuevas reglas de comandos y no deben interpretarse como estimación de precisión general.

En el conjunto de referencia, las cuatro configuraciones evitaron la llamada en solo 9 de las 18 consultas que no requerían acción. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 0,2 GB y la variante Lite pesa 54,5 MB, por lo que la huella de memoria es muy reducida y apta para dispositivos de borde.
- GPU recomendadas: no disponibles; el modelo está diseñado para ejecución on-device y las mediciones publicadas se realizaron en macOS arm64 (CPU/Apple Silicon).
- Cabe en GPU de consumo: sí, por tamaño (decenas de MB), aunque no se detallan GPU concretas compatibles.
- Opciones de despliegue: librería `cactus-needle`, paquete Python `needle-tr` (versión 1.3.0, wheel `needle_tr-1.3.0-py3-none-any.whl`) y CLI `needle-tr`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medianas de 61,2-74,3 ms y P95 de 103,7-205,3 ms por decisión inicial en macOS arm64, según la tabla de benchmarks de la model card. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card cita Qwen y Llama como alternativas externas que el modelo evita necesitar, pero no ofrece comparación cuantitativa con ellos. Por tanto, la comparativa se considera no disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Needle-TR (Estándar / Lite) | no disponible (Lite: 19 capas, 54,5 MB) | no disponible | Apache 2.0 | Hugging Face, `cactus-needle` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La coincidencia exacta en el conjunto de referencia es del 72,2-73,3 %, por lo que una parte significativa de las llamadas generadas puede ser incorrecta o incompleta.
- En el conjunto de referencia, el modelo solo evitó la llamada en 9 de 18 consultas que no requerían acción: riesgo elevado de invocaciones innecesarias.
- La model card recomienda verificar herramientas y parámetros antes de ejecutar operaciones reales.
- Las herramientas de mensaje, alarma y clima incluidas son simulaciones, no implementaciones reales.
- Cada línea de chat se procesa de forma independiente: no hay gestión de contexto conversacional multi-turno documentada.
- El alcance lingüístico se limita a turco e inglés; no se documenta soporte para otros idiomas.
- No se especifican sesgos conocidos ni tasas de alucinación; al ser un modelo de tool calling, el riesgo principal es la generación de llamadas o argumentos erróneos.
- La longitud de contexto no está documentada, lo que dificulta planificar casos de uso con entradas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (`Cactus-Compute/needle3`) y la librería `cactus-needle` deben verificarse por separado.
- Los resultados de los 20 comandos adicionales no son representativos de precisión general, según advierte la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emrekayik/needle-tr
- Modelo base: https://huggingface.co/Cactus-Compute/needle3
- Repositorio GitHub: https://github.com/emrekayik/needle-tr
- Guía de fine-tuning y herramientas personalizadas: https://github.com/emrekayik/needle-tr/blob/v1.3.0/FINETUNE_GUIDE.md#ozel-arac
- Archivos del modelo (v1.3.0): https://huggingface.co/emrekayik/needle-tr/tree/v1.3.0
- Pesos Lite v1.2.0: https://huggingface.co/emrekayik/needle-tr/resolve/lite-v1.2.0/needle3-tr-lite.cact
- Informe comparativo Lite: https://github.com/emrekayik/needle-tr/blob/lite-v1.2.0/benchmarks/LITE.md
- Resultados por consulta Lite v1.2.0: https://github.com/emrekayik/needle-tr/blob/lite-v1.2.0/benchmarks/lite-v1.2.0.json
- Metodología de benchmarks v1.3.0: https://github.com/emrekayik/needle-tr/tree/main/benchmarks/v1.3.0
- Ejemplo de consulta de stock: https://github.com/emrekayik/needle-tr/blob/v1.3.0/examples/stok_sorgula.py
