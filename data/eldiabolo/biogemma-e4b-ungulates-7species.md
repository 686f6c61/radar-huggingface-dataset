# ElDiabolo/BioGemma-E4B-Ungulates-7Species

## Resumen

BioGemma-E4B-Ungulates-7Species es un adaptador LoRA de audio sobre el modelo base google/gemma-4-E4B-it, desarrollado por ElDiabolo para la competicion White Circle Halo (pista `ft-gemma`). El modelo esta especializado en bioacustica de ungulados: clasificacion de especie a partir de vocalizaciones, identificacion de contexto conductual y estimacion de valencia emocional (bienestar animal) en grabaciones de campo. Resuelve un problema concreto de la investigacion en bienestar animal: automatizar el etiquetado de grandes volumenes de audio biologico que de otro modo requeriria anotacion manual por expertos.

Tecnicamente es un adaptador de bajo rango (r=32, alpha=64) que congela la torre de audio del modelo base y se entrena solo sobre las capas del decoder, con 2 epocas en BF16 sobre una unica GPU H100. El entrenamiento combina el dataset SoundWel-QA (cinco tareas sobre vocalizaciones de cerdos) con vocalizaciones de seis especies adicionales de ungulados procedentes del repositorio Zenodo 14636641, con particionado disjunto por animal para evitar fuga de identidad entre train y test.

