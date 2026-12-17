# joshuaforddev2941/tron-prescan-ru-aml-541488

## Resumen

La ficha corresponde a `joshuaforddev2941/tron-prescan-ru-aml-541488`, un repositorio publicado en Hugging Face cuyo contenido no es un modelo de inteligencia artificial, sino una especificación y documentación en ruso de una herramienta de pre-escaneo de direcciones TRON orientada a la evaluación de riesgo AML de USDT TRC-20 y a la revisión de aprobaciones (allowances) de contratos TRC-20. El autor es el usuario `joshuaforddev2941` y la licencia declarada es MIT.

El repositorio describe una consola de solo lectura que analiza datos públicos de la cadena TRON: validación de direcciones Base58 con prefijo T, estado de activación de la cuenta, saldos de TRX y recursos Energy/Bandwidth, historial de transferencias con señales de riesgo AML (direcciones sancionadas, mezcladores, exploits y clústeres OTC de alto riesgo), permisos `transferFrom` activos y configuración de multifirma. La documentación redirige a un sitio externo (`troncheckhub.com`) para ejecutar las comprobaciones.

No se proporciona información sobre arquitectura de red neuronal, parámetros, contexto, cuantización ni pesos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no describe un modelo de IA; es documentación de una herramienta de análisis de blockchain) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No disponible. El repositorio no contiene información sobre arquitectura de modelo, datos de entrenamiento, proceso de ajuste (RLHF, DPO u otros) ni innovaciones técnicas de inferencia. El contenido publicado consiste en una model card en ruso que documenta parámetros de escaneo de direcciones TRON y flujos de pre-escaneo previos a transacciones.

La model card enumera cuatro bloques funcionales de la herramienta descrita: validación de dirección y activación (ADDR), evaluación de riesgo AML de USDT TRC-20 (AML), revisión de permisos de contratos TRC-20 (TRC-20) y comprobación de multifirma y permisos de cuenta (PRE-SCAN). También indica que la herramienta opera únicamente con datos públicos de la cadena y que no solicita frases semilla ni claves privadas.

## Capacidades

- Validación de direcciones TRON en formato Base58 con prefijo T y longitud de 34 caracteres, incluyendo verificación de suma de control.
- Comprobación del estado de activación de la cuenta y del balance de TRX.
- Consulta de recursos de red disponibles: Energy y Bandwidth.
- Evaluación de riesgo AML de USDT TRC-20 a partir del historial de transferencias, con señales de direcciones sancionadas, mezcladores, exploits y clústeres OTC de alto riesgo.
- Listado de permisos activos de contratos TRC-20 con derecho `transferFrom`, destacando aprobaciones ilimitadas.
- Revisión de pesos de claves `owner` y `active` y detección de configuraciones de multifirma o cambios en permisos de acceso.
- Operación en modo de solo lectura sobre datos públicos de la cadena TRON.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo más allá del ruso.

## Casos de uso

- Verificación previa de contrapartes en operaciones P2P y OTC: antes de aceptar un pago en USDT TRC-20, el usuario consulta el perfil AML de la dirección remitente para detectar vínculos con direcciones sancionadas, mezcladores o exploits y evitar fondos que puedan provocar el bloqueo del depósito en un exchange.
- Auditoría de aprobaciones TRC-20 en carteras propias: la herramienta enumera los contratos con permiso `transferFrom` sobre USDT y otros tokens TRC-20, señalando límites ilimitados para que el usuario revoque los que ya no necesita.
- Comprobación de recursos de red antes de enviar transacciones: la consulta de Energy, Bandwidth y balance de TRX permite estimar si la operación se cubrirá con recursos disponibles o si será necesario quemar TRX adicional.
- Detección de manipulación de permisos de cuenta: la revisión de pesos `owner` y `active` y del indicador de multifirma ayuda a identificar configuraciones de acceso alteradas por terceros.
- Validación de direcciones en flujos de pago automatizados: la verificación de suma de control Base58 y de activación de cuenta puede integrarse como paso previo en pasarelas de pago que aceptan TRON para reducir errores de destinatario.
- Formación y concienciación de usuarios: la documentación en ruso sirve como material de referencia sobre riesgos de aprobaciones ilimitadas y sobre el impacto de recibir USDT vinculado a actividades ilícitas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no publica pesos de un modelo de IA.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no disponible; la model card apunta a un servicio web externo (`troncheckhub.com`) para ejecutar las comprobaciones descritas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no describe un modelo de IA y no se identifican en la información proporcionada alternativas comparables de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no debe tratarse como un checkpoint utilizable con bibliotecas de inferencia.
- La model card incluye enlaces a un dominio externo (`troncheckhub.com`) y recomienda su uso para realizar las comprobaciones; conviene verificar la legitimidad y las políticas de privacidad de ese servicio antes de utilizarlo.
- La documentación advierte de que nunca deben introducirse frases semilla de 12/24 palabras ni claves privadas; cualquier flujo que las solicite debe considerarse sospechoso.
- El contenido está redactado únicamente en ruso, lo que limita su uso directo por parte de lectores no rusohablantes.
- La licencia MIT permite uso comercial y modificación, pero no se especifica ningún tipo de garantía sobre la exactitud de las evaluaciones AML descritas.
- Los resultados de evaluación de riesgo AML y de detección de aprobaciones dependen de datos públicos de la cadena y de la lógica del servicio externo; no se documentan metodología, cobertura ni tasas de falsos positivos.
- El repositorio registra 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/joshuaforddev2941/tron-prescan-ru-aml-541488
- Servicio externo enlazado en la model card: https://troncheckhub.com/ru/?s=hf&c=aml
