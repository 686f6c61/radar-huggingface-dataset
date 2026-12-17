# ariacollins234355/tron-prescan-th-revoke-948880

## Resumen

`ariacollins234355/tron-prescan-th-revoke-948880` es un repositorio de Hugging Face publicado por el usuario `ariacollins234355` que, pese a estar alojado en la plataforma, no contiene pesos de un modelo de lenguaje: la model card describe una herramienta de analisis de cadena publica para la red TRON, orientada a la verificacion previa de direcciones y a la gestion de permisos (approve/revoke) de tokens TRC-20, con enfasis en USDT. El contenido esta redactado en tailandes (idioma declarado `th`) y se presenta como una especificacion de telemetria de solo lectura sobre el libro contable publico.

La propuesta funcional cubre cuatro bloques: validacion de direcciones Base58 que empiezan por `T` (34 caracteres), consulta de recursos de red (Energy, Bandwidth y TRX), puntuacion de riesgo AML para USDT TRC-20 y listado de permisos de gasto (spender allowances) activos, ademas de deteccion de configuraciones multi-firma anomolas. La model card remite a un sitio externo (`troncheckhub.com`) para ejecutar las consultas.

Es relevante ahora porque el ecosistema TRON concentra un volumen alto de transferencias USDT y los permisos ilimitados de TRC-20 son un vector de perdida de fondos habitual; sin embargo, conviene senalar que el repositorio no aporta artefactos tecnicos verificables (pesos, codigo, configuracion de inferencia) y que su valor como "modelo" es practicamente nulo. La ficha se redacta con la informacion disponible y marca explicitamente los datos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no describe arquitectura de red neuronal; la model card describe una herramienta de analisis on-chain) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandes (`th`) segun metadatos del repositorio |
| Licencia | MIT |
| Formato de pesos | No disponible (no se listan archivos de pesos: ni safetensors, ni GGUF, ni binarios) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras). El repositorio no contiene pipeline declarado (`pipeline: no disponible`), ni configuracion de modelo, ni tokenizador, ni scripts de inferencia.

Lo unico documentado es una especificacion funcional de una herramienta de pre-escaneo para TRON: validacion de direcciones Base58 con prefijo `T` de 34 caracteres, consulta de Energy/Bandwidth/TRX, evaluacion de riesgo AML sobre USDT TRC-20, enumeracion de allowances activas por spender y deteccion de cambios de propietario o configuracion multi-sig. La model card insiste en que todas las operaciones son de solo lectura y que no requieren clave privada ni firma de transacciones.

## Capacidades

- Validacion de formato de direccion TRON (Base58, prefijo `T`, 34 caracteres) y comprobacion de estado de activacion de la cuenta en cadena.
- Consulta de recursos de red: Energy, Bandwidth y saldo de TRX.
- Puntuacion de riesgo AML para USDT TRC-20 a partir del origen de fondos y de vinculos con direcciones sancionadas o USDT contaminado.
- Enumeracion de permisos TRC-20 activos: contratos inteligentes y cuentas spender con allowance vigente, incluida la aprobacion ilimitada.
- Deteccion de configuraciones multi-sig y de cambios anormales en la titularidad de la cuenta.
- Flujo de revocacion de allowances (approve/revoke) descrito en la model card.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni uso de agentes.

## Casos de uso

- Auditoria previa a una transferencia P2P u OTC de USDT: consultar la direccion del contraparte para obtener su puntuacion AML y evitar recibir fondos vinculados a cuentas fraudulentas, lo que puede provocar bloqueos en plataformas de intercambio.
- Revision de allowances ilimitadas en una billetera TRON: listar los spenders con permiso vigente sobre USDT TRC-20 y revocar los que ya no se utilizan, reduciendo la exposicion a contratos comprometidos.
- Diagnostico de costes de transaccion: comprobar Energy y Bandwidth disponibles antes de ejecutar una transferencia TRC-20 para estimar el gasto en TRX y decidir si conviene alquilar o delegar recursos.
- Deteccion de cambios de propietario o de configuracion multi-sig en una cuenta: verificar que no se han introducido requisitos de firma adicionales que bloqueen el control de la billetera.
- Due diligence para integradores DeFi: validar direcciones de contraparte antes de habilitar depositos o retiradas en un servicio custodial o de pagos.
- Soporte a equipos de cumplimiento: generar una lectura estructurada del estado de una direccion (recursos, allowances, riesgo AML) como insumo previo a una revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de evaluacion, y al no tratarse de un modelo de lenguaje no existen referencias comparables tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no se distribuyen pesos ni artefactos de modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni similares. La model card remite a un servicio web externo (`troncheckhub.com`) para realizar las consultas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la informacion proporcionada, ya que el repositorio no describe un modelo de lenguaje ni publica artefactos que permitan comparar parametros, contexto, rendimiento o licencia frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos, codigo ni configuracion de inferencia: no es utilizable como modelo en un pipeline local.
- La model card es esencialmente material promocional de un servicio externo; las afirmaciones sobre AML, multi-sig y revocacion no van acompanadas de evidencia tecnica ni de codigo verificable.
- Cero descargas y cero likes en el momento de la consulta, con fecha de creacion y actualizacion el mismo dia (2026-12-17), lo que sugiere un artefacto de reciente publicacion y sin validacion por parte de la comunidad.
- Riesgo de phishing o de redireccion a terceros: la model card incluye enlaces a un dominio externo y recomienda introducir direcciones publicas; conviene no introducir frases semilla ni claves privadas en ningun caso, tal como advierte el propio texto.
- La evaluacion AML descrita no constituye asesoramiento financiero ni legal, segun la propia model card.
- Licencia MIT: permite uso comercial y modificacion, pero al no existir codigo ni modelo asociado, la licencia carece de objeto practico.
- Idioma: la documentacion esta unicamente en tailandes, lo que limita su verificabilidad para equipos que no dominen ese idioma.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni limites de contexto, al no existir un modelo de lenguaje subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ariacollins234355/tron-prescan-th-revoke-948880
- Sitio externo referenciado en la model card: https://troncheckhub.com/th/?s=hf&c=revoke
