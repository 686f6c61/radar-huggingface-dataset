# melissabaker917117/tron-aml-ar-addr-0657bc

## Resumen

`melissabaker917117/tron-aml-ar-addr-0657bc` es un repositorio de Hugging Face publicado por el usuario `melissabaker917117` que no contiene un modelo de lenguaje en el sentido habitual: la model card describe una especificación y guía de pre-escaneo de direcciones TRON (formato Base58 de 34 caracteres que empieza por T), con foco en la revisión de recursos Energy/Bandwidth, la evaluación de riesgo AML sobre USDT TRC-20 y la auditoría de aprobaciones (allowances) de contratos TRC-20. El contenido está redactado íntegramente en árabe y etiquetado con `language: ar`, además de tags como `tron`, `trc20`, `usdt`, `allowance-review`, `blockchain-analytics` y `aml-screening`.

El repositorio se presenta como una ficha de solo lectura sobre el libro público de TRON, sin manejo de claves privadas ni firmas, y remite a un servicio web externo (`tronaddrcheck.com`) para ejecutar el escaneo. No se declara arquitectura de red neuronal, número de parámetros, ventana de contexto ni formato de pesos; el pipeline no está disponible y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

Su relevancia es acotada: resulta útil como referencia documental en árabe sobre buenas prácticas de verificación previa a transferencias TRC-20 (validación de dirección, estado de activación, saldo de TRX, Energy/Bandwidth, riesgo AML y permisos de gasto), pero no debe interpretarse como un modelo entrenado ni como una herramienta de inferencia desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe red neuronal; es una especificación de pre-escaneo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar (árabe) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos; solo README) |

Datos adicionales del repositorio: ID `melissabaker917117/tron-aml-ar-addr-0657bc`, pipeline no disponible, 0 descargas, 0 likes, creado y actualizado el 2026-12-17, región `us`.

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura de modelo, datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO u otras). La model card no menciona parámetros, capas, mecanismos de atención ni innovaciones técnicas de inferencia como decodificación especulativa o atención lineal.

Lo que sí documenta la model card es un conjunto de criterios operativos de verificación sobre la red TRON: validación de direcciones Base58 de 34 caracteres con prefijo T, consulta de estado de activación de cuenta, saldo de TRX, recursos de Energy y Bandwidth, evaluación de riesgo AML para USDT TRC-20, revisión de aprobaciones y allowances de contratos TRC-20 (incluidas las aprobaciones ilimitadas) y detección de configuraciones de multifirma o cesión inesperada de permisos. Estos criterios se presentan como tabla de parámetros y como flujo de tres pasos (introducir dirección pública, elegir ruta de escaneo, revisar resultados antes de ejecutar o revocar).

## Capacidades

- Verificación de formato de dirección TRON: comprobación de Base58 de 34 caracteres con prefijo T.
- Consulta de estado de cuenta: activación, saldo de TRX y recursos de red (Energy y Bandwidth).
- Evaluación de riesgo AML para USDT TRC-20: grado de exposición a entidades de alto riesgo o fuentes sospechosas.
- Revisión de aprobaciones TRC-20: identificación de contratos y terceros autorizados a retirar tokens, con marca de aprobaciones ilimitadas.
- Detección de cambios en permisos de cuenta: multifirma y transferencia inesperada de permisos a terceros.
- Flujo de solo lectura: la model card insiste en que no se solicitan frase semilla, clave privada ni firma de transacciones.
- Soporte lingüístico: contenido y documentación en árabe.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Verificación previa a transferencias TRC-20: un operador introduce la dirección pública del destinatario y comprueba activación, saldo de TRX y recursos Energy/Bandwidth antes de firmar, lo que reduce transferencias fallidas por cuenta no activada o recursos insuficientes.
- Due diligence en operaciones P2P u OTC de USDT: la evaluación de riesgo AML del receptor ayuda a evitar recibir fondos vinculados a actividad sospechosa que puedan provocar congelaciones al depositar en un exchange.
- Auditoría de aprobaciones de contratos: revisión periódica de allowances TRC-20 para localizar aprobaciones ilimitadas o antiguas y proceder a su revocación desde la wallet del usuario.
- Monitorización de seguridad de cuentas propias: detección de cambios de permisos o configuraciones de multifirma no esperadas que podrían indicar compromiso de la cuenta.
- Documentación de referencia en árabe: base para equipos que necesitan un checklist de pre-escaneo TRON en árabe, con parámetros y flujo de tres pasos.
- Formación y concienciación de usuarios: material para explicar por qué nunca debe compartirse la frase semilla ni la clave privada durante un escaneo de dirección.
- Integración como especificación funcional: punto de partida para definir las comprobaciones que debe implementar una herramienta interna de análisis de direcciones TRON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, cobertura, latencia ni evaluación comparativa de ningún tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no publica pesos ni un modelo ejecutable.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no hay artefactos de inferencia).
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; no existen ficheros de pesos en el repositorio.
- Latencia y throughput: no disponibles.
- Requisito práctico: el uso descrito en la model card remite a un servicio web externo de solo lectura sobre el libro público de TRON, no a ejecución local de un modelo.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (especificaciones de pre-escaneo TRON/AML en árabe) ni se aportan datos de rendimiento que permitan una comparación objetiva.

## Limitaciones y advertencias

- No es un modelo de lenguaje entrenado: no hay arquitectura, pesos ni pipeline declarados; no debe tratarse como un artefacto de inferencia.
- La model card remite a un dominio externo (`tronaddrcheck.com`) para ejecutar el escaneo; conviene verificar la identidad y la política de privacidad del servicio antes de usarlo.
- El análisis AML se describe como "orientativo" y de solo lectura; la propia model card indica que no constituye asesoramiento financiero ni legal.
- Riesgo de alucinación: no aplica en sentido estricto al no existir generación, pero la documentación no aporta fuentes verificables ni metodología de cálculo del grado de riesgo AML.
- Cobertura lingüística limitada al árabe; no hay documentación en castellano ni en inglés más allá de notas breves.
- Licencia MIT: permisiva para uso comercial, pero al no haber código ni pesos, su alcance práctico se limita al texto de la model card.
- Repositorio sin tracción (0 descargas, 0 likes) y con fecha de creación posterior a la fecha habitual de consulta; conviene tratar su contenido con cautela y contrastarlo con fuentes oficiales de TRON.
- No se documenta ningún mecanismo de validación de resultados ni de trazabilidad de las consultas realizadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/melissabaker917117/tron-aml-ar-addr-0657bc
- Servicio externo referenciado en la model card: https://tronaddrcheck.com/ar/?s=hf&c=addr
