# barbara-reyes-421278/tron-aml-de-revoke-6f6064

## Resumen

`barbara-reyes-421278/tron-aml-de-revoke-6f6064` es un repositorio de Hugging Face publicado por el usuario `barbara-reyes-421278` que no contiene un modelo de lenguaje entrenado, sino una especificación y documentación en alemán para una herramienta de análisis de solo lectura sobre la cadena de bloques TRON. La ficha describe una utilidad de diagnóstico de direcciones T (formato Base58 de 34 caracteres) orientada a tres tareas: comprobación de estado de activación y recursos (TRX, Energy, Bandwidth), cribado AML de USDT TRC-20 y revisión de *allowances* (autorizaciones de gasto) concedidas a contratos inteligentes.

El repositorio se etiqueta con `pipeline: no disponible` y no publica pesos, arquitectura ni artefactos de inferencia. Su contenido es una *model card* que actúa como página de aterrizaje hacia un servicio web externo (`tronaddrcheck.com`), con parámetros de escaneo, un procedimiento de pre-scan en tres pasos y una sección de preguntas frecuentes. La relevancia es limitada desde el punto de vista de IA: no hay modelo que evaluar, y la ficha debe interpretarse como documentación de una herramienta de seguridad blockchain, no como un modelo fundacional.

La licencia declarada es MIT, el idioma declarado es alemán (`de`) y el repositorio registra 0 descargas y 0 *likes* en el momento de la consulta. Cualquier evaluación técnica de capacidades de modelo es, por tanto, inaplicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de IA; es una especificación de herramienta de análisis blockchain) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Alemán (`de`) |
| Licencia | MIT |
| Formato de pesos | No disponible (sin pesos publicados) |

## Arquitectura y entrenamiento

No se ha publicado ninguna arquitectura de red neuronal, conjunto de datos de entrenamiento ni proceso de ajuste (RLHF, DPO o similar). El contenido del repositorio es una especificación funcional de una consulta de solo lectura contra el *ledger* público de TRON, con parámetros de escaneo definidos en una tabla: formato de dirección Base58 con prefijo T de 34 caracteres, recursos de red (Energy, Bandwidth, TRX), cribado AML con puntuación de riesgo y USDT contaminado, y autorizaciones TRC-20 activas de gasto (*allowances*).

La única "innovación" documentada es operativa: la herramienta no requiere claves privadas ni frases semilla, y realiza la consulta exclusivamente sobre datos públicos de la cadena. El procedimiento descrito se organiza en cuatro bloques de comprobación (ADDR, AML, TRC-20 y PRE-SCAN de multi-sig y permisos de cuenta) y en tres pasos de uso: introducir la dirección T, revisar recursos y señales AML, y decidir o revocar autorizaciones desde la propia cartera del usuario.

## Capacidades

- Verificación de formato de dirección TRON Base58 con prefijo T (34 caracteres) y estado de activación en cadena.
- Consulta de saldos de recursos de red: TRX, Energy y Bandwidth.
- Cribado AML de USDT TRC-20 con puntuación de riesgo basada en historial de direcciones, vínculos con direcciones sancionadas y flujos de pago sospechosos.
- Listado de autorizaciones de gasto (*allowances*) activas o ilimitadas concedidas a contratos inteligentes y direcciones externas.
- Revisión de permisos de propietario y permisos activos para detectar configuraciones multi-sig inesperadas o derechos de firma transferidos.
- Operación estrictamente de solo lectura: no solicita claves privadas, frases semilla de 12/24 palabras ni firmas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, *tool calling*, capacidades de agente ni modo *thinking*.

## Casos de uso

- Comprobación previa a operaciones P2P u OTC: antes de aceptar un pago en USDT TRC-20, el usuario introduce la dirección de la contraparte y revisa el riesgo AML para evitar recibir fondos vinculados a direcciones sancionadas que puedan provocar bloqueos en exchanges.
- Auditoría de autorizaciones ilimitadas: un titular de cartera lista las *allowances* TRC-20 concedidas a contratos inteligentes y revoca desde su propia wallet aquellas que ya no necesita, reduciendo la superficie de ataque ante contratos comprometidos.
- Verificación de estado de activación de cuentas: al enviar fondos a una dirección T nueva, se comprueba si la cuenta está activada en la cadena y si dispone de TRX, Energy o Bandwidth suficientes para cubrir las comisiones de transacción.
- Detección de configuraciones multi-sig anómalas: equipos que gestionan tesorerías en TRON revisan los permisos de propietario y activos para detectar derechos de firma transferidos o firmas compartidas no autorizadas.
- Integración en flujos de cumplimiento (KYC/AML) de plataformas cripto: el personal de cumplimiento puede usar el cribado de riesgo como primera capa de triaje antes de escalar casos a herramientas de análisis forense más completas.
- Educación y concienciación de usuarios: el procedimiento de tres pasos y las preguntas frecuentes sirven como material formativo para explicar por qué nunca deben introducirse frases semilla en herramientas de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni modelo que ejecutar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no aplica (vLLM, llama.cpp, Ollama, TGI no son relevantes). El servicio descrito se consume vía web en `tronaddrcheck.com`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en la misma categoría porque el repositorio no contiene un modelo de IA, sino documentación de una herramienta de análisis de blockchain. Como referencia funcional del dominio, existirían servicios de cribado AML on-chain (por ejemplo, proveedores comerciales de análisis de direcciones), pero no se dispone de datos en la información proporcionada para establecer una comparativa con cifras.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no puede integrarse en pipelines de inferencia.
- El repositorio actúa como página de aterrizaje hacia un dominio externo (`tronaddrcheck.com`); la calidad, disponibilidad y política de privacidad del servicio no se pueden verificar desde la información proporcionada.
- El cribado AML descrito es heurístico y basado en señales de riesgo; no constituye asesoramiento financiero ni garantiza la ausencia de fondos ilícitos.
- Riesgo de phishing y suplantación: herramientas de este tipo son un vector habitual para solicitar frases semilla o claves privadas; la propia ficha advierte de no introducirlas nunca.
- La documentación está únicamente en alemán, lo que limita su uso a audiencias germanoparlantes.
- La licencia MIT cubre el contenido del repositorio, pero no necesariamente el servicio web externo ni sus términos de uso.
- El repositorio presenta 0 descargas y 0 *likes*, sin historial de mantenimiento ni actualizaciones posteriores a la fecha de creación declarada (2026-12-17), lo que impide evaluar su vigencia.
- Las fechas declaradas en los metadatos (creación en 2026) no son verificables y deben tratarse con cautela.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/barbara-reyes-421278/tron-aml-de-revoke-6f6064
- Servicio externo referenciado en la model card: https://tronaddrcheck.com/de/?s=hf&c=revoke
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
