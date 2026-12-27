# DAN-Lab/claude-code-lowcost-router

## Resumen

`DAN-Lab/claude-code-lowcost-router` no es un modelo de lenguaje, sino un repositorio de plantillas de configuracion y utilidades de linea de comandos publicado por DAN Lab. Su proposito es documentar como redirigir clientes de agentes de programacion como Claude Code, Cline, Roo Code o Cursor hacia la pasarela de API propia de DAN Lab, que ofrece protocolos compatibles tanto con Anthropic (`/v1/messages`) como con OpenAI (`/v1/chat/completions`).

El repositorio incluye una CLI en Node.js 18+ (`calc-savings.mjs`), sin dependencias, que consulta el endpoint `https://danlab.tech/api/pricing` para estimar el gasto mensual y anual en distintos escenarios de volumen de tokens (80 millones de entrada, 8 millones de salida y un 60 % de acierto de cache en la configuracion por defecto) y compararlo con los precios oficiales.

Su relevancia es practica: el autor afirma reducciones de coste del 80 % al 97 % frente a las APIs oficiales, con multiplicadores desde `0,03x` y descuentos de lectura de prompt cache de hasta el 85 %. No obstante, la ficha se limita a describir el artefacto publicado; no hay en la informacion disponible ningun modelo entrenado por DAN Lab con arquitectura, parametros o contexto verificables, por lo que la mayoria de especificaciones tecnicas figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; es un conjunto de plantillas de configuracion y una CLI de calculo de costes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos; solo archivos `.env.example`, `.json` y `.mjs`) |

## Arquitectura y entrenamiento

No aplica: el artefacto no contiene un modelo entrenado ni una arquitectura de red neuronal. En terminos de ingenieria, el repositorio se organiza en cuatro componentes: `calc-savings.mjs`, un script ESM de Node.js 18+ sin dependencias que consulta el endpoint de precios en vivo y calcula comparativas de gasto mensual y anual con opciones como `--preset`, `--protocol`, `--tier`, `--official-cache-ratio` y `--format markdown|json`; las plantillas `configs/claude-code.env.example` y `configs/claude-code.settings.json`, que definen tres variables de entorno (`ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_MODEL`); `configs/cline-roo-code.example.json`, con presets nativos Anthropic y compatibles con OpenAI; y `configs/cursor-openai-override.json` para la opcion "Override OpenAI Base URL" de Cursor.

La model card detalla la diferencia de protocolo entre clientes: Claude Code y el proveedor Anthropic de Cline usan el formato nativo Anthropic sobre `https://api.danlab.tech`, al que el SDK anade `/v1/messages` automaticamente, mientras que Cursor y el modo OpenAI-Compatible de Cline y Roo Code requieren `https://api.danlab.tech/v1` para acceder a `/chat/completions` y `/models`. Los modelos citados en la documentacion como disponibles en la pasarela incluyen identificadores como `claude-sonnet-5-5`, `gpt-6.3-astra` y `gemini-4-carbon`, ademas de modelos especializados de seguridad `deepseek-cyber` y `qwen4-cyber` ofrecidos en un nivel gratuito de `$0.00 / 1M`. No se proporciona informacion sobre entrenamiento, datos o tecnicas de optimizacion de los modelos servidos detras de la pasarela.

## Capacidades

- Configuracion declarativa para redirigir Claude Code mediante variables de entorno o mediante el bloque `env` persistente en `~/.claude/settings.json`.
- Soporte dual de protocolos: nativo Anthropic (`/v1/messages`) y compatible con OpenAI (`/chat/completions`, `/models`).
- Compatibilidad documentada con los clientes Claude Code, Cline, Roo Code y Cursor.
- Calculo de ahorro mensual y anual con la CLI `calc-savings.mjs`, con presets (`solo-dev`, `heavy-agent`, `team-5`) y salida en Markdown o JSON.
- Consulta de precios en vivo mediante la API `https://danlab.tech/api/pricing` y ajuste por niveles de prioridad (por ejemplo, `pro-cache` a `1,2x`).
- Parametro `--official-cache-ratio` para comparar escenarios asumiendo distintos descuentos de lectura de cache en la API oficial.
- Documentacion de soporte de tool calling y streaming SSE en la pasarela, segun la propia model card.
- No se declaran capacidades de generacion, razonamiento, vision, audio ni multilingues propias del repositorio.

## Casos de uso

