# DoppelApp/judgment

## Resumen

DoppelApp/judgment es un artefacto de runtime versionado que la empresa DoppelApp publica en Hugging Face para ser consumido por versiones compatibles de su plataforma Doppel. No se trata de un modelo independiente, ni de un SDK, ni de una API pública soportada: el autor indica explícitamente que su formato, contrato de compatibilidad y comportamiento son detalles de implementación privados y pueden cambiar sin previo aviso.

El repositorio ocupa 2,7 GB y lleva las etiquetas `doppel` y `runtime-artifact`, lo que confirma su naturaleza de componente interno empaquetado. La model card no documenta arquitectura, número de parámetros, longitud de contexto ni idiomas, y declara `inference: false`, por lo que no está pensado para carga directa en frameworks estándar.

El dato técnico más relevante es la atribución de licencia: el artefacto incluye material modificado derivado de `tasksource/ModernBERT-large-nli`, un modelo de clasificación NLI basado en ModernBERT-large. Es decir, el componente subyacente es presumiblemente un encoder transformer de la familia ModernBERT, pero el autor no confirma esta correspondencia ni ofrece garantías de uso fuera de Doppel. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de runtime; material derivado de ModernBERT-large-nli segun atribucion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (artefacto propietario de runtime; tamano de repo 2,7 GB) |

## Arquitectura y entrenamiento

No hay información pública sobre la arquitectura interna del artefacto. La model card no describe capas, dimensiones, cabezas de atención ni estrategia de entrenamiento. La única referencia técnica es la atribución a `tasksource/ModernBERT-large-nli`, lo que sugiere que parte del material deriva de un encoder ModernBERT de tamaño large ajustado para inferencia de lenguaje natural (NLI), pero el autor no confirma que el artefacto sea ese modelo ni detalla qué modificaciones se han aplicado.

Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. El autor declara que no se proporciona guía de carga, conversión, integración o evaluación externa, y que el contrato de compatibilidad es privado.

## Capacidades

- No se documentan capacidades funcionales en la información disponible.
- El artefacto está diseñado para ser consumido únicamente por releases compatibles de Doppel; no se describe interfaz de inferencia pública.
- No se confirma soporte de generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No se confirma soporte multilingüe ni modo de razonamiento extendido.
- La etiqueta `runtime-artifact` y la declaración `inference: false` indican que no debe cargarse como modelo estándar en pipelines convencionales.

## Casos de uso

- Integración interna en la plataforma Doppel: el artefacto se usa como componente versionado dentro de releases compatibles de Doppel, sin exposición directa al usuario final.
- Control de versiones de dependencias: equipos que operan Doppel pueden fijar la versión del artefacto para garantizar reproducibilidad de su runtime.
- Auditoría de licencias: dado que incluye material derivado de ModernBERT-large-nli bajo Apache 2.0, el repositorio sirve para trazabilidad de atribución en despliegues de Doppel.
- Distribución controlada de artefactos: el repo actúa como canal de entrega de un binario de runtime de 2,7 GB para entornos Doppel.
- Verificación de integridad en CI interno: los pipelines de Doppel pueden comprobar hash y versión del artefacto antes de desplegar.
- No se recomienda ningún caso de uso fuera de Doppel: el autor no ofrece soporte, garantía ni contrato de compatibilidad para integraciones externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor no documenta requisitos ni permite carga externa.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el artefacto no está pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño de descarga: aproximadamente 2,7 GB de repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DoppelApp/judgment | no disponible | no disponible | Apache 2.0 | Artefacto de runtime privado, sin soporte externo |
| tasksource/ModernBERT-large-nli | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Modelo público en Hugging Face, cargable con transformers |
| ModernBERT-large (base) | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Modelo público en Hugging Face |

La comparación directa no es posible porque DoppelApp/judgment no expone especificaciones ni interfaz de evaluación. La única relación documentada es la atribución de material derivado de `tasksource/ModernBERT-large-nli`.

## Limitaciones y advertencias

- No es un modelo independiente: es un artefacto de runtime con contrato de compatibilidad privado y sujeto a cambios sin aviso.
- El autor declara explícitamente que no se proporciona guía de carga, conversión, integración ni evaluación externa.
- No hay garantía ni soporte para uso fuera de Doppel, aunque la licencia sea Apache 2.0.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma porque no se describen capacidades funcionales.
- La licencia Apache 2.0 aplica al material derivado de ModernBERT-large-nli; el uso comercial del artefacto fuera de Doppel no está soportado por el autor.
- El repositorio no contiene datos de clientes según la model card, pero no se detalla el contenido exacto de los 2,7 GB.
- No debe tratarse como sustituto de un modelo NLI público sin verificación previa del contrato de compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DoppelApp/judgment
- Modelo fuente atribuido: https://huggingface.co/tasksource/ModernBERT-large-nli
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
