# Lawless1987/Sentinel-Witness

## Resumen

Sentinel-Witness es un repositorio publicado en Hugging Face bajo el identificador `Lawless1987/Sentinel-Witness` que, pese a estar alojado en la plataforma, no contiene un modelo de inteligencia artificial en sentido estricto. La model card describe una aplicación de tipo PWA (aplicación web progresiva) orientada a la gestión de un monedero hardware Ledger y a la ejecución de operaciones en los exchanges Coinbase, Kraken y Crypto.com, con un panel de control, un sistema de aprobación manual y una capa de ejecución automatizada basada en estrategias de grid y bracket validadas mediante walk-forward.

El contenido del repositorio es parcial: la propia model card advierte de que esta rama solo incluye cuatro archivos de la aplicación (`Dashboard.jsx`, `AutomatedSetupModal.jsx`, `automatedLimits.js`, `tierNavigation.js`), el puente de trading `covenant_trading_bridge.py`, una copia de `covenant_unified_v8.py` y `requirements.txt`. No hay `package.json`, por lo que no se pueden ejecutar los comandos de instalación o test descritos en la documentación, y el motor de trading completo reside en otra rama (`sentinel-trading`).

Es relevante ahora únicamente como artefacto documental de un proyecto de trading automatizado con salvaguardas de seguridad explícitas (almacenamiento cifrado AES-GCM con PBKDF2 de 210 000 iteraciones, límites de ejecución obligatorios y confirmación física en Ledger). No debe confundirse con un modelo de lenguaje: no hay arquitectura, pesos, tokenizador ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicación PWA de trading) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no hay pesos; el repositorio contiene código fuente Python y JavaScript) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. La model card describe una aplicación web progresiva con arquitectura cliente-servidor parcial: componentes React (`Dashboard.jsx`, `AutomatedSetupModal.jsx`), módulos JavaScript de lógica de negocio (`automatedLimits.js`, `tierNavigation.js`, `secureStorage.js`, `gridMath.js`, `tradeGate.js`, `ledger.js`), integraciones de firma con exchanges (`exchanges/kraken.js`, `exchanges/cryptocom.js`, `exchanges/coinbase.js`) y un puente Python (`covenant_trading_bridge.py`) más una copia de `covenant_unified_v8.py`.

El único componente con lógica de "inteligencia" es la capa adaptativa en tiempo real que se menciona de pasada, supuestamente alimentada por parámetros de estrategia validados con walk-forward del proyecto companion `strategy/`. No se documenta ningún proceso de entrenamiento, dataset, RLHF, DPO ni innovación técnica de modelado.

## Capacidades

- Gestión de credenciales de exchange cifradas con AES-GCM y clave derivada por PBKDF2 (210 000 iteraciones), almacenadas en IndexedDB del navegador.
- Firma de transacciones con monedero hardware Ledger mediante WebHID, con confirmación física en el dispositivo.
- Ejecución escalonada de operaciones: dashboard, aprobación manual y ejecución automatizada.
- Aplicación de límites de riesgo obligatorios (`maxPerTradeUsd`, `maxDailyTradesCount`) sin opción de "ilimitado", revalidados en cada señal.
- Estrategias de grid y bracket con parámetros validados por walk-forward y una capa adaptativa en tiempo real.
- Integración con Coinbase (claves CDP con JWT ES256), Kraken y Crypto.com (firma HMAC).
- Pruebas unitarias para `secureStorage.js`, `gridMath.js`, `tradeGate.js` y la firma de exchanges, ejecutables con `node --test` en Node 22.7 o superior.
- No soporta: generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modo de pensamiento. No es un modelo de lenguaje.

## Casos de uso

