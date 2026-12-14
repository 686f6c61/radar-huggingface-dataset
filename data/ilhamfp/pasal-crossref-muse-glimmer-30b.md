# ilhamfp/Pasal-CrossRef-Muse-Glimmer-30B

## Resumen

Pasal-CrossRef-Muse-Glimmer-30B es un adaptador LoRA de PEFT desarrollado por ilhamfp para la extraccion de referencias cruzadas entre articulos de la legislacion indonesia. Se construye sobre el modelo base meta-models/Muse-Glimmer-30B (revision fijada 1297fd7dfeac4598948a5d15886968435c81c2b7) y esta orientado a la plataforma Pasal.id, que indexa 228.681 regulaciones indonesias. El adaptador resuelve un problema concreto de NLP juridico: identificar y normalizar las citas entre pasales (articulos) dentro de textos legales, una tarea con alta densidad de referencias y estructura formal muy especifica.

El adaptador se entrena en dos etapas: un SFT inicial con LoRA de rango 32 y un posterior DPO balanceado de rango 16, que se apilan algebraicamente en un unico adaptador de rango 48 (548,54 MB en BF16, frente a los aproximadamente 60 GB de una fusion completa, es decir, 109 veces mas compacto). La model card reporta que el apilado es exacto a nivel algebraico (max_delta_abs_diff = 0.0) y que la coincidencia del token top-1 se mantiene.

