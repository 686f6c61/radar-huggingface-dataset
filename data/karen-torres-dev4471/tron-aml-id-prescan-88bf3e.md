# karen-torres-dev4471/tron-aml-id-prescan-88bf3e

## Resumen

`karen-torres-dev4471/tron-aml-id-prescan-88bf3e` es una entrada de Hugging Face que no contiene un modelo de lenguaje, sino una especificación y guía de uso en indonesio para un servicio web de análisis de direcciones TRON y cribado AML de USDT TRC-20. El repositorio se presenta como "Ledger Notes" de un prescan de solo lectura sobre el libro mayor público de TRON, con enlace a una herramienta externa (`tronaddrcheck.com`) que valida direcciones Base58 con prefijo T, consulta estado de activación, saldos de TRX, Energy y Bandwidth, y revisa permisos de gasto (allowances) de contratos TRC-20.

El contenido se centra en cuatro comprobaciones: validación y activación de dirección, puntuación de riesgo AML para USDT TRC-20, listado de spenders con allowance activa y detección de cambios de permisos o flags multi-firma. No se publican pesos, arquitectura de red neuronal ni pipeline de inferencia; los tags (`tron`, `trc20`, `usdt`, `aml-screening`, `trc20-explorer`, `allowance-review`) describen el dominio de la herramienta, no un modelo entrenado.

Su relevancia es limitada desde el punto de vista de IA: se trata de material documental y de enlace a un servicio de análisis on-chain, con licencia MIT y cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de red neuronal; es una especificación de herramienta de análisis on-chain) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento documentado. El repositorio describe un flujo de trabajo de solo lectura sobre datos públicos de la cadena TRON: validación del formato de dirección Base58 de 34 caracteres con prefijo T, consulta de estado de activación y recursos de red (Energy, Bandwidth, TRX), evaluación de riesgo AML sobre USDT TRC-20 y revisión de allowances activas de contratos inteligentes.

La model card insiste en que todas las comprobaciones son de solo lectura y no requieren clave privada ni firma, y advierte explícitamente de no introducir frases semilla de 12 o 24 palabras en ninguna parte. No se detallan fuentes de datos, proveedores de inteligencia AML, ni metodología de puntuación de riesgo.

## Capacidades

- Validación de formato de dirección TRON Base58 con prefijo T (34 caracteres).
- Consulta de estado de activación on-chain y saldos de TRX, Energy y Bandwidth.
- Cribado de riesgo AML para USDT TRC-20, con detección de vínculos con direcciones de alto riesgo o USDT "contaminado".
- Listado de contratos inteligentes y spenders con allowance activa sobre USDT u otros tokens TRC-20.
- Detección de cambios de permisos del propietario y flags multi-firma para prevenir trampas de toma de control de cartera.
- Explicación del concepto de approval TRC-20 ilimitada y de los costes en TRX asociados a Energy y Bandwidth.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Verificación previa a una transferencia P2P u OTC: el usuario introduce una dirección TRON de 34 caracteres y revisa la puntuación de riesgo AML de USDT TRC-20 antes de aceptar fondos, reduciendo el riesgo de recibir USDT vinculado a fraude, hackeos o listas de sanciones.
- Auditoría de allowances TRC-20: el servicio lista los spenders con permiso activo para mover tokens del usuario, permitiendo identificar approvals ilimitadas y revocarlas antes de que sean explotadas.
- Detección de cambios de permisos y multi-firma: el prescan señala si los permisos del propietario se han modificado a un esquema multi-firma, útil para detectar intentos de toma de control de cartera.
- Comprobación de recursos de red antes de enviar tokens: consultar Energy y Bandwidth disponibles permite estimar el coste en TRX de una transferencia TRC-20 y evitar transacciones fallidas por falta de recursos.
- Onboarding de contrapartes en exchanges o mesas OTC: verificar activación y riesgo AML de una dirección antes de habilitar retiradas o depósitos hacia ella.
- Educación y concienciación de usuarios: la FAQ de la model card explica qué es una approval ilimitada y por qué conviene revisarla, material reutilizable en guías de seguridad para usuarios de TRON.
- Integración en flujos de cumplimiento interno: como referencia documental para equipos que diseñan controles de cribado AML previos a la transacción sobre la red TRON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el repositorio no distribuye pesos ni requiere GPU para inferencia.
- El servicio descrito se consume como herramienta web externa (`tronaddrcheck.com`), por lo que el requisito es un navegador con acceso a internet.
- No hay datos de VRAM, latencia ni throughput porque no existe un modelo ejecutable localmente.
- Opciones de despliegue local: no disponibles; no se publican formatos GGUF, safetensors ni artefactos de inferencia.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la información proporcionada, ya que el repositorio no contiene un modelo de lenguaje ni un clasificador entrenado, sino documentación de una herramienta de análisis on-chain.

## Limitaciones y advertencias

- No es un modelo de IA: no hay pesos, arquitectura ni pipeline de inferencia; no debe tratarse como un modelo evaluable con benchmarks estándar.
- La puntuación AML depende de fuentes externas no especificadas en la model card; no se documenta metodología, cobertura ni actualización de listas de riesgo.
- El contenido está únicamente en indonesio (`id`), lo que limita su uso directo por parte de equipos hispanohablantes sin traducción.
- La model card incluye enlaces a un dominio externo (`tronaddrcheck.com`); conviene verificar su legitimidad y políticas de privacidad antes de usarlo en producción.
- Riesgo de phishing o de servicios fraudulentos que imitan herramientas de cribado AML: la propia model card advierte de no introducir frases semilla ni claves privadas en ningún sitio.
- La licencia MIT cubre el contenido del repositorio, pero no necesariamente el servicio web externo ni sus datos.
- No constituye asesoramiento financiero ni legal, según la propia advertencia del autor.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/karen-torres-dev4471/tron-aml-id-prescan-88bf3e
- Herramienta enlazada en la model card: https://tronaddrcheck.com/id/?s=hf&c=prescan
