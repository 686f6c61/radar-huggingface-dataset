# mradermacher/Azazel-24B-i1-GGUF

## Resumen

Azazel-24B-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo Azazel-24B, publicada por el usuario mradermacher, conocido en el ecosistema open source por producir cuantizaciones de alta calidad con ficheros imatrix. El modelo base es c4tdr0ut/Azazel-24B, un modelo conversacional de aproximadamente 23.570 millones de parametros (23,57 B) orientado a generacion de texto en ingles. La ficha que aqui se documenta corresponde exclusivamente al repositorio de cuantizaciones, no al modelo original, del cual no se dispone de model card detallada en la informacion proporcionada.

El valor principal de este repositorio es que permite ejecutar un modelo de 24 B en hardware de consumo mediante cuantizaciones que van desde 5,4 GB (i1-IQ1_S) hasta 19,4 GB (i1-Q6_K). Las cuantizaciones i1 (imatrix) suelen ofrecer mejor calidad que las cuantizaciones estaticas de tamano equivalente, especialmente en rangos bajos de bits. El repositorio incluye tambien el fichero imatrix original para que otros usuarios puedan generar sus propias cuantizaciones.

La relevancia de esta ficha es practica: un desarrollador que quiera desplegar Azazel-24B en local (Ollama, llama.cpp, LM Studio) encontrara aqui los pesos listos para usar, con una tabla clara de tamanos y notas de calidad por cuantizacion. No obstante, la ausencia de informacion sobre licencia, contexto, datos de entrenamiento y benchmarks limita seriamente la evaluacion del modelo para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base c4tdr0ut/Azazel-24B; no se especifica transformer, MoE ni hibrida) |
| Parametros totales | 23.572.403.200 (23,57 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base usa transformers/safetensors |
| Tamano del repositorio | 253,6 GB |
| Fecha de creacion | 2026-11-26 |
| Descargas | 3.774 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base c4tdr0ut/Azazel-24B en la documentacion proporcionada. El unico dato firme es el numero de parametros (23,57 B) y que el pipeline del modelo base se sirve a traves de transformers con pesos en safetensors. No consta si emplea atencion estandar, atencion lineal, mezcla de expertos (MoE) o alguna variante hibrida, ni tampoco el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o similar.

Lo que si se conoce es el proceso de cuantizacion aplicado por mradermacher: cuantizaciones de tipo i1 generadas con fichero imatrix, que pondera la importancia de cada tensor segun las activaciones observadas en un corpus de calibracion. Segun las notas del propio autor, las cuantizaciones i1 suelen superar a las cuantizaciones estaticas de tamano similar, particularmente en los rangos IQ3 e IQ4. El repositorio incluye el fichero `Azazel-24B.imatrix.gguf` (0,1 GB) para que terceros puedan reproducir el proceso. Tambien se ofrece un repositorio hermano con cuantizaciones estaticas en `mradermacher/Azazel-24B-GGUF`.

## Capacidades

- Generacion de texto conversacional en ingles (el tag `conversational` aparece en el repositorio).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Ejecucion local mediante llama.cpp y derivados (Ollama, LM Studio, KoboldCpp, etc.) al estar en formato GGUF.
- No se documentan capacidades de vision, audio, tool calling, function calling, agentes, razonamiento multi-paso, modo thinking ni matematicas avanzadas.
- Capacidad multilingue limitada al ingles segun los metadatos del repositorio.
- No se especifica si soporta plantillas de chat concretas (ChatML, Llama, etc.) ni tokens especiales de rol.

## Casos de uso

- Prototipado local de chatbots en ingles: con la cuantizacion i1-Q4_K_M (14,4 GB) el modelo cabe en una GPU de 16 GB o en 24 GB con margen para contexto, lo que permite levantar un asistente conversacional completo sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 23 variantes de cuantizacion mas el fichero imatrix, lo que permite medir empíricamente la perdida de calidad (perplejidad, coherencia) al bajar de bits, un caso de uso habitual en laboratorios de investigacion aplicada.
- Generacion de cuantizaciones propias: el fichero imatrix permite a otros autores producir sus propias variantes con llama.cpp (`llama-quantize --imatrix`), util para equipos que necesiten un equilibrio especifico entre tamano y calidad.
- Despliegue en estaciones de trabajo sin GPU dedicada: la variante i1-IQ2_M (8,2 GB) o i1-Q3_K_M (11,6 GB) puede ejecutarse en CPU con llama.cpp en equipos con 16-32 GB de RAM, a velocidades de pocos tokens por segundo, suficiente para tareas offline de generacion de texto.
- Filtrado y clasificacion de textos en ingles: al ser un modelo conversacional de 24 B, puede emplearse para tareas de resumen, reescritura o etiquetado por lotes en pipelines internos, siempre que se validen las salidas.
- Base para fine-tuning posterior: aunque el repositorio entrega GGUF (no pensado para entrenamiento), el modelo base en safetensors (`c4tdr0ut/Azazel-24B`) puede servir como punto de partida para ajuste fino con LoRA en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos. Tampoco se proporcionan mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin cache KV):
  - i1-IQ1_S: ~5,4 GB
  - i1-IQ2_M: ~8,2 GB
  - i1-Q3_K_M: ~11,6 GB
  - i1-Q4_K_M: ~14,4 GB (recomendado por el autor como "fast, recommended")
  - i1-Q5_K_M: ~16,9 GB
  - i1-Q6_K: ~19,4 GB
