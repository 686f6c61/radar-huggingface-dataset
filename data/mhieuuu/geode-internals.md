# mhieuuu/geode-internals

## Resumen

geode-internals es un repositorio de artefactos de investigación publicado por el usuario mhieuuu en Hugging Face, no un modelo listo para inferencia. Contiene los "internals" pesados por ejecución (snapshots de LoRA, snapshots de ajuste fino completo, logs de gradientes y volcados de activaciones) del proyecto MARS V "Mechanistic Understanding of Elicitation vs. Teaching", cuyo código vive en el repositorio de GitHub Hieuuum/elicit-vs-teach. Funciona como complemento del repositorio `mhieuuu/geode-store`, que alberga los checkpoints finales y los manifiestos de cada ejecución.

El propósito es permitir la reproducibilidad de análisis mecanicistas: cada directorio `runs/<run_id>/` incluye pesos finales, un `manifest.json` conforme al esquema `specs/00-interfaces.md`, snapshots de adaptadores LoRA del stage objetivo, snapshots del estado base congelado sobre el que se aplican esos adaptadores, snapshots completos del padre de ajuste fino y logs prequenciales junto con normas de gradiente por paso. También incluye volcados de activaciones y resultados de análisis en parquet/csv.

La relevancia es acotada y de tipo metodológico: sirve a quienes quieran auditar o replicar los experimentos de elicitación frente a enseñanza, no a quien busque un modelo para desplegar. El repositorio ocupa 44,9 GB, la primera familia de ejecuciones es `ts38mt` y los adaptadores LoRA solo cargan mediante `geode.zoo.load_model`, porque el escalado es α/(2r) y no el α/r de PEFT. No se dispone de pipeline, licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene snapshots LoRA y checkpoints de ajuste fino; no se declara la arquitectura del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors sin variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter.safetensors de ~48 MB por snapshot LoRA; directorios completos de `save_pretrained` para los snapshots de ajuste fino) |

## Arquitectura y entrenamiento

No se documenta en la información disponible la arquitectura del modelo subyacente. Lo que sí se describe es la estructura del pipeline experimental: por cada ejecución se conservan snapshots de adaptadores LoRA del stage objetivo (unos 48 MB cada uno), el estado base congelado al que se aplican, snapshots completos del padre de ajuste fino y pesos finales duplicados desde `geode-store` por comodidad. Los adaptadores emplean un escalado α/(2r), distinto del α/r estándar de PEFT, lo que obliga a cargarlos con `geode.zoo.load_model`.

El entrenamiento se instrumenta con logs `prequential.jsonl` y `gradstats.jsonl` con normas de gradiente por paso, además de volcados de activaciones gestionados por `geode.zoo.activations`. La primera familia de ejecuciones es `ts38mt`, documentada en la sección 6.22 del archivo `EXPERIMENTS.md` del repositorio de código. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- No es un modelo desplegable: el repositorio agrupa artefactos de entrenamiento y análisis, no una API de inferencia.
- Reproducción de ejecuciones completas mediante `hf_checkpoint.py pull --run-id <id> --repo-id mhieuuu/geode-internals --with-snapshots`.
- Carga de adaptadores LoRA con escalado no estándar α/(2r) a través de `geode.zoo.load_model`.
- Análisis mecanicistas sobre snapshots intermedios: comparación entre etapas de elicitación y de enseñanza.
- Trazabilidad de gradientes paso a paso mediante `gradstats.jsonl` y evaluación prequencial con `prequential.jsonl`.
- Extracción de activaciones por ejecución para sondas e interpretabilidad.
- Resultados de análisis agregados en parquet/csv dentro de `results/`.
- No se declaran capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de elicitación frente a enseñanza: descargar una ejecución concreta con `--with-snapshots` y reconstruir la secuencia de adaptadores para verificar los resultados publicados en el proyecto MARS V.
- Auditoría de dinámica de entrenamiento: analizar `gradstats.jsonl` para detectar inestabilidades, picos de norma de gradiente o divergencias entre etapas usando los logs por paso incluidos en cada ejecución.
- Interpretabilidad de adaptadores: cargar snapshots LoRA intermedios con `geode.zoo.load_model` y comparar representaciones internas entre el estado base congelado y cada paso del stage objetivo.
- Estudios de evaluación prequencial: emplear `prequential.jsonl` para medir la evolución del rendimiento a lo largo del entrenamiento sin reejecutar el pipeline completo.
- Investigación sobre ajuste fino completo frente a LoRA: los `sft_snapshots` con directorios completos de `save_pretrained` permiten contrastar el padre de ajuste fino con los adaptadores del stage objetivo.
- Construcción de sondas lineales y análisis de activaciones: los volcados en `activations/<run_id>/` alimentan experimentos de interpretabilidad sin necesidad de instrumentar el modelo de nuevo.
- Verificación de implementaciones de escalado LoRA: útil para validar librerías propias frente al escalado α/(2r) documentado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base, que no se declara.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no determinable sin conocer el tamaño del modelo base.
- Almacenamiento: el repositorio completo ocupa 44,9 GB; conviene descargar ejecuciones individuales en lugar del repo entero.
- Despliegue: no aplica como modelo servible; los adaptadores requieren `geode.zoo.load_model` y no son compatibles directamente con PEFT, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables, dado que se trata de un repositorio de artefactos de investigación y no de un modelo con parámetros, contexto y licencia declarados.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia directa: carece de pipeline, licencia e idiomas declarados.
- La licencia no está especificada, por lo que el uso comercial queda sin marco legal claro y no debería asumirse permitido.
- Los adaptadores LoRA no cargan con PEFT estándar: el escalado es α/(2r), y usar α/r produce resultados incorrectos de forma silenciosa.
- Los pesos finales están duplicados desde `geode-store`, lo que incrementa el tamaño del repositorio y puede generar confusión sobre la fuente canónica.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.
- No hay información sobre sesgos, alucinación, cobertura idiomática ni límites de contexto del modelo subyacente.
- Los datos de activaciones y logs pueden contener información derivada del dataset de entrenamiento; conviene revisar su contenido antes de redistribuirlos.
- La reproducibilidad depende de la versión del paquete `geode` y del repositorio de código; no se documenta un versionado explícito de dependencias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mhieuuu/geode-internals
- Repositorio complementario con checkpoints finales: https://huggingface.co/mhieuuu/geode-store
- Código del proyecto: https://github.com/Hieuuum/elicit-vs-teach
