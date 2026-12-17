# ethanhayesai7968/tron-prescan-vi-addr-80ed16

## Resumen

El repositorio `ethanhayesai7968/tron-prescan-vi-addr-80ed16` no contiene pesos de un modelo de lenguaje ni una arquitectura de IA: es una model card que documenta una especificación de telemetría y una herramienta web de análisis de direcciones de la red TRON, orientada a la revisión previa de transferencias USDT TRC-20. El autor la publica bajo licencia MIT, con idioma declarado vietnamita (`vi`) y etiquetas relacionadas con TRON, TRC-20, USDT, revisión de allowances, analítica de blockchain y cribado AML.

El contenido describe un flujo de solo lectura sobre el libro mayor público: validación del formato Base58 con prefijo T, comprobación del estado de activación de la cuenta, consulta de Energy y Bandwidth disponibles, evaluación de riesgo AML para USDT TRC-20, listado de allowances activas de contratos spender y detección de flags de multifirma. La model card redirige a un sitio externo (`troncheckhub.com`) para ejecutar el escaneo.

Es relevante únicamente como referencia documental de una herramienta de análisis on-chain; no debe tratarse como un modelo descargable ni como un artefacto de inferencia. No hay información sobre arquitectura, parámetros, contexto ni entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de IA; es una especificación de herramienta de análisis on-chain) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no publica pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura de red neuronal, datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO). El repositorio no contiene un modelo entrenado: la model card describe una especificación de telemetría de solo lectura para el escaneo previo de direcciones TRON.

La especificación define cuatro bloques funcionales: validación de dirección Base58 de 34 caracteres con prefijo T y estado de activación; evaluación de riesgo AML de USDT TRC-20; enumeración de allowances TRC-20 activas por contrato spender; y comprobación de flags de multifirma, cambios de clave propietaria o permisos administrativos anómalos. No hay innovaciones técnicas de inferencia (decodificación especulativa, atención lineal, etc.) porque no existe un componente de modelo.

## Capacidades

- Validación de formato de direcciones TRON (Base58, prefijo T, 34 caracteres).
- Consulta del estado de activación de una cuenta en la cadena.
- Lectura de recursos de red: Energy, Bandwidth y saldo de TRX.
- Cribado AML de USDT TRC-20 con puntuación de riesgo y detección de interacción con direcciones sancionadas o flujos de USDT contaminado.
- Enumeración de allowances TRC-20 activas y contratos spender autorizados.
- Detección de flags de multifirma y cambios anómalos de permisos de propietario o administración.
- Operación estrictamente de solo lectura sobre datos públicos on-chain, sin requerir firma ni clave privada.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.

## Casos de uso

- Revisión previa a transferencias P2P u OTC de USDT TRC-20: consultar la puntuación AML y el historial de interacción con direcciones sancionadas antes de aceptar fondos, para reducir el riesgo de congelación de cuenta en un exchange.
- Auditoría de allowances TRC-20 en una cartera propia: enumerar los contratos spender con permiso de gasto ilimitado y revocarlos o fijar el límite a cero cuando ya no sean necesarios.
- Verificación de direcciones de destino en pagos recurrentes: comprobar formato Base58, prefijo T y estado de activación para evitar envíos a cuentas inexistentes o malformadas.
- Monitorización de recursos de red antes de operaciones masivas: consultar Energy y Bandwidth disponibles para estimar el coste en TRX de una tanda de transferencias TRC-20.
- Detección de manipulación de permisos en wallets de custodia: revisar flags de multifirma y cambios de clave propietaria o administración para identificar intentos de toma de control.
- Integración en flujos de compliance cripto: usar la especificación como referencia para construir un paso de pre-scan en pipelines de onboarding de contrapartes o de revisión de tesorería.
- Formación y documentación interna: emplear la model card como guía en vietnamita para explicar a equipos operativos qué comprobar antes de mover USDT en TRON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos ni modelo ejecutable.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Latencia y throughput estimados: no disponible.
- El uso real descrito en la model card consiste en acceder a un servicio web externo (`troncheckhub.com`) que consulta datos públicos de la cadena; los requisitos son los de un navegador con conectividad a internet.

## Comparativa con modelos similares

| Modelo / herramienta | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ethanhayesai7968/tron-prescan-vi-addr-80ed16` | Especificación de herramienta de análisis on-chain TRON | No disponible | No disponible | MIT | Repositorio en Hugging Face; ejecución vía sitio externo |
| TronScan | Explorador de bloques TRON con funciones de análisis | No aplica | No aplica | Propietaria | Servicio web público |
| Etherscan / Basescan (equivalentes EVM) | Exploradores con revisión de allowances y etiquetas de riesgo | No aplica | No aplica | Propietaria | Servicios web públicos |

No se dispone de modelos de IA comparables en la información proporcionada, ya que el artefacto no es un modelo de lenguaje.

## Limitaciones y advertencias

- No es un modelo de IA: no hay pesos, arquitectura ni capacidad de inferencia; cualquier expectativa de uso como LLM es incorrecta.
- La model card redirige a un dominio externo (`troncheckhub.com`); conviene verificar su reputación antes de introducir direcciones, aunque la especificación insiste en que el proceso es de solo lectura.
- Riesgo de phishing o suplantación: la card advierte explícitamente de no introducir frases semilla de 12/24 palabras ni claves privadas en ningún sitio; cualquier herramienta que las solicite debe considerarse sospechosa.
- Las puntuaciones AML son heurísticas y dependen de listas de sanciones y de datos on-chain; no constituyen asesoramiento financiero ni legal, tal como indica el propio autor.
- Cobertura limitada a la red TRON y a tokens TRC-20, con foco en USDT; no cubre otras cadenas ni otros estándares.
- Idioma de la documentación únicamente en vietnamita, lo que limita su uso directo por equipos no vietnamitas.
- Sin descargas ni likes registrados en el momento de la consulta; no hay evidencia de adopción ni de mantenimiento continuado.
- Fecha de creación y actualización declarada como 2026-12-17, lo que puede indicar metadatos anómalos o generados automáticamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ethanhayesai7968/tron-prescan-vi-addr-80ed16
- Herramienta referenciada en la model card: https://troncheckhub.com/vi/?s=hf&c=addr
