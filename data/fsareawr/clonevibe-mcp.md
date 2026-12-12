# fsareawr/clonevibe-mcp

## Resumen

`clonevibe-mcp` es un servidor MCP (Model Context Protocol) publicado en Hugging Face bajo el identificador `fsareawr/clonevibe-mcp` y desarrollado por KR-PRO-Labs (el autor del repositorio figura como `fsareawr`). No es un modelo de lenguaje: es una herramienta de ingenieria de software que se conecta a clientes compatibles con MCP (Claude Desktop, Cursor, Windsurf, Antigravity) para extraer una funcionalidad concreta de una referencia externa (repositorio de GitHub, paquete de npm/PyPI/Cargo o bundle JS minificado) y trasplantarla al proyecto del usuario.

El problema que resuelve es el de la contaminacion de dependencias durante el flujo de "vibe coding": en lugar de clonar un repositorio entero o instalar arboles de dependencias, la herramienta calcula el cierre transitivo AST minimo que necesita la funcionalidad objetivo, sustituye las dependencias de terceros por micro-shims sin dependencias y adapta el codigo resultante a las convenciones del proyecto anfitrion.

La relevancia actual viene de su integracion con el protocolo MCP 1.0.4 y de su enfoque en verificacion de paridad 1:1 mediante vectores Golden I/O y generacion de parches unificados no destructivos. La model card no proporciona datos de arquitectura de red neuronal, parametros ni contexto, porque no aplica: la ficha describe una herramienta, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Servidor MCP (Node.js) con pipeline de 7 etapas: ingestion, localizacion de entrypoints, slicing AST, perfilado de estilo, sintesis de graft, verificacion de paridad y patch unificado |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el limite lo impone el cliente MCP) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | TypeScript, JavaScript, Python, Rust y Go (lenguajes de codigo analizados); interfaz en ingles y coreano |
| Licencia | MIT (segun el badge de la model card) |
| Formato de pesos | no disponible (no hay pesos; distribucion como paquete npm `@kr-pro-labs/clonevibe-mcp`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal. La arquitectura es un pipeline determinista de siete etapas encadenadas: (1) `ingest_reference` hidrata la fuente (URL de GitHub, directorio local, especificacion de registro `npm:`/`pypi:`/`cargo:`, mapa de ficheros inline o bundle JS minificado) en un `ReferenceSnapshot`; (2) `locate_feature_entrypoints` puntua y ordena simbolos frente a la consulta en lenguaje natural y la centralidad de llamadas; (3) `slice_engine_graph` calcula el cierre transitivo AST minimo; (4) `profile_target_vibe` detecta convenciones del proyecto anfitrion; (5) `synthesize_chameleon_graft` genera el modulo adaptado sin dependencias; (6) `verify_engine_parity` ejecuta vectores Golden I/O; (7) `preview_graft_patch` produce el diff unificado.

Entre las innovaciones tecnicas destacan el catalogo de 10 micro-shims sin dependencias (`lodash`, `uuid`, `axios`, `chalk`, `lru-cache`, `semver`, `crc-32`, `eventemitter3`, `base64`, `limiter`), el transpilador de polyfills automatico (consolidacion de imports en Go, `from __future__ import annotations` en Python, encapsulado de `pub mod zero_dep_shims` en Rust) y el perfilado de estilo "camaleon" (camelCase/snake_case/PascalCase, ESM/CommonJS, comillas, indentacion, manejo de errores). El pruning declarado del boilerplate va del 80% al 98%.

## Capacidades

- Extraccion de funcionalidades concretas (algoritmos, parsers de tablas, schedulers de reintentos, rutinas fisicas, maquinas de estado) desde referencias externas masivas.
- Slicing AST transitivo poliglota sobre TypeScript, JavaScript, Python, Rust y Go.
- Ingestion multi-fuente: repositorios de GitHub, directorios locales, paquetes `npm:`/`pypi:`/`cargo:`, mapas de ficheros inline y bundles JS minificados con formateo estructural token-aware.
- Sustitucion automatica de dependencias por micro-shims sin dependencias (`externalDepCount === 0`).
- Perfilado de estilo del proyecto anfitrion y asimilacion cross-lenguaje del codigo generado.
- Verificacion de paridad 1:1 con vectores Golden (vacios, limites numericos, Unicode/CJK, malformados, semillas deterministas) y emision de tests ejecutables (`vitest`, `pytest`, `cargo test`, `go test`).
- Generacion de parches unificados no destructivos con deduplicacion de shims y estrategias `append`, `prepend` y `smart-replace-symbol`.
- Cumplimiento completo de MCP 1.0.4: Tools, Resources y Prompts (`surgical_slice_feature`, `audit_zero_dep_graft`, `explain_algorithmic_blueprint`).
- CLI interactiva con subcomandos `--catalog`, `--profile <dir>`, `--slice <query>`, `--bench` y salida JSON con `--json`.
- No dispone de tool calling generativo, razonamiento multi-paso ni capacidades de vision o audio: es un servidor de herramientas, no un modelo.

## Casos de uso

- Extraccion de un algoritmo concreto de un repositorio grande: un ingeniero identifica un scheduler de reintentos en un repo de 50.000 lineas y `clonevibe-mcp` calcula el cierre AST minimo, elimina el boilerplate no relacionado (entre el 80% y el 98%) y entrega solo el codigo necesario adaptado al estilo del proyecto.
- Eliminacion de dependencias pesadas en produccion: se sustituyen imports de `lodash`, `axios` o `lru-cache` por micro-shims inline sin dependencias, reduciendo el arbol de dependencias del bundle y la superficie de ataque de la cadena de suministro.
- Portabilidad entre lenguajes: se perfila el proyecto anfitrion (por ejemplo, Python con `snake_case` y `from __future__ import annotations`) y se sintetiza el graft asimilando el codigo de referencia escrito originalmente en TypeScript.
- Integracion en flujos de vibe coding con clientes MCP: configurando el servidor en `mcp_config.json` de Claude Desktop, Cursor, Windsurf o Antigravity, el asistente puede invocar las herramientas MCP para ingerir referencias y proponer parches sin salir del editor.
- Verificacion de equivalencia antes de adoptar codigo de terceros: los vectores Golden I/O prueban mecanicamente la paridad 1:1 del codigo trasplantado y generan un fichero de test listo para ejecutar en el framework del proyecto anfitrion.
- Integracion no destructiva en un workspace existente: el motor de parches genera diffs unificados con estrategias `append`, `prepend` y `smart-replace-symbol`, permitiendo revisar los cambios antes de aplicarlos.
- Auditoria de grafts ya aplicados: la herramienta `audit_zero_dep_graft` revisa que el codigo integrado mantiene el conteo de dependencias externas a cero.
- Benchmarking deterministico en CI: el subcomando `--bench` ejecuta el benchmark de 7 etapas con mas de 3.000 operaciones por segundo declaradas, util para detectar regresiones de rendimiento en pipelines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la informacion disponible. La model card declara un rendimiento del benchmark deterministico propio de mas de 3.000 operaciones por segundo y un pruning de boilerplate del 80% al 98%, pero no aporta tablas comparativas con metricas estandar (MMLU, HumanEval, GSM8K u otras), que no aplican a una herramienta de este tipo.

## Requisitos de hardware

- VRAM: no aplica; no es un modelo de lenguaje y no requiere GPU.
- CPU/RAM: Node.js >= 20.0.0; el consumo de memoria depende del tamano del `ReferenceSnapshot` ingerido (repositorios grandes o bundles minificados incrementan el uso de memoria durante el slicing AST).
- GPU recomendadas: ninguna.
- Cabe en cualquier maquina de desarrollo convencional que ejecute Node.js 20 o superior.
- Opciones de despliegue: paquete npm `@kr-pro-labs/clonevibe-mcp` invocado via `npx -y` desde la configuracion del cliente MCP; tambien compilable desde fuente (`npm install && npm run build && npm test`).
- Latencia y throughput: mas de 3.000 operaciones por segundo en el benchmark deterministico declarado por el autor; la latencia real depende del tamano de la referencia y de la profundidad del cierre AST.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye herramientas comparables de slicing AST con integracion MCP, por lo que no se pueden ofrecer datos verificables de alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de vision, audio ni tool calling generativo. Cualquier expectativa en ese sentido es un error de categoria.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad del codigo sintetizado mas alla de la verificacion de paridad Golden I/O.
- La cobertura de lenguajes se limita a TypeScript, JavaScript, Python, Rust y Go; otros lenguajes no estan soportados segun la documentacion.
- El catalogo de micro-shims cubre solo 10 paquetes (`lodash`, `uuid`, `axios`, `chalk`, `lru-cache`, `semver`, `crc-32`, `eventemitter3`, `base64`, `limiter`); dependencias fuera de esa lista pueden no sustituirse automaticamente.
- La paridad 1:1 se verifica con vectores Golden generados por la propia herramienta; no garantiza equivalencia semantica completa en casos limite no cubiertos por los vectores.
- La licencia del codigo extraido de terceros puede diferir de la licencia MIT de la herramienta; el usuario es responsable de verificar la compatibilidad de licencias del codigo trasplantado antes de su uso comercial.
- El repositorio de Hugging Face registra 0 descargas y 0 likes en la fecha de consulta, lo que indica una adopcion muy temprana y poca validacion externa.
- El contenido de la model card esta truncado en la informacion disponible; las etapas 5 a 7 y la tabla de herramientas MCP pueden contener detalles adicionales no recogidos aqui.

## Enlaces

- Hugging Face: https://huggingface.co/fsareawr/clonevibe-mcp
- Repositorio GitHub: https://github.com/KR-PRO-Labs/clonevibe-mcp
- CI (GitHub Actions): https://github.com/KR-PRO-Labs/clonevibe-mcp/actions/workflows/ci.yml
- Protocolo MCP: https://modelcontextprotocol.io/
- Node.js: https://nodejs.org/
- README en coreano: ./README.ko.md (referenciado en la model card)
- Licencia MIT: ./LICENSE (referenciado en la model card)