- GPU recomendadas:
  - RTX 3060 12 GB / RTX 4060 Ti 16 GB: adecuadas para i1-IQ3_M (10,8 GB) o i1-Q4_K_S (13,6 GB) con contexto moderado.
  - RTX 4090 24 GB: permite i1-Q5_K_M o i1-Q6_K con contexto amplio.
  - A100 40/80 GB y H100: sobradas para cualquier cuantizacion, incluyendo FP16 si se usa el modelo base en safetensors (requiere ~47 GB en BF16).
- Cabe en GPU de consumo: si, en todas las cuantizaciones de 16 GB o menos (hasta i1-Q4_1, 15,0 GB). Las variantes Q5 y Q6 requieren 24 GB o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (referencia), Ollama, LM Studio, KoboldCpp, text-generation-webui con backend llama.cpp, y servidores compatibles con la API de OpenAI mediante llama-server. vLLM y TGI no soportan GGUF de forma nativa en el momento de redactar esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen fuertemente del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Azazel-24B (este repositorio) | 23,57 B | no disponible | no disponible | GGUF (i1) | Solo ingles; sin benchmarks publicos |
| Mistral Small 24B | 24 B | 32k (segun version) | Apache 2.0 (segun version) | safetensors, GGUF | Modelo de referencia de tamano similar, con benchmarks y licencia permisiva |
| Gemma 2 27B | 27 B | 8k | Gemma Terms | safetensors, GGUF | Algo mayor, con licencia restrictiva pero ampliamente documentado |
| Qwen2.5 32B | 32 B | 32k | Apache 2.0 | safetensors, GGUF | Mayor, multilingue, con benchmarks publicos |

La comparacion es estructural: Azazel-24B carece de la documentacion, benchmarks y licencia clara que si acompanan a los modelos de referencia de su segmento. Cualquier decision de adopcion deberia contrastarse con esos modelos antes de comprometerse.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es un bloqueante para produccion hasta que el autor del modelo base publique terminos.
- Solo ingles: los metadatos declaran `language: en`, sin evidencia de capacidades multilingues.
- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, lo que impide estimar su calidad relativa.
- Riesgo de alucinacion: inherente a cualquier modelo generativo; sin evaluaciones publicadas no puede acotarse.
- Contexto desconocido: no se especifica la ventana de contexto, lo que impide planificar casos de uso con documentos largos.
- Sesgos: no documentados; al no conocerse el dataset de entrenamiento, no pueden evaluarse sesgos de genero, raza o ideologicos.
- Repositorio de cuantizaciones, no modelo original: los pesos GGUF no son adecuados para fine-tuning; para entrenamiento hay que acudir al modelo base en safetensors.
- Cuantizaciones de muy baja calidad: el propio autor advierte que i1-IQ1_S ("for the desperate"), i1-IQ1_M ("mostly desperate") y i1-Q2_K_S ("very low quality") degradan sustancialmente la calidad; no deberian usarse en produccion.
- Fecha de creacion futura (2026-11-26): conviene verificar la integridad y procedencia del repositorio antes de descargar 253,6 GB.

## Enlaces

- Repositorio de cuantizaciones i1: https://huggingface.co/mradermacher/Azazel-24B-i1-GGUF
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Azazel-24B-GGUF
- Modelo base: https://huggingface.co/c4tdr0ut/Azazel-24B
- Pagina de descargas del autor: https://hf.tst.eu/model#Azazel-24B-i1-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
