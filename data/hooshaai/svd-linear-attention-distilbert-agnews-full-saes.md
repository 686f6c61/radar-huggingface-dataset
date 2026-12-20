# Hooshaai/svd-linear-attention-distilbert-agnews-full-saes

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-saes` es un checkpoint de DistilBERT (66.955.779 parametros) sometido a un proceso de compresion post-entrenamiento mediante descomposicion en valores singulares (SVD) de las proyecciones de atencion y un modulo denominado "saes". Lo publica Hooshaai y esta pensado para tareas de clasificacion de texto en ingles, con el dataset AG News como referencia en el nombre del repositorio y GLUE como dataset declarado en los metadatos.

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer de 6 capas, 12 cabezas y dimension oculta 768. La propuesta tecnica es reducir la huella del backbone factorizando las matrices Q, K, V y O mediante SVD con asignacion simetrica de valores singulares (raiz de sigma) para mantener estabilidad numerica en FP16. Se distribuye bajo licencia MIT y con la libreria `transformers`.

Es relevante como ejemplo de investigacion en compresion de modelos y atencion lineal aplicada a un encoder pequeno, aunque la propia model card deja sin publicar las metricas finales de precision, F1, parametros tras la factorizacion y rendimiento, por lo que su evaluacion practica requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimension oculta) con factorizacion SVD de proyecciones de atencion |
| Parametros totales | 66.955.779 antes de la factorizacion; despues no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base admite hasta 512 tokens, aunque la model card no lo explicita) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch state dict); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atencion y dimension oculta 768, derivado de BERT-base mediante destilacion. Sobre ese backbone se aplica una etapa de factorizacion SVD a las proyecciones lineales de atencion (Q, K, V y O), con un rango adaptativo y una asignacion simetrica de valores singulares (raiz de sigma) para preservar la estabilidad numerica en FP16 sin perder rango de representacion. La model card denomina al modulo de compresion "saes" y lo describe como compresion post-entrenamiento con factorizacion de atencion.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo ajuste fino con RLHF o DPO. Los metadatos declaran `datasets: glue` y el nombre del repositorio menciona AG News, pero no se especifica el procedimiento de ajuste ni los hiperparametros. La model card incluye una referencia bibliografica a un articulo de 2026 sobre "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", sin enlace al paper.

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`).
- Codificacion de secuencias mediante un encoder transformer de 6 capas.
- Compresion estructural del backbone mediante factorizacion SVD de las proyecciones de atencion.
- Compatibilidad con la libreria `transformers` y con `text-embeddings-inference` segun los tags del repositorio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni uso como agente.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de titulares y noticias por categoria: el modelo esta asociado a AG News y a un pipeline de clasificacion de texto, por lo que puede emplearse para etiquetar articulos en un conjunto cerrado de categorias en ingles.
- Filtrado de contenido en pipelines de ingestion: al ser un encoder pequeno (66,9 M de parametros antes de compresion), puede ejecutarse en CPU o GPU de gama baja para descartar o etiquetar documentos antes de pasarlos a un modelo mayor.
- Clasificacion de tickets o correos en ingles: con ajuste sobre datos propios, el backbone DistilBERT sirve para enrutar solicitudes por tema con latencia baja.
- Analisis de sentimiento o deteccion de toxicidad en ingles: tareas estandar de clasificacion de texto compatibles con la arquitectura, siempre que se valide el ajuste sobre el dominio concreto.
- Experimentacion en compresion de modelos: el checkpoint sirve como referencia para reproducir la factorizacion SVD de proyecciones de atencion y medir el impacto en precision y memoria frente al DistilBERT denso.
- Base para comparativas de eficiencia: util para medir el efecto de la factorizacion en el tamano del state dict y en el consumo de VRAM frente al modelo original de 66.955.779 parametros.
- Servido como endpoint de inferencia: los tags `endpoints_compatible` y `text-embeddings-inference` indican que el repositorio esta preparado para despliegue gestionado, aunque no se aportan metricas de latencia.

## Benchmarks y rendimiento

La model card incluye una tabla de metricas, pero los valores medidos del modelo factorizado figuran como "N/A" en todos los casos. Solo se aportan referencias del modelo denso de partida.

| Metrica | Valor medido | Baseline (denso) | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representacion preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresion | 1,00x | 1,00x | Reduccion estructurada de huella |
| Parametros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros (despues) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sobrecoaste de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks con valores numericos para el modelo factorizado en la informacion disponible. El ratio de compresion declarado de 1,00x sugiere que, en el estado actual, no se ha cuantificado una reduccion efectiva de parametros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo factorizado. Como referencia, la model card cita 420,0 MB de VRAM pico para el modelo denso de 66.955.779 parametros.
- GPU recomendadas: no se especifican. Por tamano, un modelo de ~67 M de parametros en FP32 ocupa del orden de 268 MB en pesos, y en FP16 alrededor de 134 MB, por lo que cabe en cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM; no se aportan mediciones concretas.
- Opciones de despliegue: `transformers` (carga mediante `hf_hub_download` y `torch.load` del archivo `weights.pt`), `text-embeddings-inference` y endpoints compatibles segun los tags. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la tabla de la model card los deja como "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-saes | 66.955.779 antes de factorizar; despues no disponible | No disponible (base DistilBERT: hasta 512) | MIT | Compresion SVD post-entrenamiento, sin metricas finales publicadas |
| distilbert/distilbert-base-uncased | 66.955.779 | Hasta 512 tokens | Apache 2.0 | Modelo base original, ampliamente validado en GLUE |
| bert-base-uncased | ~110 M | Hasta 512 tokens | Apache 2.0 | Encoder BERT de referencia, mayor coste computacional |
| MiniLM-L6 (p. ej. sentence-transformers) | ~22,7 M | Hasta 512 tokens | Apache 2.0 | Alternativa mas ligera para clasificacion y embeddings |

La comparativa se limita a datos de arquitectura y licencia; no hay resultados de benchmarks del modelo factorizado que permitan comparar rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- La model card no publica accuracy, F1, numero de parametros tras la factorizacion, VRAM pico ni throughput del modelo comprimido: todos figuran como "N/A".
- El ratio de compresion declarado es 1,00x, lo que indica que no se ha demostrado una reduccion efectiva del tamano del modelo.
- El modelo solo declara soporte de ingles (`en`); no hay evidencia de rendimiento multilingue.
- El repositorio tiene 0 descargas y 0 likes, sin historial de validacion por parte de la comunidad.
- El tamano del repositorio figura como 0.0 GB, lo que puede indicar que los pesos no estan subidos o que la medicion no es fiable; conviene verificar la disponibilidad de `weights.pt` antes de usarlo.
- El codigo de ejemplo de la model card carga un state dict con `torch.load`, no un modelo listo para `from_pretrained`; es necesario reconstruir la arquitectura factorizada para la inferencia.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un encoder de clasificacion, el riesgo se limita a etiquetas incorrectas, no a generacion de texto.
- La licencia MIT permite uso comercial, pero no hay garantias de rendimiento ni soporte del autor.
- La referencia bibliografica citada (arXiv preprint, 2026) no incluye enlace ni identificador verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-saes
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- No se han encontrado otros enlaces (paper, blog, demo o repositorio de codigo) en la informacion disponible.
