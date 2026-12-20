# Hyukkyu/RAQUEL-r9-pareto-muse-news

## Resumen

RAQUEL-r9-pareto-muse-news es un repositorio de artefactos de investigación publicado por el usuario Hyukkyu, no un modelo listo para inferencia. Contiene el archivo completo de los barridos (sweeps) de Pareto de la release r9 del proyecto RAQUEL, orientados a experimentos de *machine unlearning* sobre el conjunto de datos muse-news. Los experimentos se realizaron sobre dos modelos base: Llama-3.1-8B y Qwen3-8B-Base, ambos de aproximadamente 8.000 millones de parámetros.

El repositorio agrupa adaptadores LoRA, registros de entrenamiento, cachés de log-probabilidades y activaciones, y los resultados de 27 ejecuciones por caso y familia, cubriendo métodos de unlearning como GA, SAUL, NPO, SimNPO, IDK y RMU, además de configuraciones *source-only*, *case-1* y *case-2*. Su relevancia es metodológica: permite reproducir y auditar experimentos de olvido selectivo de conocimiento y evaluar el compromiso entre olvido y retención (frontera de Pareto).

El tamaño del repositorio (121,7 GB) refleja que almacena múltiples adaptadores, cachés y artefactos de evaluación, no pesos consolidados de un modelo final. No hay información sobre contexto, cuantización, idiomas ni benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos base: Llama-3.1-8B y Qwen3-8B-Base, transformer decoder-only) |
| Parametros totales | No disponible (aproximadamente 8.000 millones en los modelos base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (licencia personalizada del autor; condiciones no detalladas) |
| Formato de pesos | safetensors (adaptadores LoRA); el repo no incluye pesos consolidados |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: archiva adaptadores LoRA entrenados sobre Llama-3.1-8B y Qwen3-8B-Base. La estructura incluye, por familia de modelo, adaptadores de referencia en `prep/` (source-original, source-retain, case2-original, case2-retain) con logs de entrenamiento, configuraciones de batch, manifiestos de mezcla y auditorías de procedencia. También incluye cachés de log-probabilidades de olvido para NPO y activaciones de la capa 7 para RMU.

Los barridos de Pareto (`sweeps/<case>/runs/<run>/`) contienen el adaptador final y los registros de entrenamiento de cada una de las 27 ejecuciones, con checkpoints intermedios eliminados tras la evaluación. Los métodos evaluados son GA, SAUL, NPO, SimNPO, IDK y RMU, sobre los casos source-only, case-1 y case-2. El repositorio proporciona un script (`script.training.merge_lora_baseline`) para reconstruir modelos fusionados verificables mediante SHA256, y un `MANIFEST.sha256` con el hash de cada archivo.

## Capacidades

- No es un modelo de inferencia: es un archivo de artefactos de investigación sobre unlearning.
- Permite reproducir experimentos de olvido selectivo sobre Llama-3.1-8B y Qwen3-8B-Base mediante adaptadores LoRA.
- Incluye evaluación por checkpoint (decodificaciones, veredictos y juicios) empaquetada en `records.tar.gz`.
- Soporta la reconstrucción verificable de modelos fusionados a partir de adaptadores y manifiestos.
- No dispone de capacidades documentadas de tool calling, agentes, visión, audio o multilingüismo, ya que no se distribuye como modelo desplegable.

## Casos de uso

- Reproducción de experimentos de unlearning: reconstruir los modelos fusionados con el script incluido y verificar los hashes contra los manifiestos para validar resultados publicados.
- Auditoría de métodos de olvido: comparar GA, SAUL, NPO, SimNPO, IDK y RMU sobre los mismos splits congelados (seed-0) y evaluar el compromiso olvido-retención.
- Investigación en fronteras de Pareto: analizar los 27 runs por caso para estudiar qué configuraciones dominan en el eje de retención frente al de olvido.
- Desarrollo de pipelines de evaluación: reutilizar los `records.tar.gz` (plan.json, decodes, verdicts, judgments) como banco de pruebas para métricas de unlearning.
- Estudio de adaptadores LoRA: inspeccionar los adaptadores de referencia en `prep/` y sus manifiestos de mezcla para entender el efecto de la retención frente al olvido.
- Verificación de integridad de artefactos: usar `MANIFEST.sha256` y `SHA256SUMS` para validar la procedencia de splits y pesos en entornos de investigación reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye evaluaciones internas por checkpoint (decodificaciones y veredictos) en `records.tar.gz`, pero no se reportan cifras de rendimiento en la model card.

## Requisitos de hardware

- El repositorio ocupa 121,7 GB en disco; se requiere espacio equivalente para clonarlo o descargarlo completo.
- Para reconstruir y ejecutar los modelos fusionados (Llama-3.1-8B o Qwen3-8B-Base) se necesita hardware capaz de inferir modelos de 8.000 millones de parámetros.
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB; en cuantización de 4 bits, alrededor de 5-6 GB (estimación orientativa, no documentada en el repo).
- GPU recomendadas: A100, H100 o RTX 4090 para los modelos base fusionados; el entrenamiento de adaptadores LoRA puede requerir más memoria según configuración.
- Opciones de despliegue: no documentadas en el repositorio; los modelos base son compatibles con vLLM, llama.cpp, Ollama o TGI tras fusionar los adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAQUEL-r9-pareto-muse-news | No disponible (base ~8B) | No disponible | Repositorio de artefactos de unlearning | other | Hugging Face |
| Llama-3.1-8B | ~8B | 128K | Modelo base | Llama 3.1 Community License | Hugging Face |
| Qwen3-8B-Base | ~8B | No disponible en esta ficha | Modelo base | No disponible en esta ficha | Hugging Face |

La comparativa es estructural: RAQUEL no es un modelo alternativo a Llama o Qwen, sino un conjunto de adaptadores y artefactos de evaluación construidos sobre ellos. No se dispone de datos de rendimiento para comparar directamente.

## Limitaciones y advertencias

- No es un modelo desplegable: no contiene pesos consolidados ni pipeline de inferencia documentado.
- La licencia es "other" y no se detallan las condiciones de uso comercial; es necesario consultar al autor antes de cualquier uso en producción.
- No se documentan idiomas soportados, longitud de contexto ni esquemas de cuantización.
- Los checkpoints intermedios fueron eliminados tras la evaluación; solo se conservan los adaptadores finales y los registros.
- El repositorio está orientado a investigación en unlearning; su uso fuera de ese contexto no está respaldado por documentación.
- El tamaño de 121,7 GB puede dificultar la descarga y el almacenamiento en entornos con recursos limitados.
- No hay información sobre sesgos, alucinación o comportamiento en producción, ya que el material no describe un modelo de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hyukkyu/RAQUEL-r9-pareto-muse-news
- Release RAQUEL referenciada en la model card: Hyukkyu/RAQUEL-backup@e0abac8eac19 (no se proporciona URL directa en la información disponible)
