# mangaba-ai/Mangaba-Agente-Rapido-Ferramentas-8B

## Resumen

Mangaba-Agente-Rapido-Ferramentas-8B es un adaptador LoRA de la familia "Agentes y llamada de herramientas" publicado por mangaba-ai, un proyecto brasileño de IA soberana orientado a despliegues on-premises. No es un modelo completo: se aplica sobre el modelo base inclusionAI/Ling-3.0-tiny (indicado en los metadatos con la etiqueta "8B") para especializarlo en tool calling y function calling en portugués y en inglés.

El problema que aborda es concreto: hacer que un modelo pequeño elija la función correcta y rellene sus argumentos con exactitud. Según la model card, el ajuste eleva la tasa de selección de nombre correcto del 93 % al 100 % sobre 30 casos de evaluación, y la de llamada exacta del 67 % al 73 %. El entrenamiento fue un SFT con LoRA (r=16, alpha=32, lr=1e-4, 1 época, 388 pasos) ejecutado en 2× L40S.

Es relevante ahora porque demuestra una vía barata de especialización de agentes con datos públicos (la colección Hermes function-calling, Apache-2.0), sin datos de cliente, y con licencia MIT, lo que facilita su integración en pipelines de agentes en producción. La ventana de contexto y el número exacto de parámetros del modelo base no aparecen en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre inclusionAI/Ling-3.0-tiny; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (el nombre indica 8B para el base; no confirmado en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (depende del modelo base) |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo. Según la model card, el ajuste se realizó mediante SFT con LoRA con rango 16, alpha 32, tasa de aprendizaje 1e-4, una época y 388 pasos de entrenamiento, sobre 2 GPU L40S en Brasil. El modelo base declarado es inclusionAI/Ling-3.0-tiny, del que no se detallan arquitectura interna, número exacto de parámetros ni longitud de contexto en la información disponible.

Los datos de entrenamiento proceden de la colección pública Hermes function-calling (licencia Apache-2.0), con 6.224 ejemplos de entrenamiento y 300 de prueba. La model card indica que no se emplearon datos de clientes. No se documenta en la información proporcionada el uso de RLHF, DPO ni técnicas de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en portugués e inglés.
- Llamada a herramientas y function calling: selección de la función correcta y relleno de argumentos.
- Uso en flujos de agentes: la familia declarada es "Agentes y llamada de herramientas".
- Ajuste de precisión en la llamada: la model card describe como objetivo "escolher a função certa e preencher os argumentos sem errar".
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento multi-paso, ni modo de pensamiento extendido.

## Casos de uso

- Integración en pipelines de agentes en producción: el adaptador puede aplicarse sobre el modelo base para que un asistente seleccione la herramienta adecuada (búsqueda, cálculo, API interna) y genere argumentos válidos; es adecuado porque la evaluación reportada mide precisamente selección de nombre y llamada exacta.
- Atención al cliente automatizada en portugués de Brasil: el modelo puede gestionar conversaciones multi-turno invocando APIs de consulta de pedidos o tickets; el ajuste incrementa la tasa de llamada exacta del 67 % al 73 %, lo que reduce errores de argumento.
- Automatización de back-office con herramientas internas: orquestación de consultas a bases de datos o sistemas ERP mediante function calling, con el requisito de validar argumentos antes de ejecutar.
- Asistentes de desarrollo locales: generación de código y llamadas a funciones en un entorno on-premises, alineado con la propuesta de mangaba-ai de despliegue en datacenters en Brasil.
- Enrutamiento de tareas entre múltiples herramientas: dado un conjunto de funciones, el adaptador elige la más adecuada con un 100 % de acierto de nombre en los 30 casos evaluados (muestra pequeña; ver limitaciones).
- Despliegue soberano y on-premises: el uso de un adaptador ligero sobre un modelo base de tamaño pequeño (etiqueta 8B) permite desplegar en hardware modesto sin salida de datos a la nube.
- Prototipado rápido de agentes en portugués: el adaptador se carga sobre el base con PEFT, lo que permite evaluar en horas con datasets públicos de function calling.

## Benchmarks y rendimiento

La model card únicamente reporta una evaluación interna sobre 30 casos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Métrica (30 casos) | Original | Ajustado |
|---|---|---|
| Nombre de función correcto | 93 % | 100 % |
| Llamada exacta | 67 % | 73 % |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base, etiquetado como 8B en el nombre, lo que orienta a un rango de inferencia en cuantización 4 bits de unos 5-6 GB aproximadamente (estimación orientativa, no confirmada por la documentación).
- GPU recomendadas: el ajuste se entrenó en 2× L40S; para inferencia no se indican GPU específicas.
- Capacidad en GPU de consumo: no disponible; el tamaño real del base debería verificarse antes de asumir margen en tarjetas de gama media.
- Opciones de despliegue: el adaptador es PEFT y requiere cargar el base con Transformers/PEFT (vLLM y TGI permiten cargar adaptadores LoRA en versiones recientes); no se documentan opciones como llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. El propio autor compara únicamente el adaptador ajustado con el modelo base sin ajustar (ver tabla de benchmarks). No hay datos de contexto, parámetros ni rendimiento de alternativas como otros adaptadores de tool calling o modelos de tamaño similar.

## Limitaciones y advertencias

- Tamaño de la evaluación muy reducido: solo 30 casos para el número correcto y la llamada exacta; la mejora del 93 % al 100 % puede no ser estadísticamente significativa.
- Mejora moderada en llamada exacta (67 % → 73 %), lo que implica que un 27 % de llamadas generan argumentos incorrectos o incompletos.
- El artefacto es un adaptador LoRA: requiere cargar el modelo base inclusionAI/Ling-3.0-tiny y cumplir su licencia (MIT según la model card).
- Idiomas limitados a portugués e inglés; no se documenta calidad en castellano ni en otros idiomas.
- No se informa de longitud de contexto, sesgos, tasas de alucinación ni comportamiento fuera del dominio de tool calling.
- Entrenamiento con 6.224 ejemplos de una única fuente pública; posible sobreajuste al esquema de argumentos de Hermes.
- La model card indica que la titularidad está registrada temporalmente a nombre de una persona hasta la constitución de la empresa (CNPJ); confirmar el titular legal de la licencia antes de uso comercial crítico.
- No hay casos de uso documentados fuera de la llamada de herramientas; usarlo para generación abierta puede degradar la calidad respecto al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agente-Rapido-Ferramentas-8B
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Colección de agentes y llamada de herramientas: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Artículo del autor: https://mangaba.ia.br/artigos/ajuste-chamada-de-ferramentas.html
- Sitio de mangaba-ai: https://www.mangaba.ia.br
- Todos los modelos: https://huggingface.co/mangaba-ai
