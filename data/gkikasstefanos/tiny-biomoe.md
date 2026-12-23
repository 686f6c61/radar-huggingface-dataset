# gkikasstefanos/Tiny-BioMoE

## Resumen

Tiny-BioMoE es un modelo de extracción de características (embeddings) para señales biomédicas desarrollado por Stefanos Gkikas, Ioannis Kyprakis y Manolis Tsiknakis, presentado en el ICMI '25 Companion (ACM). Convierte una representación visual de una bioserial (ECG, EMG o EEG) de 224x224 píxeles en un vector de 192 dimensiones, y está pensado como pieza ligera para pipelines de análisis de bioseriales donde el coste computacional importa.

El modelo combina dos encoders de arquitectura Vision Transformer con un total de 7,34 millones de parámetros y 3,04 GFLOPs de cómputo por inferencia, preentrenado mediante aprendizaje multitarea sobre 4,4 millones de representaciones de ECG, EMG y EEG. Su interés actual radica en que demuestra que un modelo de menos de 8 millones de parámetros puede servir como extractor de características reutilizable en tareas biomédicas descendentes (el artículo lo evalúa en evaluación automática del dolor sobre AI4Pain), con pesos de solo 30 MB en safetensors y licencia MIT.

No es un modelo generativo ni un LLM: es un encoder de embeddings que se integra en flujos de clasificación, recuperación o agrupamiento de señales fisiológicas, y requiere que el usuario transforme previamente la bioserial a una imagen (escalograma, gráfico de recurrencia, etc.).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos encoders Vision Transformer (esquema mixture-of-experts en el nombre y el diseño) |
| Parámetros totales | 7,34 M (7.371.280 según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplicable (entrada fija de imagen 224x224) |
| Tipos de cuantización | no disponible (pesos en safetensors, 30 MB) |
| Idiomas soportados | en (etiqueta del Hub; el modelo no procesa texto) |
| Licencia | MIT (código y pesos) |
| Formato de pesos | safetensors (`model.safetensors`, 30 MB), código PyTorch en `tinybiomoe.py` |
| Entrada | Imagen RGB 224x224 (representación visual de la bioserial) |
| Salida | Embedding de 192 dimensiones |
| Cómputo | 3,04 GFLOPs |
| Librería | transformers (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Tiny-BioMoE está formado por dos encoders de tipo Vision Transformer que procesan la representación visual de la bioserial y producen un embedding conjunto de 192 dimensiones. El nombre y las etiquetas del modelo indican un esquema mixture-of-experts, aunque la model card no detalla el número de expertos ni el mecanismo de enrutamiento; la información pública se limita a la descripción de los dos encoders (Encoder-1 y Encoder-2) y a las cifras de parámetros y GFLOPs.

El preentrenamiento se realizó con aprendizaje multitarea sobre 4,4 millones de representaciones visuales de bioseriales, distribuidas en tres conjuntos: EEG-BST-SZ (1,20 M de muestras, EEG), Silent-EMG (1,03 M, EMG) y ECG HBC Dataset (2,16 M, ECG). La normalización de la imagen está integrada en el modelo, de modo que el usuario solo debe redimensionar a 224x224 y convertir a tensor. No se documentan en la información disponible detalles sobre fases de ajuste fino con RLHF/DPO ni sobre aumentos de datos.

## Capacidades

- Extracción de embeddings de 192 dimensiones a partir de representaciones visuales de bioseriales (ECG, EMG, EEG).
- Procesamiento de escalogramas, gráficos de recurrencia y formas de onda renderizadas como imagen 224x224.
- Modelo multimodal en el sentido de que acepta imagen y produce vector, pero no genera texto ni responde a instrucciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa lenguaje natural.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio o vídeo.
- Sirve como backbone congelado o ajustable para tareas descendentes de clasificación, recuperación y agrupamiento de señales fisiológicas.

## Casos de uso

- Evaluación automática del dolor: el propio artículo lo ajusta sobre el dataset AI4Pain para clasificación en tres clases (sin dolor, dolor bajo, dolor alto), combinando representaciones de BVP, EDA, respiración y SpO₂; alcanza un 82,41 % de exactitud en validación y un 54,89 % en test con la configuración multimodal.
- Clasificación de arritmias en ECG: renderizando latidos o segmentos como escalogramas, el embedding de 192 dimensiones puede alimentar un clasificador ligero (regresión logística o MLP) que se ejecuta en CPU con coste mínimo.
- Detección de eventos en EEG: usando escalogramas de épocas de EEG, el modelo sirve como extractor para clasificadores de crisis o de estados de sueño en entornos con recursos limitados.
- Análisis de activación muscular en EMG: los embeddings permiten agrupar o clasificar patrones de contracción muscular en estudios de rehabilitación o interfaces mioeléctricas.
- Recuperación de señales similares: indexando los embeddings de una base de bioseriales se pueden construir sistemas de búsqueda por similitud (vecino más cercano) para localizar episodios parecidos en registros largos.
- Monitorización continua en dispositivos de borde: con 7,34 M de parámetros y 3,04 GFLOPs, el modelo cabe en dispositivos con poca memoria y puede ejecutarse en tiempo real sobre ventanas de señal renderizadas.
- Preentrenamiento de modelos mayores: los embeddings pueden usarse como características de entrada para modelos de fusión multimodal en investigación clínica, reduciendo la necesidad de entrenar encoders desde cero.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al ajuste fino sobre AI4Pain para clasificación multiclase de dolor (No Pain, Low Pain, High Pain):

| Conjunto | Modalidad | Representación | Exactitud (%) |
|---|---|---|---|
| Validación | BVP | Scalograma | 67,13 |
| Validación | EDA | Scalograma y gráfico de recurrencia | 77,88 |
| Validación | Respiración | Scalograma | 73,53 |
| Validación | SpO₂ | Scalograma y gráfico de recurrencia | 74,54 |
| Validación | BVP, EDA, respiración y SpO₂ | Scalograma, más forma de onda para EDA y SpO₂ | 82,41 |
| Test | BVP, EDA, respiración y SpO₂ | Scalograma, más forma de onda para EDA y SpO₂ | 54,89 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), que además no aplican a un modelo de embeddings de bioseriales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan 30 MB en safetensors y el modelo tiene 7,34 M de parámetros.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona igualmente en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en hardware integrado.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y PyTorch >= 2.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 3,04 GFLOPs por inferencia se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos de embeddings de bioseriales. El propio autor menciona PainFormer como modelo relacionado (modelo fundacional de visión para análisis facial y de bioseriales), pero no se aportan datos comparativos de parámetros, contexto ni rendimiento.

| Modelo | Parámetros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny-BioMoE | 7,34 M | Imagen 224x224 de bioserial | Embedding 192-D | MIT | Hugging Face |
| PainFormer | no disponible | no disponible | no disponible | no disponible | Hugging Face (gkikasstefanos/PainFormer) |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no admite instrucciones en lenguaje natural.
- La entrada debe ser una representación visual de la bioserial (escalograma, gráfico de recurrencia o forma de onda renderizada); el rendimiento depende fuertemente de cómo se construya esa imagen.
- La caída de exactitud entre validación (82,41 %) y test (54,89 %) en la tarea de evaluación del dolor sugiere riesgo de sobreajuste al dataset AI4Pain y una generalización limitada a nuevos sujetos o dominios.
- El modelo se preentrenó solo con datos de ECG, EMG y EEG; no hay evidencia de su comportamiento en otras modalidades fisiológicas.
- No se documentan sesgos demográficos ni análisis de subgrupos (edad, sexo, patología), lo que es relevante en aplicaciones clínicas.
- La licencia MIT permite uso comercial sin restricciones, pero el uso clínico real requiere validación regulatoria independiente que el modelo no aporta.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `tinybiomoe.py` antes de desplegarlo en producción.
- El repositorio figura con 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que la comunidad de usuarios y el soporte son mínimos.

## Enlaces

- Hugging Face: https://huggingface.co/gkikasstefanos/Tiny-BioMoE
- Artículo ACM (acceso abierto): https://dl.acm.org/doi/full/10.1145/3747327.3764788
- DOI: https://doi.org/10.1145/3747327.3764788
- arXiv: https://arxiv.org/abs/2507.21875
- GitHub: https://github.com/GkikasStefanos/Tiny-BioMoE
- Modelo relacionado PainFormer: https://huggingface.co/gkikasstefanos/PainFormer
- Licencia: https://huggingface.co/gkikasstefanos/Tiny-BioMoE/blob/main/LICENSE
