# david-turner-lab649/tron-aml-pl-aml-689e7b

## Resumen

`david-turner-lab649/tron-aml-pl-aml-689e7b` no es un modelo de lenguaje en el sentido habitual: la model card lo presenta como una especificación y guía de referencia en polaco para un pre-scan de direcciones TRON y evaluación de riesgo AML sobre USDT TRC-20. El repositorio se etiqueta con `tron`, `trc20`, `usdt`, `aml-screening`, `trc20-explorer` y `allowance-review`, y su contenido describe qué parámetros se comprueban antes de una transferencia: formato Base58 con prefijo T, activación de cuenta, saldos de Energy/Bandwidth/TRX, estado multi-sig, permisos `transferFrom` de contratos TRC-20 y señales de riesgo AML (sanciones, mixers, exploits, clústeres OTC).

El artefacto publicado no incluye pesos, tokenizador, configuración de arquitectura ni pipeline de inferencia; la información disponible indica únicamente una guía de lectura con enlace a una herramienta externa (`tronaddrcheck.com`). El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 17 de diciembre de 2026.

Es relevante únicamente como documentación operativa de un flujo de verificación previa a transacciones P2P/OTC en TRON, no como modelo entrenado evaluable. Quien busque un modelo de IA para detección de fraude o análisis de cadenas debe considerar que este repositorio no proporciona capacidades de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es una guía/README, no un modelo con pesos) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | polaco (`pl`) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos; solo README) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal, transformer, MoE ni SSM en la información proporcionada. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset, ni procesos de RLHF, DPO o ajuste supervisado. El contenido del repositorio es una especificación funcional en texto que enumera parámetros de escaneo (formato de dirección Base58 de 34 caracteres con prefijo T, recursos de red Energy/Bandwidth/TRX, análisis AML y permisos TRC-20 activos) y describe un procedimiento de pre-scan en tres pasos.

La única "innovación" declarada es operativa: la herramienta asociada se presenta como de solo lectura sobre el registro público de TRON, sin acceso a claves privadas ni frases semilla. No hay evidencia en la información disponible de que exista un componente de aprendizaje automático detrás de las etiquetas `aml-screening` o `allowance-review`.

## Capacidades

- Verificación de suma de control de direcciones TRON en Base58 con prefijo T (34 caracteres).
- Comprobación de activación de cuenta en la red TRON y saldo de TRX.
- Consulta de recursos de red: Energy y Bandwidth disponibles.
- Evaluación de riesgo AML para USDT TRC-20 según historial de transacciones y vínculos con entidades sancionadas, mixers, exploits o clústeres OTC.
- Enumeración de contratos con permiso `transferFrom` sobre USDT y otros tokens TRC-20, marcando aprobaciones ilimitadas.
- Detección de configuraciones multi-sig mediante pesos de permisos `owner` y `active`.
- Procedimiento documentado de pre-scan en tres pasos (pegar dirección pública, revisar telemetría y flags de riesgo, revisar o revocar permisos).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Verificación previa a transferencias P2P de USDT TRC-20: el flujo descrito permite comprobar la dirección del contraparte antes de aceptar fondos, reduciendo el riesgo de recibir USDT vinculado a sanciones o exploits que pueda provocar el bloqueo del depósito en un exchange.
- Auditoría de aprobaciones DeFi: revisar contratos con permiso `transferFrom` sobre USDT y localizar aprobaciones ilimitadas para revocarlas desde el propio monedero antes de que un contrato comprometido pueda drenar los tokens.
- Diagnóstico de cuentas TRON: confirmar activación de cuenta, saldo de TRX y disponibilidad de Energy/Bandwidth antes de ejecutar transferencias TRC-20 para evitar el quemado innecesario de TRX.
- Revisión de seguridad multi-sig: detectar modificaciones inesperadas en los pesos de permisos `owner` y `active` que indiquen pérdida de control de la cuenta.
- Onboarding de contrapartes OTC: aplicar el checklist de pre-scan como paso documentado en procedimientos internos de compliance antes de operar con una dirección nueva.
- Formación y documentación interna: usar la guía en polaco como material de referencia para equipos que operan con USDT TRC-20 y necesitan un procedimiento reproducible de verificación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no publica pesos ni requiere GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no disponible (no hay pesos para vLLM, llama.cpp, Ollama ni TGI). La funcionalidad descrita se ejecuta a través de la herramienta externa enlazada en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría (herramientas de AML screening o guías de verificación TRON), y el repositorio no es un modelo de lenguaje evaluable frente a alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos, tokenizador ni configuración de arquitectura; no es posible ejecutar inferencia local con él.
- La model card incluye enlaces a un dominio externo (`tronaddrcheck.com`); conviene verificar su legitimidad y políticas de privacidad antes de usarlo, ya que no hay información independiente que lo avale.
- El contenido está exclusivamente en polaco, lo que limita su uso directo a equipos hispanohablantes sin traducción.
- Las etiquetas `aml-screening` y `allowance-review` no están respaldadas por evidencia de un modelo entrenado; podrían ser meramente descriptivas de la guía.
- No se documenta metodología de evaluación de riesgo AML, fuentes de las listas de sanciones ni umbrales de decisión, por lo que las conclusiones de riesgo no son auditables a partir de la información disponible.
- El repositorio registra 0 descargas y 0 likes y fue creado recientemente; no hay historial que permita valorar su fiabilidad.
- La licencia MIT permite uso comercial, pero no exime de responsabilidad sobre decisiones financieras o de compliance tomadas a partir de la guía.
- Advertencia operativa de la propia model card: nunca introducir frases semilla ni claves privadas en herramientas de verificación; el pre-scan debe ser de solo lectura.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/david-turner-lab649/tron-aml-pl-aml-689e7b
- Herramienta externa enlazada en la model card: https://tronaddrcheck.com/pl/?s=hf&c=aml
