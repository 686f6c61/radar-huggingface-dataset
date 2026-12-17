# marykingdev8680/tron-prescan-vi-revoke-7fca4e

## Resumen

El repositorio `marykingdev8680/tron-prescan-vi-revoke-7fca4e` no contiene un modelo de inteligencia artificial, sino una guía de referencia en vietnamita sobre la inspección previa de direcciones TRON y la revocación de autorizaciones de gasto de tokens USDT TRC-20. El autor lo publica bajo licencia MIT y lo etiqueta con términos de cadena de bloques (`tron`, `trc20`, `usdt`, `wallet-inspector`, `onchain-telemetry`, `public-ledger`), sin pipeline declarado ni pesos asociados.

El documento describe un flujo de solo lectura sobre el libro mayor público de TRON: validación del formato de dirección Base58 con prefijo T, consulta de recursos de red (Energy, Bandwidth, TRX), evaluación de riesgo AML sobre USDT, listado de autorizaciones abiertas de contratos inteligentes y revisión de indicadores multi-firma. No hay arquitectura de red neuronal, parámetros, contexto ni dataset de entrenamiento en la información disponible.

Su relevancia es documental y operativa, no de modelado: sirve como material de referencia para equipos que necesiten revisar riesgos antes de transferir USDT TRC-20 o revocar permisos de gasto de contratos. Cualquier uso como "modelo" en el sentido de IA generativa debe descartarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una guía de referencia sobre TRON/TRC-20) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene documentación, no pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento documentado. El contenido es una especificación de referencia sobre el libro mayor público de TRON, con secciones sobre formato de direcciones Base58 (prefijo T, 34 caracteres), recursos de red (Energy, Bandwidth, TRX), evaluación de riesgo AML de USDT TRC-20, listado de autorizaciones de gasto abiertas y detección de indicadores multi-firma o cambios de propietario.

No se documentan datasets, tokens de entrenamiento, técnicas de alineación (RLHF, DPO) ni innovaciones de inferencia. El repositorio se limita a texto en vietnamita y a un enlace externo a un servicio de consulta.

## Capacidades

- Documentación en vietnamita sobre inspección previa de direcciones TRON.
- Descripción de validación de direcciones Base58 con prefijo T (34 caracteres).
- Explicación de recursos de red: Energy, Bandwidth y TRX.
- Referencia sobre evaluación de riesgo AML para USDT TRC-20.
- Listado conceptual de autorizaciones de gasto abiertas (spenders de contratos inteligentes).
- Revisión de indicadores multi-firma y cambios de propietario.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües más allá del vietnamita.

## Casos de uso

- Consulta previa a transferencias P2P u OTC de USDT TRC-20: la guía describe cómo revisar el riesgo AML de una dirección antes de recibir fondos, para evitar congelaciones o rechazos de liquidez en exchanges.
- Auditoría de autorizaciones abiertas: sirve como checklist para localizar contratos o spenders con permiso de gasto ilimitado sobre tokens TRC-20 y proceder a su revocación.
- Verificación de formato de dirección: referencia para validar direcciones Base58 con prefijo T (34 caracteres) en herramientas internas de tesorería.
- Monitorización de recursos de red: guía para interpretar Energy y Bandwidth antes de ejecutar transferencias TRC-20 y estimar el coste en TRX.
- Revisión de indicadores multi-firma: checklist para detectar cambios anómalos de propietario o permisos de firma en wallets corporativas.
- Formación interna de equipos de operaciones cripto: material en vietnamita para explicar el flujo de pre-scan y revocación de permisos.
- Integración como referencia en documentación de producto: base textual para redactar avisos y flujos de solo lectura en herramientas de inspección de wallets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no contiene un modelo evaluable con métricas estándar (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni modelo que ejecutar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Latencia y throughput: no aplica.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Guías de inspección TRON/TRC-20 (genéricas) | Modelos de lenguaje para análisis on-chain |
|---|---|---|---|
| Tipo | Documentación en vietnamita | Documentación | Modelos de IA |
| Parámetros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | MIT | variable | variable |
| Disponibilidad | Repositorio HF con 0 descargas y 0 likes | variable | variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal; etiquetas como `wallet-inspector` u `onchain-telemetry` describen el dominio, no capacidades de inferencia.
- El contenido está únicamente en vietnamita; no hay versión en castellano ni en otros idiomas.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-17, sin señales de mantenimiento posterior.
- La model card incluye un enlace externo (`troncheckhub.com`) y recomienda no introducir frases semilla ni claves privadas; conviene tratar ese enlace con cautela y verificar su legitimidad antes de usarlo.
- El propio documento indica que no constituye asesoramiento financiero ni legal.
- No hay garantía de exactitud de los criterios AML descritos; cualquier decisión operativa debe contrastarse con fuentes oficiales de TRON y de los proveedores de cumplimiento.
- La licencia MIT permite uso comercial del texto, pero no implica validación técnica del contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marykingdev8680/tron-prescan-vi-revoke-7fca4e
- Enlace externo citado en la model card: https://troncheckhub.com/vi/?s=hf&c=revoke
- Resultado de búsqueda web proporcionado (sin relación con el repositorio): https://dict.leo.org/allemand-fran%C3%A7ais/
