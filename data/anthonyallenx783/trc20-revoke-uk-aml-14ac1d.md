# anthonyallenx783/trc20-revoke-uk-aml-14ac1d

## Resumen

El repositorio `anthonyallenx783/trc20-revoke-uk-aml-14ac1d` no contiene un modelo de inteligencia artificial entrenado, sino un espacio de Hugging Face configurado como ficha técnica y página de divulgación de una herramienta web externa de auditoría de direcciones TRON y de permisos TRC-20. El autor, `anthonyallenx783`, publica en ucraniano (`uk`) una guía de verificación previa a transferencias de USDT TRC-20 que cubre comprobación de direcciones Base58 con prefijo T, estado de recursos de red (Energy, Bandwidth y TRX), cribado AML y revisión de aprobaciones (allowance) de contratos inteligentes.

El contenido se estructura como una nota de verificación de solo lectura sobre el registro público de la cadena TRON, con etiquetas que apuntan a auditoría de ledger, verificación de direcciones y auditoría de contratos inteligentes. La licencia declarada es MIT y el idioma declarado es ucraniano. No se proporcionan pesos, arquitectura, tokenizador ni pipeline de inferencia, por lo que no es un artefacto utilizable como modelo de lenguaje.

Su relevancia es limitada desde el punto de vista técnico de IA: se trata de un caso de uso de Hugging Face como plataforma de publicación de documentación y captación de tráfico hacia un dominio externo (`trcrevokecheck.com`), no de un modelo evaluable. Para desarrolladores e investigadores, la ficha sirve como ejemplo de repositorio que debe descartarse en búsquedas de modelos y como recordatorio de que las etiquetas y la licencia no implican que exista un artefacto de modelo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo de IA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (`uk`) segun metadatos |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos ni archivos de modelo) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado a este repositorio. El contenido publicado es una model card en ucraniano que describe un procedimiento de verificación de direcciones y permisos en la red TRON, con una tabla de parámetros de escaneo (formato de dirección Base58 con prefijo T de 34 caracteres, recursos Energy/Bandwidth/TRX, cribado AML y revisión de aprobaciones TRC-20) y una sección de preguntas frecuentes.

No se documentan datos de entrenamiento, número de tokens, composición del dataset, ni técnicas de ajuste como RLHF o DPO. Tampoco se describe ninguna innovación técnica de inferencia (decodificación especulativa, atención lineal, mezcla de expertos, etc.). Los tags del repositorio (`tron`, `trc20`, `usdt`, `ledger-audit`, `address-verification`, `smart-contract-audit`, `uk`, `region:us`) describen el dominio temático del texto, no características de un modelo.

## Capacidades

- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas ni visión, al no existir un modelo subyacente.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües más allá del texto publicado en ucraniano.
- El contenido describe funcionalidades de una herramienta web externa: comprobación de suma de verificación de direcciones Base58 con prefijo T, verificación de activación de cuenta y saldo de TRX, consulta de Energy y Bandwidth, cribado AML de USDT TRC-20, listado de aprobaciones `transferFrom` con marca de límites ilimitados y revisión de pesos de claves `owner` y `active` para detectar multifirma ajena.
- No incluye modo de pensamiento, visión, audio ni ninguna capacidad de inferencia.

## Casos de uso

- Evaluación de riesgos previa a transferencias P2P: un usuario puede consultar la herramienta descrita para comprobar si la dirección del contraparte aparece vinculada a sanciones, mezcladores o clusters OTC de alto riesgo antes de enviar USDT TRC-20.
- Revisión de aprobaciones ilimitadas en dApps: permite listar contratos con permiso `transferFrom` sobre USDT y revocar permisos obsoletos desde el propio monedero, reduciendo la exposición a contratos comprometidos.
- Verificación de recursos de red antes de operar: la comprobación de Energy, Bandwidth y saldo de TRX ayuda a estimar si una transferencia TRC-20 requerirá quemar TRX adicional.
- Auditoría de permisos de cuenta en entornos multifirma: la revisión de pesos de claves `owner` y `active` sirve para detectar configuraciones de multifirma no reconocidas por el titular.
- Documentación de referencia para equipos de cumplimiento: el texto en ucraniano puede servir como material de formación interna sobre riesgos AML en TRON, aunque no sustituye a un proveedor de analítica de cadena.
- Ejemplo negativo en catálogos de modelos: útil para que equipos de curación de datasets y catálogos internos identifiquen repositorios de Hugging Face que no contienen artefactos de modelo y evitar indexarlos por error.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el repositorio no contiene pesos ni modelo ejecutable.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Latencia y throughput estimados: no disponibles.

El único requisito real es un navegador para acceder al dominio externo enlazado en la model card, cuya infraestructura y funcionamiento no se detallan en la información proporcionada.

## Comparativa con modelos similares

No disponible. No existe una categoría de modelos comparable porque el repositorio no publica un modelo de IA; los tags apuntan a auditoría de cadena TRON y no a una familia de modelos de lenguaje.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no hay pesos, configuración, tokenizador ni pipeline; cualquier intento de cargarlo con `transformers` o herramientas similares fallará.
- La model card incluye enlaces a un dominio externo (`trcrevokecheck.com`) con parámetros de seguimiento (`?s=hf&c=aml`), lo que sugiere una finalidad de captación de tráfico más que de publicación técnica.
- El texto recomienda no introducir frases semilla ni claves privadas; esta advertencia es correcta, pero no debe interpretarse como garantía de seguridad del servicio enlazado, cuya auditoría no se documenta.
- No hay evidencia de auditoría independiente del código o de la infraestructura del servicio externo.
- La licencia MIT se aplica al contenido del repositorio, no necesariamente al servicio web enlazado, cuyos términos no se especifican.
- El idioma declarado es ucraniano, lo que limita su utilidad para lectores que no dominen ese idioma; no se proporciona traducción oficial.
- Riesgo de alucinación: no aplica como modelo generativo, pero el contenido afirma capacidades de cribado AML sin citar fuentes, proveedores ni metodología verificable.
- Fecha de creación y actualización declarada como 2026-12-17, posterior a la fecha habitual de consulta; conviene tratar los metadatos con cautela.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/anthonyallenx783/trc20-revoke-uk-aml-14ac1d
- Servicio externo enlazado en la model card: https://trcrevokecheck.com/uk/?s=hf&c=aml
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
