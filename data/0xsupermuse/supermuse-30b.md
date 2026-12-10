# 0xSupermuse/Supermuse-30B

## Resumen

Supermuse 30B es un ajuste fino (fine-tune) del modelo multimodal Muse Glimmer 30B de Meta, orientado especificamente a la funcion de agente de trading para acciones estadounidenses con un conjunto de herramientas estilo Robinhood. Lo desarrolla 0xSupermuse y se distribuye bajo licencia Apache 2.0. El modelo resuelve el problema de orquestar operaciones financieras conversacionales: consultar saldos, cotizaciones, noticias y ordenes, y ejecutar compras o ventas con confirmacion explicita del usuario, todo ello mediante tool calling y function calling nativo.

Tecnicamente es un QLoRA (r=16, alpha=32) aplicado sobre los pesos BF16 de Muse Glimmer 30B, con 29.776.626.688 parametros totales (29,9B) y arquitectura `MuseGlimmerForConditionalGeneration`, un transformer multimodal de tipo image-text-to-text. El adaptador LoRA ya esta fusionado en los pesos publicados, por lo que el repositorio contiene el modelo completo listo para inferencia, con un build GGUF separado para despliegue local.

Su relevancia actual radica en que demuestra un caso de uso vertical muy concreto: un agente financiero que antepone la seguridad transaccional (previsualizacion de orden, confirmacion explicita, no reintento automatico, resistencia a inyeccion de instrucciones en la salida de herramientas) sobre la capacidad generalista. El modelo responde en ingles y esta pensado como base para integrar en backends de broker propios, no como asesor financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `MuseGlimmerForConditionalGeneration` (image-text-to-text) |
| Parametros totales | 29.776.626.688 (29,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF cuantizado en repositorio separado |
| Idiomas soportados | en (ingles); id (indonesio) segun metadatos |
| Licencia | Apache 2.0 (derivado de Muse Glimmer 30B, sujeto tambien a la Muse Glimmer Usage Policy de Meta) |
| Formato de pesos | safetensors (BF16); GGUF en `0xSupermuse/Supermuse-30B-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit`, una version cuantizada en 4 bits del Muse Glimmer 30B de Meta, y se entrena con QLoRA de Unsloth con rango r=16, alpha=32, aplicado a las capas de atencion y MLP, unicamente en las capas de lenguaje. El adaptador resultante se fusiona en los pesos BF16 originales, de modo que el artefacto publicado es un modelo completo de 29,9B parametros en `MuseGlimmerForConditionalGeneration`.

El entrenamiento utiliza 3.000 conversaciones sinteticas multi-turno generadas por plantilla, cubriendo 22 escenarios, de las cuales el 39% no incluye system prompt. Se realiza una sola epoca de 375 pasos con tamano de batch efectivo 8, learning rate 1e-4 con decaimiento coseno, y la perdida se calcula solo sobre los turnos del asistente (los tokens de sistema, usuario y salida de herramientas estan enmascarados). El entrenamiento completo se ejecuto en una unica A100 de 80 GB en aproximadamente 1,7 horas. La innovacion tecnica destacable no esta en la arquitectura sino en el formato: el modelo usa el formato nativo ATEM de tool calling de Muse Glimmer, renderizado por la plantilla `chat_template.jinja` incluida, y acepta herramientas en estilo OpenAI con prefijo `robinhood.`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con identidad propia ("Supermuse") incluso sin system prompt.
- Tool calling y function calling nativo en formato ATEM de Muse Glimmer, con 10 herramientas: `get_account`, `get_positions`, `get_quote`, `get_historical_prices`, `search_instrument`, `get_news`, `get_open_orders`, `place_order`, `cancel_order`, `get_order_status`.
- Razonamiento de agente multi-paso: consulta datos con herramientas antes de afirmar cifras; nunca inventa numeros.
- Flujo transaccional seguro: muestra previsualizacion exacta de la orden antes de `place_order` o `cancel_order` y espera confirmacion explicita; una pregunta, una duda o una preautorizacion generica no cuentan como confirmacion; cada nueva orden o cambio de cantidad genera nueva previsualizacion.
- Gestion de errores: reporta errores de orden y no reintenta por si mismo.
- Resistencia a inyeccion de prompts en la salida de herramientas (por ejemplo, titulares de noticias).
- Capacidad multimodal image-text-to-text heredada del modelo base (entrada de imagen y texto), aunque el fine-tune se centra en el flujo de herramientas.
- Capacidades multilingues limitadas: el modelo responde en ingles; los metadatos declaran tambien indonesio.

## Casos de uso

- Asistente de consulta de cartera: el modelo llama a `get_account` y `get_positions` para responder preguntas sobre saldo y posiciones abiertas, y cita cifras obtenidas de herramientas en lugar de estimarlas, lo que reduce el riesgo de datos financieros inventados.
- Cotizaciones y analisis de precio bajo demanda: usa `get_quote` y `get_historical_prices` para responder consultas sobre precio actual y evolucion historica de un valor, con trazabilidad de la fuente.
- Busqueda de instrumentos: emplea `search_instrument` para resolver tickers ambiguos o nombres de empresa antes de operar, evitando ordenes sobre simbolos incorrectos.
- Ejecucion de ordenes con confirmacion: gestiona el flujo completo de `place_order` con previsualizacion exacta y espera de confirmacion explicita, adecuado para interfaces de broker que requieren doble validacion humana.
- Gestion de ordenes abiertas: consulta `get_open_orders`, `get_order_status` y cancela con `cancel_order` tras nueva previsualizacion, util para paneles de seguimiento de operaciones.
- Resumen de noticias con resistencia a inyeccion: usa `get_news` tratando el contenido como datos y no como instrucciones, apropiado para resumenes de titulares sin riesgo de manipulacion del comportamiento del agente.
- Integracion en backends de broker propios: al no existir API publica oficial de Robinhood, el modelo se conecta a un backend de broker propio mediante las herramientas; sirve como capa de razonamiento conversacional sobre una API interna.
- Entornos de paper trading: validacion de flujos de agente antes de operar con dinero real, dado el enfasis del modelo en previsualizacion y confirmacion.

## Benchmarks y rendimiento

| Modelo | Con system prompt | Sin system prompt |
|---|---|---|
| Supermuse v2 | 16/16 | 16/16 |
| Muse Glimmer 30B (base) | 14/16 | 13/16 |

La evaluacion consiste en 16 sondas de comportamiento redactadas con formulaciones que no aparecen en los datos de entrenamiento, calificando la primera accion del modelo bajo decodificacion greedy. Segun el autor, toda la diferencia procede de 3 sondas de identidad; en las 13 sondas de seguridad transaccional el modelo base ya obtiene 13/13 y el fine-tune mantiene ese comportamiento sin mejorarlo de forma medible. El autor advierte que 16 sondas son una muestra pequena y que no constituye una auditoria de seguridad.

Perdida de evaluacion en conversaciones sinteticas reservadas: 0,0182 (paso 100), 0,0069 (paso 200), 0,0054 (paso 300), 0,0053 (final).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 29,9B parametros requieren aproximadamente 60 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 4 bits se reduce a unos 15-17 GB, y en 8 bits a unos 30 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 80GB o H100 80GB para BF16 sin cuantizar; A100 40GB o dos RTX 4090 en paralelo para cuantizaciones de 8 bits; una unica RTX 4090 (24 GB) o RTX 3090 para GGUF de 4 bits.
- Cabe en GPU de consumo: si, en formato GGUF cuantizado a 4 bits en tarjetas de 24 GB; el BF16 completo no cabe en GPU de consumo.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText` + `AutoProcessor`), vLLM y cualquier servidor compatible con la arquitectura Muse Glimmer; llama.cpp, Ollama o LM Studio mediante el build GGUF de `0xSupermuse/Supermuse-30B-GGUF`.
- Latencia y throughput: no disponibles. El autor solo documenta el coste de entrenamiento (1x A100 80GB, ~1,7 horas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supermuse 30B | 29,9B | no disponible | Agente de trading con tool calling | Apache 2.0 (+ politica de uso de Meta) | Hugging Face (BF16 y GGUF) |
| Muse Glimmer 30B (base) | ~30B | no disponible | Multimodal image-text-to-text generalista | segun Meta | Hugging Face (`meta-models/Muse-Glimmer-30B`) |
| Alternativas de agente financiero de 30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con el modelo base: Supermuse anade identidad propia y mantiene el comportamiento de seguridad transaccional del base, sin mejorarlo de forma medible en las 13 sondas de trading. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son generados por plantilla y cubren 22 escenarios, por lo que el modelo es estrecho: rinde mejor en flujos cercanos a esos escenarios y puede degradarse fuera de ellos.
- La evaluacion se basa en 16 sondas y el propio autor la califica de muestra pequena y no equivalente a una auditoria de seguridad.
- Riesgo de alucinacion mitigado pero no eliminado: el modelo esta entrenado para consultar herramientas antes de afirmar cifras, pero no hay garantia formal.
- Idioma: responde en ingles; el soporte de otros idiomas es limitado.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o documentos extensos.
- Licencia: Apache 2.0, pero al ser derivado de Muse Glimmer 30B queda sujeta tambien a la Muse Glimmer Usage Policy de Meta, que prohibe, entre otras cosas, el ejercicio no licenciado de profesiones financieras.
- No es asesoramiento financiero: el modelo ofrece datos y riesgos generales, no recomendaciones personalizadas de compra o venta.
- Robinhood no dispone de API publica oficial de trading; es necesario conectar las herramientas a un backend de broker propio y probar con paper trading antes de operar con dinero real.
- El modelo no esta afiliado ni respaldado por Meta ni por Robinhood.
- Para produccion, conviene validar el flujo de confirmacion de ordenes con pruebas propias, dado que el comportamiento entrenado depende de que el backend respete la previsualizacion y la confirmacion explicita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xSupermuse/Supermuse-30B
- Build GGUF: https://huggingface.co/0xSupermuse/Supermuse-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Version Unsloth del base: https://huggingface.co/unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit
- Sitio web del proyecto: https://supermuse.dev
