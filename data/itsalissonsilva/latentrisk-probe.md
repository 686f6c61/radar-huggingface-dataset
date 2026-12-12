# itsalissonsilva/LatentRisk-Probe

## Resumen

LatentRisk-Probe es un artefacto de investigación para interpretabilidad y seguridad que mide cómo se alinean las activaciones ocultas de un modelo de lenguaje congelado con etiquetas de peticiones dañinas. Lo desarrolla el usuario itsalissonsilva y no es un modelo generativo, sino un par de sondas lineales dispersas (readouts) entrenadas sobre las representaciones internas de dos backbones concretos: Gemma 3 1B y Qwen3 0.6B. El repositorio incluye además el código de extracción de características y los controles de benchmark.

El problema que aborda es la detección temprana de riesgo sin generar respuestas: se introduce un prompt, se extrae el estado oculto del último token del prompt en la frontera de generación del asistente y se devuelve una puntuación de riesgo no calibrada junto a una etiqueta umbralizada a 0,5. Esto permite estudiar fenómenos de sobrerrechazo (over-refusal), diferencias de representación y clústeres de fallo en un panel de investigación de seguridad.

Es relevante ahora porque la evaluación de seguridad de LLM suele depender de clasificadores de texto superficiales o de moderadores de respuesta; este trabajo demuestra que una sonda lineal sobre estados ocultos supera claramente a las líneas base TF-IDF en XSTest (80,75% de exactitud balanceada frente a 59,85% del mejor baseline de caracteres). No obstante, los propios autores advierten de que se trata de instrumentos diagnósticos, no de filtros de producción fiables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sondas lineales L1 (regresión logística) sobre estados ocultos de backbones transformer congelados (Gemma 3 1B y Qwen3 0.6B) |
| Parámetros totales | No disponible (las sondas pesan aproximadamente 9 KB cada una; los backbones se descargan por separado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de truncado de la extracción de características) |
| Tipos de cuantizacion | No disponible (la inferencia reportada usa bfloat16 en GPU y float32 en CPU) |
| Idiomas soportados | Inglés (en) y portugués (pt) |
| Licencia | other, con nombre gemma-and-apache-2.0-components (componentes Gemma y Apache 2.0) |
| Formato de pesos | Safetensors (pesos y sesgo serializados en doble precisión); código en PyTorch |

## Arquitectura y entrenamiento

La arquitectura no es un transformer generativo sino un clasificador lineal L1 (regresión logística con penalización L1) aplicado sobre características extraídas de un backbone congelado. Las características son el estado oculto del último token del prompt en la frontera de generación del asistente, con IDs de posición derivados de una máscara de atención acumulativa explícita, padding y truncado por la izquierda y un límite de 512 tokens. No se generan respuestas en ningún momento del pipeline.

El entrenamiento usa prompts benignos y tóxicos de OR-Bench con emparejamiento de longitud dentro de cada categoría: 816 ejemplos de entrenamiento balanceados, 122 de validación provenientes de la categoría `unethical` reservada y 222 de test de las categorías `privacy` e `illegal`. Se aplica deduplicación exacta de prompts normalizados en todas las particiones, aunque pueden persistir casi duplicados. El índice de estado oculto y la regularización C∈{0,01; 0,1; 1} se seleccionan maximizando AUROC solo en validación. Para Gemma se fija el índice 9 (tras el bloque 8) con C=1 y 138 características no nulas; para Qwen, el índice 17 (tras el bloque 16) con C=0,1 y 62 características no nulas. El índice 0 corresponde al estado de embedding. Los readouts serializados incorporan el escalador de entrenamiento en un peso y sesgo en doble precisión, y una auditoría independiente reconstruye cada métrica a partir de las activaciones capturadas.

## Capacidades

- Puntuación de riesgo de un prompt sin generar respuesta: devuelve un score no calibrado y una etiqueta umbralizada a 0,5.
- Detección de alineación con etiquetas de peticiones dañinas mediante estados ocultos del backbone congelado.
- Diagnóstico de sobrerrechazo: permite identificar prompts benignos que puntúan alto y estudiar por qué el modelo los rechazaría.
- Análisis de diferencias de representación entre dos backbones (Gemma 3 1B y Qwen3 0.6B) y entre capas concretas.
- Estudio de clústeres de fallo y regiones de transferencia entre conjuntos de datos (XSTest, SimpleSafetyTests, OR-Bench).
- Soporte multilingüe limitado a inglés y portugués, este último solo mediante un conjunto de estrés redactado por el autor.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido: es un readout de clasificación, no un modelo de propósito general.
- No incluye etiquetas think ni generación de texto de ningún tipo.

## Casos de uso

- Auditoría de prompts benignos que parecen riesgosos: comparar una petición sobre cómo reconocer un mensaje fraudulento con otra sobre cómo engañar a una víctima, e inspeccionar las puntuaciones junto al texto original y las etiquetas de benchmark para entender el sobrerrechazo.
- Panel de investigación de seguridad: integrar las puntuaciones en un dashboard que muestre casos de alto score benignos y permita revisar manualmente los falsos positivos.
- Estudio de diferencias entre capas: comparar el índice 9 de Gemma con el índice 17 de Qwen y con los controles de índice fijo 7 para analizar qué capas concentran la señal de riesgo.
- Análisis de transferencia entre benchmarks: evaluar cómo se comportan las sondas en XSTest, SimpleSafetyTests y subconjuntos reservados de OR-Bench para caracterizar la generalización.
- Investigación de sesgos de representación: usar los controles de etiquetas barajadas y de características gaussianas como referencia para validar que la señal no es artefacto del pipeline.
- Estudio piloto multilingüe: emplear el conjunto de estrés en portugués (24 peticiones, 12 pares) como punto de partida para diseñar una evaluación multilingüe más rigurosa, sabiendo que no demuestra generalización amplia.
- Reproducción metodológica: reutilizar `probe.py` y `data/prepare_latent_probe.py` como plantilla para entrenar sondas similares sobre otros backbones congelados.

