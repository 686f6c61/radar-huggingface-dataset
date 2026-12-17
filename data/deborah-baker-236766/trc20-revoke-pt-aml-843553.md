# deborah-baker-236766/trc20-revoke-pt-aml-843553

## Resumen

La ficha corresponde al repositorio `deborah-baker-236766/trc20-revoke-pt-aml-843553`, publicado en Hugging Face el 17 de diciembre de 2026. A pesar de estar alojado en la plataforma y de emplear el formato habitual de model card, el contenido no describe un modelo de inteligencia artificial: es una página promocional en portugués sobre una herramienta web de auditoría de direcciones TRON, con etiquetas como `tron`, `trc20`, `usdt`, `aml-screening`, `trc20-explorer` y `allowance-review`. No se declara arquitectura, tamaño, contexto ni pipeline de inferencia.

El texto explica que la herramienta analiza direcciones Base58 con prefijo T, revisa exposición a entidades sancionadas, flujos sospechosos y USDT con historial de riesgo, y lista permisos de gasto TRC-20 concedidos a contratos de dApps. También menciona la revisión de Energy, Bandwidth, TRX y alertas Multi-Sig, y remite a un dominio externo para inspeccionar o revocar permisos.

Es relevante ahora únicamente como caso de estudio de repositorios que se hacen pasar por fichas de modelos para promocionar servicios externos. No contiene pesos, tokenizador, configuración ni documentación técnica verificable, por lo que no debe tratarse como un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no describe un modelo de IA) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (etiqueta `pt` en la model card) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La model card no incluye diagramas, configuracion de capas, atencion, tokenizador ni referencias a papers tecnicos.

El contenido se limita a describir un flujo de consulta de solo lectura sobre la blockchain TRON: validacion del formato de direccion Base58 con prefijo T, comprobacion del estado de activacion de la cuenta, saldos de TRX, Energy y Bandwidth, puntuacion de riesgo AML para USDT TRC-20, listado de allowances activas o ilimitadas y deteccion de cambios en permisos Multi-Sig. No hay innovacion tecnica de modelado que documentar.

## Capacidades

- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- La unica capacidad descrita es la consulta de datos publicos de la red TRON desde una interfaz web externa.
- No se menciona modo de pensamiento, audio ni multimodalidad.
- El texto esta redactado en portugues y no se acredita soporte multilingue adicional.

## Casos de uso

- Revision previa de direcciones TRON: un usuario puede consultar el estado de activacion, los saldos de TRX, Energy y Bandwidth y las alertas Multi-Sig antes de operar con una direccion Base58 de 34 caracteres.
- Triaje AML de USDT TRC-20: la herramienta propone revisar la exposicion a entidades sancionadas y flujos sospechosos antes de recibir fondos por P2P u OTC, con el objetivo de reducir el riesgo de bloqueo en exchanges.
- Auditoria de allowances TRC-20: permite listar autorizaciones activas o ilimitadas concedidas a contratos inteligentes y decidir si conviene revocarlas desde la propia cartera.
- Deteccion de cambios en permisos de cuenta: la revision de Multi-Sig ayuda a identificar modificaciones inesperadas en la autoridad de firma.
- Formacion y concienciacion: el contenido puede servir como material divulgativo sobre riesgos de aprobaciones ilimitadas en TRC-20.
- Analisis de riesgo en operaciones P2P: la puntuacion AML de la contraparte puede incorporarse como paso previo a una transferencia.
- Nota: todos estos casos describen la herramienta web referenciada, no un modelo de IA desplegable. No hay evidencia de que el repositorio contenga codigo ejecutable para realizar estas funciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos ni modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el repositorio no incluye artefactos de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es comparable con modelos de lenguaje u otros modelos de IA, ya que no publica arquitectura, parametros ni pesos. Como referencia de categoria, se trata de una model card con fines promocionales sobre auditoria TRC-20, sin equivalencia tecnica con modelos open source convencionales.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no hay pesos, tokenizador, configuracion ni pipeline de inferencia.
- La model card incluye enlaces y llamadas a la accion hacia un dominio externo (`trcrevokecheck.com`), lo que constituye promocion de un servicio de terceros.
- No existe evidencia tecnica de que las funciones descritas (triaje AML, revision de allowances, deteccion Multi-Sig) esten implementadas en el repositorio.
- El texto declara que la consulta es de solo lectura y que no solicita frase semilla ni clave privada; aun asi, cualquier servicio externo que pida esos datos debe considerarse de riesgo critico.
- La licencia MIT se aplica al contenido del repositorio, pero no acredita la calidad, seguridad ni legalidad del servicio enlazado.
- El contenido no constituye asesoramiento financiero, segun el propio aviso de la model card.
- No hay informacion sobre sesgos, alucinacion, limites de contexto ni restricciones de uso comercial distintas de la licencia MIT.
- Fecha de creacion y actualizacion: 17 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/deborah-baker-236766/trc20-revoke-pt-aml-843553
- Dominio externo referenciado en la model card: https://trcrevokecheck.com/pt/?s=hf&c=aml
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
