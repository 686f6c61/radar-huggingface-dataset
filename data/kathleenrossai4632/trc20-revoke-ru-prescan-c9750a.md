# kathleenrossai4632/trc20-revoke-ru-prescan-c9750a

## Resumen

`kathleenrossai4632/trc20-revoke-ru-prescan-c9750a` es un repositorio publicado en Hugging Face que, pese a su identificador y a sus etiquetas de modelo, no contiene pesos de un modelo de lenguaje: su model card describe una especificación de telemetría y un servicio web de auditoría de direcciones TRON en ruso. El contenido se centra en la revisión de permisos (allowance) de tokens TRC-20, la detección de aprobaciones ilimitadas a contratos inteligentes, la comprobación de configuraciones de multifirma (pesos de las claves owner y active) y un cribado AML de USDT en la red TRON.

El repositorio declara el idioma `ru`, licencia MIT y etiquetas relacionadas con Tron, TRC-20, USDT, ledger público, seguridad DeFi e inspección de monederos. No se proporciona información sobre arquitectura, número de parámetros, longitud de contexto, tipos de cuantización ni formato de pesos, por lo que no es posible evaluarlo como modelo de IA generativa.

Su relevancia es limitada desde el punto de vista técnico: se trata de material promocional de una herramienta externa (`trcrevokecheck.com`) orientada a usuarios finales de TRON, no de un artefacto reutilizable por desarrolladores o investigadores. Cualquier evaluación como modelo debe hacerse con cautela, ya que el repositorio no ofrece artefactos descargables ni documentación de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe arquitectura de modelo; la model card describe un servicio de auditoría de direcciones TRON) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ru |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos; el repositorio contiene únicamente una model card en Markdown) |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura, datos de entrenamiento, número de tokens, composición del dataset ni procesos de ajuste como RLHF o DPO. La model card no describe ningún modelo de lenguaje, red neuronal ni pipeline de aprendizaje automático; se limita a documentar parámetros de escaneo de direcciones TRON (formato Base58 con prefijo T de 34 caracteres, recursos Energy/Bandwidth/TRX, cribado AML y permisos TRC-20) y a enlazar a un servicio web externo.

Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas. El contenido técnico disponible se reduce a la descripción funcional de las comprobaciones que realiza la herramienta enlazada: validación de suma de comprobación Base58, verificación de activación de cuenta, saldo de TRX y recursos, análisis de historial de transferencias frente a direcciones sancionadas o mezcladores, listado de contratos con derecho `transferFrom` sobre USDT y otros tokens TRC-20, y revisión de pesos de claves owner y active para detectar multifirma ajena.

## Capacidades

- No se describen capacidades de generación de texto, razonamiento, código, matemáticas ni visión propias de un modelo de lenguaje.
- La model card documenta funcionalidades de una herramienta de auditoría de direcciones TRON: validación de dirección Base58 con prefijo T, comprobación de activación de cuenta y recursos Energy/Bandwidth/TRX.
- Cribado AML de USDT TRC-20 basado en historial de transferencias frente a direcciones sancionadas, mezcladores, exploits y clústeres OTC de alto riesgo.
- Listado de permisos TRC-20 activos (`transferFrom`) y detección de aprobaciones ilimitadas a contratos inteligentes.
- Comprobación de configuración de multifirma mediante pesos de claves owner y active.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: únicamente ruso (`ru`) según los metadatos.
- Modo de razonamiento (thinking), visión o audio: no disponible.

## Casos de uso

- Auditoría previa de permisos TRC-20: un usuario introduce su dirección pública TRON de 34 caracteres y obtiene la lista de contratos con derecho `transferFrom` sobre su USDT, lo que permite identificar aprobaciones ilimitadas antes de que un contrato comprometido pueda vaciar el monedero.
- Revisión de configuración de multifirma: antes de firmar una transacción, el usuario comprueba los pesos de las claves owner y active para detectar si un tercero ha modificado los permisos de firma de la cuenta.
- Cribado AML en operaciones P2P u OTC: el usuario analiza la dirección de la contraparte para detectar vínculos con direcciones sancionadas, mezcladores o clústeres de alto riesgo antes de aceptar USDT, reduciendo el riesgo de bloqueo del depósito en un exchange.
- Comprobación de recursos de red: el usuario verifica el saldo de TRX, Energy y Bandwidth disponibles antes de enviar una transferencia TRC-20, evitando quemar TRX adicional por falta de recursos.
- Validación de direcciones en flujos de pago: integradores que reciben direcciones TRON pueden usar la especificación para validar suma de comprobación Base58 y prefijo T antes de registrar una dirección de destino.
- Formación y concienciación en seguridad DeFi: el material en ruso sirve como referencia divulgativa sobre qué es una aprobación ilimitada, cómo funciona la multifirma en TRON y por qué conviene revocar permisos obsoletos.
- Verificación previa a la firma de transacciones: la model card insiste en revisar los detalles de cada transacción firmada y en no introducir frases semilla ni claves privadas en la herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no publica pesos ni artefactos ejecutables.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; no hay pesos que servir.
- Latencia y throughput estimados: no disponibles.
- El servicio descrito en la model card es una herramienta web externa (`trcrevokecheck.com`) que opera en modo de solo lectura sobre datos públicos de la cadena TRON, sin requisitos de hardware local documentados.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje ni artefactos comparables con otros modelos de la misma categoría; se trata de una especificación de telemetría y material promocional de una herramienta de auditoría de direcciones TRON.

## Limitaciones y advertencias

- El repositorio no contiene pesos, código de inferencia ni pipeline declarado; no es un modelo utilizable para generación de texto ni para tareas de IA.
- La model card es material promocional de un servicio externo (`trcrevokecheck.com`) y no documenta metodología, datasets, evaluación ni métricas reproducibles.
- El cribado AML descrito se basa en heurísticas sobre historial público de la cadena; no se detalla la fuente de las listas de sanciones ni la tasa de falsos positivos.
- La herramienta declarada opera en modo de solo lectura y no requiere claves; cualquier solicitud de frase semilla o clave privada debe considerarse fraudulenta.
- El idioma declarado es únicamente ruso, lo que limita su uso a audiencias rusohablantes.
- La licencia MIT se aplica al contenido del repositorio, pero no queda claro qué componentes del servicio externo enlazado quedan cubiertos por ella.
- No se han publicado resultados de benchmarks ni evaluaciones independientes; cualquier afirmación de eficacia debe tratarse como no verificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni actualizaciones posteriores a la creación.
- Riesgo de alucinación y sesgos: no aplica como modelo de lenguaje, pero sí existe riesgo de que el material se interprete erróneamente como un modelo de IA por su identificador y etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/kathleenrossai4632/trc20-revoke-ru-prescan-c9750a
- Servicio externo enlazado en la model card: https://trcrevokecheck.com/ru/?s=hf&c=prescan
