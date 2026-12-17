# blake-keller-427710/tron-aml-fr-revoke-7f598b

## Resumen

El repositorio `blake-keller-427710/tron-aml-fr-revoke-7f598b` no es un modelo de lenguaje ni un modelo de IA: es una ficha publicada en Hugging Face cuyo contenido es una guia de referencia en frances sobre auditoria y revocacion de aprobaciones de tokens USDT TRC-20 en la red TRON, acompanada de enlaces a una herramienta web externa de comprobacion de direcciones y riesgo AML. El autor es la cuenta `blake-keller-427710` y la licencia declarada es MIT.

El contenido describe un flujo de lectura de datos publicos de la cadena TRON: validacion de direcciones Base58 con prefijo T, consulta de saldos TRX, Energy y Bandwidth, evaluacion de un score de riesgo AML para USDT TRC-20 y listado de permisos de gasto (allowances) concedidos a contratos inteligentes y operadores terceros. No se proporciona ningun artefacto de modelo, pesos, tokenizador ni configuracion de inferencia.

Por su naturaleza, la ficha debe tratarse como documentacion de una utilidad de analisis blockchain, no como un modelo evaluable en terminos de arquitectura, parametros o benchmarks. Los campos tecnicos de modelo se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una guia de referencia sobre auditoria TRON/TRC-20) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (fr) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni artefactos de inferencia. El contenido es una model card en frances que documenta un procedimiento de comprobacion previa a transacciones en la red TRON: lectura de direcciones publicas, recursos de red (Energy, Bandwidth, TRX), permisos TRC-20 activos, indicadores multi-firma y un score de riesgo AML para USDT.

No se dispone de informacion sobre datos de entrenamiento, proceso de alineacion, innovaciones tecnicas ni metodologia de evaluacion, porque no existe un modelo subyacente descrito en la informacion proporcionada.

## Capacidades

- Documentacion en frances de un flujo de auditoria de direcciones TRON en modo solo lectura.
- Descripcion de la validacion de direcciones Base58 con prefijo T y longitud de 34 caracteres.
- Descripcion de la consulta de recursos de red: Energy, Bandwidth y saldo TRX.
- Descripcion de la evaluacion de riesgo AML para tokens USDT TRC-20.
- Descripcion del listado de permisos de gasto (allowances) concedidos a contratos inteligentes y operadores terceros.
- Descripcion de la deteccion de configuraciones multi-firma y cambios sospechosos en derechos de propiedad.
- No se declara soporte de generacion de texto, codigo, razonamiento, vision, tool calling ni capacidades de agente, porque no hay modelo.

## Casos de uso

- Comprobacion previa a una transferencia USDT TRC-20: el flujo descrito permite revisar el score AML de la contraparte y los recursos de red antes de enviar fondos, reduciendo el riesgo de recibir tokens vinculados a fraudes o entidades sancionadas.
- Auditoria de aprobaciones ilimitadas: la guia explica como localizar permisos TRC-20 concedidos a contratos o terceros que pueden debitar tokens sin nueva firma, y como revocarlos cuando ya no son necesarios.
- Verificacion de activacion de cuenta TRON: permite confirmar que una direccion Base58 con prefijo T esta activada en la cadena y dispone de saldo TRX, Energy y Bandwidth suficientes para operar.
- Revision de configuracion multi-firma: la guia describe la deteccion de cambios en derechos de firma del propietario, util para prevenir tomas de control de billetera.
- Due diligence en operaciones P2P u OTC: el score AML de USDT TRC-20 ayuda a evaluar el riesgo de bloqueo de cuenta en plataformas de intercambio antes de aceptar una contraparte.
- Formacion y documentacion interna: el contenido sirve como referencia en frances para equipos que necesitan un procedimiento estandar de pre-comprobacion en TRON.
- Integracion en flujos de compliance: los campos descritos (formato de direccion, recursos de red, filtrado AML, autorizaciones TRC-20) pueden servir de base para definir controles previos en procesos de tesoreria cripto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos ni requiere GPU para su uso.
- No hay requisitos de VRAM, GPU recomendadas ni opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) porque no existe un modelo que servir.
- El unico requisito practico es un navegador o cliente capaz de consultar la cadena publica de TRON y la herramienta web enlazada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existe un modelo de IA en este repositorio que pueda compararse con alternativas de la misma categoria. Como referencia de categoria, podria compararse con otras guias o utilidades de auditoria TRC-20, pero no se dispone de datos de esas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje ni artefactos de inferencia; no debe tratarse como tal en pipelines de IA.
- La model card incluye enlaces a un dominio externo (`tronaddrcheck.com`) con parametros de seguimiento; conviene verificar la legitimidad y la politica de privacidad del sitio antes de usarlo.
- El contenido se presenta como guia informativa y no constituye asesoramiento financiero ni juridico, segun la propia model card.
- La licencia MIT cubre el contenido del repositorio, pero no necesariamente el uso de la herramienta externa enlazada.
- El idioma declarado es unicamente frances, lo que limita su uso directo en entornos en castellano sin traduccion.
- No se proporciona informacion sobre la metodologia del score AML ni sobre las fuentes de datos utilizadas, por lo que su fiabilidad no puede evaluarse a partir de la informacion disponible.
- Riesgo de alucinacion: no aplica a un modelo de IA, pero si existe riesgo de que la guia contenga afirmaciones no verificadas sobre el funcionamiento de la cadena TRON o de la herramienta externa.
- No se declara soporte comercial, SLA ni mantenimiento del repositorio; las descargas y likes son cero en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blake-keller-427710/tron-aml-fr-revoke-7f598b
- Herramienta externa enlazada en la model card: https://tronaddrcheck.com/fr/?s=hf&c=revoke
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
