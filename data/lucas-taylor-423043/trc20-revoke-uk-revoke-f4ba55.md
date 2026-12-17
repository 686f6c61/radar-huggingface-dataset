# lucas-taylor-423043/trc20-revoke-uk-revoke-f4ba55

## Resumen

El repositorio `lucas-taylor-423043/trc20-revoke-uk-revoke-f4ba55` no contiene un modelo de lenguaje: es una model card publicada en Hugging Face que actúa como folleto de un servicio web de auditoría de permisos (allowances) de tokens TRC-20 en la red TRON, orientado a usuarios de habla ucraniana. El contenido describe una herramienta de solo lectura que consulta el estado público de la blockchain TRON para revisar aprobaciones de contratos inteligentes, recursos de red (Energy y Bandwidth) y perfiles de riesgo AML de direcciones USDT TRC-20.

El autor, `lucas-taylor-423043`, no publica pesos, arquitectura ni pipeline de inferencia; las etiquetas del repositorio (`tron`, `trc20`, `usdt`, `aml-screening`, `trc20-explorer`, `allowance-review`) y el README remiten a un dominio externo (`trcrevokecheck.com`) como destino principal del servicio. La licencia declarada es MIT y el único idioma etiquetado es `uk` (ucraniano).

Para desarrolladores e investigadores, este repositorio no es evaluable como modelo de IA: carece de parámetros, contexto, formatos de pesos y benchmarks. Su relevancia se limita al ámbito de herramientas de seguridad blockchain y a la detección de contenido promocional en el ecosistema de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de IA; es una model card descriptiva de un servicio web) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no publica pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal, datos de entrenamiento, proceso de ajuste (RLHF, DPO) ni innovaciones técnicas de inferencia que reportar. El README describe las funciones de un escáner de blockchain: validación de direcciones Base58 con prefijo T, consulta de recursos Energy, Bandwidth y TRX, evaluación de riesgo AML sobre USDT TRC-20, listado de aprobaciones activas de contratos con derecho a `transferFrom` y comprobación de pesos de claves `owner` y `active` para detectar configuraciones de multifirma ajenas.

Toda la operativa descrita es de solo lectura sobre datos públicos de TRON y no implica claves privadas ni frases semilla. El repositorio no documenta el código del escáner, la infraestructura que lo respalda ni el modelo de datos utilizado.

## Capacidades

- Validación de direcciones TRON Base58 de 34 caracteres con prefijo T, incluida la comprobación de suma de control.
- Consulta del estado de activación de una cuenta y de su saldo de TRX.
- Estimación de recursos de red disponibles: Energy y Bandwidth.
- Evaluación de riesgo AML de direcciones USDT TRC-20 frente a sanciones, mezcladores, exploits y clústeres OTC de alto riesgo.
- Listado de contratos inteligentes con permisos `transferFrom` activos sobre tokens TRC-20 del usuario, con marcado de aprobaciones ilimitadas.
- Detección de configuraciones de multifirma y cambios en los pesos de claves `owner` y `active`.
- Guía para revocar aprobaciones mediante firma en el propio monedero del usuario.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.

## Casos de uso

- Auditoría previa de aprobaciones DeFi: un usuario que ha interactuado con protocolos DeFi en TRON puede listar los contratos con permiso de `transferFrom` sobre su USDT y revocar los ilimitados desde su monedero, reduciendo la exposición ante contratos comprometidos.
- Comprobación AML antes de operaciones P2P u OTC: la evaluación de riesgo de la dirección contraparte ayuda a evitar recibir USDT vinculados a sanciones, fraudes o exploits que podrían provocar el bloqueo de fondos en un exchange.
- Diagnóstico de recursos de red: antes de enviar transferencias TRC-20, el usuario puede comprobar si cuenta con Energy y Bandwidth suficientes para evitar quemar TRX adicional.
- Revisión de seguridad de cuentas multifirma: la comprobación de los pesos de claves `owner` y `active` permite detectar configuraciones de multifirma no reconocidas o cambios de permisos de control.
- Verificación de activación de direcciones: útil al recibir una dirección TRON nueva para confirmar que está activada y es válida antes de realizar un envío.
- Formación y concienciación en seguridad cripto: el contenido en ucraniano sirve como material divulgativo sobre riesgos de aprobaciones ilimitadas y buenas prácticas de pre-scan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable ni métricas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos ni modelo ejecutable.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Latencia y throughput: no disponibles.

El único requisito real es un navegador con acceso al dominio externo referenciado en la model card para usar el servicio descrito.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el repositorio no es un modelo de IA, sino una model card de un servicio de auditoría blockchain. Como referencia de categoría, herramientas de análisis de aprobaciones TRC-20 como Tronscan o revoke.cash cubren funciones similares, pero no se dispone de datos en la información proporcionada para establecer una comparativa técnica.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje ni pesos: no debe tratarse como un modelo evaluable en pipelines de IA.
- La model card funciona como material promocional de un dominio externo (`trcrevokecheck.com`); conviene tratar el contenido con cautela y verificar la legitimidad del servicio antes de interactuar con él.
- Las afirmaciones sobre AML, detección de multifirma y revocación de aprobaciones no están respaldadas por código, documentación técnica ni auditorías publicadas en el repositorio.
- El servicio descrito opera en modo de solo lectura según el README, pero la revocación efectiva requiere firmar transacciones en el monedero del usuario; cualquier solicitud de frase semilla o clave privada debe considerarse fraudulenta.
- La licencia MIT se aplica al contenido del repositorio, no necesariamente al servicio web externo, cuyos términos no se detallan.
- El idioma del contenido es exclusivamente ucraniano, lo que limita su uso a esa comunidad.
- No hay información sobre sesgos, alucinación o limitaciones de contexto porque no existe un modelo generativo implicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lucas-taylor-423043/trc20-revoke-uk-revoke-f4ba55
- Servicio referenciado en la model card: https://trcrevokecheck.com/uk/?s=hf&c=revoke
