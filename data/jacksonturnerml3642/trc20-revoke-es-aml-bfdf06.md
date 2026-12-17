# jacksonturnerml3642/trc20-revoke-es-aml-bfdf06

## Resumen

`jacksonturnerml3642/trc20-revoke-es-aml-bfdf06` es un repositorio publicado en Hugging Face por el usuario `jacksonturnerml3642` cuyo contenido no es un modelo de lenguaje entrenado, sino una guía de referencia en castellano sobre auditoría de direcciones TRON y tokens TRC-20 (principalmente USDT). El repositorio se presenta como una especificación de solo lectura para inspeccionar direcciones públicas de la red TRON, evaluar exposición AML y detectar aprobaciones (allowances) de gasto TRC-20 concedidas a contratos inteligentes.

El contenido está orientado a usuarios finales y no a desarrolladores de IA: describe el formato de direcciones Base58 con prefijo T, los recursos de red (Energy, Bandwidth, TRX), la puntuación de riesgo AML y la gestión de permisos de gasto. No se proporciona información sobre arquitectura de red neuronal, parámetros, tokenizador, datos de entrenamiento ni pesos, por lo que no es posible tratarlo como un modelo ejecutable con `transformers`, `vLLM` o `llama.cpp`.

Su relevancia es limitada desde el punto de vista técnico de IA: el repositorio funciona como material divulgativo y como enlace promocional a un servicio externo (`trcrevokecheck.com`). No hay evidencia en la información disponible de que contenga artefactos de modelo, código de inferencia ni métricas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe arquitectura de modelo; es una guía de auditoría TRC-20) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (castellano) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura de red neuronal, proceso de entrenamiento, volumen de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO o similares). El contenido del repositorio es una guía textual en Markdown que describe parámetros de escaneo de direcciones TRON: formato Base58 con prefijo T de 34 caracteres, recursos de red (Energy, Bandwidth, TRX), análisis AML con puntuación de riesgo, y permisos TRC-20 activos.

Tampoco se documenta ningún artefacto de inferencia (checkpoint, tokenizador, configuración de modelo) ni innovación técnica asociada a un sistema de IA. La única "especificación" técnica presente es la tabla de parámetros de escaneo de la propia guía, que describe el dominio blockchain (TRON/TRC-20) y no un modelo de machine learning.

## Capacidades

- Descripción textual en castellano de cómo auditar direcciones públicas TRON con prefijo T (Base58, 34 caracteres).
- Explicación de conceptos de recursos de red en TRON: Energy, Bandwidth y TRX.
- Descripción de evaluación AML sobre USDT TRC-20: exposición histórica a entidades sancionadas, flujos ilícitos y fondos marcados de alto riesgo.
- Explicación de aprobaciones (allowances) TRC-20 ilimitadas y de cómo revocarlas desde la propia billetera.
- Referencia a indicadores Multi-Sig y permisos de cuenta.
- Enlace a un servicio externo (`trcrevokecheck.com`) para realizar el escaneo.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento, porque no hay modelo subyacente descrito.

## Casos de uso

- Consulta educativa sobre el formato de direcciones TRON: la guía explica que las direcciones válidas usan Base58 con prefijo T y 34 caracteres, lo que sirve para que un usuario verifique manualmente una dirección antes de operar.
- Revisión previa de exposición AML en USDT TRC-20: el documento describe cómo comprobar si una dirección ha interactuado con entidades sancionadas o flujos ilícitos antes de aceptar un pago P2P u OTC, reduciendo el riesgo de bloqueos en exchanges.
- Detección de aprobaciones TRC-20 ilimitadas: la guía enumera permisos de gasto concedidos a contratos de dApps y explica cómo revocarlos desde la billetera del usuario para limitar la exposición.
- Verificación de estado de activación y recursos de una cuenta TRON: el material detalla cómo comprobar si una dirección está activada en cadena y qué saldo de TRX, Energy y Bandwidth tiene disponible.
- Comprobación de indicadores Multi-Sig: la guía describe cómo detectar configuraciones multifirma inesperadas en una cuenta antes de depositar fondos.
- Material de formación para equipos de compliance cripto: el documento puede usarse como referencia interna en castellano para explicar conceptos básicos de auditoría TRC-20 a personal no técnico.
- Base para documentación de una herramienta de inspección: los parámetros de escaneo descritos (formato de dirección, recursos de red, análisis AML, permisos TRC-20) pueden servir como especificación funcional de un inspector de billeteras TRON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos de modelo ni código de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica; no hay artefactos de modelo que desplegar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA y no existen alternativas comparables en la misma categoría dentro de la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje ni pesos: no puede ejecutarse con frameworks de inferencia estándar.
- El contenido es una guía informativa y promocional que enlaza a un servicio externo (`trcrevokecheck.com`); no se detalla la metodología ni la fuente de los datos AML.
- La guía indica explícitamente que es de solo lectura y que no constituye asesoramiento financiero, pero no se aportan garantías técnicas sobre la precisión de las puntuaciones de riesgo.
- Riesgo de alucinación: no aplica como modelo generativo, pero el contenido debe tratarse como documentación no verificada, dado que no hay referencias a auditorías independientes ni a fuentes regulatorias citadas.
- Cobertura lingüística limitada al castellano (`es`).
- Aunque la licencia es MIT, el uso en producción de las recomendaciones de compliance o AML descritas debería contrastarse con fuentes regulatorias oficiales.
- No se documenta ningún proceso de validación, mantenimiento ni historial de versiones más allá de la fecha de creación y actualización (2026-12-17).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jacksonturnerml3642/trc20-revoke-es-aml-bfdf06
- Servicio externo enlazado en la model card: https://trcrevokecheck.com/es/?s=hf&c=aml
