# carlosharrisml4570/trc20-revoke-th-aml-22740b

## Resumen

`carlosharrisml4570/trc20-revoke-th-aml-22740b` es un repositorio publicado en Hugging Face por el usuario `carlosharrisml4570` que, pese a estar alojado en la plataforma de modelos, no contiene un modelo de lenguaje ni pesos de red neuronal: la model card describe una herramienta de analisis de riesgo AML y de auditoria de permisos TRC-20 sobre la red TRON, orientada a usuarios de habla tailandesa. El contenido se centra en la verificacion de direcciones Base58 que empiezan por T, la evaluacion de riesgo de USDT TRC-20, la revision de allowances ilimitadas a contratos inteligentes y la deteccion de configuraciones multi-sig sospechosas.

La relevancia del artefacto es limitada desde el punto de vista tecnico: no se publican pesos, arquitectura, tokenizador ni pipeline de inferencia, y la unica funcionalidad descrita es un enlace externo a un sitio web de terceros (`trcrevokecheck.com`) que actua como interfaz de la supuesta herramienta. La model card incluye advertencias explicitas de que la comprobacion es de solo lectura y de que no deben introducirse frases semilla ni claves privadas, lo que sugiere un uso orientado a la prevencion de fraudes y a la higiene de seguridad en carteras.

Por tanto, esta ficha documenta el repositorio tal como aparece publicado, senalando de forma explicita que no existe informacion tecnica de un modelo de IA subyacente y que cualquier evaluacion de rendimiento, arquitectura o requisitos de hardware no puede realizarse con los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe una arquitectura de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tailandes (`th`) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se listan ficheros de pesos en la informacion proporcionada) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO. La model card no menciona ningun transformer, modelo MoE, SSM ni arquitectura hibrida, y tampoco describe un proceso de entrenamiento o evaluacion.

El contenido del repositorio se limita a una especificacion funcional de una herramienta de auditoria on-chain: formato de direccion Base58 de 34 caracteres iniciada por T, gestion de recursos Energy, Bandwidth y TRX, cribado AML de USDT TRC-20, listado de allowances activas a spenders y deteccion de cambios en permisos multi-sig. No hay evidencia en la informacion proporcionada de que exista un componente de aprendizaje automatico entrenado detras de esas comprobaciones.

## Capacidades

- Analisis de direcciones TRON en formato Base58 de 34 caracteres con prefijo T.
- Consulta de estado de activacion de cuenta y saldos de recursos de red (Energy, Bandwidth, TRX).
- Evaluacion de riesgo AML asociado a USDT TRC-20, segun la model card, a partir de origen de fondos e historial de vinculacion con direcciones prohibidas.
- Listado de contratos inteligentes y spenders con allowance activa sobre tokens TRC-20, incluida la allowance ilimitada.
- Deteccion de configuraciones multi-sig y de cambios anormales en permisos de propietario.
- Interfaz en tailandes, con flujo de tres pasos: pegar direccion publica, leer resultado y actuar antes de la transaccion.
- No se documenta soporte de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento, porque no se describe un modelo de lenguaje.

## Casos de uso

- Revision previa a operaciones P2P u OTC: el usuario introduce una direccion TRON publica y obtiene, segun la model card, un score AML de USDT TRC-20 para evitar recibir fondos vinculados a cuentas fraudulentas o de origen ilicito, reduciendo el riesgo de bloqueo en plataformas de intercambio.
- Auditoria de allowances ilimitadas: la herramienta lista los spenders con permiso de gasto sobre tokens TRC-20 en la cartera y permite identificar contratos dApp que ya no se usan para revocar su allowance y limitar la exposicion.
- Deteccion de trampas de permisos en cartera: la comprobacion de configuracion multi-sig y de cambios de propietario ayuda a detectar patrones de secuestro de cuenta antes de firmar nuevas transacciones.
- Verificacion de estado de recursos antes de transferir: la consulta de Energy, Bandwidth y TRX permite estimar si la cuenta dispone de recursos suficientes para cubrir las comisiones de una transferencia TRC-20.
- Formacion y concienciacion de usuarios tailandeses: el contenido en tailandes y el flujo de tres pasos sirven como material divulgativo para explicar que es una allowance ilimitada y por que conviene revisarla.
- Integracion en flujos internos de compliance: un equipo de cumplimiento podria usar la especificacion descrita como referencia para construir comprobaciones de solo lectura sobre direcciones publicas, sin manejo de claves privadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: no se publican pesos ni pipeline de inferencia, por lo que no hay requisitos de VRAM asociados a un modelo.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 ni otras) porque no existe un componente de inferencia descrito.
- No hay datos sobre ejecucion en GPU de consumo.
- El unico mecanismo de uso descrito es el acceso web a `trcrevokecheck.com`, que no requiere hardware local.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- No se proporcionan estimaciones de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no describe un modelo de IA con parametros, contexto o benchmarks comparables a otras alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje ni pesos: no debe tratarse como un artefacto de inferencia.
- La model card redirige a un dominio externo (`trcrevokecheck.com`) con parametros de seguimiento (`?s=hf&c=aml`); conviene verificar la legitimidad y la politica de privacidad de ese sitio antes de usarlo.
- La propia model card advierte de que la herramienta es de solo lectura y de que nunca deben introducirse frases semilla de 12 o 24 palabras ni claves privadas; cualquier solicitud de esos datos debe considerarse fraudulenta.
- La model card declara que el servicio no constituye asesoramiento financiero ni legal.
- No se documenta metodologia, fuentes de datos AML ni calibracion de los supuestos scores de riesgo, por lo que los resultados no son auditables.
- El idioma declarado es unicamente tailandes (`th`), sin soporte documentado de otros idiomas.
- La licencia MIT se aplica al repositorio, pero no queda claro que cubra el servicio externo enlazado.
- No hay descargas ni likes registrados en el momento de la consulta, lo que impide valorar adopcion o mantenimiento.
- Riesgo de alucinacion no aplicable al no existir generacion de texto, pero si riesgo de falsos positivos o negativos en las comprobaciones AML si la herramienta no esta respaldada por datos verificables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/carlosharrisml4570/trc20-revoke-th-aml-22740b
- Herramienta externa enlazada desde la model card: https://trcrevokecheck.com/th/?s=hf&c=aml
