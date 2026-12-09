# mangaba-ai/Mangaba-Ling-Ferramentas-8B

## Resumen

Mangaba-Ling-Ferramentas-8B es un adaptador LoRA publicado por Mangaba AI sobre el modelo base inclusionAI/Ling-3.0-tiny, un transformer MoE híbrido de 7,9 mil millones de parámetros totales con 1,3 mil millones activos por token (arquitectura BailingMoeV3). El adaptador está especializado en una única tarea: la llamada de herramientas (tool calling o function calling). Su objetivo no es la generación de texto generalista, sino que el modelo elija correctamente qué función invocar y rellene sus argumentos con precisión.

El ajuste se realizó con SFT y LoRA de rango 16 aplicado sobre las capas de atención y los expertos compartidos, entrenado en una sola GPU L40S. Según la model card, el adaptador eleva la selección de la herramienta correcta del 93 % al 100 % y la exactitud de la llamada del 67 % al 73 % sobre un conjunto de 30 casos de llamada fuera de entrenamiento. Son cifras modestas en tamaño de evaluación, pero indican una mejora medible en la tarea objetivo.

Es relevante para desarrolladores que construyen agentes en portugués e inglés y necesitan un modelo pequeño, con licencia MIT y desplegable en hardware de gama media, que sea fiable a la hora de emitir llamadas estructuradas. El adaptador se distribuye como pesos PEFT (safetensors) y requiere cargar el modelo base con `trust_remote_code=True` para instanciar la arquitectura BailingMoeV3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (BailingMoeV3), adaptador LoRA sobre el modelo base |
| Parametros totales | 7,9 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | 1,3 mil millones por token (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors PEFT; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | portugués, inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de tipo híbrido, identificado en la model card como BailingMoeV3. Cuenta con 7,9 mil millones de parámetros totales y activa 1,3 mil millones por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. El adaptador LoRA (rango 16) se aplica sobre las capas de atención y sobre los expertos compartidos del modelo base, de modo que el ajuste modifica tanto el enrutamiento de la información como la representación compartida entre expertos.

El entrenamiento consistió en SFT con LoRA sobre una GPU L40S. Los datos proceden exclusivamente de conjuntos abiertos: Hermes function-calling v1 (licencia Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). No se emplearon datos de clientes. El conjunto de datos de entrenamiento está publicado en el repositorio mangaba-ai/mangaba-ferramentas-sft. La evaluación se realizó sobre 30 casos de llamada fuera del conjunto de entrenamiento, midiendo dos métricas: selección de la herramienta correcta y exactitud de la llamada (argumentos incluidos).

## Capacidades

- Llamada de funciones (function calling) y de herramientas (tool calling): selección de la función adecuada entre un conjunto de definiciones y generación de los argumentos correspondientes.
- Detección de irrelevancia: el adaptador se entrenó también con el conjunto xLAM irrelevance, por lo que está preparado para no emitir una llamada cuando ninguna herramienta es aplicable.
- Soporte para agentes: la salida estructurada de llamadas permite integrar el modelo en bucles de razonamiento multi-paso con ejecución de herramientas externas.
- Multilingüe limitado: portugués e inglés, tanto en la instrucción como en los argumentos de las llamadas.
- Generación de texto base: hereda las capacidades del modelo Ling-3.0-tiny, aunque el adaptador está orientado a la tarea de llamada de herramientas.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Orquestación de agentes en producción: el modelo recibe la definición de un conjunto de herramientas y la petición del usuario, y devuelve la llamada estructurada que un orquestador ejecuta; su tamaño (1,3B activos) permite desplegarlo con latencia baja en una GPU L40S o inferior.
- Asistentes de atención al cliente con acciones: el modelo decide si la consulta requiere consultar un pedido, abrir un ticket o escalar a un humano, y rellena los parámetros (identificador de pedido, categoría, prioridad) de forma consistente.
- Automatización de back-office: integración con APIs internas (facturación, CRM, gestión de inventario) donde el modelo traduce lenguaje natural en llamadas a endpoints con argumentos validados.
- Pipelines de CI/CD y DevOps: interpretación de instrucciones en lenguaje natural para invocar herramientas de despliegue, consulta de logs o creación de incidencias, con detección de irrelevancia para evitar acciones no solicitadas.
- Asistentes en portugués: aplicaciones dirigidas al mercado brasileño que necesitan function calling nativo en portugués, un nicho con pocos adaptadores publicados.
- Enrutamiento de consultas: clasificación de la intención del usuario y derivación a la herramienta o servicio adecuado dentro de una arquitectura de microservicios.
- Prototipado rápido de agentes: al ser un adaptador LoRA ligero sobre un modelo de 7,9B con licencia MIT, permite experimentar con agentes sin depender de APIs propietarias.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los de la evaluación propia sobre 30 casos de llamada fuera de entrenamiento:

| Metrica | Modelo original | Modelo ajustado |
|---|---|---|
| Herramienta correcta | 93 % | 100 % |
| Llamada exacta (argumentos incluidos) | 67 % | 73 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BFCL, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa muy poco espacio (el repositorio figura con 0,0 GB), pero requiere cargar el modelo base completo de 7,9B parámetros.
- VRAM estimada para el modelo base en precisión completa (BF16): en torno a 16 GB; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: L40S (la empleada en el entrenamiento), A100, H100 para inferencia en BF16 con mayor throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para BF16; GPUs de 8-12 GB viables con cuantización de 4 u 8 bits.
- Despliegue: el adaptador es PEFT, por lo que se puede cargar con la librería `peft` sobre Transformers; para servir en producción se puede fusionar con el modelo base y usar vLLM o TGI. La arquitectura BailingMoeV3 requiere `trust_remote_code=True`, lo que puede limitar la compatibilidad con algunos motores de inferencia; conviene verificar el soporte antes de desplegar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Ling-Ferramentas-8B | 7,9B totales / 1,3B activos (LoRA) | no disponible | Tool calling (pt, en) | MIT | Hugging Face |
| inclusionAI/Ling-3.0-tiny | 7,9B totales / 1,3B activos | no disponible | Modelo base generalista | MIT | Hugging Face |
| Adaptadores de function calling sobre modelos de 7-8B (familia Hermes, xLAM) | variable | variable | Tool calling | variable (Apache-2.0, CC-BY-4.0 en datos) | Hugging Face |

La comparación con alternativas concretas no está disponible en la información proporcionada; los datos de la familia Hermes y xLAM se citan solo como origen de los datos de entrenamiento.

## Limitaciones y advertencias

- La evaluación se basa en solo 30 casos, por lo que las cifras de mejora (100 % y 73 %) tienen un margen de error amplio y no deben extrapolarse sin una validación propia.
- La exactitud de la llamada (73 %) implica que aproximadamente una de cada cuatro llamadas generadas contiene algún error en los argumentos; en producción es imprescindible validar y sanear la salida antes de ejecutarla.
- Cobertura lingüística limitada a portugués e inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación inherente al modelo base: puede inventar nombres de funciones o argumentos no presentes en el esquema proporcionado, especialmente con esquemas largos o ambiguos.
- Sesgos del modelo base no documentados en la información disponible; los datos de entrenamiento (Hermes, xLAM) pueden introducir sesgos propios de sus fuentes.
- La licencia MIT permite uso comercial, pero el titular del ajuste es Mangaba AI (registrado a nombre de su fundador, Dheiver Santos, hasta la constitución de la empresa); conviene revisar los términos de atribución.
- Requiere `trust_remote_code=True` para cargar el modelo base, lo que implica ejecutar código del repositorio y puede no ser aceptable en entornos con políticas de seguridad estrictas.
- No se documentan la longitud de contexto ni los tipos de cuantización soportados; ambos deben verificarse en el repositorio del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Ling-Ferramentas-8B
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/mangaba-ai/mangaba-ferramentas-sft
- Sitio de Mangaba AI: https://mangaba.ia.br
