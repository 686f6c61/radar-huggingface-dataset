# barbara-sanchez6069/tron-aml-zh-addr-d73fad

## Resumen

`barbara-sanchez6069/tron-aml-zh-addr-d73fad` es un repositorio publicado en Hugging Face que, pese a estar etiquetado como modelo, no contiene un modelo de lenguaje entrenado: su model card describe una guia y una herramienta web de pre-scan de direcciones TRON en chino (zh). El contenido se centra en la validacion de direcciones Base58 con prefijo T, la consulta del estado de activacion de una cuenta, el saldo de TRX, los recursos de Energy y Bandwidth, las autorizaciones de contratos TRC-20 y una puntuacion de riesgo AML para USDT TRC-20.

El autor lo presenta como una especificacion de telemetria de solo lectura sobre el libro mayor publico de TRON, con la promesa de no requerir claves privadas ni frases semilla. No se declara arquitectura de red neuronal, numero de parametros, longitud de contexto ni proceso de entrenamiento en la informacion disponible; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

Su relevancia es limitada desde el punto de vista de IA open source: se trata mas bien de un artefacto de documentacion y enlace a un servicio externo (`tronaddrcheck.com`) que de un modelo evaluable con benchmarks. Cualquier uso en produccion deberia tratar la model card como material informativo no verificado y no como especificacion tecnica de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe una arquitectura de red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh |
| Licencia | MIT |
| Formato de pesos | no disponible (no se listan ficheros de pesos en la informacion proporcionada) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La model card no menciona transformer, MoE, SSM ni ninguna otra familia de modelos, y tampoco describe un proceso de entrenamiento o ajuste.

El contenido disponible corresponde a una guia funcional de deteccion previa a transacciones sobre TRON: validacion de direcciones Base58 de 34 caracteres con prefijo T, lectura de estado de activacion, saldo TRX, cuotas de Energy y Bandwidth, autorizaciones TRC-20 vigentes, estructura de multisig y permisos de cuenta, y una puntuacion de riesgo AML para USDT TRC-20 basada en asociaciones con etiquetas de alto riesgo, entidades sancionadas y flujos anomalos. No se documenta ninguna innovacion tecnica de inferencia (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Validacion de direcciones TRON Base58 con prefijo T de 34 caracteres.
- Consulta de solo lectura del estado de activacion de una cuenta, saldo de TRX y recursos disponibles de Energy y Bandwidth.
- Puntuacion de riesgo AML para USDT TRC-20 a partir de asociaciones on-chain con etiquetas de riesgo, entidades sancionadas y patrones de flujo anomalos.
- Listado de autorizaciones de gasto de contratos TRC-20 vigentes, con marcado de permisos infinitos.
- Deteccion de estructuras de multisig y cambios de permisos activos en la cuenta.
- Soporte linguistico limitado al chino (zh) segun el campo `language` de la model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Verificacion previa a una transferencia P2P u OTC: el flujo descrito permite pegar una direccion T publica y revisar estado de activacion, saldo y riesgo AML antes de enviar o recibir USDT TRC-20, reduciendo el riesgo de recibir fondos contaminados que disparen controles en un exchange.
- Revision de autorizaciones TRC-20 residuales: listar los contratos con permiso de gasto sobre USDT y localizar autorizaciones infinitas para revocarlas desde la wallet, mitigando el riesgo de drenaje por contratos vulnerables o abandonados.
- Comprobacion de recursos antes de operar: confirmar si la cuenta tiene Energy y Bandwidth suficientes para una transferencia o llamada a contrato, y estimar la necesidad de TRX para cubrir el coste de red.
- Auditoria de permisos y multisig: detectar si una direccion ha sido reconfigurada como multisig o si existen cambios de permisos activos, como control previo frente a tomas de control maliciosas.
- Onboarding de contrapartes en un flujo de compliance: usar la puntuacion AML como primera criba documental en un proceso KYC/AML interno antes de habilitar una direccion como destino de pagos.
- Material de referencia para equipos que integran comprobaciones TRON: la model card sirve como especificacion funcional de los campos a consultar (formato de direccion, Energy, Bandwidth, TRX, autorizaciones TRC-20, multisig) al disenar un panel o un script de solo lectura.
- Soporte en chino para operadores: al estar redactada en zh, puede servir como guia interna para equipos hispanohablantes que operen con contrapartes o documentacion en chino, siempre que se traduzca y valide tecnicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se describe ningun modelo con pesos que requiera GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el artefacto descrito es una guia y un enlace a un servicio web externo, no un checkpoint desplegable.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria, dado que el repositorio no contiene un modelo de lenguaje ni un checkpoint evaluable.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado: no hay pesos, arquitectura ni benchmarks verificables, por lo que no debe tratarse como un modelo de IA evaluable.
- La model card redirige a un servicio web externo (`tronaddrcheck.com`); la calidad, disponibilidad y politicas de ese servicio no estan verificadas en la informacion proporcionada.
- El contenido esta exclusivamente en chino (zh); no hay version en castellano ni en otros idiomas.
- Las puntuaciones AML descritas son heuristicas basadas en asociaciones on-chain y no constituyen asesoramiento legal, financiero ni de cumplimiento, segun la propia advertencia de la model card.
- Riesgo de alucinacion no evaluado: al no haber modelo generativo documentado, no aplica una evaluacion estandar, pero tampoco existe garantia de exactitud de las afirmaciones de la guia.
- La licencia MIT permite uso comercial del contenido del repositorio, pero no cubre necesariamente el servicio externo enlazado ni sus datos.
- El repositorio presenta 0 descargas y 0 likes y fue creado y actualizado en la misma fecha (2026-12-17), lo que indica ausencia de validacion por parte de la comunidad.
- Cualquier integracion en produccion deberia verificar de forma independiente las consultas al libro mayor de TRON y no delegar decisiones de riesgo unicamente en esta guia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/barbara-sanchez6069/tron-aml-zh-addr-d73fad
- Servicio externo enlazado en la model card: https://tronaddrcheck.com/zh/?s=hf&c=addr
