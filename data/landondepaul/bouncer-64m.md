# LandonDepaul/bouncer-64m

## Resumen

Bouncer es un enrutador de llamadas a herramientas (tool router) de 64 millones de parámetros, desarrollado por LandonDepaul como parte del proyecto GPUless. Su función es mapear texto humano informal a llamadas a herramientas en formato JSON estricto, pensado para ejecutarse íntegramente en CPU sin GPU ni llamadas a API externas. La arquitectura MiniMind (8 capas × 768 dimensiones ocultas) y los pesos en fp32 ocupan 137 MB, con una latencia aproximada de 0,6-0,7 segundos por mensaje en un procesador de escritorio.

El modelo se entrenó mediante destilación desde un profesor `gpt-oss-120b` que etiquetó mensajes de usuario breves, seguido de una división train/holdout y un ajuste supervisado (SFT) sobre MiniMind de 768 dimensiones. El pipeline completo se ejecutó en unos 20 minutos en una sola máquina. Su relevancia radica en ofrecer una alternativa totalmente offline y de bajo coste para enrutamiento de intenciones en sistemas de agentes, con un contrato de salida JSON definido y un conjunto de 13 herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniMind (transformer, 8 capas × 768 dimensiones ocultas) |
| Parametros totales | 64 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (atribución requerida, heredada de MiniMind) |
| Formato de pesos | PyTorch `.pth` (`router_toolcall_v2_768.pth`, 137 MB fp32) |

## Arquitectura y entrenamiento

Bouncer emplea la arquitectura MiniMind, un transformer de 8 capas con tamaño oculto de 768 y 64 millones de parámetros totales. No es un modelo nativo de `transformers`: requiere cargar la clase `MiniMindForCausalLM` desde el archivo `model_minimind.py` incluido en el repositorio. El modelo se entrenó mediante destilación desde `gpt-oss-120b`, que etiquetó mensajes de usuario concisos; tras verificar las etiquetas se realizó una división entre conjunto de entrenamiento y holdout, y se aplicó SFT sobre MiniMind 768-dim. El proceso completo de destilación y ajuste se completó en aproximadamente 20 minutos en una única máquina.

El contrato de salida del modelo es un JSON con la forma `{"calls": [{"t": "<tool>", "a": {"<arg>": "<value>"}}]}`. El conjunto de 13 herramientas incluye `scan_fire`, `cam_view`, `trade_execute`, `trade_status`, `bank_profits`, `post_content`, `content_ideas`, `osint_lookup`, `web_research`, `tablet_control`, `system_status`, `reminder` y `unknown`. El prompt de etiquetado se construye a partir de `config_toolcall.json`, que contiene la lista de etiquetas y la plantilla de prompt.

## Capacidades

- Enrutamiento de texto a llamadas a herramientas en JSON estricto (tool calling / function calling).
- Clasificación de intención sobre un conjunto cerrado de 13 herramientas.
- Generación de secuencias de llamadas (tool-sequence) y coincidencia exacta de llamadas.
- Ejecución completamente offline en CPU, sin dependencia de GPU ni de APIs externas.
- Salida estructurada con contrato JSON verificable.
- No está entrenado para conversación abierta ni para razonamiento multi-turno general.
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).
- No dispone de modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz o chat: el modelo recibe el texto del usuario y devuelve la llamada JSON correspondiente a una de las 13 herramientas, con latencia de ~0,6 s en CPU, lo que permite integrarlo en pipelines de atención al cliente sin infraestructura GPU.
- Automatización de operaciones de sistema: mensajes como "run the fire scanner for 15 minutes" se traducen directamente a `scan_fire` con el argumento `minutes: 15`, útil para paneles de control internos y scripts de administración.
- Orquestación de agentes en entornos con recursos limitados: al ser un router ligero de 64 M, puede desplegarse en dispositivos edge o contenedores sin GPU para decidir qué herramienta invocar antes de delegar en un modelo mayor.
- Clasificación de comandos en aplicaciones de escritorio: integración con interfaces tipo tablet o control de sistema (`tablet_control`, `system_status`) para traducir lenguaje natural a acciones concretas.
- Enrutamiento en pipelines de trading o finanzas: las herramientas `trade_execute`, `trade_status` y `bank_profits` permiten mapear instrucciones del usuario a operaciones estructuradas, con la ventaja de que el modelo es determinista en decodificación greedy.
- Investigación OSINT y web: las herramientas `osint_lookup` y `web_research` convierten consultas informales en llamadas parametrizadas, adecuadas para flujos de recolección de información automatizada.
- Publicación de contenido: `post_content` y `content_ideas` permiten convertir instrucciones breves en acciones de publicación o generación de ideas dentro de un flujo editorial.

## Benchmarks y rendimiento

Resultados verificados el 2026-12-18 en CPU con decodificación greedy sobre `toolcall_gold.jsonl` (40 ejemplos holdout, suite de 13 herramientas):

| Metrica | Resultado |
|---|---|
| JSON valido | 39/40 = 97,5 % |
| Coincidencia de secuencia de herramientas | 39/40 = 97,5 % |
| Coincidencia exacta de llamada | 38/40 = 95,0 % |

Latencia aproximada: ~0,6-0,7 s por mensaje en CPU de escritorio. El autor advierte que estos resultados corresponden al conjunto gold incluido (40 ejemplos) y deben tratarse como una prueba de humo reproducible, no como un benchmark general.

## Requisitos de hardware

- VRAM estimada: 0 GB (ejecución en CPU); los pesos fp32 ocupan 137 MB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en cualquier CPU moderna; no requiere GPU de consumo.
- Opciones de despliegue: PyTorch + `transformers` (cargando `model_minimind.py` incluido) y `huggingface_hub` para descarga. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: ~0,6 s/mensaje en CPU; ~0,7 s/mensaje en CPU de escritorio según la model card.
- El repositorio ocupa 0,1 GB en total.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El modelo pertenece a la categoría de routers ligeros para tool calling en CPU; no se proporcionan datos de alternativas comparables (parámetros, contexto, rendimiento, licencia) en la documentación suministrada.

## Limitaciones y advertencias

- Arquitectura personalizada: no es un modelo nativo de `transformers`; debe cargarse con `model_minimind.py` incluido en el repositorio.
- Es un router, no un chatbot: no está entrenado para conversación abierta ni para razonamiento multi-turno general.
- El 97,5 % de acierto se mide sobre un conjunto gold de 40 ejemplos incluido en el propio repositorio; es una prueba de humo, no un benchmark representativo.
- Los candidatos de entrenamiento más recientes (`v3b`, `nightshift_cand`) regresan a 0 % de JSON válido; el checkpoint de producción es `router_toolcall_v2`.
- Licencia Apache-2.0 con atribución requerida (heredada de MiniMind); verificar obligaciones de atribución en uso comercial.
- No se especifican idiomas soportados ni longitud de contexto; el comportamiento fuera del conjunto de 13 herramientas y del formato de prompt esperado no está garantizado.
- Riesgo de alucinación en la selección de herramienta o argumentos fuera de la distribución de entrenamiento; el contrato JSON no elimina errores semánticos.
- No se dispone de información sobre sesgos, cuantizaciones alternativas ni despliegue en producción más allá de lo indicado.

## Enlaces

- Hugging Face: https://huggingface.co/LandonDepaul/bouncer-64m
- Proyecto GPUless: https://github.com/Landon87/GPUless
- Pipeline de destilación: https://github.com/Landon87/GPUless/tree/main/bouncer/distill
- MiniMind (arquitectura base): https://github.com/jingyaogong/minimind
