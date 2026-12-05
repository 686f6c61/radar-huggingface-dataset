# meettttttttttt/edgecar-1.5b-GGUF

## Resumen

EdgeCar 1.5B es un modelo de lenguaje especializado en el parseo semantico de consultas en lenguaje natural sobre datos registrados de un vehiculo electrico. Lo desarrolla el autor independiente meettttttttttt como parte de EdgeCar AI, un asistente de datos de vehiculo que se ejecuta integramente en el dispositivo, presentado al reto Tata Elxsi TELIPORT Season 4 (Case Study 5, "Natural Language Vehicle Information using On-Device SLM/LLM"). No es un modelo conversacional: dado un enunciado en ingles, emite un comando corto de una a tres palabras que un motor externo ejecuta en modo de solo lectura contra los registros del coche.

El modelo parte de Qwen2.5-1.5B-Instruct y se ha afinado para producir exclusivamente comandos dentro de una gramatica cerrada de 10 verbos sobre 15 metricas y 10 tipos de evento (115 comandos en total). Esta version del repositorio es la cuantizacion GGUF para llama.cpp, con variantes Q4_K_M (986 MB) y Q8_0 (1.647 MB), e incluye el fichero de gramatica GBNF que garantiza que toda salida sea un comando valido.

Su relevancia practica esta en el diseno de seguridad: al restringir el espacio de salida a comandos de lectura, el peor fallo posible es una consulta valida pero equivocada, nunca una accion sobre el vehiculo. Segun la model card, sin las comprobaciones de rechazo de EdgeCar, el modelo responde `unsupported` a 38 de 40 peticiones fuera de alcance, inyecciones de prompt y ordenes de control del coche. La latencia declarada es de aproximadamente 0,4 s en dos nucleos de portatil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), afinado desde Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en el ejemplo de despliegue de la model card; no se documenta la ventana maxima del modelo base |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); pesos originales en safetensors en el repo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); safetensors (repo meettttttttttt/edgecar-1.5b) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 1,54 mil millones de parametros, obtenido por fine-tuning del instructivo Qwen2.5-1.5B-Instruct. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion figura como no disponible. El repositorio base contiene los pesos fusionados y este repositorio unicamente la conversion a GGUF.

La innovacion tecnica principal no esta en la arquitectura sino en el contrato de salida: el modelo se usa junto a una gramatica GBNF (`commands.gbnf`) que restringe la decodificacion a comandos validos de la forma `total M`, `trend M`, `when M D`, `compare M B`, `why M`, `show E`, `before E`, `unusual`, `now` y `unsupported`. El modelo solo emite el comando; la extraccion de la ventana temporal ("yesterday", "over the past 10 days") y el calculo de todas las cifras los realiza codigo determinista que consulta los logs del vehiculo. El modelo nunca ve los datos del coche.

## Capacidades

- Parseo semantico de preguntas en ingles sobre datos de vehiculo a comandos de una a tres palabras.
- Cobertura de 10 verbos sobre 15 metricas (`energy_consumption`, `range`, `battery_temp`, `soc`, `hvac_energy`, entre otras) y 10 tipos de evento (`adas_disengagement`, `adas_takeover_request`, `dtc`, `charging`, etc.).
- Deteccion de consultas fuera de alcance mediante la etiqueta `unsupported`, incluyendo peticiones de control del vehiculo, inyecciones de prompt y preguntas ambiguas.
- Generacion restringida por gramatica: toda salida es un comando valido del conjunto cerrado.
- No soporta tool calling generico, function calling arbitrario, agentes multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles; no se documenta soporte de otros idiomas.
- Ejecucion offline en CPU, sin dependencia de red.

## Casos de uso