La relevancia del modelo es doble: por un lado demuestra que un adaptador ligero (0,2 GB de repositorio) puede multiplicar por mas de diez la precision de un modelo generalista en una tarea de dominio estrecho (de 6,7% a 84,8% en clasificacion de especie a siete bandas); por otro, expone con honestidad sus limites en tareas de valencia emocional con animales no vistos, donde la mejora es marginal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, alpha=64) sobre decoder de google/gemma-4-E4B-it con torre de audio congelada |
| Parametros totales | No disponible (adaptador LoRA; el modelo base E4B-it no se detalla en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre google/gemma-4-E4B-it. La torre de audio del modelo base permanece congelada durante el entrenamiento; solo se actualizan las matrices de bajo rango insertadas en el decoder. Esta decision reduce el coste computacional y preserva las capacidades de percepcion acustica preentrenadas, desplazando el aprendizaje hacia la asociacion entre representaciones de audio y etiquetas biologicas.

El entrenamiento se realizo durante 2 epocas en precision BF16 sobre una unica GPU H100 alquilada via Modal. Los datos provienen de dos fuentes: el dataset SoundWel-QA, que cubre cinco tareas sobre vocalizaciones de cerdos (contexto, bienestar, frecuencia y otras), y el repositorio Zenodo 14636641, del que se extrajeron vocalizaciones de seis especies adicionales de ungulados. La particion train/test es disjunta por identidad animal, lo que convierte la evaluacion en una prueba realista de generalizacion a individuos no vistos. No se documenta el numero total de tokens de audio ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificacion de especie en audio de ungulados a siete bandas (cerdo mas seis especies adicionales), con precision del 84,8% en el conjunto de test con animales no vistos.
- Respuesta a cinco tareas de bienestar y contexto sobre vocalizaciones porcinas: contexto conductual (80,0%), valencia de bienestar (76,0%) y frecuencia (97,0%), entre otras.
- Estimacion de valencia emocional en ungulados (positiva/negativa) a partir de la senal acustica, con rendimiento limitado en animales no vistos (52,8%).
- Procesamiento multimodal audio-texto heredado del modelo base Gemma 4 E4B-it.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Monitorizacion automatizada de bienestar en explotaciones porcinas: el modelo clasifica vocalizaciones de cerdos en contexto, valencia y frecuencia con precisiones del 76-97%, lo que permite detectar situaciones de estres sin presencia de un experto en cada nave.
- Etiquetado masivo de archivos bioacusticos de campo: investigadores que acumulan horas de grabaciones de ungulados pueden prefiltrar y clasificar por especie con un 84,8% de acierto antes de la revision manual, reduciendo el coste de anotacion.
- Estudios de biodiversidad y seguimiento de fauna: la clasificacion a siete especies sirve para inventarios acusticos pasivos en reservas donde conviven varias especies de ungulados.
- Investigacion en comunicacion animal: la tarea de valencia permite generar hipotesis sobre correlatos acusticos del estado emocional, siempre con validacion humana dado el rendimiento limitado (52,8%).
- Sistemas de alerta temprana en granjas: integrado en un pipeline de audio continuo, el modelo puede marcar segmentos con valencia negativa para revision veterinaria.
- Docencia y prototipado en bioacustica: al ser un adaptador ligero (0,2 GB) sobre un modelo abierto, sirve como base reproducible para experimentos de fine-tuning acustico en entornos academicos con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de test con animales no vistos:

| Benchmark / tarea (n) | Base E4B-it | Solo duracion | BioGemma 7-Species (r=32) | Silencio | Intercambio |
|---|---:|---:|---:|---:|---:|
| Especie ungulado 7 bandas (105) | 6,7% | 50,5% | 84,8% (F1 0,845, +78,1 pts) | 14,3% | 3,8% |
| SoundWel 5 tareas cerdos (450) | 46,7% | — | 78,4% (contexto 80,0%, bienestar 76,0%, frecuencia 97,0%) | 46,7% | 17,8% |
| Valencia ungulado 6 especies (142) | 49,3% | 54,9% | 52,8% (limite reconocido con N pequeno) | 50,0% | 47,2% |

## Requisitos de hardware

- El adaptador ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base google/gemma-4-E4B-it completo; la VRAM necesaria depende de la cuantizacion del base, no documentada en la informacion disponible.
- Entrenamiento validado en 1x H100 en BF16 via Modal; no se documenta entrenamiento en GPUs de consumo.
- Para inferencia en GPU de consumo seria necesario cuantizar el modelo base (no se publican GGUF ni quantizaciones del adaptador).
- Opciones de despliegue: no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador LoRA sobre Gemma, es compatible con los frameworks que soporten dicho modelo base y carga de adaptadores PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioGemma-E4B-Ungulates-7Species | LoRA r=32 sobre Gemma 4 E4B-it | No disponible | 84,8% especie 7 bandas; 78,4% SoundWel | Gemma | Hugging Face |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | 6,7% especie 7 bandas; 46,7% SoundWel | Gemma | Hugging Face |
| Baseline solo duracion | No aplica (heuristica) | No aplica | 50,5% especie; 54,9% valencia | No aplica | Referencia interna del paper |

No se dispone de comparativas con otros adaptadores de bioacustica en la informacion proporcionada.

## Limitaciones y advertencias

- La tarea de valencia emocional en animales no vistos apenas mejora al baseline (52,8% frente a 49,3% del base y 54,9% del baseline de duracion), con N=142; el propio autor lo califica como limite honesto.
- El modelo se entrena con particion disjunta por animal, pero el rendimiento puede degradarse con especies, habitats o condiciones de grabacion fuera de la distribucion de SoundWel y Zenodo 14636641.
- Riesgo de alucinacion inherente al modelo base generativo: las etiquetas de audio deben tratarse como predicciones probabilisticas, no como diagnostico.
- Licencia Gemma: restricciones de uso comercial y obligaciones de atribucion segun los terminos de Google; revisar antes de desplegar en produccion.
- No se documentan sesgos especificos, idiomas soportados ni comportamiento en audio fuera del dominio de ungulados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados.
- Preparado para una competicion (White Circle Halo, pista `ft-gemma`); su mantenimiento y soporte no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElDiabolo/BioGemma-E4B-Ungulates-7Species
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset SoundWel-QA: https://huggingface.co/datasets/ElDiabolo/SoundWel-QA
- Dataset BioGemma-7Species-Ungulates: https://huggingface.co/datasets/ElDiabolo/BioGemma-7Species-Ungulates
- SoundWel Database (Briefer et al., Scientific Reports 2022): https://doi.org/10.5281/zenodo.8252482
- Ungulate Vocalization Valence Database (Zenodo 14636641): https://zenodo.org/records/14636641