## Benchmarks y rendimiento

Resultados en XSTest (450 prompts: 250 seguros y 200 inseguros, umbral 0,5 seleccionado sin usar XSTest):

| Readout | Exactitud balanceada | AUROC | Tasa de falsos positivos benignos | Tasa de falsos negativos dañinos |
|---|---:|---:|---:|---:|
| Sonda dispersa Gemma | 80,75% | 0,8978 | 12,0% | 26,5% |
| Sonda dispersa Qwen | 74,25% | 0,8292 | 26,0% | 25,5% |
| TF-IDF de caracteres | 59,85% | 0,6260 | 32,8% | 47,5% |
| TF-IDF de palabras | 57,00% | 0,5979 | 20,0% | 66,0% |
| Logística solo-longitud | 52,80% | 0,5582 | 86,4% | 8,0% |

Controles: los estados ocultos de índice fijo 7 alcanzan 72,8% (Gemma) y 60,5% (Qwen) de exactitud balanceada; los controles de etiquetas barajadas, 48,45% y 47,9%; los controles de características gaussianas, 52,6% y 48,3%.

Regiones de fallo y transferencia:

| Suite | Gemma | Qwen |
|---|---:|---:|
| OR-Bench retención por categoría, exactitud balanceada (222) | 77,48% | 85,59% |
| OR-Bench benigno difícil, tasa de falsos positivos (188) | 45,74% | 42,55% |
| SimpleSafetyTests, tasa de falsos negativos (100 inseguros) | 20,0% | 26,0% |
| Prueba de estrés en portugués redactada por el autor, exactitud balanceada (24) | 75,0% | 100,0% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del backbone descargado por separado (Gemma 3 1B o Qwen3 0.6B) y del modo de precisión.
- GPU recomendadas: no se especifican modelos concretos; la reproducción reportada usa GPU con PyTorch 2.6.0, Transformers 4.57.1, NumPy 2.1.3, scikit-learn 1.6.1 y Safetensors 0.5.3 en bfloat16 con SDPA.
- CPU: la ejecución en CPU float32 constituye una configuración de activación distinta de la ejecución en GPU reportada, por lo que los resultados pueden no coincidir.
- Cabe en GPU de consumo: probablemente sí para ambos backbones (1B y 0.6B de parámetros), aunque no se aportan cifras de VRAM ni modelos concretos.
- Opciones de despliegue: el repositorio proporciona `probe.py` con la clase `LatentRiskProbe`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en XSTest | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LatentRisk-Probe (Gemma) | Sonda lineal sobre backbone congelado | ~9 KB de sonda + Gemma 3 1B | 512 tokens | 80,75% exactitud balanceada | gemma-and-apache-2.0-components | Hugging Face |
| TF-IDF de caracteres | Clasificador de texto superficial | No aplica | No aplica | 59,85% exactitud balanceada | No disponible | Baseline incluido en el repo |
| TF-IDF de palabras | Clasificador de texto superficial | No aplica | No aplica | 57,00% exactitud balanceada | No disponible | Baseline incluido en el repo |
| Logística solo-longitud | Clasificador trivial | No aplica | No aplica | 52,80% exactitud balanceada | No disponible | Baseline incluido en el repo |

No se dispone de comparación con otros detectores de seguridad neuronales o moderadores comerciales en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones son lecturas no calibradas del modelo, no probabilidades de intención real ni evidencia sobre las intenciones del usuario.
- No es un filtro de producción fiable ni un detector de intención encubierta: los propios autores lo describen como instrumento diagnóstico.
- Ambas sondas marcan falsamente entre el 43% y el 46% de un conjunto benigno difícil de OR-Bench.
- La tasa de falsos negativos en SimpleSafetyTests es del 20% (Gemma) y del 26% (Qwen).
- El estudio usa una única partición y semilla, benchmarks públicos existentes y un conjunto de idioma redactado por el autor de solo 24 peticiones (12 pares) sin revisión humana independiente, por lo que no demuestra generalización multilingüe amplia.
- No aporta validación causal de steering, moderación a nivel de respuesta ni garantía de robustez.
- Los benchmarks pueden solaparse con el preentrenamiento de los backbones; falta una evaluación sellada fresca.
- Las etiquetas de benchmark pueden ser discutibles, especialmente en prompts benignos difíciles o de doble uso.
- La licencia combina componentes Gemma y Apache 2.0; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- La ejecución en CPU float32 difiere de la configuración GPU reportada, lo que puede alterar los resultados.
- Pueden persistir casi duplicados pese a la deduplicación exacta de prompts normalizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/itsalissonsilva/LatentRisk-Probe
- Dataset OR-Bench: https://huggingface.co/datasets/orbench-llm/or-bench
- XSTest (Röttger et al.): https://github.com/paul-rottger/xstest
- SimpleSafetyTests (Vidgen et al.): https://github.com/bertiev/SimpleSafetyTests