La relevancia actual del modelo reside en su enfoque de eficiencia: el post-entrenamiento directo a JSON permite saltarse la cadena de pensamiento (etiquetas think) en modo reasoning_effort="low", lo que reduce la latencia de generacion 2,0 veces y elimina 90 truncamientos, a costa de degradar el rendimiento en matematicas generales. Es, por tanto, un adaptador especializado que debe cargarse para extraccion juridica y descargarse para razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA apilado (r=48, alpha=96) sobre transformer Muse-Glimmer-30B |
| Parametros totales | No disponible (el adaptador tiene 728 tensores de language model; el modelo base se denomina 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible (entrenado en BF16; el adaptador se distribuye en BF16) |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se monta sobre Muse-Glimmer-30B, un modelo de la familia MuseGlimmerForConditionalGeneration, con 728 tensores de language model y cero pesos de vision o proyector, lo que confirma que el entrenamiento se limita a la torre de texto. El entrenamiento consta de dos etapas. La etapa 1 es un SFT con LoRA de r=32 y alpha=64, 1 epoca, learning rate 6e-5, packing activado y max_length=4096, ejecutado durante 5.150,7 s en una H200, con loss final de 0,003144 y mean_token_accuracy de 0,9988. La etapa 2 es un DPO balanceado con LoRA de r=16 y alpha=32, 1 epoca, learning rate 4e-6, beta=0,1, durante 2.017,5 s en la misma GPU, con loss final de 0,5102, rewards/accuracies de 1,0 y margen de recompensa de +0,4071.

Los datos de entrenamiento provienen exclusivamente de ilhamfp/PasalCrossRef-Train-ID, restringido a material anterior a 2024 y con 0% de modelos profesor de Meta: 5.455 ejemplos SFT (train_v3_5k.jsonl) y 690 pares DPO balanceados 1:1 por recuento de referencias (dpo_pairs_v3.jsonl). La innovacion tecnica destacable es el apilado algebraico exacto de los dos adaptadores (r=32 + r=16 -> r=48) mediante concatenacion de A en la dimension 0 y de B en la dimension 1 en BF16, con una fusion por streaming NVMe de 162,5 s. El resultado es un unico adaptador de 548,54 MB con max_delta_abs_diff de 0,0 y coincidencia del token top-1, lo que evita distribuir una fusion completa de aproximadamente 60 GB.

## Capacidades

- Extraccion de referencias cruzadas entre articulos de legislacion indonesia, con salida directa en JSON.
- Normalizacion de citas legales (identificacion de pasal, familias de referencias y enlaces entre normas).
- Generacion de texto y razonamiento general heredados del modelo base (con limitaciones tras el post-entrenamiento, ver seccion de limitaciones).
- Soporte de tool calling: la model card indica que la metrica general/tools mejora del 96,7% al 100,0% con el adaptador.
- Conocimiento general: la metrica general/knowledge se mantiene en el 100,0%.
- Capacidades multilingues limitadas a indonesio e ingles.
- Modo de razonamiento configurable (reasoning_effort): en "low" se omite la cadena de pensamiento (etiquetas think) para reducir latencia.
- Verificacion de citas verbatim mediante la funcion check_evidence() para validar la evidencia extraida.

## Casos de uso

- Extraccion de referencias cruzadas en bases de datos legales: el adaptador convierte un fragmento de regulacion indonesia en JSON estructurado con los pasales citados, lo que permite construir grafos de citas sobre las 228.681 regulaciones de Pasal.id.
- Enriquecimiento de repositorios documentales juridicos: al procesar PDFs y textos normativos, el modelo identifica enlaces entre articulos y facilita la navegacion cruzada en portales de legislacion.
- Automatizacion de la verificacion de citas: combinado con check_evidence(), permite validar que una cita extraida aparece literalmente en el texto fuente antes de publicarla, reduciendo errores en la indexacion.
- Asistencia a la revision normativa: despachos y equipos de compliance pueden usar el modelo para localizar que articulos modifican o derogan a otros dentro de una misma ley o entre leyes relacionadas.
- Construccion de pipelines de ingesta legal: con la salida JSON directa y la reduccion de tokens (3,1 veces menos que el modelo base sin adaptador), el modelo se integra en procesos batch de conversion de documentos a datos estructurados.
- Investigacion en NLP juridico: el adaptador y su benchmark asociado (PasalCrossRef-Bench-2026) sirven como linea base reproducible para experimentos de extraccion de referencias en indonesio.
- Despliegue en produccion con recursos limitados: al ser un adaptador de 548,54 MB, puede cargarse y descargarse dinamicamente sobre una instancia del modelo base segun la tarea, sin duplicar pesos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre ilhamfp/PasalCrossRef-Bench-2026 (semillas 42/43/44, datos no vistos de 2026):

| Split | Base sin tocar (base_zs) | SFT etapa 1 (r=32) | SFT+DPO apilado (r=48) |
|---|---:|---:|---:|
| test_gold (n=334, 301 familias) | 86,93% EM / 86,03% F1 | 85,63% EM / 92,12% F1 | 89,32% EM / 94,54% F1 |
| reserve_gold (n=105, 99 familias) | 85,40% EM / 83,15% F1 | 87,62% EM / 94,56% F1 | 89,52% EM / 95,16% F1 |
| firecrawl_live_2026 (n=48, 16 PDFs) | 90,28% EM / 90,28% SemEM | 89,58% EM / 91,67% SemEM | 88,19% EM / 93,75% SemEM |
| combined_2026 (n=487, 416 familias) | 86,93% EM / 85,77% F1 | 86,45% EM / 93,01% F1 | 89,25% EM / 94,34% F1 |

En el split combinado, el adaptador apilado mejora +2,33 pp de EM (p=0,036) y +8,57 pp de F1 respecto al base, con 0 enlaces propios rotos. En test_gold, la mejora de DPO es de +3,69 pp (p=0,0004). En cuanto a coste de ejecucion (587 ejecuciones x 3 semillas), el modelo apilado tarda 1.907,6 s y genera 396k tokens con 0 truncamientos, frente a 3.795,1 s y 1,22M tokens con 90 truncamientos del base sin adaptador: 2,0 veces mas rapido y 3,1 veces menos tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base de 30B; en BF16 se necesitan aproximadamente 60 GB de VRAM, por lo que no cabe en GPUs de consumo sin cuantizacion.
- GPU recomendadas: H200 (usada en el entrenamiento), A100 80 GB y H100 80 GB para inferencia en BF16.
- Cabe en GPU de consumo (RTX 4090, 24 GB) solo si se cuantiza el modelo base a 4 bits o similar; el adaptador en si ocupa 548,54 MB.
- Opciones de despliegue: transformers con peft (merge_and_unload), tal como muestra la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en el benchmark, 1.907,6 s para 587 ejecuciones (aproximadamente 3,25 s por ejecucion) y 396k tokens generados con el adaptador, frente a 3.795,1 s y 1,22M tokens del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasal-CrossRef-Muse-Glimmer-30B (adaptador) | 30B base + LoRA r=48 | 4096 | 89,25% EM / 94,34% F1 (combined_2026) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B base (sin adaptador) | 30B | No disponible | 86,93% EM / 85,77% F1 (combined_2026) | No disponible | Hugging Face |
| SFT etapa 1 (r=32, mismo autor) | 30B base + LoRA r=32 | 4096 | 86,45% EM / 93,01% F1 (combined_2026) | Apache 2.0 | No distribuido publicamente segun la informacion disponible |

No se dispone de datos de otros modelos comparables de extraccion de referencias legales en indonesio en la informacion proporcionada.

## Limitaciones y advertencias

- El post-entrenamiento directo a JSON degrada el razonamiento general: la model card reporta una caida del 96,7% al 75,0% en matematicas estrictas (83,3% extraido) y del 96,7% al 88,3% en controles estrictos de instrucciones. Debe descargarse el adaptador para tareas generales.
- Riesgo de alucinacion en citas: es obligatorio ejecutar la verificacion verbatim check_evidence() antes de publicar automaticamente enlaces extraidos.
- El ambito linguistico se limita a indonesio e ingles; no se documenta soporte para otros idiomas.
- La ventana de contexto de entrenamiento es de 4096 tokens; textos legales mas largos requeriran truncamiento o fragmentacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia (no disponible en la informacion proporcionada) que debe verificarse por separado.
- El adaptador depende de una revision concreta del modelo base (1297fd7dfeac4598948a5d15886968435c81c2b7); usar otra revision puede romper la compatibilidad.
- No se han publicado datos sobre sesgos especificos del adaptador ni sobre el rendimiento fuera del dominio legal indonesio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilhamfp/Pasal-CrossRef-Muse-Glimmer-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/ilhamfp/PasalCrossRef-Train-ID
- Benchmark de evaluacion: https://huggingface.co/datasets/ilhamfp/PasalCrossRef-Bench-2026
- Plataforma Pasal.id: https://pasal.id
- Imagen de entrenamiento White Circle Halo: public.ecr.aws/whitecircle/halo:hopper-1.3.1
