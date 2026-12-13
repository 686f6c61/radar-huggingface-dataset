# anilkay/Anil-Bilge-9B-TR-Summarizer-0.1

## Resumen

Anil-Bilge-9B-TR-Summarizer-0.1 es un modelo experimental de resumen abstractivo en turco, obtenido mediante un ajuste fino supervisado (QLoRA/SFT) sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El ajuste lo firma Anil Kaynar como proyecto independiente, sin respaldo ni certificación de TÜBİTAK. El modelo cuenta con aproximadamente 9.031 millones de parámetros (9B) y se distribuye en formato safetensors en BF16, con un repositorio de 18,1 GB.

Su propósito es generar resúmenes concisos en turco, especialmente de artículos periodísticos. El entrenamiento se realizó con 5.000 muestras (4.500 de LR-Sum turco y 500 del dataset sintético Turkish Structured Summarization 1.5M), una sola época, rango LoRA 16 y longitud máxima de secuencia de 2048 tokens. Es relevante como ejemplo de ajuste eficiente (QLoRA en 4 bits sobre una única NVIDIA L4 de 24 GB en unas dos horas) aplicado a una tarea concreta de PLN en turco, un idioma con menos recursos que el inglés.

La versión 0.1 es claramente preliminar: la evaluación se limita a cinco textos generados manualmente, sin benchmarks estandarizados publicados. Está pensado para investigación en resumen abstractivo y experimentación con ajuste fino, no como asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3, segun tag del repositorio; detalles de la base no disponibles) |
| Parametros totales | 9.031.693.312 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como contexto nativo; entrenamiento con longitud maxima de secuencia de 2048 tokens |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); pesos distribuidos en BF16; no se publican GGUF ni otras cuantizaciones |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement v1.0) |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-base, un transformer decoder-only de aproximadamente 9B parámetros; el tag del repositorio lo asocia a la familia qwen3, aunque la model card no detalla la arquitectura interna de la base. El ajuste se realizó con QLoRA: cuantización 4-bit NF4 durante el entrenamiento, rango LoRA 16, alpha 32, dropout 0,05, módulos objetivo all-linear, learning rate 1e-4 con scheduler coseno, batch efectivo de 4, optimizador Paged AdamW 8-bit y una única época sobre 5.000 muestras. El adaptador resultante se fusionó en el modelo base BF16 para permitir inferencia autónoma.

