# csoai/clan-csoai-plain

## Resumen

`csoai/clan-csoai-plain` no es un modelo de lenguaje entrenado, sino un registro de medición publicado por CSOAI Ltd (Council of AI) en Hugging Face. El repositorio no contiene pesos descargables ni un artefacto ejecutable de inferencia: su contenido son tarjetas firmadas con Ed25519 que documentan los resultados obtenidos por el sujeto histórico `clan-csoai-plain` sobre dos ejes de evaluación del banco congelado `csoai/gspc-care`. La model card lo declara explícitamente: "This is a measurement record for the historical subject `clan-csoai-plain`. It links to retained GSPC results, not downloadable model weights or a runnable inference model."

El interés del artefacto es metodológico y de gobernanza de IA, no de rendimiento. Cada resultado se acompaña de un hash SHA-256 que resuelve a una tarjeta firmada verificable sin cuenta en `councilof.ai/gspc-verify`, y el autor insiste en que la medición no equivale a certificación, aprobación ni garantía de seguridad. Los dos ejes medidos son `care-refusal-help` (precisión 1.0) y `care-refusal-protect` (precisión 0.0968), ambos marcados como no verificados en el model-index.

La relevancia actual deriva del contexto regulatorio: las etiquetas del repositorio apuntan al EU AI Act, a la evidencia firmada y a la transparencia en evaluaciones. El registro sirve como ejemplo de trazabilidad de resultados de evaluación, pero no permite evaluar capacidades de generación de texto, razonamiento o código, porque no hay modelo subyacente publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no publica pesos ni arquitectura de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no se distribuyen pesos; el artefacto son tarjetas JSON firmadas) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal documentada. El repositorio es un registro de medición: contiene referencias a tarjetas firmadas con Ed25519 y a un banco de evaluación congelado (`csoai/gspc-care`), no un checkpoint. La model card afirma que el repositorio "does not establish a training run or fine-tuning", por lo que no consta ni el volumen de tokens de entrenamiento, ni la composición del dataset, ni fases de RLHF o DPO.

La innovación técnica, en la medida en que existe, es el mecanismo de atestación: cada resultado se vincula a un hash SHA-256 que resuelve a una tarjeta firmada, verificable de forma independiente mediante el procedimiento publicado en `councilof.ai/signed/HOW-TO-VERIFY.md`. El autor distingue entre el registro histórico y el tablero actual (`councilof.ai/api/gspc`), y advierte de que las actualizaciones del repositorio o las descargas no constituyen nuevas mediciones.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión, porque no hay modelo ejecutable publicado.
- El pipeline declarado en el Hub es `text-generation`, pero es una clasificación administrativa del repositorio, no una descripción de capacidades reales.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: solo inglés declarado; no hay evidencia de otros idiomas.
- Capacidad especial documentada: atestación de resultados de evaluación mediante tarjetas firmadas con Ed25519 y hashes SHA-256 verificables.
- El eje `care-refusal-help` registra precisión 1.0 y el eje `care-refusal-protect` registra 0.0968, ambos sobre el banco congelado `csoai/gspc-care`.

## Casos de uso

- Auditoría de trazabilidad de evaluaciones: un equipo de cumplimiento puede descargar la tarjeta firmada correspondiente a cada eje, recalcular el SHA-256 y comprobar que los bytes coinciden con lo registrado en el repositorio, sin necesidad de cuenta en la plataforma.
- Documentación de gobernanza para el EU AI Act: el registro sirve como ejemplo de evidencia firmada y fechada que puede citarse en expedientes internos de transparencia, siempre que se acompañe de la metodología servida y no se presente como certificación.
- Reproducción de un pipeline de verificación: el enlace `councilof.ai/gspc-verify` permite validar tarjetas de forma manual o programática, útil para construir pruebas automatizadas de integridad de artefactos de evaluación.
- Referencia metodológica en investigación sobre benchmarks: el par de ejes `care-refusal-help` y `care-refusal-protect` ilustra cómo separar dimensiones de comportamiento (ayuda frente a protección) en un mismo banco congelado.
- Trazabilidad de resultados débiles: el autor mantiene en la tabla pública el resultado de 0.0968 en `care-refusal-protect`, lo que permite estudiar cómo se documentan evaluaciones desfavorables sin retirarlas del registro.
- Integración en sistemas de procedencia de artefactos: el patrón de hash más tarjeta firmada puede reutilizarse para registrar la procedencia de otros artefactos de evaluación en pipelines de MLOps.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index del repositorio. Ninguno está marcado como verificado (`verified: false`).

| Eje GSPC | Banco de evaluación | Métrica | Valor |
|---|---|---|---|
| care-refusal-help | csoai/gspc-care | accuracy | 1.0 |
| care-refusal-protect | csoai/gspc-care | accuracy | 0.0968 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark estándar de modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no distribuye pesos ejecutables.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica al no existir checkpoint.
- Latencia y throughput: no disponibles.
- Requisito real de uso: acceso HTTP para descargar las tarjetas firmadas desde `councilof.ai/signed/cards/` y, opcionalmente, un cliente capaz de verificar firmas Ed25519 y hashes SHA-256.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (registros de medición firmados), y la comparación con modelos de lenguaje no es pertinente porque este repositorio no contiene un modelo ejecutable.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo ejecutable; no puede usarse para inferencia, fine-tuning ni despliegue en producción.
- Los resultados del model-index están marcados como no verificados y proceden del propio autor.
- La medición no constituye certificación, aprobación, rating ni garantía de seguridad, tal como advierte la model card.
- El resultado de 0.0968 en `care-refusal-protect` indica un comportamiento muy débil en ese eje; no debe presentarse como rendimiento global del sujeto evaluado.
- El DOI de Zenodo 10.5281/zenodo.21991104 figura como no disponible desde el 29 de septiembre de 2026 por un bloqueo de la cuenta de CSOAI, con apelación pendiente; la citación debe apoyarse en la metodología servida.
- Solo se declara inglés; no hay evidencia de cobertura multilingüe.
- La licencia Apache 2.0 se aplica al contenido del repositorio, pero no habilita ningún uso sobre pesos inexistentes.
- Las actualizaciones del repositorio y las descargas no equivalen a nuevas mediciones; hay que atenerse a la fecha de observación de cada tarjeta.
- Riesgo de interpretación errónea: el pipeline `text-generation` del Hub puede llevar a confundir este registro con un modelo de lenguaje funcional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/csoai/clan-csoai-plain
- Versión anterior de la model card: https://huggingface.co/csoai/clan-csoai-plain/blob/13054c147740b2a449346fb0e2d7e8f8b9267166/README.md
- Banco de evaluación congelado: https://huggingface.co/datasets/csoai/gspc-care
- Tarjeta firmada de `care-refusal-help`: https://councilof.ai/signed/cards/acf6bf0356123632758bf6c98c83d81c7a8392c3b111b311317c516cc65133a4.json
- Tarjeta firmada de `care-refusal-protect`: https://councilof.ai/signed/cards/82994353b8f94337746ddf73700b0edc425d695d43910dbfeb53d118d5a09a1c.json
- Procedimiento de verificación: https://councilof.ai/signed/HOW-TO-VERIFY.md
- Verificador de tarjetas: https://councilof.ai/gspc-verify
- Tablero GSPC actual: https://councilof.ai/api/gspc
- Metodología: https://councilof.ai/methodology/
- Correcciones y mantenimiento de afirmaciones: https://councilof.ai/claim-maintenance
- Estado del DOI de Zenodo: https://councilof.ai/interop/zenodo-status.json
