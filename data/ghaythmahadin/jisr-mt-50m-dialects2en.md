# GhaythMahadin/Jisr-MT-50M-Dialects2En

## Resumen

Jisr-MT-50M-Dialects2En es un modelo de traducción automática neuronal especializado en la conversión de 13 dialectos del árabe al inglés. Lo desarrolla GhaythMahadin (publicado bajo la organización oddadmix) y se construye mediante ajuste fino del modelo base Jisr-MT-50M, un MarianMT de 49 millones de parámetros. El problema que aborda es concreto: los sistemas de traducción convencionales rinden mal con árabe dialectal, y los modelos frontera de gran tamaño comprenden estos dialectos pero no siempre los traducen con fidelidad.

La relevancia del modelo reside en su relación entre tamaño y rendimiento. Con 48.172.288 parámetros (aproximadamente 49M), alcanza el 76,2% de la calidad del modelo de 12B que generó sus datos de entrenamiento (gemma-4-12B-it) y el 82% de gpt-5.1 en el benchmark UBC-NLP/alexandria, con una ventana de contexto propia de la arquitectura Marian (no documentada en la información disponible). El entrenamiento completo requirió 23 minutos en una sola GPU.

Arquitectura encoder-decoder de tipo transformer (Marian), licencia Apache 2.0, pesos en safetensors y soporte para los 13 dialectos árabes listados más árabe estándar e inglés. Es un modelo unidireccional: solo traduce de árabe (dialectal o estándar) a inglés, sin dirección inversa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parametros totales | 48.172.288 (~49M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors en bf16/fp32; no se documentan GGUF ni otras) |
| Idiomas soportados | ar, en, arz, ary, arq, aeb, ayl, acm, apc, ajp, ars, afb, apd, acq (13 dialectos árabes + árabe estándar + inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un MarianMT, arquitectura transformer encoder-decoder diseñada originalmente para traducción automática. Se inicializa desde Jisr-MT-50M (49M parámetros, 29,35 BLEU en árabe estándar a inglés) y se ajusta con 1.654.567 filas: 1.272.744 pares dialecto-inglés en 13 dialectos más 381.823 pares de árabe estándar a inglés como replay (factor 0,3×). El entrenamiento consistió en 1 época, 25.852 pasos, batch size 64, learning rate 3e-4 con schedule coseno y precisión bf16, completado en 23 minutos en una sola GPU.

La innovación técnica clave es el uso de destilación a nivel de secuencia: los objetivos ingleses fueron generados por gemma-4-12B-it a partir de transcripciones ASR de habla real (el lado fuente es humano, el lado destino es sintético). Según el autor, esta configuración funciona mucho mejor que la dirección inversa (inglés a dialecto) porque el ruido en la fuente cuesta menos que el ruido en el destino: el modelo nunca tiene que reproducir la traducción automática, solo aprender a mapear hacia ella. El modelo requiere una única etiqueta obligatoria, `>>eng<<`, y no emplea etiquetas por dialecto: infiere el dialecto del propio texto de entrada.

## Capacidades

- Traducción de 13 dialectos árabes al inglés: sirio, sudanés, saudí, libanés, tunecino, palestino, egipcio, yemení, libio, marroquí, y otros tres dialectos incluidos en la lista de idiomas.
- Traducción de árabe estándar moderno (MSA) a inglés, aunque con degradación respecto al modelo base (ver limitaciones).
- Inferencia automática del dialecto sin etiqueta específica por dialecto.
- Generación de texto de traducción con beam search (el autor reporta resultados con beam 4).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No soporta visión ni audio.
- Modelo unidireccional: no traduce de inglés a árabe.

## Casos de uso

- Traducción de contenido en redes sociales: el modelo convierte publicaciones y comentarios en dialectos árabes (egipcio, marroquí, levantino) a inglés para moderación o análisis de sentimiento, aprovechando que infiere el dialecto sin etiqueta previa.
- Subtitulado y localización de medios audiovisuales: integrado en un pipeline que recibe transcripciones ASR de habla dialectal y genera subtítulos en inglés, con la ventaja de que el modelo fue entrenado precisamente sobre transcripciones ASR humanas.
- Atención al cliente multilingüe: procesamiento de mensajes de usuarios en dialectos árabes para enrutarlos o responderlos en inglés, con un coste computacional mínimo (49M parámetros) que permite desplegarlo en CPU.
- Análisis de inteligencia de fuentes abiertas: traducción de conversaciones y documentos en dialectos regionales (sudanés, yemení, libio) a inglés para analistas que no dominan esos dialectos.
- Investigación lingüística y sociolingüística: generación de traducciones de referencia en inglés para corpus dialectales, útil para estudiar variación dialectal o construir datasets paralelos.
- Despliegue en entornos con recursos limitados: al caber en cualquier GPU consumer e incluso en CPU, sirve para traducción por lotes en servidores modestos o dispositivos edge donde un modelo de 12B no es viable.
- Preprocesamiento en pipelines de NLP: traducción previa al inglés de textos dialectales para alimentar modelos downstream (clasificadores, RAG) que solo operan en inglés.

## Benchmarks y rendimiento

Resultados en los splits de test de UBC-NLP/alexandria con beam 4, métrica chrF++:

| Dialecto | Base 49M | Este modelo | Ganancia | gemma-4-12B | % del profesor |
|---|---|---|---|---|---|
| Sirio | 37,19 | 51,48 | +14,29 | 64,52 | 79,8% |
| Sudanés | 35,38 | 47,79 | +12,40 | 57,60 | 83,0% |
| Saudí | 38,90 | 47,53 | +8,64 | 63,16 | 75,3% |
| Libanés | 31,11 | 46,34 | +15,23 | 55,72 | 83,2% |
| Tunecino | 32,34 | 46,19 | +13,85 | 64,42 | 71,7% |
| Palestino | 34,33 | 46,15 | +11,81 | 55,71 | 82,8% |
| Egipcio | 32,72 | 45,11 | +12,39 | 61,08 | 73,9% |
| Yemení | 34,34 | 43,88 | +9,55 | 57,36 | 76,5% |
| Libio | 32,65 | 41,50 | +8,85 | 53,17 | 78,1% |
| Marroquí | 25,71 | 40,60 | +14,89 | 55,69 | 72,9% |
| Media ponderada | 32,66 | 45,29 | +12,63 | 59,46 | 76,2% |

Comparación con modelos frontera (200 turnos por dialecto, chrF++):

| Dialecto | Este modelo (49M) | gpt-5.1 | gemma-4-12B | % de gpt-5.1 |
|---|---|---|---|---|
| Libanés | 46,34 | 53,16 | 55,72 | 87% |
| Palestino | 46,15 | 53,25 | 55,71 | 87% |
| Sudanés | 47,79 | 55,23 | 57,60 | 87% |
| Sirio | 51,48 | 59,80 | 64,52 | 86% |
| Libio | 41,50 | 49,55 | 53,17 | 84% |
| Yemení | 43,88 | 52,86 | 57,36 | 83% |
| Saudí | 47,53 | 57,68 | 63,16 | 82% |
| Egipcio | 45,11 | 56,44 | 61,08 | 80% |
| Tunecino | 46,19 | 59,44 | 64,42 | 78% |
| Marroquí | 40,60 | 52,61 | 55,69 | 77% |
| Media ponderada | 45,29 | 55,48 | 59,46 | 82% |

En FLORES+ devtest (MSA árabe a inglés, 1.012 frases), el modelo pierde calidad respecto al base: BLEU 23,18 frente a 29,35 (−6,17), chrF 52,59 frente a 57,86 (−5,27) y chrF++ 50,65 frente a 55,87 (−5,22).

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 para los 49M de parámetros (0,2 GB de pesos en el repo), y menos aún en bf16 o fp16.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama baja lo ejecutan sin problema.
- Cabe en cualquier GPU consumer, incluidas las de gama de entrada, y también en CPU con latencia aceptable para traducción por frases.
- Opciones de despliegue: transformers (MarianMTModel), endpoints compatibles según los tags del repo; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento de 1 época completa requirió 23 minutos en una sola GPU, lo que da una idea del reducido coste computacional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | chrF++ medio (dialectos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jisr-MT-50M-Dialects2En | 49M | No disponible | 45,29 | Apache 2.0 | Hugging Face |
| Jisr-MT-50M (base) | 49M | No disponible | 32,66 | Apache 2.0 | Hugging Face |
| gemma-4-12B-it | 12B | No disponible | 59,46 | No disponible en la información | Modelo del profesor |
| gpt-5.1 | No disponible | No disponible | 55,48 | Propietaria | API |

El modelo base Jisr-MT-50M es la referencia directa de partida; la mejora media es de +12,63 chrF++ en dialectos, a costa de una pérdida de 6,17 BLEU en árabe estándar. Frente a gemma-4-12B-it, el modelo alcanza el 76,2% de su rendimiento con 1/245 del tamaño. Frente a gpt-5.1, alcanza el 82% de media, con un rango de 77% a 87% según el dialecto.

## Limitaciones y advertencias

- Pérdida de calidad en árabe estándar moderno: −6,17 BLEU y −5,22 chrF++ en FLORES+ devtest respecto al modelo base. El autor recomienda usar Jisr-MT-50M para MSA y este modelo solo para dialectos.
- El replay de MSA al 0,3× resultó insuficiente para evitar el olvido catastrófico; el autor sugiere que una futura ejecución debería probar 1×.
- Modelo unidireccional: no existe dirección inglés a árabe.
- La etiqueta `>>eng<<` es obligatoria; sin ella el comportamiento no está documentado.
- Los objetivos de entrenamiento son traducciones generadas por gemma-4-12B-it, no traducciones humanas, lo que puede introducir sesgos de estilo del modelo profesor.
- Riesgo de alucinación inherente a los modelos de traducción neuronal, especialmente con entradas ruidosas o fuera de dominio.
- Cobertura dialectal desigual: el rendimiento varía de 40,60 (marroquí) a 51,48 (sirio) en chrF++, con porcentajes del profesor entre 71,7% y 83,2%.
- No se documentan sesgos específicos de género, registro o contenido en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni evaluaciones de robustez en producción.
- Sin datos publicados sobre longitud de contexto máxima, cuantizaciones soportadas ni latencia, lo que dificulta planificar despliegues con requisitos estrictos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/Jisr-MT-50M-Dialects2En
- Modelo base: https://huggingface.co/oddadmix/Jisr-MT-50M
- Modelo relacionado (inglés a marroquí): https://huggingface.co/oddadmix/Jisr-MT-50M-Moroccan
- Modelo relacionado (destilación 15M): https://huggingface.co/oddadmix/Jisr-15M-distill
- Dataset de entrenamiento: oddadmix/dialectal-arabic-english-parallel (referenciado en la model card)
- Benchmark UBC-NLP/alexandria (referenciado en la model card)
