# amelia-weber-dev1595/tron-aml-fr-addr-601b0e

## Resumen

`amelia-weber-dev1595/tron-aml-fr-addr-601b0e` es una entrada de Hugging Face que no contiene un modelo de lenguaje entrenado, sino una model card descriptiva de una herramienta de inspección de direcciones TRON orientada a verificaciones previas a transferencias de USDT TRC-20. El autor, `amelia-weber-dev1595`, publica la ficha en francés y la etiqueta como "lecture seule" sobre registro público, con enlaces a un servicio externo (`tronaddrcheck.com`) donde se ejecutaría el análisis real.

La relevancia de esta entrada es más documental que técnica: describe un flujo de pre-control (formato de dirección Base58 con prefijo T, activación de cuenta, saldos de TRX, Energy y Bandwidth, puntuación AML y permisos de gasto TRC-20) pero no publica pesos, arquitectura ni artefactos de inferencia. No hay información sobre parámetros, contexto, cuantizaciones ni formato de pesos, por lo que debe tratarse como una ficha de producto/servicio alojada en el Hub y no como un modelo evaluable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la entrada no describe un modelo de IA; es una ficha de herramienta de análisis de direcciones TRON) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fr |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos ni artefactos de inferencia) |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura, datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO). La model card describe únicamente parámetros funcionales de la herramienta: formato de dirección Base58 con prefijo T de 34 caracteres, consulta de recursos de red (Energy, Bandwidth y TRX), filtrado AML con puntuación de riesgo y control de USDT, y listado de permisos de gasto TRC-20 activos.

Tampoco se documenta ningún proceso de entrenamiento ni innovación técnica asociada a un modelo. El contenido se limita a especificar qué elementos se inspeccionan antes de una transacción (activación de cuenta, exposición AML, permisos de gasto y configuración multi-firma) y a remitir a un servicio web externo para ejecutar el análisis.

## Capacidades

- Validación del formato de dirección TRON en Base58 con prefijo T (34 caracteres).
- Comprobación de activación de cuenta en la cadena.
- Consulta de saldos de TRX, Energy y Bandwidth.
- Cálculo de una puntuación de riesgo AML para USDT TRC-20 y detección de interacciones con direcciones sancionadas o fondos comprometidos.
- Listado de contratos inteligentes y operadores autorizados a debitar USDT o tokens TRC-20 sin nueva firma.
- Detección de configuraciones multi-firma y modificaciones sospechosas de derechos de propiedad.
- Operación declarada en modo de solo lectura sobre el registro público, sin solicitud de clave privada ni frase semilla.
- Soporte de idioma francés en la documentación y la interfaz descrita.

## Casos de uso

- Pre-control de contrapartes en operaciones P2P u OTC: antes de aceptar USDT TRC-20 de un tercero, se consulta la puntuación AML y el historial de interacciones con direcciones sancionadas para evitar el bloqueo de la cuenta en un exchange.
- Revisión de permisos de gasto TRC-20: el listado de "spenders" permite identificar autorizaciones ilimitadas concedidas a contratos o terceros y revocarlas antes de que sean explotadas.
- Auditoría rápida de una wallet propia: la consulta de Energy y Bandwidth ayuda a estimar el coste en TRX de una transferencia TRC-20 y a decidir si conviene alquilar o delegar recursos.
- Detección de cambios de propiedad o multi-firma: la comprobación de indicadores multi-sig sirve para verificar que los derechos de firma del propietario no han sido alterados en una wallet de custodia compartida.
- Verificación previa en integraciones de tesorería: un equipo que mueve stablecoins en TRON puede incorporar el pre-control como paso obligatorio antes de liberar pagos a direcciones nuevas.
- Soporte a investigaciones de fraude: el análisis de exposición AML de una dirección permite documentar interacciones con entidades sancionadas en informes internos o comunicaciones con plataformas.
- Formación y concienciación en seguridad DeFi: la ficha y su flujo de tres pasos (pegar dirección, analizar informe, actuar antes de enviar) sirven como material didáctico en francés para usuarios no técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no se publican pesos ni artefactos ejecutables.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; la funcionalidad descrita se ofrece a través de un servicio web externo (`tronaddrcheck.com`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La entrada no describe un modelo de IA con parámetros, contexto o rendimiento comparables, por lo que no procede establecer una comparativa con modelos de la misma categoría.

## Limitaciones y advertencias

- La entrada no contiene pesos, código de inferencia ni configuración de despliegue; no es un modelo ejecutable en local.
- La funcionalidad descrita depende de un servicio externo enlazado en la model card (`tronaddrcheck.com`), cuyo funcionamiento, disponibilidad y política de datos no se documentan en el Hub.
- La puntuación AML es una heurística declarada por el proveedor; no se especifica metodología, fuentes de listas de sanciones ni umbrales, por lo que no debe tratarse como prueba concluyente.
- La documentación advierte de que la herramienta no constituye asesoramiento financiero ni jurídico.
- El idioma declarado es únicamente francés (`fr`); no se documenta soporte multilingüe.
- Riesgo de suplantación o de confianza excesiva: al tratarse de una ficha de terceros con 0 descargas y 0 likes, conviene verificar la identidad del autor y la legitimidad del dominio enlazado antes de introducir direcciones reales.
- La licencia MIT cubre el contenido publicado en el Hub, pero no aclara las condiciones de uso del servicio externo referenciado.
- No se documenta tratamiento de sesgos, alucinaciones ni límites de contexto porque no hay componente de generación de lenguaje descrito.

## Enlaces

- Hugging Face: https://huggingface.co/amelia-weber-dev1595/tron-aml-fr-addr-601b0e
- Servicio externo enlazado en la model card: https://tronaddrcheck.com/fr/?s=hf&c=addr