Los datos de entrenamiento combinan un 90% de LR-Sum turco (resúmenes periodísticos escritos por humanos, CC BY 4.0, del BLT Lab) y un 10% del dataset sintético Turkish Structured Summarization 1.5M (CC0 1.0). Las muestras se filtraron, deduplicaron, mezclaron y formatearon para SFT. No se menciona RLHF ni DPO. La pérdida de validación descendió de forma consistente entre los checkpoints reportados (de 1,666 a 1,606 entre los pasos 250 y 1000). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de resúmenes abstractivos en turco, orientados a estilo periodístico y conciso.
- Resumen de textos cortos con el formato de prompt indicado: "Aşağıdaki metni özetle: {text} Özet:".
- Generación determinista recomendada (do_sample=False, max_new_tokens=192), lo que favorece la reproducibilidad.
- Terminación controlada: en la evaluación preliminar, las cinco generaciones finalizaron con token EOS.
- Capacidad multilingüe: no disponible; solo se declara turco.
- Tool calling / function calling: no disponible; no se documenta.
- Soporte de agentes o razonamiento multi-paso: no disponible; el autor indica explícitamente que no es un asistente conversacional general.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Resumen de noticias en turco: el modelo se entrenó mayoritariamente con LR-Sum, un corpus de noticias con resúmenes humanos, por lo que encaja en la generación de sumarios breves de artículos periodísticos.
- Enriquecimiento de agregadores de noticias: integración en un pipeline que reciba el cuerpo de la noticia y genere un resumen de una o dos frases para listados o boletines, con revisión posterior.
- Investigación en resumen abstractivo: uso como línea base ajustada en turco para comparar estrategias de SFT, prompts o datasets en experimentos académicos.
- Experimentación con ajuste fino eficiente: el modelo sirve como referencia reproducible de un flujo QLoRA completo (4-bit NF4, rango 16, una L4 de 24 GB, dos horas), útil para replicar la metodología con otros idiomas o dominios.
- Preprocesado de corpus turcos: generación de resúmenes automáticos de documentos para indexación o búsqueda semántica, siempre con verificación humana de cifras y entidades.
- Prototipado de productos de PLN en turco: validación rápida de la viabilidad de un resumen automático antes de invertir en un modelo mayor o en datos propios, dado su bajo coste de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única evaluación es preliminar y manual: cinco textos periodísticos turcos generados de forma independiente (tecnología, economía, ciencia, medio ambiente y educación), con terminación EOS en los cinco casos, una media de 15,8 tokens generados (incluido EOS) y una captura general del tema principal con omisión frecuente de detalles numéricos. El autor advierte que estos resultados no constituyen un benchmark exhaustivo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 18 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB.
- VRAM estimada con cuantización de 8 bits: aproximadamente 9-10 GB para pesos; en 4 bits, en torno a 5-6 GB, aunque no se publican pesos cuantizados oficiales y habría que generarlos.
- GPU recomendadas: NVIDIA L4 (24 GB, la empleada en entrenamiento), A100, H100 o RTX 4090 (24 GB) para BF16.
- GPU de consumo: cabe en RTX 4090 y, con cuantización, en tarjetas de 8-12 GB, siempre que se generen los pesos cuantizados.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag text-generation-inference y endpoints_compatible); llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles; solo se conoce la duración del entrenamiento (unas dos horas en una L4).

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. A continuación se comparan características declaradas con el modelo base y con la categoría de modelos multilingües de tamaño similar.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Anil-Bilge-9B-TR-Summarizer-0.1 | ~9B | Entrenado a 2048 tokens | bilge-community-1.0 | Resumen abstractivo en turco (ajuste QLoRA) |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | bilge-community-1.0 | Modelo base turco de propósito general |
| Qwen3 (familia, referencia de arquitectura) | Variable | no disponible | Segun variante | Generación de texto multilingüe |
| LR-Sum como referencia de tarea | No aplica (dataset) | No aplica | CC BY 4.0 | Corpus de resumen periodístico |

La comparación de rendimiento con modelos como Qwen3 o Bilge-9B-base no está disponible por ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Modelo experimental: el autor lo califica como tal y no recomienda su uso como asistente conversacional general.
- Tiende a generar resúmenes muy cortos de estilo periodístico (media de 15,8 tokens en la evaluación preliminar).
- Puede omitir información numérica importante.
- Riesgo de alucinación de hechos y entidades nombradas.
- Puede generar ocasionalmente palabras incompletas.
- El rendimiento en documentos largos y fuera de dominio no se ha evaluado de forma exhaustiva.
- Los resúmenes generados deben verificarse de forma independiente antes de su uso.
- Licencia bilge-community-1.0: uso sujeto al acuerdo de TÜBİTAK, con requisitos de uso aceptable; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial.
- El proyecto no está respaldado, certificado ni validado por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Solo idioma turco declarado; no hay evidencia de capacidades multilingües.
- Sin resultados de benchmarks estandarizados ni cuantizaciones oficiales publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anilkay/Anil-Bilge-9B-TR-Summarizer-0.1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Términos de uso: https://bilge.gov.tr/terms-of-use/
- Dataset LR-Sum: https://huggingface.co/datasets/bltlab/lr-sum
- Paper de LR-Sum: https://aclanthology.org/2023.findings-acl.427/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset Turkish Structured Summarization 1.5M: https://huggingface.co/datasets/GoktugD/turkish-structured-summarization-1.5m
- Licencia CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
