# helen-rodriguez-914177/trc20-revoke-ru-revoke-84b13c

## Resumen

Este repositorio de Hugging Face, publicado bajo el identificador `helen-rodriguez-914177/trc20-revoke-ru-revoke-84b13c`, no contiene un modelo de inteligencia artificial en el sentido habitual (pesos, arquitectura, tokenizador). Se trata de una ficha en ruso que documenta un servicio web de auditoría de permisos (allowances) de tokens TRC-20 en la red TRON, con foco en USDT y en la detección de aprobaciones ilimitadas a contratos inteligentes.

El contenido del repositorio es una guía operativa (handbook) que describe un flujo de "pre-scan" de solo lectura sobre datos públicos de la cadena TRON: validación de direcciones Base58 con prefijo T, comprobación de recursos Energy y Bandwidth, revisión de configuración multi-firma y cribado AML de historial de transacciones. La acción de revocación se delega en un sitio externo (`trcrevokecheck.com`) y en la firma de la transacción desde el monedero del usuario.

Su relevancia es limitada desde el punto de vista técnico de IA: no hay arquitectura, parámetros, contexto ni benchmarks. Resulta relevante únicamente como ejemplo de repositorio que utiliza el ecosistema de Hugging Face para alojar documentación y enlazar a un servicio externo de terceros, lo que conviene señalar por sus implicaciones de seguridad y de confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es documentación de un servicio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ru |
| Licencia | MIT |
| Formato de pesos | no disponible (no contiene pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado. El repositorio es una página de documentación en Markdown con metadatos YAML (`language: ru`, etiquetas `tron`, `trc20`, `usdt`, `aml-screening`, `trc20-explorer`, `allowance-review`, licencia MIT).

El contenido describe un procedimiento de auditoría en cuatro bloques: verificación de dirección y activación de cuenta (suma de control Base58, saldo de TRX, recursos Energy y Bandwidth), cribado AML del historial de USDT TRC-20, listado de contratos con permiso `transferFrom` vigente y revisión de pesos de claves `owner` y `active` en la configuración multi-firma. No se documenta ningún algoritmo, modelo estadístico ni infraestructura de análisis; la lógica real reside en el servicio externo enlazado.

## Capacidades

- Publicación de una guía en ruso sobre revocación de aprobaciones TRC-20 en TRON.
- Descripción de parámetros de escaneo: formato de dirección Base58 con prefijo T de 34 caracteres, recursos de red (Energy, Bandwidth, TRX), cribado AML y permisos TRC-20 activos.
- Listado de comprobaciones previas a una transacción: validez de dirección, activación de cuenta, saldo de TRX, disponibilidad de recursos, riesgo AML, permisos de contratos y configuración multi-firma.
- Enlace a un servicio web externo para ejecutar la comprobación y la revocación.
- No se declara soporte de generación de texto, razonamiento, código, tool calling, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Auditoría de aprobaciones ilimitadas: un usuario de TRON puede revisar qué contratos tienen permiso `transferFrom` sobre su USDT y revocar los que ya no utiliza, reduciendo la exposición ante contratos comprometidos.
- Cribado AML previo a operaciones P2P u OTC: la guía propone comprobar el historial del contraparte para detectar vínculos con direcciones sancionadas, mezcladores o grupos de alto riesgo antes de aceptar fondos.
- Verificación de recursos de red: comprobar Energy y Bandwidth disponibles antes de enviar transferencias TRC-20 para evitar quemar TRX adicional.
- Revisión de configuración multi-firma: detectar cambios no autorizados en los pesos de claves `owner` y `active` que pudieran indicar una sustitución de permisos.
- Material de referencia en ruso: documentación para equipos o usuarios hispanohablantes de habla rusa que necesiten un procedimiento estructurado de pre-scan.
- Punto de partida para integraciones: el esquema de comprobaciones descrito puede servir de base para diseñar un panel propio de auditoría de allowances sobre la API pública de TRON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene modelo, pesos ni evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay modelo que ejecutar.
- GPU recomendadas: no aplica.
- Cabe en GPU consumer: no aplica.
- Opciones de despliegue: no aplica (no hay pesos en formato safetensors, GGUF ni similar). El servicio asociado se consume vía navegador en `trcrevokecheck.com`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA y no existen alternativas comparables en la misma categoría dentro del ecosistema de modelos.

## Limitaciones y advertencias

- No es un modelo de IA: carece de pesos, arquitectura, tokenizador y pipeline declarado (`pipeline: no disponible`).
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma marca temporal (2026-12-17T13:41:32.000Z), lo que sugiere una publicación automatizada o de un solo uso.
- El contenido enlaza a un dominio externo de terceros (`trcrevokecheck.com`) con parámetros de seguimiento (`?s=hf&c=revoke`); conviene tratar dicho enlace con cautela y verificar su legitimidad antes de usarlo.
- La guía insiste en no introducir frases semilla ni claves privadas, pero el flujo de revocación requiere firmar una transacción en el monedero; un sitio fraudulento podría inducir a firmar una operación distinta de la esperada.
- La licencia MIT cubre el contenido del repositorio, no el servicio externo ni sus términos de uso.
- El idioma declarado es únicamente ruso; no hay versión en castellano ni en inglés en el repositorio.
- No se aporta información sobre sesgos, alucinación o límites de contexto porque no hay componente generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/helen-rodriguez-914177/trc20-revoke-ru-revoke-84b13c
- Servicio externo enlazado en la model card: https://trcrevokecheck.com/ru/?s=hf&c=revoke