- Gestión de un monedero Ledger desde el navegador: la aplicación usa WebHID para conectar con el dispositivo y firmar operaciones con confirmación física, sin exponer nunca la frase semilla ni la clave privada al código.
- Automatización de operaciones de grid en Kraken o Crypto.com: el usuario configura parámetros de estrategia validados por walk-forward y la aplicación ejecuta órdenes límite con límites de riesgo revalidados en cada señal.
- Panel de control de balances multi-exchange: la aplicación lee saldos de Coinbase, Kraken y Crypto.com y los presenta en un dashboard unificado accesible desde el móvil como PWA.
- Ejecución con aprobación manual como paso intermedio: antes de activar el modo automatizado, el usuario revisa y aprueba cada operación propuesta, lo que permite validar la lógica de la estrategia en condiciones reales.
- Auditoría de seguridad de credenciales: el cifrado AES-GCM con PBKDF2 y el almacenamiento en IndexedDB permiten verificar que las claves de API no quedan en claro en disco, aunque la model card advierte de que no equivale a un Keychain nativo.
- Desarrollo y pruebas de lógica de límites de riesgo: `automatedLimits.js` y `tradeGate.js` se pueden probar de forma aislada con `node --test`, lo que permite validar invariantes de capital y rutas de rechazo sin conectar a exchanges reales.
- Integración en pipelines de CI para verificar que el README no referencia archivos ausentes: el script `checks/readme_files.py` falla si el README nombra un archivo que no está en la rama ni en `checks/NOT_IN_THIS_BRANCH.txt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo de IA y la model card no reporta métricas de rendimiento de ningún tipo.

## Requisitos de hardware

- No aplica en el sentido habitual de VRAM para inferencia: no hay modelo que cargar en GPU.
- Para ejecutar la parte JavaScript: Node 22.7 o superior (para `node --test tests/*.test.mjs`).
- Para ejecutar la parte Python: Flask, cryptography y waitress según `requirements.txt`.
- Para la conexión con Ledger: navegador Chrome o Edge en escritorio y Android con soporte WebHID. No funciona en ningún navegador de iOS, incluido Safari en iPhone; requeriría una app nativa con el SDK Bluetooth de Ledger, que la model card indica que no está construida.
- Para la interfaz React: navegador real y un proceso de build (no disponible en esta rama porque falta `package.json`).
- Opciones de despliegue: servidor de desarrollo local (`npm run dev`) y build de producción (`npm run build`, salida en `dist/`), aunque ambos comandos no se pueden ejecutar en esta rama por la ausencia de `package.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA, por lo que no existe una categoría de modelos comparables en parámetros, contexto o rendimiento. Como referencia de categoría funcional (aplicaciones de trading con monedero hardware), podrían citarse herramientas como Ledger Live o interfaces de exchanges, pero no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no hay pesos, arquitectura, tokenizador ni datos de entrenamiento. Cualquier expectativa de uso como modelo de lenguaje es infundada.
- La model card advierte explícitamente de que `covenant_unified_v8.py` es una copia antigua de otro proyecto, no mantenida aquí, y que no debe exponerse a una red porque su API no tiene autenticación. Aunque desde el cambio indicado la API escucha en loopback (127.0.0.1) salvo que se especifique un host, los sockets de peer y bridge siguen escuchando en todas las interfaces si no se indica host.
- La rama está incompleta: faltan `package.json`, `App.jsx`, `tradeGate.js` y el resto de la aplicación descrita en el README. `tierNavigation.js` importa `./tradeGate.js`, que no está en la rama, por lo que no se puede cargar.
- Las pruebas de `ledger.js`, las llamadas reales a exchanges y la interfaz de usuario no se han podido ejecutar en el entorno de desarrollo (sin WebHID, sin Ledger real y sin acceso de red a los exchanges).
- La verificación de la clave CDP de Coinbase solo confirma el mecanismo de firma JWT ES256, no que una clave real importe correctamente.
- El cifrado de credenciales en IndexedDB no equivale a un Keychain o Keystore nativo del sistema operativo; una PWA no puede acceder a ellos.
- La licencia Apache 2.0 permite uso comercial, pero el código es una aplicación de trading con implicaciones financieras y de seguridad; la model card no ofrece garantías sobre su corrección en producción.
- No hay información sobre sesgos, alucinación o limitaciones de idioma porque no aplica a un modelo de lenguaje.
- La fecha de creación del repositorio (2026-10-26) y la de actualización (2026-12-07) son posteriores a la fecha actual habitual de referencia; conviene verificar la vigencia de los datos antes de citarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lawless1987/Sentinel-Witness
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
