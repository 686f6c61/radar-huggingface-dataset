# bettyschneider075807/tron-aml-pt-prescan-586b97

## Resumen

`bettyschneider075807/tron-aml-pt-prescan-586b97` es un repositorio publicado en Hugging Face que no contiene un modelo de lenguaje entrenado, sino una ficha descriptiva en portugues de una herramienta de preanalisis de direcciones TRON orientada a la revision de permisos multi-firma, allowances TRC-20 y senales de riesgo AML en USDT. El autor, `bettyschneider075807`, lo etiqueta con los terminos `tron`, `trc20`, `usdt`, `trc20-explorer`, `allowance-review` y `blockchain-analytics`, y lo distribuye bajo licencia MIT.

El contenido del README describe una consulta de solo lectura sobre el libro mayor publico de TRON: validacion del formato de direccion Base58 con prefijo T (34 caracteres), estado de activacion de la cuenta, saldos de TRX, Energy y Bandwidth, permisos de gasto TRC-20 activos o ilimitados, alertas de multi-firma y una puntuacion de riesgo AML asociada a USDT TRC-20. La herramienta se presenta como un paso previo a operaciones P2P u OTC para evitar recibir USDT vinculado a entidades sancionadas.

Es relevante ahora por la expansion de estafas con allowances ilimitadas y la presion regulatoria sobre stablecoins en redes de bajo coste como TRON. Conviene senalar que el repositorio no incluye pesos, codigo de inferencia ni pipeline declarado: es un artefacto documental que redirige a un panel web externo (`tronaddrcheck.com`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo neuronal; artefacto documental de analisis blockchain) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (`pt`) |
| Licencia | MIT |
| Formato de pesos | No disponible (sin pesos publicados; solo README) |

## Arquitectura y entrenamiento

No se trata de un transformer, MoE ni SSM. El repositorio es una ficha tecnica en Markdown que documenta el funcionamiento de un servicio de pre-scan sobre la red TRON. No se publica informacion sobre datos de entrenamiento, proceso de ajuste (RLHF, DPO ni similares), tokenizador ni innovaciones de inferencia, porque no existe un modelo subyacente en el artefacto.

La logica descrita se organiza en cuatro bloques funcionales: validacion de direccion y activacion (`ADDR`), analisis de riesgo AML en USDT TRC-20 (`AML`), listado de allowances TRC-20 activas o ilimitadas (`TRC-20`) e inspeccion de permisos de propietario y firma activa para detectar cambios en multi-firma (`PRE-SCAN`). El propio README indica que la consulta es de solo lectura y que no solicita clave privada ni frase semilla de 12/24 palabras.

## Capacidades

- Validacion del formato de direccion TRON Base58 con prefijo T y longitud de 34 caracteres.
- Comprobacion del estado de activacion de la cuenta en la red TRON.
- Consulta de saldos de TRX, Energy y Bandwidth.
- Listado de autorizaciones de gasto TRC-20 activas o ilimitadas concedidas a contratos inteligentes y direcciones.
- Deteccion de alertas de multi-firma por cambios en permisos de propietario y firma activa.
- Puntuacion de riesgo AML sobre USDT TRC-20, con indicadores de exposicion a entidades sancionadas y flujos sospechosos.
- Interfaz documentada en portugues, orientada a usuarios de habla portuguesa.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.

## Casos de uso

- Revision previa a operaciones P2P: antes de aceptar un pago en USDT TRC-20, el usuario consulta la direccion del pagador para comprobar activacion, saldo y puntuacion AML y reducir el riesgo de recibir fondos vinculados a entidades sancionadas.
- Auditoria de allowances en carteras propias: el servicio lista autorizaciones TRC-20 ilimitadas concedidas a contratos, lo que permite identificar aprobaciones antiguas y revocarlas desde la propia cartera.
- Deteccion de cambios no autorizados en multi-firma: equipos que gestionan tesoreria en TRON pueden comprobar si la autoridad de firma de una cuenta se ha compartido o modificado de forma inesperada.
- Onboarding de contrapartes OTC: mesas de cambio y brokers pueden usar el pre-scan como filtro documental antes de habilitar una direccion como contraparte recurrente.
- Soporte a equipos de cumplimiento: analistas pueden usar la puntuacion AML y el historial de exposicion como primera capa de triaje, aunque no sustituye a herramientas de KYT certificadas.
- Formacion y documentacion interna: el README sirve como material de referencia en portugues sobre que parametros revisar (Energy, Bandwidth, allowances, multi-firma) antes de firmar una transaccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos ni modelo que cargar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no hay artefacto desplegable en el repositorio; el servicio descrito se consume mediante el panel web externo `tronaddrcheck.com`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Criterio | tron-aml-pt-prescan-586b97 | Servicios KYT de terceros (p. ej. proveedores de analitica blockchain) | Exploradores TRON publicos |
|---|---|---|---|
| Tipo de artefacto | Ficha documental en Hugging Face | API/SaaS de cumplimiento | Interfaz web de consulta |
| Pesos publicados | No | No | No |
| Cobertura AML | Puntuacion de riesgo declarada, sin metodologia publicada | Reglas y listas sancionadas documentadas | Limitada o nula |
| Allowances TRC-20 | Si, segun el README | Si | Parcial |
| Multi-firma | Si, segun el README | Variable | No habitual |
| Licencia | MIT (solo el texto del repositorio) | Comercial | Variable |
| Idioma | Portugues | Multiidioma | Multiidioma |

No se dispone de datos comparativos de rendimiento ni de precision de deteccion para ninguno de los artefactos citados.

## Limitaciones y advertencias

- El repositorio no contiene pesos, codigo ni pipeline: no es un modelo ejecutable y no puede evaluarse como tal.
- La puntuacion AML se describe sin metodologia, fuentes de listas sancionadas ni metricas de falsos positivos, por lo que no es verificable.
- El README redirige a un dominio externo (`tronaddrcheck.com`) con parametros de seguimiento (`?s=hf&c=prescan`); conviene tratar el enlace con cautela y no introducir frases semilla ni claves privadas en ningun panel de terceros.
- El propio autor declara que el panel es informativo y no constituye asesoramiento financiero.
- La licencia MIT cubre el texto del repositorio, no necesariamente el servicio externo ni sus datos.
- Cobertura linguistica limitada al portugues; no hay version en castellano ni en ingles.
- Ausencia total de descargas y likes en el momento de la consulta, sin historial que permita evaluar fiabilidad.
- No sustituye a herramientas de KYT o AML certificadas para obligaciones regulatorias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bettyschneider075807/tron-aml-pt-prescan-586b97
- Panel externo referenciado en la model card: https://tronaddrcheck.com/pt/?s=hf&c=prescan
