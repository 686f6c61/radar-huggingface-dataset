# lucaskimx4702/trc20-revoke-th-prescan-3eb654

## Resumen

`lucaskimx4702/trc20-revoke-th-prescan-3eb654` es una ficha de Hugging Face publicada por el usuario `lucaskimx4702` que no contiene un modelo de lenguaje en sentido estricto, sino una especificación de telemetría en tailandés para una herramienta de auditoría de permisos TRC-20 en la red TRON. El contenido describe un flujo de "prescan" de solo lectura sobre el libro público de TRON: validación de direcciones Base58, consulta de recursos de red (Energy/Bandwidth/TRX), puntuación de riesgo AML para USDT TRC-20 y listado de allowances activas de spenders.

La ficha está etiquetada con `language: th`, licencia MIT y tags relacionados con Tron, TRC-20, USDT, revisión de allowances, analítica blockchain y cribado AML. No se declara arquitectura de red neuronal, número de parámetros ni longitud de contexto, y la model card no incluye pesos, tokenizador ni pipeline asociado. Su relevancia práctica es documental: sirve como referencia de especificación para integraciones de análisis on-chain en tailandés, no como artefacto inferible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo neuronal; es una especificación de telemetría/auditoría on-chain) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandés (`th`) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no publica pesos; solo model card y metadatos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal declarada. El artefacto consiste en una model card en tailandés que define una especificación de telemetría de solo lectura para la red TRON, con identificador de revisión `3eb6`. Los campos descritos son: formato de dirección Base58 de 34 caracteres que empieza por `T`, recursos de red (Energy, Bandwidth y TRX), cribado AML con puntuación de riesgo y verificación de USDT sospechoso, y listado de allowances TRC-20 activas por spender.

No se documenta proceso de entrenamiento, dataset, número de tokens, RLHF, DPO ni innovaciones técnicas de inferencia. Tampoco se publican pesos, tokenizador, configuración de modelo ni pipeline de Hugging Face. El contenido funcional se limita a describir cuatro bloques de comprobación: `ADDR` (formato, activación y recursos), `AML` (riesgo de USDT TRC-20), `TRC-20` (allowances de spenders) y `PRE-SCAN` (configuración multi-sig y permisos de propietario).

## Capacidades

- Validación de direcciones TRON en formato Base58 de 34 caracteres con prefijo `T`.
- Consulta de estado de activación de cuenta y recursos disponibles (Energy, Bandwidth, TRX).
- Evaluación de riesgo AML para USDT TRC-20 a partir de origen de fondos e historial de direcciones sancionadas.
- Listado de allowances TRC-20 activas por smart contract o spender con permiso de gasto sin firma adicional.
- Detección de configuraciones multi-sig y cambios anómalos en permisos de propietario.
- Flujo de prescan de solo lectura sobre datos públicos on-chain, sin requerir clave privada ni frase mnemónica.
- Soporte lingüístico exclusivo en tailandés para la documentación y la interfaz descrita.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Auditoría previa a transferencias P2P u OTC de USDT TRC-20: el flujo descrito permite consultar la puntuación AML y el historial de la dirección contraparte antes de aceptar fondos, reduciendo el riesgo de bloqueo de cuenta en plataformas.
- Revisión de allowances abiertas en una wallet TRON: listar spenders con permiso ilimitado sobre USDT y revocar los innecesarios para limitar la exposición a contratos comprometidos.
- Detección de configuraciones multi-sig anómalas: comprobar si los permisos de propietario han cambiado y si la cuenta exige firmas múltiples no reconocidas por el usuario.
- Integración en paneles de analítica blockchain: usar la especificación como referencia para construir endpoints de solo lectura que devuelvan estado de cuenta, recursos y allowances.
- Cribado AML en procesos de onboarding cripto: incorporar la lógica de puntuación de riesgo descrita para marcar direcciones con vínculos a fuentes sancionadas.
- Documentación técnica en tailandés para equipos de cumplimiento: la model card sirve como base para manuales internos de prescan y procedimientos de revocación.
- Monitorización de recursos de red antes de operaciones: consultar Energy y Bandwidth para estimar el coste en TRX de una transferencia TRC-20.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no publica pesos ni modelo inferible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no disponible; no hay artefactos de inferencia (vLLM, llama.cpp, Ollama, TGI) asociados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lucaskimx4702/trc20-revoke-th-prescan-3eb654` | Especificación de telemetría on-chain en tailandés | No disponible | No disponible | MIT | Repositorio Hugging Face sin pesos |
| Modelos de lenguaje tailandeses (p. ej. familias open source con soporte `th`) | Modelo neuronal con pesos publicados | Variable según familia | Variable | Variable | Hugging Face con pesos y pipeline |
| Herramientas de auditoría TRC-20 (p. ej. exploradores y servicios de revocación) | Servicio o utilidad on-chain | No aplica | No aplica | Variable | Web o API, no modelo |

La comparativa directa con modelos de lenguaje no es significativa porque el artefacto no contiene pesos ni pipeline. Frente a herramientas de auditoría TRC-20, la diferencia es que aquí solo se publica la especificación documental en tailandés, sin implementación ejecutable en el repositorio.

## Limitaciones y advertencias

- El repositorio no publica pesos, tokenizador, configuración ni pipeline; no es utilizable como modelo de inferencia.
- La model card incluye enlaces externos a un dominio de terceros (`trcrevokecheck.com`) con parámetros de seguimiento; conviene tratarlos con cautela y no como parte del artefacto.
- El contenido está exclusivamente en tailandés, lo que limita su uso directo por equipos no tailandeses.
- La especificación remite a datos públicos on-chain; no constituye asesoramiento financiero ni legal según la propia model card.
- No se documentan sesgos, tasas de alucinación ni evaluación de calidad, al no existir modelo entrenado.
- La licencia MIT cubre el contenido del repositorio, pero no garantiza derechos sobre servicios externos enlazados.
- El identificador `3eb654` y la nota de telemetría `3eb6` sugieren una revisión concreta; no hay historial de versiones documentado.
- Las fechas de creación y actualización (diciembre de 2026) deben verificarse antes de citar el artefacto en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lucaskimx4702/trc20-revoke-th-prescan-3eb654
- Herramienta externa enlazada en la model card: https://trcrevokecheck.com/th/?s=hf&c=prescan
