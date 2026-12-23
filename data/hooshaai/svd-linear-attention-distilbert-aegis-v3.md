# Hooshaai/svd-linear-attention-distilbert-aegis-v3

## Resumen

`Hooshaai/svd-linear-attention-distilbert-aegis-v3` es un checkpoint de DistilBERT base uncased sometido a un proceso de compresión post-entrenamiento mediante factorización SVD de las proyecciones de atención (Q, K, V, O), con el objetivo de reducir la huella del modelo manteniendo la representación aprendida. Lo publica el autor Hooshaai bajo licencia MIT y está orientado a clasificación de texto en inglés (`pipeline_tag: text-classification`), tomando como referencia el conjunto de datos GLUE.

El modelo parte de la arquitectura DistilBERT (6 capas de transformer, 12 cabezas de atención, dimensión oculta de 768) y aplica una descomposición por valores singulares con asignación simétrica de la raíz de los valores singulares para preservar la estabilidad numérica en FP16. La model card lo etiqueta como "v3" de un pipeline de compresión propio, pero no aporta métricas cerradas: la mayoría de los campos de rendimiento aparecen como "N/A" o "no disponible".

Su relevancia es metodológica más que de producto: sirve como ejemplo reproducible de factorización SVD aplicada a modelos encoder pequeños, con un script de carga mínimo. No obstante, el repositorio tiene un tamaño de 0,0 GB y no se declara el número de parámetros resultantes, por lo que debe tratarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT): 6 capas, 12 cabezas, 768 de dimensión oculta |
| Parametros totales | 66.955.779 (antes de factorizar); después: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens; no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`); el repositorio no publica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT base uncased, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta 768, entrenado originalmente mediante destilación de BERT. Sobre ese backbone, el autor aplica una etapa de factorización SVD a las proyecciones de atención Q, K, V y O, sustituyéndolas por factores de rango adaptativo. La asignación simétrica de la raíz de los valores singulares (√Σ) se presenta como mecanismo para mantener la estabilidad numérica en FP16 sin perder rango de representación.

No se documentan datos de entrenamiento propios, número de tokens, composición del dataset, ni fases de RLHF o DPO. El único conjunto de datos referenciado es GLUE, usado como banco de evaluación. Tampoco se especifica el rango de truncado aplicado ni el ratio de compresión efectivo: la tabla declara un ratio de 1,00x y un rango "adaptativo", lo que no permite verificar la reducción real de parámetros.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Codificación de secuencias mediante representaciones contextuales de DistilBERT.
- Evaluación sobre tareas de GLUE (el autor declara métricas de accuracy y F1, aunque sin valores numéricos publicados).
- Carga mediante `transformers` y `huggingface_hub` con un `state_dict` de PyTorch.
- No se declara soporte de generación de texto, tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se declara capacidad multilingüe: solo inglés.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto: el modelo puede recibir textos en inglés y devolver una etiqueta de polaridad, aprovechando el backbone DistilBERT y su entrenamiento de referencia en GLUE (SST-2).
- Detección de spam o contenido tóxico en foros: al ser un encoder pequeño, permite inferencia de baja latencia sobre lotes grandes de mensajes en inglés.
- Enrutado de tickets de soporte: clasificación de consultas entrantes en categorías predefinidas antes de asignarlas a un agente humano.
- Filtrado de comentarios en pipelines de moderación: integración como paso previo a modelos generativos más costosos, reduciendo el volumen que llega a etapas posteriores.
- Etiquetado de datos para entrenamiento: uso como anotador automático de corpus en inglés para generar conjuntos de entrenamiento de clasificadores mayores.
- Investigación sobre compresión de modelos: el checkpoint sirve como referencia reproducible para comparar técnicas de factorización SVD frente a destilación o pruning en encoders pequeños.
- Evaluación de robustez numérica en FP16: la asignación simétrica √Σ permite estudiar la degradación de precisión al factorizar proyecciones de atención.

## Benchmarks y rendimiento

La model card incluye una tabla con métricas, pero los valores medidos están marcados como "N/A" y solo se aportan referencias del modelo denso base.

| Metrica | Valor medido | Baseline denso | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructural |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks con valores numéricos verificables en la información disponible. Las cifras de baseline (~82 % de accuracy, ~0,8190 de F1) corresponden al modelo denso de referencia, no al checkpoint factorizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la model card cita 420,0 MB de VRAM pico para el baseline denso.
- GPU recomendadas: no se especifican. Por el tamaño del backbone (DistilBERT base, ~67 M de parámetros), cabe en cualquier GPU consumer con al menos 2 GB de VRAM.
- Cabe en GPU consumer: sí, previsiblemente en GTX 1060, RTX 2060, RTX 3060, RTX 4090 y similares, aunque el autor no lo confirma.
- Opciones de despliegue: carga mediante `transformers` y `huggingface_hub`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El formato de pesos es `weights.pt`, no safetensors ni GGUF.
- Latencia y throughput: no disponibles; la tabla de la model card los marca como "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-aegis-v3 | 66.955.779 antes de factorizar; después no disponible | no disponible | Sin métricas numéricas publicadas | MIT | Hugging Face |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | GLUE ~82 % accuracy (referencia del autor) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | GLUE superior a DistilBERT en tareas estándar | Apache 2.0 | Hugging Face |
| MiniLM-L6-H384 | 22,7 M | 512 tokens | GLUE competitivo con DistilBERT | MIT | Hugging Face |

La comparativa se limita a modelos encoder pequeños de clasificación en inglés. No se dispone de datos de rendimiento del checkpoint factorizado que permitan afirmar equivalencia con el baseline.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de DistilBERT base uncased, entrenado con corpus web en inglés; no se documenta análisis de sesgo.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí puede producir clasificaciones erróneas en dominios fuera de GLUE.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no se declara explícitamente en la ficha.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar la licencia del modelo base (DistilBERT, Apache 2.0) y las condiciones de GLUE.
- Caveat importante para producción: la model card no publica métricas numéricas del checkpoint factorizado, el número de parámetros tras la compresión ni el rango SVD aplicado. El ratio de compresión declarado es 1,00x, lo que sugiere que la reducción efectiva no está cuantificada.
- El repositorio tiene un tamaño de 0,0 GB y solo 11 descargas, sin likes; la verificación "PASS" del badge no está respaldada por datos reproducibles en la ficha.
- El formato de pesos es `weights.pt`, no safetensors, lo que requiere `torch.load` y no ofrece las garantías de seguridad de safetensors.
- La cita BibTeX referencia un artículo de 2026 sin identificador arXiv ni enlace verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-aegis-v3
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