- Reduccion de coste en flujos de agentes de programacion: configurar Claude Code con las tres variables de entorno indicadas permite enviar las peticiones a la pasarela de DAN Lab sin modificar el codigo fuente del cliente, con el objetivo declarado de recortar entre un 80 % y un 97 % la factura mensual frente a la API oficial.
- Estimacion previa de presupuesto: ejecutar `node calc-savings.mjs` con el preset `heavy-agent` calcula el gasto mensual y anual para un volumen de 80 millones de tokens de entrada y 8 millones de salida con un 60 % de acierto de cache, util para justificar o descartar el cambio de proveedor.
- Comparativa equitativa frente a la API oficial: la opcion `--official-cache-ratio 0.1` permite estimar el gasto oficial suponiendo un 90 % de descuento en lecturas de cache, evitando comparaciones sesgadas.
- Despliegue en equipos: el preset `team-5` con nivel `pro-cache` (multiplicador `1,2x`) modela el consumo de cinco ingenieros sobre el nivel prioritario, lo que sirve para planificar el saldo a precargar.
- Integracion en Cursor mediante "Override OpenAI Base URL": sustituir la URL base por `https://api.danlab.tech/v1` y anadir los identificadores exactos de modelo permite reutilizar una unica clave para modelos de distintos proveedores.
- Validacion sin coste: la model card propone usar primero los modelos gratuitos `deepseek-cyber` y `qwen4-cyber` con saldo `$0` para comprobar latencia, streaming SSE y tool calling antes de realizar cualquier deposito.
- Estandarizacion de configuracion entre herramientas: las plantillas JSON permiten versionar la configuracion de Cline, Roo Code y Cursor en un repositorio e incorporarla al onboarding de nuevos desarrolladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara afirmaciones de coste y ahorro (multiplicadores desde `0,03x`, descuentos de prompt cache de hasta el 85 % y ahorros del 80 % al 97 %), sin mediciones de calidad, latencia o throughput reproducibles.

## Requisitos de hardware

- VRAM: no aplica, porque el repositorio no contiene pesos. El consumo de inferencia se produce en los servidores de la pasarela de DAN Lab.
- Hardware local: cualquier maquina con Node.js 18 o superior para ejecutar `calc-savings.mjs`; el script no tiene dependencias externas y requiere acceso HTTPS a `https://danlab.tech/api/pricing`.
- GPU: no aplica. Si el usuario quiere ejecutar localmente los modelos referenciados en la pasarela, la informacion disponible no incluye requisitos de VRAM.
- Despliegue: la integracion se realiza del lado del cliente de agentes (Claude Code, Cline, Roo Code, Cursor) mediante variables de entorno o ficheros JSON de configuracion; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card sugiere validarlos directamente con los modelos gratuitos en balance `$0`.

## Comparativa con modelos similares

| Artefacto | Tipo | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|
| DAN-Lab/claude-code-lowcost-router | Repositorio de configuracion y CLI | Plantillas de redireccion a pasarela dual Anthropic/OpenAI y calculo de ahorro | No disponible | Hugging Face (0 descargas, 0 likes) |
| Gateways LLM autohospedados (por ejemplo LiteLLM) | Software de enrutamiento de API | Proxy multiproveedor con soporte Anthropic y OpenAI | No disponible en esta fuente | No disponible en esta fuente |
| Routers comerciales de API (OpenRouter y similares) | Servicio gestionado | Enrutamiento multiproveedor con precios variables | No disponible en esta fuente | No disponible en esta fuente |

No hay en la informacion proporcionada datos de parametros, contexto o rendimiento para establecer una comparativa tecnica con modelos concretos.

## Limitaciones y advertencias

- El repositorio no es un modelo: no contiene arquitectura, pesos ni resultados de evaluacion, por lo que no puede evaluarse su calidad como generador de codigo.
- Las cifras de ahorro (80 %-97 %, multiplicadores `0,03x`, descuentos de cache de hasta `-85 %`) proceden exclusivamente de la model card del autor y no estan verificadas de forma independiente.
- La disponibilidad y los multiplicadores de precios cambian de forma dinamica: la propia model card indica una instantanea con marca `2026-12-27T09:29:34.004Z` y catalogo `2026-12-27-v8`, y pide volver a consultar el endpoint o ejecutar la CLI.
- Las plantillas incluyen marcadores de clave (`sk-danlab-your-key-here`) que el usuario debe sustituir; exponer claves en ficheros versionados dentro de `~/.claude/settings.json` o en repositorios puede filtrarlas.
- Redirigir un cliente a una pasarela de terceros implica envios de codigo y prompts a un servidor externo: hay que revisar las politicas de retencion y privacidad del proveedor antes de su uso en produccion.
- Algunos mensajes de la model card califican los modelos gratuitos como "uncensored", lo que puede implicar politicas de contenido permisivas; conviene validar la idoneidad para entornos corporativos.
- La redaccion promocional de la model card (referencias a "zero-deposit verification", "Frontier flagships") no debe interpretarse como evidencia tecnica independiente.
- La licencia no figura en los metadatos ni en la model card, de modo que las condiciones de uso comercial y redistribucion son desconocidas.
- La model card esta truncada en la informacion disponible (termina en "or visit danlab.tech/pricing ... for liv"), por lo que podria faltar contenido adicional.

## Enlaces

- Hugging Face: https://huggingface.co/DAN-Lab/claude-code-lowcost-router
- Sitio del autor: https://danlab.tech/
- Precios en vivo: https://danlab.tech/pricing
- Endpoint de precios consultado por la CLI: https://api.danlab.tech (y https://danlab.tech/api/pricing)
- Papers, repositorios de codigo, demos o articulos adicionales: no disponibles en la informacion proporcionada.