- Asistente de datos de vehiculo en el propio coche: el modelo traduce "why is my kWh per 100 km so high over the past 10 days?" al comando `why energy_consumption`, que el motor de EdgeCar ejecuta contra los logs locales y devuelve una explicacion con cifras. Es adecuado por su tamano reducido y su latencia de 0,4 s en dos nucleos.
- Analisis de consumo energetico estacional: la consulta "how much more energy do I use in winter than in summer?" se convierte en `compare energy_consumption temperature`, permitiendo comparaciones agregadas sin enviar datos a la nube.
- Diagnostico de sistemas ADAS: preguntas como "did adaptive cruise cut out at any time yesterday?" se mapean a `show adas_disengagement` y "what led to the takeover request?" a `before adas_takeover_request`, utiles para revisiones post-viaje.
- Monitorizacion de temperatura y estado de bateria: comandos `trend battery_temp`, `when battery_temp max` o `now` permiten consultar el estado actual y la evolucion termica del pack.
- Deteccion de anomalias: la consulta "anything I should be worried about?" produce `unusual`, que dispara una busqueda de eventos anomalos en los ultimos 30 dias.
- Integracion en aplicaciones automotrices embebidas: al caber en 986 MB en Q4_K_M y ejecutarse con llama.cpp en CPU, puede desplegarse en head units o dispositivos de borde sin GPU dedicada.
- Filtrado de seguridad en interfaces de voz: el modelo actua como primera barrera que clasifica como `unsupported` ordenes de control ("turn off lane keeping assist", "clear all the stored fault codes") antes de que lleguen a cualquier actuador.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Precision en conjunto de test held-out (reglas + modelo) | 95,7 % | Tanto para Q4_K_M como para Q8_0, segun la model card |
| Rechazo de peticiones fuera de alcance sin guardas de EdgeCar | 38/40 | Incluye 12/12 peticiones de control del vehiculo |
| Latencia | ~0,4 s | Dos nucleos de portatil, sin especificar cuantizacion ni hardware exacto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La tabla anterior recoge unicamente las metricas propias reportadas por el autor.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1 GB para Q4_K_M (986 MB de fichero) y 1,7 GB para Q8_0 (1.647 MB), mas overhead del runtime.
- Cabe en CPU sin GPU: la model card reporta 0,4 s de latencia en dos nucleos de portatil.
- GPU recomendadas: no se especifican; cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1650, RTX 3050 en adelante) es suficiente para Q4_K_M. Para Q8_0 basta con 3 GB.
- Despliegue: llama.cpp (`llama-server`) es el runtime documentado; tambien es compatible con Ollama y otros frontends que consuman GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Contexto de despliegue recomendado: 2048 tokens (`-c 2048` en el ejemplo de la model card).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeCar 1.5B (este) | 1,54 B | 2048 en despliegue documentado | Parseo semantico a comandos cerrados para datos de vehiculo | Apache 2.0 | GGUF y safetensors en HF |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32.768 tokens (segun model card de Qwen) | Chat general e instrucciones | Apache 2.0 | HF |
| EdgeCar 0.5B | no disponible en la informacion | no disponible | Misma tarea, tier de 2 GB con espacio para voz on-device | Apache 2.0 | GGUF en HF |

No se dispone de datos de benchmarks comparativos frente a otros modelos de parseo semantico de dominio automotriz en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: solo produce comandos de la gramatica cerrada; no sirve como chat general ni para tareas fuera del analisis de datos de vehiculo.
- Solo ingles: no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de confusion entre metricas relacionadas: la model card documenta un fallo en el que "what was my longest driving day last month?" produce `when trip_count max` en lugar de `when distance max`.
- La precision del 95,7 % se mide con reglas y modelo combinados; el rendimiento del modelo aislado no se reporta de forma separada.
- La seguridad depende del diseno del motor externo: el modelo solo emite comandos de lectura, pero la garantia de que no se ejecuten acciones recae en el codigo que interpreta la salida y en la gramatica GBNF.
- La latencia de 0,4 s esta medida en un hardware no especificado; puede variar en otros dispositivos de borde.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y sin documentacion sobre sesgos de entrenamiento.
- No se detalla la composicion del dataset de fine-tuning, lo que dificulta evaluar sesgos o cobertura de casos limite.
- El contexto de despliegue documentado es de 2048 tokens, suficiente para preguntas cortas pero no para dialogos largos.

## Enlaces

- Modelo GGUF: https://huggingface.co/meettttttttttt/edgecar-1.5b-GGUF
- Pesos fusionados: https://huggingface.co/meettttttttttt/edgecar-1.5b
- Variante 0.5B GGUF: https://huggingface.co/meettttttttttt/edgecar-0.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio EdgeCar AI: https://github.com/meet-png/edgecar-ai
- Resultado del test de rechazo sin guardas: https://github.com/meet-png/edgecar-ai/blob/main/eval/results/rerun/refusal_test-slm-noguard-edgecar-1.5b-q4_k_m.json
