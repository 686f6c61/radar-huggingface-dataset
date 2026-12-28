# BashCache/temp-llada-instruct-wikitext-semi-2of10-snr-weighted-adapters

## Resumen

Los adaptadores `temp-llada-instruct-wikitext-semi-2of10-snr-weighted-adapters` son un conjunto de adaptadores LoRA enmascarados (r=8, alpha=32, dropout 0,1) entrenados sobre el modelo base `GSAI-ML/LLaDA-8B-Instruct` mediante un proceso de ajuste fino con poda semi-estructurada. El autor, BashCache, los ha publicado como artefacto experimental en Hugging Face con fecha del 28 de diciembre de 2026, sin descripciones ni métricas adjuntas en la model card.

El interés técnico reside en la metodología: se aplica una poda que anula 2 de cada 10 pesos de entrada consecutivos (relación keep:group = 8:10) en todas las matrices de atención y MLP, y las puntuaciones se calculan con K-FAC ponderado por relación señal-ruido (SNR) calibrado sobre WikiText-2. El entrenamiento combina WikiText-2, C4 y Alpaca, presumiblemente como datos de ajuste instructivo.

El repositorio ocupa 0,2 GB e incluye dos ficheros: `best_adapter.safetensors` (paso 3900 de 5422, seleccionado por pérdida de validación con máscara aleatoria) y `final_adapter.safetensors`. No está en formato PEFT, por lo que debe fusionarse usando la función `load_and_merge_adapters` del código de poda del autor. No hay datos publicados de benchmarks ni de licencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (r=8, alpha=32, dropout 0,1) sobre LLaDA-8B-Instruct con poda semi-estructurada 8:10 |
| Parametros totales | No disponible (adaptadores sobre un modelo base de 8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (no PEFT; requiere fusión con `load_and_merge_adapters`) |

## Arquitectura y entrenamiento

El modelo base es LLaDA-8B-Instruct (GSAI-ML), un modelo de difusión para lenguaje. Sobre él se han entrenado adaptadores LoRA enmascarados con rango 8, alpha 32 y dropout 0,1. Las posiciones podadas se mantienen a cero. La poda es semi-estructurada: en cada matriz de atención y MLP se anulan 2 de cada 10 pesos de entrada consecutivos (keep:group = 8:10). La selección de qué pesos podar se realiza mediante puntuaciones K-FAC ponderadas por SNR, calibradas sobre WikiText-2.

El ajuste fino combina WikiText-2, C4 y Alpaca. El checkpoint `best_adapter.safetensors` corresponde al paso 3900 de 5422 y se eligió por pérdida de validación con máscara aleatoria. No se especifica si hubo fases de RLHF o DPO. El autor indica que los adaptadores no están en formato PEFT y deben fusionarse con `load_and_merge_adapters` del código de poda.

## Capacidades

- No se documentan capacidades específicas en la model card más allá de las heredadas del modelo base LLaDA-8B-Instruct.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta soporte multilingüe explícito.
- No se describe ningún modo especial (thinking, visión, audio) en la información disponible.

## Casos de uso

- Investigación en poda semi-estructurada de modelos de difusión para lenguaje: los adaptadores permiten reproducir el esquema 8:10 con calibración K-FAC-SNR sobre WikiText-2 para evaluar el impacto de la poda en modelos LLaDA.
- Ablación de pérdida de validación con máscara aleatoria: el repositorio ofrece dos checkpoints (`best_adapter` en 3900 y `final_adapter` en 5422) para comparar criterios de selección.
- Experimentos de fusión de adaptadores no-PEFT: sirve como caso práctico de integración con `load_and_merge_adapters` en pipelines de investigación.
- Evaluación de degradación por poda en tareas instructivas: el ajuste con Alpaca permite medir el efecto de la poda sobre capacidades de instrucción del modelo base.
- Reproducibilidad de entrenamiento con mezcla WikiText-2/C4/Alpaca: útil como referencia metodológica en estudios de regularización y poda.
- Integración en estudios de eficiencia de adaptadores LoRA enmascarados: el repositorio aporta un ejemplo concreto de adaptadores con posiciones mantenidas a cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de adaptadores sobre un modelo de 8B, el requisito dependerá del modelo base fusionado y de la cuantización elegida.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se especifica cuantización ni footprint.
- Opciones de despliegue: no disponible; se indica únicamente que los adaptadores requieren fusión con `load_and_merge_adapters` del código de poda antes de su uso.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye referencias a modelos comparables ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No hay datos de licencia publicados; no se puede verificar si permite uso comercial.
- No hay información sobre sesgos, alucinación ni limitaciones idiomáticas.
- Los adaptadores no están en formato PEFT: una carga directa con la librería estándar PEFT no funcionará y requiere el código de poda del autor.
- La fusión con el modelo base debe realizarse con `load_and_merge_adapters`, cuya disponibilidad y mantenimiento no se garantizan.
- El autor no adjunta métricas de evaluación en la model card; el rendimiento real tras la fusión es desconocido.
- Es un artefacto experimental (nombre con prefijo `temp-`), sin garantía de estabilidad ni soporte.
- Las posiciones podadas se mantienen a cero en el adaptador; si se fusiona con un modelo base sin respetar el esquema 8:10, el comportamiento será indeterminado.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/temp-llada-instruct-wikitext-semi-2of10-snr-weighted-adapters
- Modelo base (referenciado): GSAI-ML/LLaDA-8B-Instruct
- Repositorio de adaptadores base (referenciado): BashCache/temp-llada-instruct-wikitext-semi-2of10-snr-weighted
