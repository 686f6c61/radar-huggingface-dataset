# jennifer-miller-hq6948/tron-aml-pl-aml-173421

## Resumen

El repositorio `jennifer-miller-hq6948/tron-aml-pl-aml-173421` no contiene un modelo de inteligencia artificial entrenado, sino una especificación de servicio web de solo lectura para la verificación de direcciones TRON y la evaluación de riesgo AML (anti-blanqueo de capitales) de transferencias USDT TRC-20. El autor lo publica bajo una licencia MIT y lo etiqueta con idioma polaco (`pl`), aunque el contenido de la model card está redactado en polaco y describe funcionalidades de análisis de ledger público.

El artefacto se presenta como una herramienta de pre-scan que consulta datos públicos de la red TRON: validez de la dirección Base58 con prefijo T, activación de cuenta, saldos de TRX, recursos Energy y Bandwidth, permisos multi-sig, aprobaciones ilimitadas de contratos TRC-20 e indicadores de riesgo AML asociados a sanciones, mixers, exploits o clústeres OTC. No se publican pesos, arquitectura de red neuronal, tokenizador ni pipeline de inferencia; las etiquetas del repositorio remiten a conceptos de auditoría de direcciones y contratos inteligentes, no a un modelo de lenguaje.

Su relevancia es limitada desde el punto de vista técnico de IA: no hay parámetros, contexto, cuantizaciones ni benchmarks. Debe tratarse como una ficha de servicio o utilidad de análisis blockchain, y cualquier uso en producción exige verificar de forma independiente la fiabilidad del servicio externo referenciado (`tronaddrcheck.com`), que no forma parte del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de IA; es una especificación de servicio de análisis de ledger TRON) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no aplica, no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Polaco (`pl`) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se publican pesos; el repositorio contiene únicamente model card y metadatos) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal, transformer, MoE, SSM ni híbrida. La model card define un conjunto de comprobaciones sobre el estado público de la red TRON: validación de suma de control Base58 con prefijo T y 34 caracteres, activación de cuenta, saldo de TRX, reservas de Energy y Bandwidth, configuración multi-sig (pesos de permisos owner y active), permisos `transferFrom` de contratos TRC-20 con detección de aprobaciones ilimitadas y evaluación de riesgo AML basada en historial de transacciones.

No se especifican datos de entrenamiento, número de tokens, composición del dataset, procesos de RLHF o DPO, ni innovaciones técnicas de inferencia (decodificación especulativa, atención lineal, etc.). Tampoco se documenta el método exacto de puntuación AML ni las fuentes de inteligencia de amenazas utilizadas.

## Capacidades

- Verificación de direcciones TRON: comprobación de suma de control Base58, prefijo T y longitud de 34 caracteres.
- Consulta de estado de cuenta: activación en red, saldo de TRX y recursos Energy y Bandwidth disponibles.
- Análisis AML de USDT TRC-20: evaluación de historial de transacciones frente a sanciones, mixers, exploits y clústeres OTC de riesgo.
- Auditoría de permisos TRC-20: identificación de contratos con autorización `transferFrom` y marcado de aprobaciones ilimitadas.
- Detección de configuración multi-sig: revisión de pesos de permisos owner y active para detectar bloqueos o control inesperado.
- Modo de solo lectura: el servicio declara no requerir ni almacenar claves privadas ni frases semilla.
- Soporte de idioma: contenido y documentación en polaco.
- No se declaran capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Pre-scan de contrapartes en operaciones P2P u OTC: antes de aceptar USDT TRC-20 de un vendedor desconocido, se consulta la dirección para detectar vínculos con sanciones, mixers o exploits y evitar bloqueos posteriores en exchange u operador de pagos.
- Verificación de direcciones de destino en tesorería: un equipo financiero puede validar la suma de control Base58 y la activación de la cuenta antes de emitir una transferencia, reduciendo errores de dirección.
- Auditoría de aprobaciones TRC-20 en wallets corporativas: revisión periódica de permisos `transferFrom` ilimitados concedidos a contratos DeFi o dApps y revocación de los innecesarios desde el propio monedero.
- Diagnóstico de cuentas multi-sig: comprobación de pesos owner y active para detectar configuraciones anómalas o posibles tomas de control en cuentas de custodia.
- Monitorización de riesgo en pasarelas de pago cripto: integración del pre-scan como paso previo a la aceptación de depósitos USDT TRC-20, con reglas de rechazo basadas en la puntuación AML.
- Due diligence en integraciones DeFi: evaluación de direcciones de contraparte o contratos antes de conceder liquidez o permisos, verificando también el estado de recursos Energy y Bandwidth para estimar costes de transacción.
- Formación y concienciación en seguridad: uso del servicio como ejemplo práctico de buenas prácticas de solo lectura, sin exposición de frases semilla ni claves privadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto no contiene pesos ni requiere GPU para su consulta.
- GPU recomendadas: no disponible; el servicio descrito es una consulta web a un ledger público.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no se documenta despliegue local con vLLM, llama.cpp, Ollama ni TGI; la model card remite a un servicio web externo (`tronaddrcheck.com`).
- Latencia y throughput estimados: no disponibles; dependen del servicio externo y de la red TRON.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de IA comparable con alternativas de la misma categoría (LLM, modelos de visión, etc.). Como referencia funcional, existen servicios comerciales de análisis de riesgo blockchain (por ejemplo, proveedores de inteligencia on-chain), pero no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no hay pesos, arquitectura, tokenizador ni pipeline de inferencia; no debe evaluarse como LLM.
- Dependencia de un servicio externo: la funcionalidad descrita se ejecuta en `tronaddrcheck.com`, fuera del repositorio, por lo que la disponibilidad, privacidad y precisión no están garantizadas por el artefacto.
- Riesgo de falsos positivos y negativos en la puntuación AML: no se documenta la metodología, las fuentes de inteligencia ni los umbrales utilizados.
- La evaluación AML no sustituye el cumplimiento normativo: cualquier uso regulatorio (KYC/AML) requiere validación legal y auditoría independiente.
- Restricciones de licencia: MIT permite uso comercial, pero la licencia del servicio externo referenciado no se especifica en el repositorio.
- Idioma: la documentación está en polaco; no hay versión en castellano ni en inglés en la información disponible.
- Advertencia de seguridad: el propio autor insiste en no introducir frases semilla ni claves privadas; cualquier herramienta que las solicite debe considerarse sospechosa.
- Fecha de creación futura (2026-12-17): metadato anómalo que conviene verificar antes de confiar en el repositorio.
- Sin descargas ni likes: no hay evidencia de uso, revisión comunitaria ni mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jennifer-miller-hq6948/tron-aml-pl-aml-173421
- Servicio referenciado en la model card: https://tronaddrcheck.com/pl/?s=hf&c=aml
