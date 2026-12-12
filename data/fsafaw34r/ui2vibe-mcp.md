# fsafaw34r/ui2vibe-mcp

## Resumen

`ui2vibe-mcp` no es un modelo de lenguaje, sino un servidor del Model Context Protocol (MCP) publicado en Hugging Face bajo el identificador `fsafaw34r/ui2vibe-mcp`. Lo desarrolla KR-PRO-Labs (cuenta `@sjdhfjdj30-hash`) y su funcion es actuar como capa de absorcion de interfaces de usuario: recibe referencias de UI (HTML, CSS, Tailwind, JSX/TSX, SFC de Vue o snapshots del DOM computado) y las destila en tokens de diseno, esqueletos de layout responsivos, fisica de movimiento y componentes listos para produccion en multiples frameworks.

El repositorio se presenta como la contraparte frontend de `clonevibe-mcp`, una herramienta del mismo autor centrada en extraer algoritmos de backend. La implementacion declarada es un paquete Node.js (requiere version 20 o superior, con ESM estricto en Node 22) que expone seis herramientas MCP y dos recursos integrados. No incluye pesos, no entrena ningun modelo y no genera texto de forma autonoma: la inteligencia la aporta el cliente MCP que lo invoca (por ejemplo, un asistente de codigo).

Su relevancia actual radica en el auge del "vibe coding" y de los agentes de desarrollo que necesitan integrar disenos de referencia sin arrastrar dependencias de librerias UI. La ficha se ha elaborado a partir de la model card publicada; los campos no cubiertos en ella se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Servidor MCP (Node.js, ESM estricto) con pipeline de 6 herramientas; no es un modelo neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (documentacion en ingles y coreano) |
| Licencia | MIT (segun badges de la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | no disponible (no hay pesos; paquete npm/Node.js) |

## Arquitectura y entrenamiento

El proyecto no entrena ningun modelo. Su arquitectura es un pipeline de procesamiento determinista implementado en Node.js que encadena seis etapas: `capture_ui_reference` (normalizador de AST de DOM y estilos), `extract_design_tokens` (conversion de color a OKLCH, escalas tipograficas y rejilla de 8 puntos), `decompose_layout_skeleton` (resolucion de ejes Flex/Grid, breakpoints y Container Queries), `extract_motion_physics` (extraccion de transiciones CSS, `@keyframes` y `cubic-bezier`, con resolucion de parametros de muelle de segundo orden: rigidez, amortiguacion, masa y tiempo de asentamiento), `synthesize_vibe_component` (sintesis multi-framework) y `audit_ui_fidelity` (auditoria WCAG y de estabilidad de layout).

Entre las innovaciones tecnicas declaradas destacan la conversion perceptiva a OKLCH con emparejamiento automatico de modo claro/oscuro, la poda de cadenas redundantes de `div` en landmarks semanticos HTML5, el soporte de CSS Subgrid y Container Queries, la extraccion de Scroll-Driven Timelines (`animation-timeline: view()`) y la sintesis de curvas de morphing de rutas SVG. No se documentan datos de entrenamiento, RLHF ni DPO porque no aplican.

## Capacidades

- Extraccion de tokens de diseno: conversion sRGB/Hex/HSL a OKLCH, clasificacion de roles semanticos (background, surface, text-primary, accent, border, glass) y generacion de contrapartidas para modo oscuro.
- Descomposicion de layout: poda de "div-soup" en etiquetas HTML5 semanticas, resolucion de ejes Flexbox/Grid, breakpoints `sm`, `md`, `lg`, `xl`, Container Queries y herencia de Subgrid.
- Fisica de movimiento: conversion de curvas `cubic-bezier` a parametros de muelle fisico y extraccion de timelines de scroll.
- Sintesis multi-framework: emision de componentes sin dependencias para `react-tailwind`, `react-css-vars`, `vanilla-css`, `vue-tailwind` y `svelte-css`, con variables CSS `:root`/`.dark` y extensiones de tema para Tailwind.
- Auditoria de accesibilidad y fidelidad: verificacion de contraste WCAG 2.1 AA (>= 4,5:1) y AAA (>= 7,0:1), objetivos tactiles minimos de 44x44 px, guardas de `prefers-reduced-motion`, fallbacks con `@supports` y estabilidad CLS, con puntuacion global de 0 a 100.
- Recursos MCP integrados: catalogo de presets de curvas de movimiento (`ui2vibe://presets/motion-curves`) y guia de flujo de trabajo (`ui2vibe://guide/ui-absorption-workflow`).
- No dispone de generacion de texto, razonamiento, codigo libre, vision ni audio propios: depende del cliente MCP que lo orquesta.

## Casos de uso

- Migracion de disenos a Tailwind: dado un snippet HTML/CSS legacy, el servidor extrae los tokens y emite una extension de `tailwind.config` con escalas tipograficas y de espaciado cuantizadas a la rejilla de 8 puntos, reduciendo el trabajo manual de traduccion.
- Armonizacion de modo claro/oscuro: a partir de una paleta en sRGB, `extract_design_tokens` genera las contrapartidas en OKLCH y las variables `:root`/`.dark`, lo que evita ajustes manuales de contraste en cada componente.
- Refactorizacion de layouts anidados: `decompose_layout_skeleton` colapsa cadenas de `div` de un solo hijo en landmarks semanticos, util en auditorias de accesibilidad y en la limpieza de bases de codigo heredadas.
- Sistemas de movimiento coherentes: `extract_motion_physics` convierte animaciones CSS dispersas en un conjunto unificado de parametros de muelle, lo que facilita mantener una identidad de movimiento consistente entre equipos.
- Generacion de componentes para multiples frameworks: un mismo diseno de referencia se puede sintetizar como componente React con Tailwind, Vue con Tailwind o CSS vanilla, lo que resulta util en equipos que mantienen varias implementaciones.
- Puerta de calidad en CI: `audit_ui_fidelity` puede integrarse en pipelines para bloquear fusiones que incumplan ratios de contraste WCAG, tamanos tactiles o que introduzcan animaciones sin guarda de movimiento reducido.
- Absorcion de referencias en agentes de codigo: conectado como servidor MCP a un asistente, permite que este "absorba" una captura de DOM de una web de referencia y la replique en el proyecto anfitrion sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un proceso Node.js que consume CPU y memoria del host.
- Requisito de runtime declarado: Node.js >= 20.0.0 (el pipeline se describe como ESM estricto sobre Node 22).
- Instalacion via `git clone`, `npm install`, `npm run typecheck`, `npm test` y `npm run build`; el cliente MCP se configura apuntando a `dist/index.js`.
- Despliegue como servidor MCP local en el cliente (por ejemplo, via configuracion `mcpServers` en JSON); no se documentan opciones de servidor remoto, vLLM, llama.cpp, Ollama ni TGI porque no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Funcion principal | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ui2vibe-mcp` | Servidor MCP | Absorcion de UI, tokens, layout, movimiento y auditoria | MIT (segun badge) | Hugging Face y GitHub de KR-PRO-Labs |
| `clonevibe-mcp` | Servidor MCP | Extraccion y trasplante de algoritmos de backend | no disponible en la informacion | GitHub de KR-PRO-Labs |
| Asistentes de codigo con vision (genericos) | Modelos multimodales | Replicar UI a partir de capturas | variable | no disponible |

No se dispone de datos de rendimiento comparables entre estas herramientas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, razonamiento ni codigo por si mismo; su utilidad depende del cliente MCP que lo invoca.
- La model card no detalla sesgos, tasas de alucinacion ni evaluaciones de calidad independientes; no hay evidencia publica de su comportamiento en produccion.
- El campo de licencia en Hugging Face figura como no disponible; el badge de la model card indica MIT, pero conviene verificar el archivo LICENSE del repositorio antes de un uso comercial.
- El identificador de Hugging Face (`fsafaw34r/ui2vibe-mcp`) no coincide con el nombre del paquete (`@kr-pro-labs/ui2vibe-mcp`), lo que puede generar confusion sobre la procedencia y el mantenimiento.
- Las fechas de creacion y actualizacion (noviembre de 2026) son posteriores a la redaccion de esta ficha y deben tratarse con cautela.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad.
- La documentacion esta en ingles y coreano; no se declara soporte de espanol.
- La fidelidad de la sintesis depende de la calidad del snapshot de DOM o del codigo de referencia aportado; no se documentan limites de tamano de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/fsafaw34r/ui2vibe-mcp
- Repositorio GitHub: https://github.com/KR-PRO-Labs/ui2vibe-mcp
- Repositorio relacionado: https://github.com/KR-PRO-Labs/clonevibe-mcp
- Organizacion: https://github.com/KR-PRO-Labs
- Perfil del autor: https://github.com/sjdhfjdj30-hash
- Especificacion MCP: https://modelcontextprotocol.io/
- Node.js: https://nodejs.org/
