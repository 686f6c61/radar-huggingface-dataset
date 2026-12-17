# donna-thompson-238442/tron-prescan-th-addr-37a699

## Resumen

`donna-thompson-238442/tron-prescan-th-addr-37a699` es un repositorio publicado en Hugging Face que, pese a estar etiquetado como modelo, no contiene un modelo de lenguaje ni pesos entrenados: su model card describe una especificación de herramienta de análisis de direcciones TRON de solo lectura, orientada a la verificación previa de transacciones (formato de dirección Base58, estado de activación de cuenta, recursos Energy/Bandwidth, puntuación AML de USDT TRC-20 y permisos de gasto de tokens TRC-20).

El contenido está redactado en tailandés (idioma declarado: `th`) y se presenta como un "TRON Unified Pre-Scan Hub" con enlaces externos a un sitio web de terceros (`troncheckhub.com`). No se proporciona información sobre arquitectura, parámetros, contexto, dataset de entrenamiento ni benchmarks, porque no existe un artefacto de modelo subyacente en la información disponible.

Es relevante únicamente como ejemplo de repositorio de Hugging Face con metadatos de modelo pero contenido de tipo documentación/herramienta, y como advertencia sobre repositorios de confianza nula (0 descargas, 0 likes, autor sin historial verificable) que enlazan a dominios externos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe arquitectura de modelo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | tailandés (`th`) según metadatos |
| Licencia | MIT |
| Formato de pesos | no disponible (no se declaran pesos ni ficheros de modelo) |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura, datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO u otras). La model card no menciona ningún transformer, MoE, SSM ni arquitectura híbrida; su contenido es una descripción funcional de una herramienta de consulta de blockchain TRON.

El único contenido técnico de la tarjeta son parámetros de escaneo de direcciones: formato Base58 de 34 caracteres que empieza por `T`, consulta de recursos de red (Energy, Bandwidth, TRX), cribado AML de USDT TRC-20 y listado de permisos de gasto (spender approvals) activos. No hay evidencia de innovaciones técnicas de modelado (decodificación especulativa, atención lineal, etc.).

## Capacidades

- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- La model card describe funcionalidades de una herramienta de solo lectura sobre la red TRON: validación de formato de dirección Base58 con prefijo `T`, comprobación de activación de cuenta, consulta de Energy/Bandwidth/TRX, estimación de riesgo AML para USDT TRC-20, listado de aprobaciones de spender TRC-20 y detección de configuraciones multi-sig o cambios de propietario.
- No se declara ningún modo especial (thinking mode, audio, visión) ni capacidad multilingüe más allá del tailandés indicado en metadatos.

## Casos de uso

- Verificación previa de direcciones TRON antes de una transferencia: la especificación descrita permitiría comprobar que una dirección cumple el formato Base58 de 34 caracteres con prefijo `T` y que la cuenta está activada en cadena, reduciendo errores de envío a direcciones inexistentes o mal formadas.
- Cribado AML en operaciones P2P u OTC con USDT TRC-20: la tarjeta propone evaluar la puntuación de riesgo del origen de fondos y el historial de vínculos con direcciones sancionadas antes de aceptar un depósito, para evitar bloqueos en plataformas de intercambio.
- Revisión y revocación de aprobaciones TRC-20: listar los contratos inteligentes y spenders con permiso activo para transferir USDT u otros tokens TRC-20 sin firma adicional, y revocar los que ya no sean necesarios.
- Auditoría de configuración multi-sig y permisos de propietario: detectar cambios inusuales en los umbrales de firma o en la propiedad de la cuenta que puedan indicar trampas de control de billetera.
- Estimación de costes de transacción: consultar Energy y Bandwidth disponibles para calcular el gasto en TRX de una transferencia TRC-20 antes de ejecutarla.
- Integración en flujos de cumplimiento interno: usar la especificación como referencia para construir un panel de pre-scan de solo lectura sobre datos públicos de la cadena, sin manejo de claves privadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos ni código de inferencia, por lo que no hay requisitos de VRAM ni de GPU.
- No se declara soporte para vLLM, llama.cpp, Ollama, TGI ni ningún runtime de inferencia.
- No se dispone de datos de latencia ni throughput.
- La única dependencia operativa descrita es el acceso a datos públicos de la red TRON y, según la tarjeta, un servicio web externo enlazado.

## Comparativa con modelos similares

No disponible. No hay modelos comparables en la información proporcionada, ya que el repositorio no describe un modelo de lenguaje ni un artefacto entrenado con el que establecer comparación por parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: los metadatos de Hugging Face (tags de modelo, idioma, licencia) no se corresponden con artefactos de pesos ni con una arquitectura descrita.
- Confianza nula: 0 descargas, 0 likes, autor sin historial verificable y fecha de creación futura en los metadatos (2026-12-17), lo que sugiere un repositorio automatizado o de baja fiabilidad.
- La model card incluye enlaces externos a un dominio de terceros (`troncheckhub.com`) con parámetros de seguimiento (`?s=hf&c=addr`); no debe asumirse que el servicio enlazado sea seguro ni que esté afiliado a Hugging Face.
- La propia tarjeta advierte de que la herramienta es de solo lectura y de que no se deben introducir frases mnemónicas de 12/24 palabras ni claves privadas; cualquier servicio que las solicite debe considerarse fraudulento.
- No es asesoramiento financiero ni legal, según la propia model card.
- La licencia MIT se declara en los metadatos, pero al no existir código ni pesos en la información disponible, su alcance práctico es indeterminado.
- El contenido está únicamente en tailandés; no hay documentación en castellano ni en inglés más allá de la nota de telemetría.
- Riesgo de alucinación no aplicable (no hay modelo generativo), pero sí riesgo de que un lector interprete el repositorio como un modelo utilizable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/donna-thompson-238442/tron-prescan-th-addr-37a699
- Sitio externo enlazado en la model card (no verificado): https://troncheckhub.com/th/?s=hf&c=addr
