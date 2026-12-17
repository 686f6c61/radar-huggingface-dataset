# aidenriverapro6202/tron-prescan-vi-aml-61848e

## Resumen

`aidenriverapro6202/tron-prescan-vi-aml-61848e` es un repositorio de Hugging Face que, pese a estar catalogado como modelo, no contiene un modelo de lenguaje entrenado: su model card describe una especificacion de herramienta de analisis de solo lectura para la red TRON, orientada a la evaluacion de riesgo AML de USDT TRC-20 y a la revision de aprobaciones de tokens antes de realizar transacciones. El autor es el usuario `aidenriverapro6202`, con licencia MIT y etiqueta de idioma vietnamita (`vi`).

El contenido publicado es una ficha tecnica en vietnamita que enumera los parametros de escaneo (formato de direccion Base58 con prefijo T, recursos Energy/Bandwidth/TRX, puntuacion de riesgo AML, aprobaciones TRC-20 activas y flags multi-sig) y redirige a un sitio externo, `troncheckhub.com`, para ejecutar la comprobacion. No se publican pesos, arquitectura de red neuronal, tokenizador ni datos de entrenamiento.

Su relevancia es limitada desde el punto de vista de IA: se trata de un artefacto de documentacion o de enlace promocional dentro de Hugging Face, no de un modelo evaluable. Cualquier uso en produccion como modelo de IA no es posible con la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de red neuronal; la model card describe una especificacion de herramienta de escaneo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO. El repositorio no contiene pesos ni configuracion de modelo.

La model card describe, en su lugar, un conjunto de comprobaciones sobre la cadena TRON: validacion del formato de direccion Base58 de 34 caracteres con prefijo T, estado de activacion de la cuenta, saldo de Energy y Bandwidth, puntuacion de riesgo AML sobre flujos de USDT TRC-20, listado de contratos y spenders con aprobaciones activas, y deteccion de flags multi-sig o cambios de propietario. Todas las operaciones se presentan como de solo lectura sobre el libro mayor publico.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- La unica capacidad descrita es la consulta de datos on-chain de TRON: direcciones, recursos de red, riesgo AML y aprobaciones TRC-20.
- El idioma de la documentacion es vietnamita.
- No se documenta modo de razonamiento, vision ni audio.

## Casos de uso

- Revision previa de contrapartes en operaciones P2P u OTC: la especificacion propone consultar la puntuacion de riesgo AML de una direccion TRON antes de recibir USDT, para evitar fondos vinculados a wallets fraudulentas o listas negras.
- Auditoria de aprobaciones TRC-20: listar los contratos y spenders con permisos de gasto activos sobre USDT y detectar aprobaciones ilimitadas que conviene revocar o poner a cero.
- Verificacion de recursos de red: comprobar Energy y Bandwidth disponibles antes de enviar tokens TRC-20 para estimar el coste en TRX de la transaccion.
- Deteccion de configuraciones multi-sig anomalas: revisar flags de firma multiple y cambios de propietario o administracion en una direccion antes de operar con ella.
- Comprobacion de formato y activacion de direcciones: validar que una direccion Base58 con prefijo T es sintacticamente correcta y esta activada on-chain.
- Documentacion de referencia para integradores: usar la tabla de parametros de escaneo como especificacion de los campos que debe devolver una herramienta de pre-scan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el repositorio no publica pesos ni artefactos de inferencia, por lo que no hay requisitos de VRAM.
- No se especifican GPU recomendadas ni compatibilidad con GPU de consumo.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI u otras).
- No se documentan latencia ni throughput.
- La unica dependencia operativa mencionada es el acceso al sitio externo `troncheckhub.com` para ejecutar el escaneo.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la informacion proporcionada, dado que el artefacto no es un modelo de lenguaje y no publica pesos ni metricas.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no hay pesos, tokenizador ni configuracion, por lo que no puede desplegarse ni evaluarse como tal.
- La model card redirige a un dominio externo (`troncheckhub.com`); conviene tratar ese enlace con cautela y verificar su legitimidad antes de usarlo.
- La propia model card advierte de que la herramienta es de solo lectura y no constituye asesoramiento financiero ni legal; no debe interpretarse su salida como garantia de ausencia de riesgo.
- No se documenta ningun proceso de evaluacion, validacion ni auditoria del contenido publicado.
- La licencia MIT cubre el contenido del repositorio, pero no aclara derechos sobre el servicio externo enlazado.
- El repositorio tiene 0 descargas y 0 likes, sin senales de uso o mantenimiento por parte de la comunidad.
- La documentacion esta unicamente en vietnamita, lo que limita su verificacion por parte de revisores que no dominen ese idioma.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque no existe un modelo generativo subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aidenriverapro6202/tron-prescan-vi-aml-61848e
- Sitio externo enlazado en la model card: https://troncheckhub.com/vi/?s=hf&c=aml
- Resultados de busqueda web no relacionados con el artefacto (dominio de cerraduras electronicas Onity): http://onity.fr/ y https://buildings.honeywell.com/fr/fr/brands/our-brands/onity
