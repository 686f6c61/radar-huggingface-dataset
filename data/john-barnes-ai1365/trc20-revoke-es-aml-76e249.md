# john-barnes-ai1365/trc20-revoke-es-aml-76e249

## Resumen

`trc20-revoke-es-aml-76e249` es un repositorio publicado en Hugging Face por el usuario `john-barnes-ai1365` que **no contiene un modelo de lenguaje ni pesos entrenados**: la model card describe una especificación y una herramienta web de solo lectura para auditoría de direcciones TRON (TRC-20), con foco en detección de riesgo AML sobre USDT y revisión de aprobaciones (allowances) ilimitadas. El repositorio se etiqueta con `language: es`, licencia MIT y una colección de tags relacionados con TRON, TRC-20, USDT, verificación de direcciones y auditoría de contratos inteligentes.

La model card presenta una tabla de parámetros de escaneo (formato de dirección Base58 con prefijo T de 34 caracteres, recursos de red Energy/Bandwidth/TRX, puntuación de riesgo AML y permisos TRC-20 activos) y enlaza a un sitio externo, `trcrevokecheck.com`, donde se realizaría el pre-escaneo. No se declara arquitectura, número de parámetros, longitud de contexto, formato de pesos ni pipeline de inferencia.

Por su naturaleza, este repositorio debe interpretarse como una ficha descriptiva de una utilidad de análisis blockchain y no como un artefacto de IA desplegable. Cualquier evaluación como modelo debe hacerse con esa premisa: no hay artefacto de inferencia que cargar, y la información técnica disponible se limita a la descripción funcional de la herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio no contiene un modelo de IA; describe una herramienta de auditoría de direcciones TRON/TRC-20 |
| Parametros totales | No disponible (no hay pesos ni artefacto de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Español (`es`) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se publican pesos; la model card solo describe parámetros de escaneo) |

Datos adicionales declarados en la model card:

| Parametro | Valor |
|---|---|
| Formato de dirección analizada | Base58 con prefijo `T`, 34 caracteres |
| Recursos de red considerados | Energy, Bandwidth, TRX |
| Análisis AML | Puntuación de riesgo y detección de USDT contaminado |
| Permisos TRC-20 | Autorizaciones activas de gasto (allowances), incluidas ilimitadas |
| Modo de operación | Solo lectura sobre datos públicos de la red TRON |
| Fecha de creación del repositorio | 2026-12-17 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal, proceso de entrenamiento, dataset, número de tokens ni técnica de alineación (RLHF, DPO u otras). El repositorio no publica pesos en safetensors, GGUF ni ningún otro formato, y no declara pipeline de inferencia.

Lo que la model card sí documenta es la lógica funcional de la herramienta de auditoría, organizada en cuatro bloques:

- **ADDR**: validación del formato Base58 con prefijo `T`, estado de activación en cadena y saldos de TRX, Energy y Bandwidth.
- **AML**: evaluación de exposición histórica a entidades sancionadas, flujos ilícitos y fondos USDT marcados como de alto riesgo.
- **TRC-20**: enumeración de aprobaciones activas o ilimitadas concedidas a contratos inteligentes y direcciones autorizadas.
- **PRE-SCAN**: verificación de indicadores de propietario y permisos de cuenta para detectar configuraciones multifirma inesperadas.

El flujo descrito es: introducir una dirección pública `T` de 34 caracteres, revisar recursos y alertas AML, y decidir si se revocan permisos desde la propia billetera. La model card insiste en que la herramienta es de solo lectura y que nunca solicita frase semilla ni clave privada.

## Capacidades

- Validación de formato de dirección TRON Base58 con prefijo `T` (34 caracteres).
- Comprobación del estado de activación de la cuenta en la red TRON.
- Consulta de saldos y recursos: TRX, Energy y Bandwidth.
- Puntuación de riesgo AML sobre USDT TRC-20 y detección de fondos marcados como contaminados.
- Enumeración de allowances TRC-20 activas, incluidas aprobaciones ilimitadas.
- Detección de indicadores de cuenta multifirma y permisos de propietario.
- Salida orientada a decisión operativa: operar o revocar permisos.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente, al no existir un modelo de IA subyacente.

## Casos de uso

- **Pre-verificación de contrapartes en P2P u OTC**: antes de aceptar un pago en USDT TRC-20, se consulta la dirección del pagador para comprobar si presenta alertas AML o exposición a entidades sancionadas, reduciendo el riesgo de bloqueos posteriores en exchanges.
- **Auditoría de allowances antes de operar con dApps**: el usuario enumera las aprobaciones TRC-20 vigentes y detecta permisos ilimitados concedidos a contratos inteligentes, lo que permite revocarlos desde su billetera antes de seguir interactuando.
- **Revisión de cuentas propias tras un incidente**: si se sospecha compromiso de una dirección, la comprobación de indicadores multifirma y permisos de propietario ayuda a identificar configuraciones inesperadas en la cuenta.
- **Verificación de direcciones de tesorería**: equipos que reciben USDT en una dirección operativa pueden validar periódicamente el estado de activación, recursos y alertas AML de esa dirección como control previo a la recepción de fondos.
- **Onboarding de wallets en entornos con requisitos de cumplimiento**: una organización puede incorporar la comprobación de riesgo AML como paso documentado en su procedimiento de alta de direcciones de contraparte.
- **Diagnóstico de recursos de red**: la consulta de Energy, Bandwidth y TRX permite estimar si una dirección tiene recursos suficientes para ejecutar transacciones antes de iniciar una operación.
- **Formación y concienciación de usuarios**: el flujo de tres pasos descrito en la model card (pegar dirección, revisar alertas, decidir o revocar) sirve como guion didáctico para explicar riesgos de aprobaciones ilimitadas y de contrapartes con alertas AML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de precisión, cobertura, latencia ni evaluaciones de detección de riesgo AML.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni artefacto de modelo que cargar.
- GPU recomendadas: no disponible; la herramienta descrita opera como consulta de datos públicos de la red TRON, no como inferencia local.
- Ejecución en GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; no existe un checkpoint compatible con estos servidores.
- Latencia y throughput: no disponibles.

El acceso descrito en la model card se realiza a través del sitio externo `trcrevokecheck.com`, que actúa como interfaz de la comprobación de solo lectura.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría, dado que este repositorio no publica un modelo de IA sino la descripción de una utilidad de auditoría blockchain.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código de inferencia; no puede utilizarse como modelo de lenguaje.
- La model card enlaza a un dominio externo (`trcrevokecheck.com`) para realizar el escaneo; conviene verificar la identidad y la política de privacidad de ese servicio antes de introducir direcciones.
- La herramienta es de solo lectura según la model card, pero cualquier servicio externo que reciba direcciones públicas debe evaluarse por separado en términos de registro de consultas y trazabilidad.
- La puntuación de riesgo AML se describe de forma cualitativa; no se documentan metodología, fuentes de listas de sanciones, umbrales ni tasa de falsos positivos.
- No se especifica cobertura temporal del análisis histórico ni frecuencia de actualización de las listas de riesgo.
- La model card declara explícitamente que la herramienta no constituye asesoramiento financiero.
- Licencia MIT: permisiva para uso comercial, sin garantías; al no haber artefacto de modelo, la licencia aplica al contenido del repositorio.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-17, sin historial de mantenimiento ni versiones previas.
- No se documenta soporte para redes distintas de TRON ni para otros estándares de token.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/john-barnes-ai1365/trc20-revoke-es-aml-76e249
- Sitio externo enlazado en la model card: https://trcrevokecheck.com/es/?s=hf&c=aml
