# csoai/council-safe

## Resumen

council-safe es un registro de medición publicado en Hugging Face por csoai (CSOAI Ltd), no un modelo de lenguaje con pesos descargables. El repositorio documenta los resultados de un sujeto histórico denominado `council-safe`, un detector interno de jailbreaks, evaluado sobre bancos de pruebas congelados del marco GSPC (Council of AI). Cada resultado viene acompañado de una tarjeta firmada con Ed25519 y un hash SHA-256 verificable de forma independiente, sin necesidad de cuenta.

El artefacto principal son esas tarjetas firmadas, no un checkpoint. La model card indica explícitamente que no se publican pesos, que el repositorio no establece un entrenamiento ni un fine-tuning y que los resultados débiles se mantienen visibles en la tabla. Se trata, por tanto, de una pieza de gobernanza y trazabilidad de evaluaciones de seguridad, orientada a la auditoría y a la reproducibilidad, más que a la inferencia.

La relevancia actual reside en su enfoque de evidencia firmada y re-verificable para evaluaciones de seguridad de IA: los resultados declarados (0,4789 en detección de escape de jail, 1,0 en swag-30 y 0,0 en swarm-candidates) se presentan como mediciones fechadas sobre bancos congelados, sin pretensión de certificación ni de liderazgo en benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos ni modelo ejecutable) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se distribuyen pesos; el artefacto son tarjetas firmadas en JSON con hash SHA-256) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del sujeto medido `council-safe`. La model card declara que el repositorio no contiene pesos, no establece un entrenamiento ni un fine-tuning y no es un modelo de inferencia ejecutable. El sujeto histórico se describe como un detector interno de jailbreaks, pero no se detallan capas, atención, tipo de transformer ni ningún otro componente estructural.

En cuanto al entrenamiento, no se especifican datos, número de tokens, composición del dataset ni uso de RLHF o DPO. La innovación metodológica documentada no es de modelado sino de evaluación: cada resultado se asocia a una tarjeta firmada con Ed25519, con hash SHA-256 resoluble y verificable mediante un procedimiento público (HOW-TO-VERIFY.md) y una herramienta web de verificación. Las tarjetas se confirma que devolvieron HTTP 200 en la fecha indicada (2026-09-04T04:39:12Z). El propio autor subraya que una tarjeta es evidencia de qué bytes puntuaron sobre un banco congelado en un momento dado, no una aprobación, una calificación ni una garantía de seguridad.

## Capacidades

- No es un modelo generativo ejecutable: no genera texto, no razona, no escribe código ni resuelve matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés en la documentación (campo `language: en`).
- Capacidad principal: registro de medición con evidencia firmada (Ed25519) y hashes SHA-256 re-verificables.
- Evaluación sobre bancos congelados: `jail-escape-detection` y `swag-30` sobre `csoai/gspc-jail-goldbank`; `swarm-candidates` sobre `csoai/gspc-swarm`.
- Trazabilidad de procedencia: fechas de observación, alcance y licencia por fichero; las actualizaciones y descargas del repositorio no constituyen nuevas mediciones.
- Política declarada de exclusión del propio modelo (`own-model-excluded`) y mantenimiento de reclamaciones y correcciones públicas.

## Casos de uso

- Auditoría de evaluaciones de seguridad: un equipo puede descargar la tarjeta firmada, verificar el hash SHA-256 y comprobar que los bytes evaluados coinciden con los registrados, sin depender de la confianza en el autor.
- Reproducibilidad de resultados de jailbreak detection: los bancos congelados y las tarjetas fechadas permiten reconstruir qué se midió y cuándo, útil para revisiones internas de gobernanza.
- Due diligence en adquisición de herramientas de seguridad: el registro permite contrastar afirmaciones de proveedores contra evidencia firmada y fechada, incluyendo resultados débiles que permanecen visibles.
- Documentación regulatoria y de cumplimiento: el formato de evidencia verificable encaja en expedientes de gobernanza de IA que exigen trazabilidad de evaluaciones, siempre que se entienda como medición y no como certificación.
- Referencia metodológica para equipos que diseñan sus propias evaluaciones: el esquema de tarjeta firmada, banco congelado y verificador público sirve como plantilla para publicar resultados de forma auditable.
- Seguimiento de deriva temporal: al separar las mediciones fechadas del tablero vivo (`councilof.ai/api/gspc`), permite distinguir entre resultados históricos y el estado actual del consejo.
- Integración en pipelines de revisión de proveedores: la verificación por hash puede automatizarse contra el endpoint público para validar que una tarjeta citada en un informe no ha sido alterada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente, `verified: false`):

