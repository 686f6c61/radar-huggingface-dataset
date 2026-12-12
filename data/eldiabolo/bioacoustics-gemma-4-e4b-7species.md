# ElDiabolo/BioAcoustics-Gemma-4-E4B-7Species

## Resumen

BioAcoustics-Gemma-4-E4B-7Species es un adaptador LoRA de tipo audio-text-to-text sobre el modelo multimodal google/gemma-4-E4B-it, publicado por el usuario ElDiabolo en Hugging Face. Su proposito es la clasificacion y descripcion bioacustica de vocalizaciones de siete especies de ungulados (vaca, cabra, caballo, cerdo, caballo de Przewalski, oveja y jabali), una tarea de interes para el bienestar animal y la monitorizacion automatica de ganado y fauna.

El adaptador se ha entrenado con el framework White Circle Halo 1.3.0 en su modo de SFT de audio nativo, manteniendo congelado el codigo del audio tower y aplicando LoRA unicamente al modelo de lenguaje (r=32, alpha=64, precision BF16, una sola GPU H100). El repositorio ocupa 0,2 GB y contiene exclusivamente los pesos del adaptador en formato safetensors, por lo que requiere cargar el modelo base por separado.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de adaptacion de un modelo multimodal abierto a un dominio muy especifico (bioacustica animal); por otro, el autor reporta una mejora sustancial frente al modelo base en la tarea de identificacion de especie con animales no vistos durante el entrenamiento, lo que resulta un dato util para quien evalue reutilizar el enfoque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal google/gemma-4-E4B-it con audio tower congelado |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0,2 GB; los parametros del modelo base no se detallan en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se ha entrenado en BF16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (la model card no especifica idiomas; la tarea es de audio a texto) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se aplica sobre google/gemma-4-E4B-it, un modelo multimodal que procesa audio y texto. La configuracion concreta del adaptador es r=32, alpha=64, con el modulo de audio (audio_tower) congelado y el entrenamiento limitado al modelo de lenguaje. El entrenamiento se realizo con el framework White Circle Halo 1.3.0, en su modo audio_sft, sobre una GPU H100 en BF16 y en el contexto de la competicion White Circle Halo (pista ft-gemma).

Los datos de entrenamiento provienen de dos conjuntos publicados por el propio autor: ElDiabolo/Ungulates-7Species-QA y ElDiabolo/SoundWel-QA. La evaluacion se realizo con separacion estricta por animal (animal-ID-disjoint), es decir, los animales del conjunto de test no aparecen en entrenamiento, lo que hace las metricas mas representativas de generalizacion. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Clasificacion de especie de ungulado a partir de audio: siete clases (Cow, Goat, Horse, Pig, PrzewalskiHorse, Sheep, WildBoar).
- Respuesta a preguntas de audio a texto (audio-text-to-text) sobre vocalizaciones animales, incluyendo tareas de contexto, bienestar (welfare) y frecuencia.
- Evaluacion de valencia emocional (valence) en vocalizaciones de seis especies de ungulados.
- Capacidad multimodal heredada del modelo base Gemma 4 E4B-it (audio y texto), aunque el adaptador se centra en la tarea bioacustica.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Modo thinking, vision o audio adicional: no documentado mas alla del audio de entrada.

## Casos de uso

- Monitorizacion de bienestar animal en explotaciones ganaderas: el adaptador clasifica vocalizaciones de vaca, cerdo, cabra y oveja, lo que permite detectar cambios de estado o situaciones de estres a partir de audio ambiente en granjas.
- Conservacion de fauna y seguimiento de especies silvestres: la clase WildBoar y PrzewalskiHorse permiten usar el modelo en sensores acusticos de campo para inventariar presencia de especies sin necesidad de identificacion manual.
- Analisis de valencia emocional en estudios de comportamiento: el modelo reporta valencia en vocalizaciones de seis especies, util para investigadores que estudian estados afectivos animales a partir de grabaciones.
- Etiquetado asistido de grandes archivos de audio bioacustico: el adaptador puede preclasificar clips y reducir el trabajo manual de anotacion en proyectos de bioacustica.
- Investigacion en bioacustica comparada: la evaluacion con separacion por animal permite usar el modelo como linea base reproducible en estudios de generalizacion entre individuos.
- Docencia y divulgacion: al ser un adaptador pequeno (0,2 GB) sobre un modelo abierto, sirve como ejemplo practico de SFT de audio con LoRA en un dominio cientifico concreto.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, sobre conjuntos de evaluacion con animales no vistos:

