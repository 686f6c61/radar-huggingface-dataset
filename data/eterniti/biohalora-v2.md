# Eterniti/BioHaloRa-V2

## Resumen

BioHaloRa-V2 es un adaptador LoRA en BF16 publicado por el usuario Eterniti sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 (revision cdbee75f17c01a7cc42f958dc650907174af0554, licencia Apache-2.0). El adaptador se entrena mediante SFT con la herramienta Halo 1.3.0 y esta orientado a la resolucion de problemas bioquimicos verificables. No se trata de un modelo completo, sino de un delta de pesos de 264.309.400 bytes (aproximadamente 0,26 GB) que debe aplicarse sobre el checkpoint base para su uso.

El modelo aborda un nicho concreto: el razonamiento bioquimico con verificacion determinista. El autor reporta que el adaptador se entreno con 2.000 problemas sinteticos del dataset Eterniti/BioHaloRa-training, donde cada respuesta objetivo fue validada por un solver de referencia independiente (biohalora.reference) con concordancia exacta de unidades y tolerancias rtol/atol. La relevancia actual es limitada: los resultados medidos en el conjunto confirmatorio congelado muestran una mejora de solo +1,33 puntos porcentuales sobre el modelo base (10,33% frente a 9,00%), sin significacion estadistica declarada.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye informacion sobre pipeline, licencia del adaptador ni idiomas soportados. El tamano total del repo es de 0,3 GB, coherente con un unico fichero safetensors de adaptador LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador de 264.309.400 bytes; modelo base Qwen3-4B con 4B parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507; no especificada en la model card) |
| Tipos de cuantizacion | BF16 para el adaptador; cuantizaciones del modelo base no especificadas |
| Idiomas soportados | no disponibles |
| Licencia | no disponible para el adaptador; modelo base Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA en BF16 con rango r=64 y alpha=128, aplicado sobre las proyecciones q, k, v, o, gate, up y down del modelo base Qwen3-4B-Instruct-2507. El entrenamiento se realizo con Halo 1.3.0 en modo SFT, durante 2 epocas y 250 pasos, con learning rate 5e-5 y semilla 20261202. El checkpoint publicado es checkpoint-250. La perdida final de entrenamiento fue de 0,3706 y el pico de memoria GPU durante el entrenamiento fue de 9,65 GiB.

Los datos de entrenamiento consisten en 2.000 problemas bioquimicos sinteticos del dataset Eterniti/BioHaloRa-training (fichero train_sft_v2.jsonl). Cada objetivo fue aceptado por el solver independiente biohalora.reference con concordancia exacta de unidades y tolerancias rtol/atol. No se utilizaron respuestas de evaluacion congeladas durante el entrenamiento. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento sobre problemas bioquimicos de plantilla sintetica.
- Resolucion de calculos con verificacion determinista externa (solver biohalora.reference).
- Entrenamiento y evaluacion reproducibles mediante scripts publicos (eval_confirmatory.sh, reproduce.sh).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documenta modo thinking, vision ni audio.
- El autor advierte que la aritmetica del modelo y la deteccion de supuestos invalidos son debiles.

## Casos de uso

- Investigacion academica sobre verificacion de razonamiento bioquimico: el adaptador sirve como punto de partida para estudiar como el SFT con datos sinteticos validados por solver afecta al comportamiento del modelo base en tareas de calculo con unidades.
- Educacion en bioquimica computacional: permite generar ejercicios y soluciones de plantilla que pueden contrastarse contra un verificador determinista, util en entornos docentes controlados.
- Reproduccion de experimentos: los scripts publicados permiten replicar la evaluacion confirmatoria en tres semillas de inferencia, adecuado para cursos de metodologia experimental en IA.
- Desarrollo de pipelines de evaluacion con verifier: el adaptador puede integrarse junto a biohalora.reference para estudiar la brecha entre generacion libre y verificacion exacta en dominios cientificos.
- Estudio de adaptadores LoRA de bajo coste: con 0,26 GB de pesos y 9,65 GiB de pico en entrenamiento, es un caso practico para analizar el rendimiento de LoRA r=64 sobre modelos de 4B en tareas de nicho.
- Analisis de significacion estadistica en evaluaciones pequenas: el conjunto confirmatorio con tres semillas y delta de +1,33 puntos (SD 2,52) sirve como ejemplo de resultados no concluyentes en publicaciones de adaptadores.

## Benchmarks y rendimiento

Resultados medidos por el autor en el conjunto confirmatorio congelado Eterniti/BioHaloRa-confirmatory, con tres semillas de inferencia sobre un unico adaptador:

| Modelo | Precision |
|---|---:|
| Base (Qwen3-4B-Instruct-2507) | 9,00% |
| BioHaloRa-V2 | 10,33% |

Delta pareado: +1,33 puntos (SD 2,52; rango por semilla de -1,0 a +4,0). El autor no reclama mejora significativa. Conjuntos exploratorios para V2: congelado 8,00%, challenge 10,33%, razonamiento general 22,67%. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-4B-Instruct-2507 en BF16 requiere aproximadamente 8 GB de VRAM, y el adaptador anade unos 0,26 GB.
- GPU recomendadas: no especificadas en la model card. Por tamano del base, una GPU con 16 GB o mas (RTX 4090, A100, H100) es suficiente en BF16.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) y en GPUs de 16 GB en BF16; en cuantizaciones de 8 bits o 4 bits del base cabria en GPUs de 8-12 GB, aunque no se documenta.
- Opciones de despliegue: no especificadas. El adaptador es compatible con el ecosistema PEFT/safetensors; vLLM, llama.cpp, Ollama y TGI no se mencionan en la model card.
- Latencia y throughput: no disponibles. Unico dato de rendimiento: pico de 9,65 GiB de memoria GPU durante el entrenamiento.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de referencia es el modelo base Qwen3-4B-Instruct-2507, sobre el que el adaptador mejora +1,33 puntos en el conjunto confirmatorio sin significacion estadistica.

| Modelo | Parametros | Contexto | Precision confirmatoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioHaloRa-V2 (adaptador) | no disponible (base 4B) | no disponible | 10,33% | no disponible (base Apache-2.0) | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 9,00% | Apache-2.0 | Hugging Face |
| Alternativas de nicho bioquimico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Mejora no significativa: delta de +1,33 puntos con SD 2,52 y rango por semilla de -1,0 a +4,0; el autor no reclama mejora estadistica.
- Datos sinteticos: las plantillas sinteticas no establecen precision clinica ni de laboratorio.
- Aritmetica debil: el autor advierte que la aritmetica del modelo y la deteccion de supuestos invalidos son puntos flojos; debe usarse junto al verificador determinista.
- Prohibido para decisiones medicas, diagnosticas o de seguridad critica segun el autor.
- Licencia del adaptador no disponible; el uso comercial debe verificarse contra la licencia del modelo base (Apache-2.0) y las condiciones del autor.
- Sin informacion sobre sesgos, idiomas soportados ni longitud de contexto efectiva.
- Repositorio sin descargas ni likes; sin validacion externa por la comunidad.
- Resultados en conjuntos exploratorios inconsistentes (8,00% en congelado frente a 10,33% en confirmatorio y challenge), lo que sugiere alta varianza.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Eterniti/BioHaloRa-V2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Eterniti/BioHaloRa-training
- Conjunto confirmatorio: https://huggingface.co/datasets/Eterniti/BioHaloRa-confirmatory
- Fork de Halo (codigo): https://github.com/whitecircle/halo
- Repositorio de competicion con CITATION.cff: no disponible como URL directa en la informacion proporcionada
