# Lawless1987/Sentinel-Witness

## Resumen

Sentinel-Witness no es un modelo de lenguaje: es un repositorio publicado en Hugging Face por el usuario Lawless1987 que contiene una aplicacion web progresiva (PWA) para un panel de trading con integracion de Ledger, Coinbase, Kraken y Crypto.com. El repositorio se presenta como "Ledger Trading Dashboard" y su model card describe una aplicacion con ejecucion escalonada (dashboard manual → aprobacion manual → ejecucion automatizada) basada en parametros de estrategia de grid/bracket validados con walk-forward.

La model card advierte explicitamente de que, a fecha de 2026-12-27, se elimino una copia antigua y sin mantenimiento del "covenant core" (con API sin autenticacion) y que la rama actual solo contiene cuatro archivos de la aplicacion (`Dashboard.jsx`, `AutomatedSetupModal.jsx`, `automatedLimits.js` y `tierNavigation.js`). No hay `package.json`, no se pueden ejecutar los comandos `npm install` ni `npm test` descritos en el README, y el motor de trading reside en otra rama (`sentinel-trading`).

Por tanto, no existen parametros, arquitectura de red neuronal, contexto, cuantizaciones ni benchmarks que reportar. Las siguientes secciones documentan lo disponible y marcan como "no disponible" todo lo que no figura en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo de IA; es una PWA de trading en JavaScript/React) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no hay pesos; el contenido son archivos fuente `.js`/`.jsx`) |

## Arquitectura y entrenamiento

No aplica: el artefacto no es un modelo entrenado, sino codigo de aplicacion. Segun la model card, la rama actual aloja cuatro archivos de una PWA "phone-first" que integra Ledger (firma en dispositivo via WebHID), Coinbase (claves CDP con JWT ES256), Kraken y Crypto.com (firmas de API). El almacenamiento de credenciales usa AES-GCM con clave derivada por PBKDF2 a 210.000 iteraciones en IndexedDB del navegador.

El README indica que el motor de trading y sus pruebas estan en la rama `sentinel-trading`, que `tierNavigation.js` importa `./tradeGate.js` (ausente en esta rama) y que hay modulos probados (gridMath, firma de Kraken y Crypto.com, secureStorage) y otros no probables en sandbox (Ledger con WebHID, llamadas reales a exchanges, UI). No hay informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones de modelado porque no existe un modelo.

## Capacidades

- No hay capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling propias de un LLM.
- La logica descrita incluye ejecucion de senales con guardrails en `tradeGate.js`: limites finitos y positivos de `maxPerTradeUsd` y `maxDailyTradesCount` revalidados en cada senal.
- Confirmacion obligatoria en Ledger para cada ruta de ejecucion segun la model card.
- Gestion de credenciales cifradas en almacenamiento local del navegador.
- Navegacion por niveles ("tier") y modal de configuracion automatizada.
- No consta soporte multilingue ni capacidades de agente mas alla del flujo de trading descrito.
- Tarea de ensamblado de blobs de transacciones XRP sin firmar: marcada como no implementada (`not_implemented`).

## Casos de uso

- Panel de seguimiento de cartera en movil: la PWA esta disenada "phone-first" y muestra saldos y estado de operaciones de Ledger, Coinbase, Kraken y Crypto.com desde el navegador.
- Gestion de credenciales de API en cliente: cifrado AES-GCM con PBKDF2 (210.000 iteraciones) en IndexedDB, util para no dejar secretos en claro en disco.
- Pruebas de reglas de limites de riesgo: `automatedLimits.js` y su test (`node --test tests/*.test.mjs` con Node 22.7+) permiten validar invariantos de capital y throttle sin instalar dependencias.
- Verificacion de firmas de exchange: `exchanges/kraken.js` y `cryptocom.js` tienen pruebas de determinismo y formato; Coinbase usa JWT ES256 con verificacion criptografica del mecanismo.
- Flujo de aprobacion manual previa a ejecucion automatizada: la model card describe tres etapas (dashboard, aprobacion manual, ejecucion automatizada) con confirmacion fisica en Ledger.
- Validacion de parametros de estrategia grid/bracket: la model card remite a un proyecto Python companero (`strategy/`) con validacion walk-forward, aunque no esta incluido en esta rama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay modelo ni pesos.
- GPU recomendadas: no disponible (no se requiere GPU para el codigo descrito).
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: servidor de desarrollo y build con `npm run dev` y `npm run build` segun el README, aunque en esta rama faltan `package.json` y el resto de la aplicacion. Las pruebas ejecutables se lanzan con `node --test tests/*.test.mjs` (Node 22.7 o superior).
- Requisitos funcionales relevantes: WebHID para Ledger solo funciona en Chrome/Edge de escritorio y Android; no funciona en iOS. Las llamadas reales a exchanges no se pudieron probar en el entorno de desarrollo del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: el artefacto no es un modelo de IA y no hay alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo; etiquetarlo como tal en Hugging Face puede inducir a error en busquedas y pipelines.
- La rama actual esta incompleta: faltan `package.json`, la mayor parte de la aplicacion y `tradeGate.js`, por lo que no se puede instalar ni ejecutar el proyecto completo.
- La model card advierte de que se retiro una copia antigua del "covenant core" con API sin autenticacion y recomienda no ejecutarla ni exponerla a la red.
- WebHID no funciona en iOS; se requeriria una app nativa con el SDK Bluetooth de Ledger.
- El cifrado en IndexedDB no equivale al Keychain/Keystore de una app nativa.
- No se han probado llamadas reales a Coinbase, Kraken ni Crypto.com en el entorno del autor; la importacion de claves CDP reales de Coinbase no esta verificada.
- La firma de transacciones XRP sin firmar no esta implementada y lanza `not_implemented`.
- Las claves de API de los exchanges no deben tener permisos de retirada; la aplicacion solo necesita lectura de saldos y creacion/cancelacion de ordenes limite.
- Riesgo financiero intrinseco del caso de uso (trading automatizado con criptomonedas) y ausencia de auditoria externa declarada.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos, sin garantia.

## Enlaces

- Hugging Face: https://huggingface.co/Lawless1987/Sentinel-Witness
- Repositorio covenant: https://github.com/LAWLESS1987/covenant
