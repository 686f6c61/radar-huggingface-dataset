# kimberly-williams-075077/tron-prescan-en-prescan-43a309

## Resumen

`tron-prescan-en-prescan-43a309` es un repositorio publicado en Hugging Face por el usuario `kimberly-williams-075077` que, pese a estar alojado en la plataforma de modelos, no contiene pesos de un modelo de lenguaje: su model card describe una especificacion y flujo de trabajo para un servicio web de pre-escaneo de direcciones TRON y auditoria de contratos TRC-20. El contenido se centra en tres comprobaciones sobre el ledger publico de TRON: validacion de direccion Base58 con prefijo T, evaluacion de riesgo AML sobre USDT TRC-20 y revision de allowances (`transferFrom`) concedidas a contratos.

El artefacto se presenta como "read-only" y "zero keys": todas las comprobaciones se realizan sobre datos publicos de la cadena y no requieren frase semilla ni clave privada, salvo la firma de una transaccion estandar en la cartera del usuario cuando se revoca una aprobacion. La relevancia practica esta en el contexto de estafas con tokens y aprobaciones ilimitadas en TRON, donde una pre-verificacion del receptor y de los permisos activos reduce el riesgo de fondos congelados en exchanges centralizados o de drenaje de USDT.

No se proporciona informacion sobre arquitectura de red neuronal, numero de parametros, longitud de contexto ni datos de entrenamiento; el repositorio funciona como documentacion de producto de un servicio externo (`troncheckhub.com`), no como un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio no contiene un modelo de IA; documenta un servicio de analisis sobre el ledger publico de TRON |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se publican pesos; el repositorio contiene documentacion) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura de modelo, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO. El contenido del repositorio es una especificacion funcional de un flujo de pre-escaneo con cuatro modulos declarados: `ADDR` (validacion de direccion Base58 T-prefix de 34 caracteres, activacion de cuenta, reservas de TRX y disponibilidad de Energy/Bandwidth), `AML` (puntuacion de riesgo sobre historial de transacciones USDT TRC-20 y exposicion a entidades sancionadas, mixers, exploits o clusters OTC de alto riesgo), `TRC-20` (listado de contratos con permisos `transferFrom` y marcado de limites de gasto ilimitados) y `PRE-SCAN` (pesos de permisos de propietario y cuenta activa para detectar bloqueos multi-firma o umbrales de control comprometidos).

La model card no detalla la implementacion tecnica del servicio (lenguaje, infraestructura, fuentes de datos AML ni metodologia de scoring), por lo que no es posible evaluar su rigor tecnico a partir de la informacion disponible.

## Capacidades

- Validacion de direcciones TRON en formato Base58 con prefijo `T` de 34 caracteres, incluyendo comprobacion de checksum.
- Comprobacion del estado de activacion de una cuenta en la red TRON.
- Consulta de reservas de TRX y disponibilidad de Energy y Bandwidth para transferencias.
- Evaluacion de riesgo AML sobre USDT TRC-20 en funcion del historial de transacciones de la contraparte.
- Listado de allowances TRC-20 activas (`transferFrom`) y marcado de aprobaciones con limite ilimitado.
- Deteccion de configuraciones multi-firma y pesos de permisos modificados en la cuenta propietaria.
- Flujo de revocacion de aprobaciones, que requiere firma de una transaccion estandar en la cartera del usuario.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Verificacion previa a una transferencia P2P u OTC de USDT: el flujo `AML` permite comprobar el historial de la contraparte y rechazar fondos vinculados a hacks, estafas o clusters sancionados antes de aceptar el pago, evitando congelaciones automaticas en exchanges centralizados.
- Auditoria de aprobaciones TRC-20 en una cartera propia: el modulo `TRC-20` lista los contratos con permiso `transferFrom` sobre USDT y marca los limites ilimitados, de modo que el usuario puede revocar los que ya no utiliza.
- Deteccion de bloqueos multi-firma inesperados: el modulo `PRE-SCAN` compara los pesos de permisos de propietario y cuenta activa para identificar umbrales de control alterados que impedirian firmar transacciones salientes.
- Comprobacion de recursos antes de operar: la consulta de Energy, Bandwidth y reservas de TRX permite estimar si una transferencia fallara por falta de recursos o si quemara TRX adicional.
- Integracion en flujos de compliance para exchanges o pasarelas de pago: la evaluacion de riesgo AML sobre direcciones TRON puede usarse como paso previo a la aceptacion de depositos de USDT TRC-20.
- Formacion y concienciacion de usuarios: la documentacion del repositorio sirve como guia de procedimiento seguro (nunca introducir frase semilla ni clave privada) para equipos que operan con activos en TRON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de precision del scoring AML, tasas de falsos positivos ni evaluaciones comparativas con otros servicios de analisis de cadena.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos ni codigo de inferencia, por lo que no requiere VRAM ni GPU.
- El servicio descrito se consume como aplicacion web externa (`troncheckhub.com`), accesible desde cualquier navegador.
- No hay opciones de despliegue local documentadas (vLLM, llama.cpp, Ollama, TGI u otras).
- No se publican datos de latencia ni throughput del servicio.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de IA y no se han proporcionado alternativas comparables en la informacion suministrada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado: no debe interpretarse como un artefacto de IA desplegable ni como pesos utilizables.
- La metodologia del scoring AML no se documenta, por lo que no es posible evaluar su precision, cobertura de listas de sanciones ni tasa de falsos positivos.
- El servicio depende de un dominio externo (`troncheckhub.com`) cuya disponibilidad, politicas de privacidad y condiciones de uso no se detallan en la model card.
- Aunque la licencia del repositorio es MIT, la licencia y los terminos del servicio web externo no se especifican.
- El contenido esta exclusivamente en ingles; no hay version en castellano documentada.
- Riesgo de dependencia de terceros: cualquier integracion en produccion deberia verificar de forma independiente las fuentes de datos AML y el tratamiento de las direcciones consultadas.
- La model card advierte explicitamente de que nunca se deben introducir frases semilla ni claves privadas; cualquier interfaz que las solicite debe considerarse fraudulenta.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kimberly-williams-075077/tron-prescan-en-prescan-43a309
- Servicio referenciado en la model card: https://troncheckhub.com/en/?s=hf&c=prescan
