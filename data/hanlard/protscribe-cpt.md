# Hanlard/ProtScribe-CPT

## Resumen

ProtScribe-CPT es un checkpoint de preentrenamiento continuado de ProtScribe, un modelo de 9.475 millones de parametros (9,47B) desarrollado por Hanlard que transforma una descripcion en lenguaje natural de una funcion proteica deseada en una secuencia de aminoacidos. Se construye sobre el backbone multimodal Qwen/Qwen3.5-9B y forma parte de la trayectoria de entrenamiento descrita en el preprint "Toward Bounded Recursive Self-Improvement in Protein Design" (bioRxiv, 2026), que se libera en cuatro checkpoints sucesivos: preentrenamiento continuado (este), SFT, RL etapa 1 y RL etapa 2.

El modelo resuelve el problema de la generacion condicionada de proteinas: dado un conjunto de descriptores funcionales en el vocabulario InterPro/GO, produce una secuencia candidata en el alfabeto de 20 aminoacidos estandar. Este checkpoint concreto es la base de la trayectoria y se obtiene tras preentrenar el backbone sobre aproximadamente 60.000 millones de tokens de un corpus anotado automaticamente a partir de 92,71 millones de representantes de TrEMBL filtrados por redundancia.

Su relevancia actual radica en que es el primer escalon de un curriculum verificable: aunque no es el checkpoint con mejor recuperacion funcional (InterPro 69,66%), presenta el mayor pLDDT medio (78,35) y la mejor puntuacion de repeticion (Rep5 0,46) de los cuatro, lo que lo convierte en la referencia para estudiar como el RL posterior mejora la funcion a costa de la plegabilidad estructural predicha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), ruta de lenguaje entrenada para diseno de proteinas |
| Parametros totales | 9.475.349.744 (9,47B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (18,9 GB en bf16; repo de 19,0 GB) |

## Arquitectura y entrenamiento

ProtScribe-CPT reutiliza el backbone Qwen3.5-9B en su variante vision-lenguaje (`Qwen3_5ForConditionalGeneration`), aunque solo se entrena la ruta de lenguaje para la tarea de diseno de proteinas. El checkpoint se carga completo con `AutoModelForImageTextToText`; la clase text-only `AutoModelForCausalLM` no coincide con los prefijos de pesos almacenados. Para servir el modelo se recomienda vLLM con `language_model_only=True`.

El entrenamiento consiste en un preentrenamiento continuado sobre un corpus de aproximadamente 60.000 millones de tokens sintetizado a partir de 92,71 millones de representantes de TrEMBL filtrados por redundancia (149M en bruto, 141M tras control de calidad, 92,71M tras agrupamiento con MMseqs2 a 90% de identidad y 90% de cobertura). La supervision cubre diseno directo (descripcion de funcion a secuencia), identificacion inversa (secuencia a descripcion) y tres pistas auxiliares. Este checkpoint corresponde a la epoca 1 del corpus limpio (`v2.3max-clean-ep1`) y es el punto de partida tanto para el SFT como para los entrenamientos RL desde CPT descritos en el paper.

## Capacidades

- Generacion condicionada de secuencias de proteinas a partir de descripciones funcionales en vocabulario InterPro/GO.
- Diseno directo: descripcion de funcion a secuencia de aminoacidos en mayusculas.
- Identificacion inversa: secuencia de aminoacidos a descripcion funcional.
- Tres pistas auxiliares de supervision adicionales (no detalladas en la informacion disponible).
- Conversacion de un solo turno (single-turn chat) con plantilla de chat incluida (`chat_template.jinja`).
- Generacion de pools de candidatos para cribado computacional posterior (plegamiento con ESMFold/AlphaFold, puntuacion con ProTrek).
- Capacidades multimodales heredadas del backbone Qwen3.5 (vision-lenguaje), aunque no entrenadas para la tarea proteica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Diseno de proteinas condicionado por funcion: el modelo recibe una descripcion con dominios y familias (por ejemplo, dominio Kazal, superfamilia de union a NAD(P)) y devuelve una secuencia candidata en mayusculas, adecuada para generar hipotesis iniciales de diseno.
- Generacion de pools de candidatos para cribado computacional: se generan diez candidatos por prompt a temperatura 0,6 y top-p 0,95, que luego se pliegan con ESMFold o AlphaFold y se puntuan con ProTrek o un pipeline de anotacion.
- Filtrado por validez y novedad: las secuencias se validan contra el alfabeto de 20 aminoacidos estandar con longitud entre 1 y 1024, y se calcula la novedad de secuencia para descartar copias de proteinas conocidas.
- Anotacion inversa de secuencias: dado un candidato, el modelo puede generar una descripcion funcional que ayude a priorizar que secuencias merecen caracterizacion experimental.
- Investigacion en bucles de entrenamiento con verificador: este checkpoint sirve como linea base para estudiar como el RL guiado por verificadores (ProTrek, ESMFold, InterProScan) mejora la recuperacion funcional respecto al preentrenamiento continuado.
- Estudio de curricula de entrenamiento por etapas: al liberarse los cuatro checkpoints de la misma trayectoria, permite analizar el efecto aislado de cada etapa (CPT, SFT, RL1, RL2) sobre metricas de diseno, plegabilidad y novedad.
- Docencia y experimentacion en modelos de lenguaje aplicados a biologia computacional: el modelo es accesible con transformers y vLLM y su licencia Apache 2.0 facilita su uso en entornos academicos.

## Benchmarks y rendimiento

Metricas de la pista de diseno de ProteinArena sobre 870 prompts, diez candidatos por prompt, decodificacion a temperatura 0,6 / top-p 0,95 con `max_tokens=2048`. SR = tasa de exito, Rep5 = puntuacion de repeticion, pLDDT de ESMFold, InterPro = recuperacion funcional, Novelty = novedad de secuencia dura.

| Modelo / etapa | ProTrek val. reward (x100) | SR | Rep5 | pLDDT | InterPro | Novelty |
|---|---|---|---|---|---|---|
| ProtScribe-CPT (este) | +3,23 a +7,01 sobre base | 93,07 | 0,46 | 78,35 | 69,66 | 27,67 |
| ProtScribe-SFT | 14,92 | 100,00 | 0,56 | 77,69 | 78,11 | 29,29 |
| ProtScribe-RL-Stage1 | 23,74 | 99,89 | 0,66 | 71,19 | 68,09 | 34,01 |
| ProtScribe-RL-Stage2 | 29,18 | ~99 | no disponible | 75,8 (grupo dificil) | no disponible | no disponible |
| Datos de laboratorio (referencia) | 28,44 | -- | -- | -- | -- | -- |
| Claude Opus 5 (0813) (referencia) | 25,24 | 79,89 | 1,12 | 76,23 | 75,90 | 34,05 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB en bf16 (pesos de 18,9 GB) mas overhead de activaciones y cache KV; en cuantizacion de 8 bits cabria en torno a 10-11 GB, y en 4 bits en torno a 6-7 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para bf16 sin cuantizar; RTX 4090 (24 GB) puede alojar el modelo en bf16 al limite, y RTX 3090/4090 con cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con `device_map="auto"` y en GPUs de 16-24 GB con cuantizacion.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText`; vLLM con `language_model_only=True` para servir; llama.cpp/Ollama no estan confirmados para este formato de pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtScribe-CPT | 9,47B | no disponible | Diseno de proteinas condicionado por funcion (CPT) | apache-2.0 | Hugging Face |
| ProtScribe-RL-Stage2 | 9,47B (misma trayectoria) | no disponible | Diseno de proteinas con RL composicional | apache-2.0 | Hugging Face |
| Claude Opus 5 (0813) | no disponible | no disponible | Modelo general de referencia en la tabla del paper | propietaria | API |
| Qwen/Qwen3.5-9B | 9B | no disponible | Modelo base multimodal general | no disponible | Hugging Face |

## Limitaciones y advertencias

- No apto para uso clinico, terapeutico, relevante para bioseguridad ni para laboratorio humedo sin revision independiente; no sustituye la caracterizacion experimental.
- La recuperacion funcional (InterPro 69,66%) es la mas baja de los cuatro checkpoints de la trayectoria; el SFT y el RL mejoran esta metrica.
- Solo soporta ingles; las descripciones en otros idiomas pueden degradar la calidad de las secuencias generadas.
- Conversacion de un solo turno: no esta disenado para dialogos multi-turno ni para razonamiento agentico.
- Riesgo de alucinacion funcional: el modelo puede generar secuencias validas en el alfabeto pero que no cumplan la funcion descrita; se recomienda verificacion con ESMFold, ProTrek e InterProScan.
- La validez estructural se mide con pLDDT predicho por ESMFold, no con datos experimentales.
- Sesgos conocidos: no documentados en la informacion disponible; el corpus proviene de TrEMBL, con los sesgos de anotacion y cobertura taxonomica de esa base de datos.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe explicitamente el uso biosanitario y de bioseguridad.
- El checkpoint se sirve como modelo vision-lenguaje completo; la carga con clases text-only falla por los prefijos de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hanlard/ProtScribe-CPT
- Coleccion ProtScribe: https://huggingface.co/collections/Hanlard/protscribe-9b-protein-design-6b10f41faeef5d8f199d549d
- Preprint: https://www.biorxiv.org/content/10.64898/2026.12.01.770703v1
- DOI: https://doi.org/10.64898/2026.12.01.770703
- Checkpoint SFT: https://huggingface.co/Hanlard/ProtScribe-SFT
- Checkpoint RL etapa 1: https://huggingface.co/Hanlard/ProtScribe-RL-Stage1
- Checkpoint RL etapa 2: https://huggingface.co/Hanlard/ProtScribe-RL-Stage2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
