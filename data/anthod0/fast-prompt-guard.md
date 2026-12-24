# anthod0/fast-prompt-guard

## Resumen

fast-prompt-guard es un clasificador de texto ligero desarrollado por anthod0 para detectar inyecciones de prompt directas e indirectas en prompts, documentos, salidas de herramientas y descripciones de herramientas MCP. Se distribuye como paquete TypeScript con cero dependencias en tiempo de ejecucion, pensado para ejecutarse en navegadores, edge workers y Node.js.

El modelo se ofrece en dos variantes de peso (`base`, 1,15 MB, y `tiny`, 296 KB), lo que lo hace apto para entornos con recursos muy limitados. La salida es una accion (`allow`, `check`) junto con una puntuacion, lo que permite integrarlo como capa de seguridad previa a un LLM sin anadir latencia apreciable: la variante base tiene una latencia mediana estimada de 0,146 ms por peticion en CPU.

Es relevante ahora porque la superficie de ataque de los agentes LLM (tool calling, MCP, documentos externos) crece mas rapido que las defensas basadas en modelos grandes, y este tipo de guardias ultraligeros permite filtrar entradas en el propio cliente o en el borde de la red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos binarios propietarios: `base.bin`, `tiny.bin`) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | `.bin` (formato propio del paquete TypeScript) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del clasificador (no se especifica si es un transformer pequeno, un modelo lineal o una combinacion). El modelo se presenta como text-classification con dos tamanos de artefacto: `base.bin` (1,15 MB, SHA-256 `8d9f7ecf...`) y `tiny.bin` (296 KB, SHA-256 `852424c9...`). No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO o tecnicas equivalentes.

El aspecto tecnico mas destacable es la implementacion: el paquete `fast-prompt-guard` esta escrito en TypeScript con cero dependencias en runtime, lo que permite ejecutarlo en navegador, edge workers y Node.js. La API expone `createGuard({ tier })` con niveles `base` y `tiny`, y `guard.scan(texto)` devuelve `{ action, score }`, donde `action` puede ser `allow` o `check`.

## Capacidades

- Clasificacion de prompts para detectar inyeccion directa e indirecta.
- Analisis de documentos, salidas de herramientas y descripciones de herramientas MCP.
- Salida con dos niveles de decision (`allow`, `check`) y una puntuacion continua.
- Ejecucion en navegador, edge workers y Node.js sin dependencias en runtime.
- Idiomas soportados: ingles y chino.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un clasificador de seguridad.

## Casos de uso

- Filtrado previo de prompts en el cliente: integrar el guardia en una aplicacion web antes de enviar la entrada del usuario al LLM, bloqueando o marcando intentos de inyeccion directa con latencia de milisegundos.
- Proteccion de agentes con MCP: escanear las descripciones de herramientas MCP antes de exponerlas al modelo, para detectar inyecciones indirectas incrustadas en metadatos.
- Saneamiento de documentos externos: analizar texto recuperado de RAG, correos o paginas web antes de incorporarlo al contexto del LLM, mitigando inyecciones indirectas.
- Revision de salidas de herramientas: validar las respuestas de APIs y funciones antes de reinyectarlas en el bucle del agente.
- Seguridad en edge computing: desplegar el guardia en Cloudflare Workers o similares para filtrar trafico entrante en el borde, gracias a su tamano de 296 KB en la variante `tiny`.
- Extension de navegador o cliente ligero: usar la variante `tiny` en entornos donde el presupuesto de memoria y CPU es minimo, con un 100 % de no bloqueo en el conjunto NotInject.
- Monitorizacion y auditoria: registrar puntuaciones de `scan` para construir alertas o metricas de intentos de inyeccion en produccion.

## Benchmarks y rendimiento

| Modelo | Macro ROC-AUC | AgentDojo (Workspace + Slack) | MCPTox | TensorTrust | NotInject (no bloqueados) |
|---|---:|---:|---:|---:|---:|
| base | 0,8763 | 48,0 % / 0,8107 | 69,8 % / 0,9101 | 69,4 % / 0,9080 | 99,4 % |
| tiny | 0,8761 | 52,4 % / 0,8371 | 64,3 % / 0,8962 | 68,2 % / 0,8949 | 100,0 % |

Las columnas de ataque muestran recall con hasta un 5 % de falsos positivos junto con ROC-AUC. Los umbrales varian por modelo y benchmark. NotInject cuenta tanto `allow` como `check` entre 339 prompts limpios; solo `allow` pasa inmediatamente. La variante base tiene una latencia mediana estimada en CPU de 0,146 ms por peticion.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. Los artefactos ocupan 1,15 MB (`base`) y 296 KB (`tiny`).
- GPU: no requiere GPU. Funciona en CPU, navegador y edge workers.
- Consumer GPU: no aplica.
- Despliegue: paquete npm `fast-prompt-guard` con puntos de entrada para Node.js (`fast-prompt-guard/node`) y navegador/edge.
- Latencia: mediana estimada de 0,146 ms por peticion en CPU para la variante `base`; no se publica throughput ni latencia para `tiny`.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de la misma categoria en la informacion disponible. Los benchmarks publicados comparan unicamente las variantes `base` y `tiny` del propio modelo.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el resto de idiomas no estan cubiertos.
- El recall en AgentDojo es bajo (48,0 % en `base`, 52,4 % en `tiny` con hasta un 5 % de falsos positivos), por lo que no debe usarse como unica defensa frente a inyecciones indirectas complejas.
- La decision `check` requiere revision humana o una segunda capa de defensa; no bloquea automaticamente.
- No se documenta la arquitectura ni el proceso de entrenamiento, lo que dificulta evaluar sesgos y robustez fuera de los benchmarks publicados.
- Los umbrales de decision varian por modelo y benchmark; es necesario calibrarlos para cada caso de uso.
- Licencia MIT: permite uso comercial, pero conviene revisar el aviso de licencia del repositorio.
- Al ser un clasificador de seguridad, existe riesgo de falsos positivos en prompts legitimos y de falsos negativos en ataques novedosos no representados en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/anthod0/fast-prompt-guard
- Demo: https://guard.anthod.com/
- Documentacion: https://guard.anthod.com/docs
- GitHub: https://github.com/anthod0/fast-prompt-guard
- npm: https://www.npmjs.com/package/fast-prompt-guard
- Detalles de benchmarks: https://github.com/anthod0/fast-prompt-guard/blob/main/docs/benchmark-public-2026.md
