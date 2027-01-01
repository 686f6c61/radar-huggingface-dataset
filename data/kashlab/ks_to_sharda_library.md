# Kashlab/ks_to_sharda_library

## Resumen

`Kashlab/ks_to_sharda_library` es una librería de transliteración de kashmiri (koshur) desde el alfabeto perso-árabe hacia el alfabeto sharada, publicada por la organización Kashlab en Hugging Face. No es un modelo neuronal entrenado, sino un recurso de conversión basado en reglas (rule-based) con pipeline `other`, empaquetado como librería bajo el identificador `ks-sharda`.

El problema que resuelve es la conversión ortográfica entre dos sistemas de escritura del kashmiri: el perso-árabe, de uso mayoritario en la actualidad, y el sharada, escritura histórica de la región. Al ser una transformación determinista de reglas, resulta útil para normalizar corpus, digitalizar textos antiguos y construir herramientas de procesamiento del lenguaje para una lengua de bajos recursos.

Su relevancia radica en la escasez de recursos abiertos para el kashmiri: se publica con licencia Apache 2.0, acceso restringido (gated) y sin descargas ni likes registrados en el momento de la consulta. No se dispone de información sobre arquitectura de red neuronal, número de parámetros ni longitud de contexto en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: sistema de transliteración basado en reglas (rule-based) |
| Parametros totales | No disponible (no es un modelo con pesos entrenados) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no aplica a una librería de reglas) |
| Idiomas soportados | Kashmiri (código ISO 639-1: `ks`, denominado koshur) |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (librería bajo el identificador `ks-sharda`; no se especifican artifacts de pesos) |

Otros metadatos: pipeline `other`, librería `ks-sharda`, acceso restringido (gated) que exige aceptar condiciones en Hugging Face, autor `Kashlab`, creado y actualizado el 2027-01-01, 0 descargas y 0 likes.

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura, datos de entrenamiento ni proceso de ajuste. Los tags del repositorio indican `rule-based`, por lo que la conversión se implementa mediante reglas de mapeo entre grafemas del perso-árabe y del sharada, sin fase de entrenamiento supervisado ni refuerzo (RLHF/DPO) descritos.

No hay datos sobre innovaciones técnicas como decodificación especulativa, atención lineal, tokenizadores propios o composición del corpus de desarrollo. Tampoco se detalla si la librería cubre diacríticos, ligaduras, consonantes ambiguas o préstamos árabes/persas, que son los puntos habitualmente problemáticos en este tipo de conversión.

## Capacidades

- Transliteración de kashmiri desde perso-árabe a sharada mediante reglas.
- Conversión determinista de grafemas, adecuada para preprocesado de texto y normalización.
- Soporte del pinyin/romanización: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al idioma `ks` (kashmiri).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Digitalización de archivos históricos: convertir transcripciones en perso-árabe de manuscritos kashmiri a sharada para ediciones críticas o corpus académicos, aprovechando que la conversión es determinista y auditable.
- Normalización de corpus para NLP: generar versiones en sharada de conjuntos de datos existentes en perso-árabe antes de entrenar modelos de análisis morfológico u OCR.
- Procesamiento de lenguas de bajos recursos: usar la librería como componente de código abierto (Apache 2.0) para construir tokenizadores y analizadores ortográficos en sharada.
- Desarrollo de editores y teclados: integrar la conversión en aplicaciones que permitan al usuario escribir en perso-árabe y obtener el texto en sharada.
- Enseñanza de la escritura sharada: producir ejercicios y materiales didácticos a partir de textos contemporáneos en kashmiri.
- Búsqueda y recuperación multiescritura: indexar documentos en sharada y consultarlos mediante patrones escritos en perso-árabe, tras aplicar la transliteración previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Tampoco se describe precisión de conversión, cobertura de glifos ni tasas de error.

## Requisitos de hardware

- VRAM estimada: no aplica; al ser una librería basada en reglas, no requiere GPU ni memoria de pesos.
- GPU recomendadas: ninguna; ejecución en CPU.
- Cabida en GPU consumer: no aplica.
- Opciones de despliegue: uso como dependencia de Python asociada al identificador `ks-sharda`; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos con pesos.
- Latencia y throughput: no disponibles; la latencia dependerá del rendimiento del motor de reglas o expresiones regulares que implemente la librería, dato que no se publica.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables ni librerías alternativas de transliteración kashmiri perso-árabe a sharada.

## Limitaciones y advertencias

- Al ser un sistema basado en reglas, la fiabilidad depende de la cobertura y el orden de las reglas; no se documenta su comportamiento en casos ambiguos (vocales cortas no escritas, ligaduras, consonantes homófonas en préstamos).
- Riesgo de errores en términos prestados del árabe o del persa, donde la ortografía no se corresponde directamente con la pronunciación kashmiri.
- Alcance lingüístico restringido a `ks` (kashmiri); no se declara soporte de otras lenguas ni de variantes escritas.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio es de acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de la descarga, lo que debe contemplarse en procesos automatizados de CI/CD.
- No se especifica el formato de distribución ni si existen dependencias adicionales, por lo que la integración en producción requiere revisar la documentación del repositorio.
- No hay métricas de calidad publicadas ni actividad registrada (0 descargas, 0 likes), por lo que conviene validar la ortografía resultante con expertos antes de un uso editorial.

## Enlaces

- Hugging Face: https://huggingface.co/Kashlab/ks_to_sharda_library
- No se han encontrado en la búsqueda web otros enlaces relevantes (papers, blogs, repositorios o demos) para este recurso.