| Benchmark / tarea (n) | Base E4B-it | Duration-only | BioAcoustics 7-Species (r=32) | Silence | Swap |
|---|---:|---:|---:|---:|---:|
| 7-Way Ungulate Species (105, animales no vistos) | 6,7% | 50,5% | 84,8% / 84,8% (F1 0,845; +78,1 pts) | 14,3% | 3,8% |
| SoundWel 5-Task Pig Test (450, sin tocar) | 46,7% | — | 78,4% / 79,1% (context 80,0%; welfare 76,0%; freq 97,0%) | 46,7% | 17,8% |
| 6-Species Ungulate Valence (142, animales no vistos) | 49,3% | 54,9% | 52,8% / 52,8% (r=16 con early stopping: 60,6% forzado) | 50,0% | 47,2% |

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB, pero requiere cargar el modelo base google/gemma-4-E4B-it; la VRAM total depende del modelo base y de la cuantizacion elegida, dato no disponible en la informacion proporcionada.
- El autor entreno el adaptador en una unica GPU H100 en BF16; para inferencia se puede usar hardware menor segun la cuantizacion del modelo base.
- No se documenta si el modelo base cuantizado cabe en GPU de consumo (RTX 4090, etc.); no disponible.
- Opciones de despliegue: al ser un adaptador PEFT, es compatible con el ecosistema Hugging Face Transformers y PEFT; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioAcoustics-Gemma-4-E4B-7Species | adaptador LoRA sobre Gemma 4 E4B-it | no disponible | Clasificacion bioacustica de 7 ungulados | gemma | Hugging Face (0 descargas) |
| google/gemma-4-E4B-it (base) | no disponible en la informacion | no disponible | Multimodal audio-texto general | gemma | Hugging Face |
| Alternativas especificas de bioacustica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de bioacustica de ungulados en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en siete especies de ungulados; no se ha validado en otras especies ni en dominios acusticos distintos.
- La tarea de valencia emocional muestra una mejora limitada frente al modelo base (52,8% frente a 49,3%), con un resultado de 60,6% solo al forzar una configuracion r=16 con early stopping; la fiabilidad en esta tarea es baja.
- La evaluacion se realizo con separacion por animal, pero los conjuntos son relativamente pequenos (105, 450 y 142 muestras), lo que limita la solidez estadistica de las conclusiones.
- Riesgo de alucinacion inherente a los modelos de lenguaje: el adaptador puede generar descripciones plausibles pero incorrectas sobre el audio.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: la licencia gemma (Gemma Terms of Use) impone condiciones de uso comercial y de redistribucion que deben revisarse antes de un despliegue en produccion.
- El modelo es un fine-tune comunitario independiente, no afiliado ni respaldado por Google; la marca Gemma pertenece a Google LLC.
- No se documentan idiomas soportados ni limitaciones de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/ElDiabolo/BioAcoustics-Gemma-4-E4B-7Species
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset Ungulates-7Species-QA: https://huggingface.co/datasets/ElDiabolo/Ungulates-7Species-QA
- Dataset SoundWel-QA: https://huggingface.co/datasets/ElDiabolo/SoundWel-QA
- SoundWel Database (Briefer et al., Scientific Reports, 2022): https://doi.org/10.5281/zenodo.8252482
- Ungulate Vocalization Valence Database (Briefer et al.): https://zenodo.org/records/14636641
