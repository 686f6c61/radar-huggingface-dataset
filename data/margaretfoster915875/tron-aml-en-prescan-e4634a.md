# margaretfoster915875/tron-aml-en-prescan-e4634a

## Resumen

`margaretfoster915875/tron-aml-en-prescan-e4634a` no es un modelo de lenguaje en el sentido habitual: es un artefacto publicado en Hugging Face con etiquetas de TRON, TRC-20, USDT y telemetría on-chain, cuya model card describe una especificación de verificación previa (pre-scan) de direcciones TRON y cribado AML en inglés. El repositorio lo firma el usuario `margaretfoster915875`, tiene licencia MIT, idioma declarado `en`, cero descargas y cero likes, y no declara pipeline de inferencia.

El contenido del README no documenta pesos, arquitectura ni proceso de entrenamiento: describe un conjunto de comprobaciones sobre el libro público de TRON (formato de dirección Base58 con prefijo T, activación de cuenta, reservas de Energy y Bandwidth, permisos multi-firma y allowances TRC-20) y remite a un sitio externo, `tronaddrcheck.com`, para ejecutar el escáner. Por tanto, el artefacto debe tratarse como una ficha descriptiva de un servicio de análisis on-chain, no como un modelo evaluable con benchmarks.

Su relevancia es acotada: la temática (detección de USDT TRC-20 "tainted" y de aprobaciones ilimitadas) es de interés real en seguridad DeFi, pero la ausencia de pesos, de código en el repositorio y de cualquier métrica publicada impide verificar las afirmaciones de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se describe arquitectura de red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | mit |
| Formato de pesos | no disponible (el repositorio no declara ficheros de pesos) |

Datos adicionales del repositorio: ID `margaretfoster915875/tron-aml-en-prescan-e4634a`, autor `margaretfoster915875`, creado el 2026-12-17T13:41:19Z, actualizado el 2026-12-17T13:41:20Z, 0 descargas, 0 likes, pipeline no disponible.

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO u otras) en la informacion disponible. El README no menciona pesos, checkpoints, tokenizador ni proceso de entrenamiento alguno.

Lo unico que la model card describe es la especificacion funcional del pre-scan, con cuatro bloques: validacion del formato de direccion Base58 con prefijo T y checksum, comprobacion de activacion de cuenta y reservas de TRX, Energy y Bandwidth; cribado AML de USDT TRC-20 frente a entidades sancionadas, mixers, exploits y clusters OTC de alto riesgo; listado de allowances `transferFrom` concedidas a contratos inteligentes, marcando caps ilimitados; y revision de pesos de permisos de owner y cuenta activa para detectar bloqueos multi-firma inesperados o umbrales de control comprometidos. No se detalla que metodologia, fuentes de datos ni umbrales producen la puntuacion de riesgo AML.

## Capacidades

- Validacion de direcciones TRON en formato Base58 con prefijo T (34 caracteres) y verificacion de checksum.
- Consulta del estado de activacion de una cuenta en la red TRON.
- Lectura de reservas de TRX, Energy y Bandwidth disponibles para transferencias.
- Cribado AML de USDT TRC-20: puntuacion de riesgo y comprobacion de fondos "tainted" por exposicion a entidades sancionadas, mixers, exploits o clusters OTC de alto riesgo.
- Enumeracion de allowances TRC-20 activas (`transferFrom`) por contrato gastador, con marcado de aprobaciones ilimitadas.
- Inspeccion de pesos de permisos de owner y cuenta activa para detectar bloqueos multi-firma o umbrales de control modificados.
- Operacion declarada como de solo lectura sobre datos publicos del libro de TRON, sin solicitud de claves privadas ni frases semilla.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles (`en`).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Cribado previo a una transferencia P2P u OTC de USDT TRC-20: consultar la direccion de la contraparte antes de enviar fondos para detectar exposicion a entidades sancionadas, mixers o exploits, y evitar congelaciones automaticas en exchanges centralizados.
- Auditoria de allowances en una wallet de tesoreria: enumerar los contratos con permiso `transferFrom` sobre USDT y localizar aprobaciones ilimitadas heredadas de interacciones previas con dApps, para revocarlas desde la propia wallet.
- Verificacion de salud operativa de una direccion de custodia: comprobar activacion, reservas de Energy y Bandwidth y saldo de TRX antes de programar pagos recurrentes, de modo que las transferencias no consuman TRX extra por falta de recursos.
- Deteccion de cambios de control en cuentas multi-firma: revisar los pesos de permisos de owner y cuenta activa para identificar umbrales modificados o bloqueos multi-firma no esperados en una direccion corporativa.
- Triaje en un flujo de compliance cripto: usar la puntuacion de riesgo AML como primera senal en un proceso de alta de contrapartes, antes de una revision manual mas profunda.
- Formacion y concienciacion de usuarios: ilustrar con direcciones publicas reales que es una aprobacion ilimitada, que significa el estado multi-firma y por que no debe compartirse la frase semilla en herramientas de terceros.
- Integracion en un panel interno de monitorizacion: consumir la especificacion de parametros (formato de direccion, recursos, AML, allowances) como base para definir las comprobaciones de un dashboard propio sobre la API publica de TRON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no publica pesos ni declara ejecucion local de un modelo.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; la model card remite a un servicio web externo (`tronaddrcheck.com`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos, codigo ni pipeline declarado: no es un modelo ejecutable y no puede reproducirse localmente a partir del artefacto.
- Las afirmaciones sobre cribado AML, deteccion de fondos "tainted" y puntuacion de riesgo no van acompanadas de metodologia, fuentes de listas de sanciones, umbrales ni validacion publica.
- La model card remite a un dominio externo (`tronaddrcheck.com`) con parametros de seguimiento en la URL (`?s=hf&c=prescan`); conviene tratar ese enlace como promocional y no como documentacion tecnica verificada.
- Riesgo de phishing y de ingenieria social: aunque el texto insiste en que la comprobacion es de solo lectura y no requiere claves, cualquier herramienta de terceros que pida frase semilla o clave privada debe considerarse fraudulenta. La propia model card advierte de no introducirlas.
- La revocacion de allowances requiere firmar una transaccion en la wallet del usuario; el artefacto no ejecuta esa accion ni puede garantizar su resultado.
- Sesgos conocidos: no disponible. Al operar sobre datos on-chain, la calidad del cribado depende de las listas y heuristicas del proveedor, no documentadas aqui.
- Limitaciones de idioma: solo ingles (`en`).
- Restricciones de licencia: MIT, lo que permite uso comercial y modificacion con atribucion; sin embargo, la licencia cubre el artefacto publicado, no necesariamente los datos o el servicio externo referenciado.
- Ausencia de traccion verificable: 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento.
- Caveat para produccion: no usar la puntuacion de riesgo como unica base para decisiones de compliance o para autorizar transferencias; se requiere validacion independiente y, en su caso, revision legal.

## Enlaces

- Hugging Face: https://huggingface.co/margaretfoster915875/tron-aml-en-prescan-e4634a
- Servicio externo referenciado en la model card: https://tronaddrcheck.com/en/?s=hf&c=prescan
- Paper, blog, repositorio de codigo o demo adicionales: no disponible en la informacion proporcionada.
