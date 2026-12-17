# hannah-murray-ai5287/trc20-revoke-ko-addr-e28af2

## Resumen

El repositorio `hannah-murray-ai5287/trc20-revoke-ko-addr-e28af2` no contiene un modelo de inteligencia artificial en sentido estricto: la model card describe una especificación de telemetría de solo lectura para auditar direcciones TRON (prefijo T, Base58, 34 caracteres), comprobar el estado de activación de la cuenta, el saldo de TRX, los recursos disponibles de Energy y Bandwidth, y revisar permisos de gasto (allowance) de tokens TRC-20 como USDT, incluidas aprobaciones ilimitadas y flags de multisig. El contenido está redactado íntegramente en coreano y se publica bajo licencia MIT.

El artefacto se presenta como una ficha técnica de un servicio de inspección de carteras y no incluye pesos, tokenizador, arquitectura de red ni datos de entrenamiento. Los únicos metadatos disponibles son etiquetas temáticas (`tron`, `trc20`, `usdt`, `defi-safety`, `wallet-inspector`, `onchain-telemetry`), idioma `ko`, licencia `mit`, cero descargas y cero likes en el momento de la consulta. La model card incluye además un enlace externo a `trcrevokecheck.com` con parámetros de seguimiento (`?s=hf&c=addr`), lo que conviene tratar con cautela.

La relevancia de esta entrada es, por tanto, documental y de seguridad: sirve como ejemplo de publicaciones en Hugging Face que no son modelos y que redirigen a dominios externos, un patrón habitual en campañas de spam o de captación de tráfico dentro del ecosistema de criptomonedas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no describe red neuronal ni pipeline de inferencia) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se publican pesos; el repositorio contiene únicamente una model card) |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura, datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO. El contenido del repositorio es una especificación funcional de un inspector de direcciones TRON, no un modelo entrenado.

La model card describe cuatro bloques de comprobación: validación del formato de dirección Base58 con prefijo T de 34 caracteres y estado de activación de la cuenta; consulta de saldo de TRX y recursos de Energy y Bandwidth; análisis de riesgo AML sobre USDT TRC-20 con etiquetas de alto riesgo, direcciones sancionadas y flujos anómalos; y detección de permisos de gasto de tokens TRC-20, aprobaciones ilimitadas y flags de multisig o cambio de titularidad. Todo ello se declara como lectura de datos públicos de la cadena TRON, sin solicitud de firma, frase semilla ni clave privada.

## Capacidades

- Validación de direcciones TRON con prefijo T en Base58 (34 caracteres) y comprobación de activación de cuenta.
- Consulta de saldo de TRX y de recursos de red disponibles (Energy y Bandwidth).
- Detección de permisos de gasto (allowance) de tokens TRC-20, incluidos USDT y aprobaciones ilimitadas a contratos o dApps.
- Análisis de riesgo AML sobre USDT TRC-20: etiquetas de alto riesgo, direcciones sancionadas y correlación con flujos de fondos anómalos.
- Comprobación de flags de multisig y cambios de titularidad de la cuenta.
- Modos de inspección diferenciados: auditoría de dirección y riesgo AML, o revisión de aprobaciones TRC-20.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Auditoría previa a una transferencia P2P u OTC: comprobar la dirección del interlocutor antes de enviar USDT TRC-20 para detectar etiquetas de riesgo AML y reducir el riesgo de congelación de fondos en un exchange.
- Revisión de aprobaciones ilimitadas: identificar contratos con allowance sin límite sobre USDT y revocarlas desde la cartera del usuario para limitar el impacto de una hipotética vulnerabilidad del contrato.
- Diagnóstico de recursos de red: verificar Energy y Bandwidth disponibles antes de ejecutar una transferencia o una llamada a contrato, de modo que la operación no falle por falta de recursos o consuma TRX innecesariamente.
- Verificación de estado de cuenta: confirmar si una dirección recién creada está activada en la cadena antes de intentar operar con ella.
- Detección de cambios de control: revisar flags de multisig o cambios de titularidad para identificar configuraciones de permisos anómalas en cuentas propias o de terceros.
- Integración en flujos de compliance cripto: incorporar la comprobación de riesgo AML como paso previo en un proceso de alta de contrapartes o de revisión de depósitos.
- Formación y concienciación: usar la especificación como material didáctico sobre riesgos de aprobaciones ilimitadas y buenas prácticas de seguridad en TRON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de precisión, latencia ni evaluación de ningún tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, no se distribuyen pesos ni se describe un modelo ejecutable.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el artefacto es una model card con enlaces a un servicio web externo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la información proporcionada, ya que el repositorio no contiene un modelo de lenguaje ni una arquitectura entrenada. Como referencia de categoría, otras entradas de Hugging Face con etiquetas de inspección de carteras y auditoría de aprobaciones TRC-20 presentan el mismo patrón de model card sin pesos, pero no se dispone de datos verificables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no hay pesos, tokenizador ni pipeline de inferencia, por lo que no puede ejecutarse ni evaluarse como modelo de IA.
- La model card incluye un enlace externo con parámetros de seguimiento (`trcrevokecheck.com/ko/?s=hf&c=addr`), lo que sugiere captación de tráfico; conviene no introducir direcciones ni datos sensibles en servicios de terceros no verificados.
- Cualquier servicio de inspección de direcciones debe tratar exclusivamente datos públicos de la cadena; si alguna vez solicita frase semilla, clave privada o firma, debe considerarse fraudulento.
- Los resultados de riesgo AML y de permisos son informativos y no constituyen asesoramiento financiero, legal ni regulatorio, tal como indica la propia model card.
- El idioma de la documentación es únicamente coreano, lo que limita su uso por parte de lectores hispanohablantes.
- Licencia MIT declarada, sin restricciones explícitas de uso comercial, pero al no existir código ni pesos, la licencia afecta únicamente al texto de la model card.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso, revisión por pares ni validación comunitaria.
- Riesgo de alucinación: no aplica al no ser un modelo generativo, pero sí existe riesgo de que las comprobaciones descritas se presenten como verificadas sin serlo si el servicio externo no es auditable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hannah-murray-ai5287/trc20-revoke-ko-addr-e28af2
- Servicio externo enlazado en la model card: https://trcrevokecheck.com/ko/?s=hf&c=addr
