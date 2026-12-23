# jakeatx/Muse-Glimmer-1.5-30B-ampcal-v2

## Resumen

Muse Glimmer 1.5 (30B) — Full-Hessian Calibration Maps es un repositorio de artefactos de calibración, no un checkpoint de pesos en si. Lo publica el usuario jakeatx en Hugging Face bajo licencia Apache 2.0 y contiene dos mapas `.ampcal` con estadísticas de Hessiano de activaciones y sensibilidades por capa, generados a partir de `Muse-Glimmer-1.5-30B-BF16.gguf` (55.725.521.120 bytes, 52 capas). Su función es servir como material reutilizable para experimentos de cuantización post-entrenamiento (PTQ).

El corpus de calibración empleado abarca 1 millón de tokens de dominios mixtos: código, agentic, conocimiento y RAG, con un 10 % de contexto profundo continuo de 100K tokens, marcado agéntico basado en esquemas de herramientas y XML/JSON, y ponderación de 4x estructural y 3x por entropía. Cada mapa cubre la mitad de las capas: uno las capas 0..25 junto con los tensores no vinculados a capa, y otro las capas 26..51.

La relevancia de este repositorio es operativa para quienes cuantizan Muse Glimmer 1.5 en formato GGUF: permite reutilizar Hessianos completos sin recalcular sobre el corpus, algo especialmente costoso en un modelo de 52 capas y 55,7 GB en BF16. No se aportan datos sobre arquitectura del modelo base, idiomas soportados, benchmarks ni calidad resultante de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de calibracion para un modelo GGUF de 52 capas) |
| Parametros totales | no disponible (el fichero BF16 de referencia ocupa 55.725.521.120 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el modelo; el corpus de calibracion incluye un 10 % de contexto continuo de 100K tokens |
| Tipos de cuantizacion | no disponible (artefactos `.ampcal` destinados a herramientas PTQ; formatos GGUF indicados en etiquetas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ampcal` (mapas de calibracion por capas, troceados en `part00`/`part01`); modelo base en GGUF BF16 |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado sino mapas de calibración en dos shards: `cal_0_25.ampcal.part00` y `part01` (capas 0..25 más tensores no de capa, dos trozos de ~12,25 GiB que se reconstruyen con `cat`), y `cal_26_51.ampcal.part00` y `part01` (capas 26..51, mismo corpus y troceado). Se generan a partir del fichero `Muse-Glimmer-1.5-30B-BF16.gguf`, que tiene un total de 52 capas y un tamaño de 55.725.521.120 bytes.

El procedimiento subyacente combina un cálculo completo del Hessiano de activaciones y mapas de sensibilidad por capa. El corpus de calibración suma 1 millón de tokens repartidos entre código, cargas agénticas, conocimiento y RAG, con un 10 % de contexto profundo continuo de 100K tokens y datos etiquetados como esquemas de herramientas y marcado XML/JSON. Se aplica una ponderación de 4x estructural y 3x por entropía. Los mapas resultantes contienen, según el autor, cero texto de evaluación y cero secretos, y coinciden con la disposición exacta de tensores y la huella de cabecera de `unsloth/Muse-Glimmer-1.5-30B-GGUF` `Muse-Glimmer-1.5-30B-BF16.gguf`.

## Capacidades

- Almacenar estadísticas Hessianas de activaciones completas por capa para modelos GGUF de 52 capas.
- Proporcionar mapas de sensibilidad por capa para guiar la asignación de bits en cuantización post-entrenamiento.
- Servir a herramientas de cuantización con soporte de múltiples shards sin necesidad de fusionar los ficheros copia.
- Verificación de integridad mediante checksums SHA-256 por shard reconstruido y por trozo (`.parts.sha256`).
- Reutilización del mismo corpus de calibración (1M tokens, multi-dominio, con 10 % de 100K de contexto y marcado agéntico XML/JSON) en experimentos sucesivos.
- No se describen capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo, porque el repositorio no publica pesos de modelo.

## Casos de uso

- Cuantización PTQ rápida de Muse Glimmer 1.5: se pasan los dos shards con `--cal cal_0_25.ampcal --cal cal_26_51.ampcal` a una herramienta compatible con múltiples shards y se evita recalcular el Hessiano sobre 1M tokens, que sería el paso más caro en un modelo de 55,7 GB.
- Ajuste de presupuestos de bits por capa: los mapas de sensibilidad permiten asignar más bits a capas con mayor error Hessiano y reducir en las menos críticas, optimizando tamaño final en GGUF.
- Reproducibilidad de experimentos de cuantización: al publicar checksums SHA-256 de cada shard y de los trozos, otros equipos pueden validar que sus mapas coinciden bit a bit antes de comparar resultados.
- Calibración orientada a cargas agénticas: el corpus incorpora esquemas de herramientas y marcado XML/JSON, lo que hace los mapas adecuados para cuantizar modelos que se usan en llamadas a funciones y flujos multi-paso.
- Calibración con contexto largo: el 10 % de contexto profundo continuo de 100K tokens cubre la cola larga de atención, útil si el modelo se despliega en tareas de RAG o documentos extensos.
- Integración en pipelines de cuantización automatizados: las herramientas pueden leer directamente los shards sin paso de fusión intermedio, simplificando la automatización de compilaciones en CI.
- Validación previa de cuantizaciones: antes de publicar un GGUF cuantizado, se puede comprobar la correspondencia entre los mapas y el fingerprint de cabecera del fichero base de `unsloth/Muse-Glimmer-1.5-30B-GGUF`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se reportan métricas de perplejidad, MMLU, HumanEval, GSM8K ni degradación medida tras cuantizar con estos mapas.

## Requisitos de hardware

- Almacenamiento: dos shards por capa, cada uno de aproximadamente 12,25 GiB repartido en dos trozos `part00`/`part01`; el conjunto completo de calibración ocupa varias decenas de GiB en disco.
- RAM para cuantizar: hacerlo sobre un modelo BF16 de 55,7 GB exige más memoria que el propio fichero si la herramienta mantiene mapas y pesos en memoria; no se ha publicado una cifra concreta.
- VRAM estimada para inferencia: no disponible; depende del GGUF cuantizado que se genere, no de estos mapas.
- GPU recomendadas: no disponibles en la documentación; el cálculo de Hessianos a 1M tokens con contexto de hasta 100K suele requerir aceleradores de gran memoria, pero el autor no especifica modelos.
- ¿Cabe en GPU de consumo? No está indicado para la generación de los mapas. El modelo resultante, cuantizado, podría caber en GPUs de 24 GB en formatos de 4 bits o inferiores, pero no es un dato publicado.
- Opciones de despliegue: las herramientas de cuantización GGUF con soporte de múltiples shards (el autor indica el patrón `--cal`); no se citan vLLM, llama.cpp, Ollama ni TGI concretos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B-ampcal-v2 | unsloth/Muse-Glimmer-1.5-30B-GGUF | Cuantizaciones GGUF estándar derivadas |
|---|---|---|---|
| Tipo de artefacto | Mapas de calibración `.ampcal` | Pesos en GGUF (BF16 y cuantizados) | Pesos GGUF cuantizados |
| Licencia | Apache 2.0 | No indicada en esta ficha | No indicada en esta ficha |
| Cobertura | 52 capas en dos shards | Modelo completo | Modelo completo |
| Corpus | 1M tokens multi-dominio con 10 % de 100K y marcado agéntico | No disponible | No disponible |
| Uso principal | PTQ reutilizable con Hessianos completos | Inferencia y punto de partida para cuantizar | Inferencia con menor huella |

No se dispone de datos comparativos de rendimiento ni de otros repositorios de mapas de calibración equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo ejecutable: sin pesos no permite inferencia ni evaluación directa.
- Sesgos conocidos: no disponibles; el corpus de calibración se describe por dominios pero no se detalla su composición ni equilibrado lingüístico.
- Riesgo de alucinación: no disponible, no se publican evaluaciones.
- Contexto e idioma: el modelo no declara idiomas soportados ni longitud de contexto; el corpus de calibración solo incluye un 10 % de 100K tokens, de modo que los mapas pueden estar sesgados hacia esa proporción.
- Licencia Apache 2.0: permisiva para uso comercial, pero el autor no publica condiciones adicionales sobre la procedencia del modelo base ni del corpus de calibración.
- Compatibilidad estricta: los mapas están atados al layout y a la huella de cabecera de `Muse-Glimmer-1.5-30B-BF16.gguf` de `unsloth/Muse-Glimmer-1.5-30B-GGUF`; usarlos con otro fichero o revisión puede invalidar la calibración.
- Requiere reconstruir los shards con `cat` y verificar los SHA-256 antes de pasarlos a la herramienta; un trozo corrupto invalida silenciosamente la cuantización.
- Repositorio sin descargas ni "me gusta" en el momento de la consulta, sin pipeline declarado y sin fecha de revisión posterior: madurez y mantenimiento no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/jakeatx/Muse-Glimmer-1.5-30B-ampcal-v2
- Modelo base referenciado (GGUF BF16): `unsloth/Muse-Glimmer-1.5-30B-GGUF` (nombre citado en la model card; sin URL directa en la información disponible)
- Paper, blog, repositorio de código y demo: no disponibles.
