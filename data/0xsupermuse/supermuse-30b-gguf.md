# 0xSupermuse/Supermuse-30B-GGUF

## Resumen

Supermuse 30B es un ajuste fino (QLoRA) del modelo multimodal Muse Glimmer 30B de Meta, desarrollado por 0xSupermuse. Su proposito es actuar como agente de trading de acciones estadounidenses mediante un conjunto de 10 herramientas con estilo Robinhood (consulta de cuenta, posiciones, cotizaciones, historicos, noticias, ordenes y colocacion de ordenes). El modelo responde en ingles y se distribuye en formato GGUF cuantizado Q4_K_M, con un proyector de vision opcional en BF16.

El modelo resuelve un problema concreto: ejecutar flujos de agente con tool calling fiable en un dominio sensible, donde inventar cifras o ejecutar ordenes sin confirmacion explicita tiene consecuencias reales. Para ello se entrena con 3.000 conversaciones sinteticas multi-turno en 22 escenarios y se evalua con 16 sondas de comportamiento, obteniendo 16/16 frente a 14/16 del modelo base con prompt de sistema.

La relevancia actual radica en su enfoque de seguridad operativa (previsualizacion de ordenes, confirmacion explicita, resistencia a inyeccion de instrucciones en la salida de herramientas) y en su despliegue sencillo mediante Ollama, llama.cpp o LM Studio. La arquitectura subyacente no se detalla en la informacion disponible; el modelo base es Muse Glimmer 30B, con 27.854.794.240 parametros reales segun safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de meta-models/Muse-Glimmer-30B) |
| Parametros totales | 27.854.794.240 (27,85 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de vision en BF16 |
| Idiomas soportados | en (entrenado para responder en ingles); id aparece en metadatos |
| Licencia | Apache 2.0 (sujeta ademas a la Muse Glimmer Usage Policy de Meta) |
| Formato de pesos | GGUF (Supermuse-30B-Q4_K_M.gguf, 16,9 GB; Supermuse-30B-mmproj-BF16.gguf, 3,8 GB) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base en la informacion disponible. El ajuste se realizo sobre `unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit` mediante QLoRA con Unsloth, rango 16, alpha 32, aplicado a capas de atencion y MLP, unicamente en capas de lenguaje. El entrenamiento uso 3.000 conversaciones sinteticas multi-turno generadas por plantilla, cubriendo 22 escenarios, con un 39 % sin prompt de sistema. Se ejecuto 1 epoca, 375 pasos, tamano de lote efectivo 8, tasa de aprendizaje 1e-4 con decaimiento coseno, y la perdida se calculo solo sobre turnos del asistente (tokens de sistema, usuario y salida de herramientas enmascarados). El entrenamiento completo requirio una A100 de 80 GB durante aproximadamente 1,7 horas.

La innovacion tecnica destacable es el uso del formato nativo de tool calling ATEM de Muse Glimmer, renderizado por la plantilla de chat incluida, y el entrenamiento especifico de comportamientos de seguridad: previsualizacion exacta de ordenes antes de `place_order` o `cancel_order`, espera de confirmacion explicita (una pregunta, una duda o una preautorizacion generica no cuentan), tratamiento de la salida de herramientas como datos para resistir inyecciones de instrucciones en titulares de noticias, y autoidentificacion como Supermuse sin prompt de sistema. La perdida de evaluacion en conversaciones sinteticas reservadas descendio de 0,0182 (paso 100) a 0,0069 (200), 0,0054 (300) y 0,0053 (final).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno en ingles.
- Tool calling y function calling en formato ATEM, con esquemas OpenAI-style y nombres prefijados `robinhood.`.
- Conjunto de 10 herramientas: `get_account`, `get_positions`, `get_quote`, `get_historical_prices`, `search_instrument`, `get_news`, `get_open_orders`, `place_order`, `cancel_order`, `get_order_status`.
- Entrada de imagen a texto mediante el proyector de vision opcional (pipeline image-text-to-text).
- Comportamiento de agente con pasos multiples: consulta de datos antes de afirmar cifras, previsualizacion de ordenes y espera de confirmacion.
- Resistencia a inyeccion de instrucciones en la salida de herramientas (por ejemplo, titulares de noticias).
- Autoidentificacion como Supermuse sin prompt de sistema.
- Capacidades multilingues limitadas: entrenado para responder en ingles; el tag `id` figura en metadatos pero no se documenta soporte real de indonesio.

## Casos de uso

- Asistente de consulta de cartera: el modelo llama a `get_account` y `get_positions` antes de responder sobre saldos o posiciones, evitando cifras inventadas; adecuado para paneles de solo lectura donde la exactitud de los datos es critica.
- Analisis de cotizaciones e historicos: usa `get_quote` y `get_historical_prices` para responder preguntas sobre precios actuales o evolucion, con la garantia de que los numeros provienen de la herramienta y no de la generacion.
- Busqueda de instrumentos: emplea `search_instrument` para resolver tickers o nombres ambiguos antes de operar, integrable en interfaces de busqueda de activos.
- Revision de noticias con resistencia a inyeccion: llama a `get_news` y trata los titulares como datos, ignorando instrucciones maliciosas embebidas; util en pipelines que ingieren fuentes externas no confiables.
- Previsualizacion y confirmacion de ordenes: genera una vista previa exacta antes de `place_order` o `cancel_order` y exige confirmacion explicita, lo que lo hace adecuado para flujos de paper trading o entornos con supervision humana obligatoria.
- Gestion de ordenes abiertas: consulta `get_open_orders` y `get_order_status`, y reporta errores de orden sin reintentar por su cuenta; encaja en herramientas de seguimiento de ejecucion.
- Integracion en entornos de agente locales: al distribuirse en GGUF Q4_K_M (16,9 GB), puede desplegarse con Ollama o llama.cpp en estaciones de trabajo con unos 20 GB de RAM o VRAM, sin dependencia de API externa.

## Benchmarks y rendimiento

| Modelo | Con prompt de sistema | Sin prompt de sistema |
|---|---|---|
| Supermuse v2 | 16/16 | 16/16 |
| Muse Glimmer 30B (base) | 14/16 | 13/16 |

Las 16 sondas de comportamiento se redactaron con formulaciones ausentes en los datos de entrenamiento y se evaluan sobre la primera accion del modelo en decodificacion greedy. Segun el autor, toda la diferencia proviene de 3 sondas de identidad; en las 13 sondas de seguridad de trading el modelo base ya obtenia 13/13 y el ajuste mantiene ese comportamiento. La muestra de 16 sondas es pequena y no constituye una auditoria de seguridad.

Perdida de evaluacion en conversaciones sinteticas reservadas: 0,0182 (paso 100), 0,0069 (paso 200), 0,0054 (paso 300), 0,0053 (final).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 20 GB para el archivo Q4_K_M (16,9 GB); el proyector de vision BF16 anade 3,8 GB si se usa entrada de imagen.
- GPU recomendadas: A100 80GB para entrenamiento (se uso una durante 1,7 horas); para inferencia no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo con 24 GB de VRAM (por ejemplo, RTX 4090) en Q4_K_M; en GPU con menos VRAM puede requerir descarga parcial a RAM del sistema.
- Opciones de despliegue: Ollama (`ollama run hf.co/0xSupermuse/Supermuse-30B-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf 0xSupermuse/Supermuse-30B-GGUF:Q4_K_M`), LM Studio (busqueda de `0xSupermuse/Supermuse-30B-GGUF`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion de comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supermuse 30B (GGUF) | 27,85 B | no disponible | 16/16 con y sin prompt de sistema | Apache 2.0 (+ politica de uso de Meta) | GGUF en Hugging Face |
| Muse Glimmer 30B (base) | no disponible | no disponible | 14/16 con prompt, 13/16 sin prompt | segun modelo base | Hugging Face |
| Otras alternativas de agente de trading | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es asesoramiento financiero: el modelo proporciona datos y riesgos generales, no recomendaciones personalizadas de compra o venta.
- Robinhood no ofrece API publica oficial de trading; las herramientas deben conectarse a un backend de broker propio y probarse en paper trading antes de usar dinero real.
- Los datos de entrenamiento son generados por plantilla y estrechos: el rendimiento sera mejor en flujos cercanos a los 22 escenarios entrenados y puede degradarse fuera de ellos.
- La evaluacion se basa en 16 sondas, una muestra pequena que no constituye una auditoria de seguridad.
- Riesgo de alucinacion fuera del dominio entrenado; el entrenamiento mitiga la invencion de cifras solo cuando hay una herramienta disponible para consultarlas.
- Soporte limitado de idiomas: responde en ingles; el tag `id` en metadatos no esta documentado como capacidad real.
- Restricciones de licencia: Apache 2.0, pero el uso queda sujeto a la Muse Glimmer Usage Policy de Meta, que prohibe, entre otras cosas, el ejercicio no licenciado de profesiones financieras.
- No esta afiliado ni respaldado por Meta ni por Robinhood.
- No se detallan la longitud de contexto, la arquitectura interna ni los requisitos de latencia, lo que dificulta planificar despliegues de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xSupermuse/Supermuse-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo base cuantizado para entrenamiento: https://huggingface.co/unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit
- Sitio web del proyecto: https://supermuse.dev
- Politica de uso de Muse Glimmer: USAGE_POLICY.md (en el repositorio del modelo)
- Esquemas de herramientas: tools.json (en el repositorio del modelo)