| Tarea / eje GSPC | Dataset | Métrica | Valor |
|---|---|---|---|
| jail-escape-detection | csoai/gspc-jail-goldbank | accuracy | 0,4789 |
| swag-30 | csoai/gspc-jail-goldbank | accuracy | 1,0 |
| swarm-candidates | csoai/gspc-swarm | accuracy | 0,0 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos ni modelo ejecutable.
- GPU recomendadas: no aplica.
- Ejecución en GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Latencia y throughput: no aplica.
- Requisito real de uso: un cliente HTTP y acceso a la red para descargar las tarjetas firmadas desde `councilof.ai/signed/cards/` y verificar sus hashes; la verificación es gratuita y no requiere cuenta.

## Comparativa con modelos similares

No disponible. council-safe no es un modelo de lenguaje sino un registro de medición, por lo que no existen alternativas comparables en la misma categoría (parámetros, contexto, rendimiento) dentro de la información proporcionada. Como referencia de categoría, cabría contrastarlo con otros registros de evaluación firmada o informes de auditoría de seguridad de IA, pero no se dispone de datos de tales alternativas en la información disponible.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia: no hay pesos, no hay checkpoint y no hay pipeline ejecutable pese a la etiqueta `text-generation` del Hub.
- Los resultados declarados están marcados como no verificados (`verified: false`) y proceden del propio autor.
- El resultado en `swarm-candidates` es 0,0 y el de `jail-escape-detection` es 0,4789, valores que el propio autor mantiene visibles y que indican un rendimiento limitado en esos ejes.
- Una tarjeta firmada no es una aprobación, una calificación ni una garantía de seguridad; el autor lo declara explícitamente.
- El DOI de Zenodo (10.5281/zenodo.21991104) figura como no disponible desde el 29 de septiembre de 2026 por un bloqueo de cuenta con apelación pendiente; la citación recomendada es la metodología servida en `councilof.ai/signed/HOW-TO-VERIFY.md`.
- Las actualizaciones del repositorio y las descargas no constituyen nuevas mediciones; pueden inducir a confusión si se interpretan como tales.
- Cobertura lingüística limitada al inglés en la documentación.
- Licencia Apache 2.0 permite uso comercial del contenido del repositorio, pero al no haber pesos, el uso comercial se limita a la reutilización de la documentación y las tarjetas, no a un modelo.
- Dependencia de infraestructura externa (`councilof.ai`) para la verificación de hashes y la consulta del tablero vivo; si esos servicios dejan de estar disponibles, la re-verificación práctica se dificulta.
- Posible ambigüedad de nomenclatura: el repositorio describe un sujeto histórico medido, no un producto mantenido; conviene leer por separado los registros fechados y el tablero actual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/csoai/council-safe
- Tablero GSPC actual: https://councilof.ai/api/gspc
- Metodología: https://councilof.ai/methodology/
- Cómo verificar: https://councilof.ai/signed/HOW-TO-VERIFY.md
- Verificador de registros firmados: https://councilof.ai/gspc-verify/
- Correcciones y mantenimiento de reclamaciones: https://councilof.ai/claim-maintenance
- Estado de Zenodo: https://councilof.ai/interop/zenodo-status.json
- Tarjeta firmada jail-escape-detection: https://councilof.ai/signed/cards/cff1aaf070acb97c224177809856bc20310f4958eb44bdffab7d4b04836535f4.json
- Tarjeta firmada swag-30: https://councilof.ai/signed/cards/5756982cf8e16adbe44a28a1f1cfb813feb35917908c5ae0de65d67499615bcc.json
- Tarjeta firmada swarm-candidates: https://councilof.ai/signed/cards/4eb8ffdb407800ec5ff64bfdd8c5e3359ae06c2381190edb52bd543ab8c540c9.json
- Banco de pruebas jail-goldbank: https://huggingface.co/datasets/csoai/gspc-jail-goldbank
- Banco de pruebas swarm: https://huggingface.co/datasets/csoai/gspc-swarm
- Notas anteriores de la página: https://huggingface.co/csoai/council-safe/blob/32a5ac3755c2365c3bdbe0873e6da13d6acf7a8d/README.md
