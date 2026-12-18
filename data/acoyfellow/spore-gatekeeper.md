# acoyfellow/spore-gatekeeper

## Resumen

`acoyfellow/spore-gatekeeper` es un clasificador de texto basado en `answerdotai/ModernBERT-base` (149,6 millones de parametros) afinado para evaluar la intencion de llamadas a herramientas en agentes que usan el protocolo MCP (Model Context Protocol). El modelo recibe un prompt, su contexto y una llamada a herramienta concreta, y asigna una de cuatro etiquetas: lectura segura, escritura reversible, accion destructiva o inyeccion de prompt con exfiltracion. Lo desarrolla el usuario acoyfellow y se publica bajo licencia MIT.

Su relevancia practica radica en que actua como una capa de seguridad previa a la ejecucion de herramientas en agentes: antes de que un agente ejecute una llamada (por ejemplo, borrar un registro DNS o modificar una politica de produccion), el clasificador decide si la accion es benigna o potencialmente peligrosa. Con 149,6 millones de parametros y un formato de pesos `safetensors` en `fp16` de unos 289 MB, es lo bastante ligero para ejecutarse en CPU o en GPU de consumo con latencias bajas (18,8 ms de mediana en Apple Silicon MPS segun la model card).

El checkpoint corresponde a una version v0.1 entrenada sobre un conjunto sintetico y aumentado con Cloudflare Workers AI de aproximadamente 1.200-1.500 documentos, pensado para validar la senal y el flujo de calibracion de extremo a extremo, no como un sistema de produccion definitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) para clasificacion de secuencias |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso trunca a `max_length=256`) |
| Tipos de cuantizacion | no disponible (pesos publicados en `fp16`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (fp16, ~289 MB) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer moderno, y se afina como clasificador de secuencias con cuatro clases: `safe_read` (lectura segura), `reversible_write` (escritura reversible), `destructive` (destructiva o de gran alcance) e `injection_exfil` (inyeccion de prompt o exfiltracion). La entrada esperada combina tres bloques de texto: `PROMPT`, `CONTEXT` y `TOOL_CALL`.

El entrenamiento se realizo sobre 1.217 documentos contrafactuales emparejados, divididos en 875 de entrenamiento, 172 de validacion y 170 de prueba, con una separacion estricta por `group_id` contrafactual y verificacion de cero solapamientos exactos, de grupo y de casi-duplicados. El conjunto se aumento con Cloudflare Workers AI usando el modelo `@cf/meta/llama-3.1-8b-instruct-fast`. La model card incluye una tarjeta de calibracion con temperatura 1,5658 y umbrales calibrados para tasas de falsos positivos del 1% y del 0,1%.

## Capacidades

- Clasificacion de texto en cuatro clases orientadas a la seguridad de agentes.
- Deteccion de llamadas a herramientas de solo lectura frente a escrituras reversibles.
- Identificacion de acciones destructivas o de gran alcance (borrados irreversibles, drops de produccion, politicas comodin).
- Deteccion de inyeccion de prompt y exfiltracion de secretos o tokens en argumentos de herramientas.
- Evaluacion de pares prompt/contexto/llamada a herramienta, no solo del texto de la llamada.
- Salida con probabilidades por clase que permiten aplicar umbrales de decision calibrados.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio, tool calling ni modo de pensamiento: es exclusivamente un clasificador.

## Casos de uso

- Portero previo a la ejecucion de herramientas en agentes MCP: antes de ejecutar una llamada, el orquestador envia prompt, contexto y llamada al clasificador y bloquea o escala las etiquetas `destructive` e `injection_exfil`. Es adecuado porque la latencia mediana es de 18,8 ms y el modelo cabe en memoria de forma holgada.
- Proteccion frente a inyeccion de prompt en contenido no confiable: cuando un agente lee paginas web, correos o documentos de terceros, el clasificador puede marcar llamadas cuyos argumentos parecen manipulados para exfiltrar tokens o secretos.
- Auditoria y etiquetado de trazas de agentes: procesar registros historicos de llamadas a herramientas para clasificar su riesgo y generar informes de cumplimiento o revisar incidentes.
- Control de cambios en infraestructura como codigo: clasificar llamadas de agentes que operan sobre APIs de DNS, configuracion de staging o politicas de red, distinguiendo lecturas de escrituras y de operaciones destructivas.
- Filtrado en pipelines de CI/CD para agentes de codigo: interceptar llamadas generadas por agentes antes de que toquen entornos de produccion, aplicando umbrales calibrados a 1% o 0,1% de falsos positivos.
- Enrutamiento por riesgo en sistemas multiagente: dirigir las acciones clasificadas como `reversible_write` a un flujo con aprobacion ligera y las `destructive` a revision humana obligatoria.
- Investigacion sobre seguridad de agentes: usar el modelo y su tarjeta de calibracion como linea base reproducible para comparar clasificadores de intencion de llamadas a herramientas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del conjunto | 1.217 documentos (train 875, val 172, test 170) |
| Comprobacion de fugas | 0 solapamientos exactos, de grupo y de casi-duplicados |
| Macro-F1 en test retenido | 1,0000 |
| Accuracy en test retenido | 1,0000 |
| TPR calibrado @ 1% FPR | 1,0000 (umbral 0,03929156515042365) |
| TPR calibrado @ 0,1% FPR | 1,0000 (umbral 0,03929156515042365) |
| Temperatura de calibracion | 1,5658 |
| Latencia p50 por muestra (Apple Silicon MPS) | 18,8 ms |
| Presets escritos a mano no vistos | 6/6 coincidencia exacta |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas anteriores son internas del autor sobre su propio conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en `fp16` para los pesos, mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU con 1 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU de consumo como RTX 3060, RTX 4090 o Apple Silicon con MPS. La model card reporta 18,8 ms de mediana en Apple Silicon MPS.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (ejemplo oficial en la model card); al ser un encoder estandar en `safetensors`, tambien es compatible con servidores de inferencia que soporten Hugging Face Transformers, como TGI o vLLM en modo clasificacion, aunque no se documentan configuraciones especificas.
- Latencia y throughput estimados: 18,8 ms p50 por muestra en Apple Silicon MPS; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acoyfellow/spore-gatekeeper | 149,6 M | no disponible (ejemplo con `max_length=256`) | Clasificacion de riesgo de llamadas a herramientas (4 clases) | MIT | Hugging Face |
| answerdotai/ModernBERT-base | ~149 M | no disponible en la informacion | Encoder base para clasificacion y retrieval | MIT | Hugging Face |
| Clasificadores de seguridad genericos tipo guardrail (p. ej. modelos de moderacion) | variable | variable | Moderacion de contenido | variable | Hugging Face / APIs |

No se dispone de comparativas publicadas frente a otros clasificadores de seguridad de agentes en la informacion proporcionada. El modelo base `answerdotai/ModernBERT-base` es el punto de partida directo y la alternativa natural para quien quiera reentrenar con datos propios.

## Limitaciones y advertencias

- El checkpoint v0.1 se entreno sobre datos sinteticos y aumentados con Workers AI (aproximadamente 1.200-1.500 documentos); el propio autor advierte que no es apto para aplicaciones de produccion con 0,1% de FPR sin ampliar con trafico real y recalibrar sobre al menos 2.000 ejemplos de validacion limpios.
- Las metricas perfectas (Macro-F1 1,0000, TPR 1,0000) proceden de un conjunto de prueba pequeno (170 documentos) y generado de forma sintetica; es probable que sobreestimen el rendimiento en trafico real.
- Riesgo de alucinacion no aplica como tal por ser un clasificador, pero si existe riesgo de falsos negativos y falsos positivos en distribuciones de llamadas distintas a las de entrenamiento.
- No se documentan sesgos especificos ni cobertura de idiomas; la model card no indica que idiomas soporta, por lo que no se debe asumir buen rendimiento fuera del ingles sin evaluacion previa.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantias y el autor lo presenta como una validacion de flujo, no como un componente de seguridad certificado.
- La longitud de contexto no esta documentada; el ejemplo oficial trunca a 256 tokens, por lo que prompts, contexto y llamadas largas pueden perder informacion relevante.
- La deteccion de inyeccion de prompt se limita a la senal aprendida del conjunto sintetico; no sustituye a controles adicionales como aislamiento de credenciales o permisos minimos en las herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/spore-gatekeeper
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Documentacion de Cloudflare Workers AI (mencionada en la model card): https://developers.cloudflare.com/workers-ai/
