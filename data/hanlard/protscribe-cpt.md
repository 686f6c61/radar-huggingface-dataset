# Hanlard/ProtScribe-CPT

## Resumen

ProtScribe-CPT es un modelo de lenguaje de proteinas de 9.475 millones de parametros (aproximadamente 9B) desarrollado por Hanlard, construido a partir del backbone Qwen/Qwen3.5-9B mediante preentrenamiento continuado. Su tarea principal es convertir una descripcion en lenguaje natural de una funcion proteica deseada en una secuencia de aminoacidos, es decir, diseno de proteinas guiado por texto (function-to-sequence). Es el primero de una trayectoria de cuatro etapas (preentrenamiento continuado, SFT, RL con recuperacion y RL composicional) y forma parte del preprint "Toward Bounded Recursive Self-Improvement in Protein Design".

El checkpoint se ha entrenado sobre aproximadamente 60.000 millones de tokens de supervision proteica anotada automaticamente, derivada de 92,71 millones de representantes de TrEMBL filtrados por casi-redundancia mediante agrupamiento MMseqs2 al 90% de identidad y 90% de cobertura. La relevancia actual reside en que demuestra que un LLM generalista de 9B puede adaptarse a dominios cientificos especializados con preentrenamiento continuado y servir de base para etapas posteriores de RL, alcanzando en esta etapa el mayor pLDDT medio (78,35) y el mejor score de repeticion (Rep5 0,46) de los cuatro checkpoints, aunque con la menor recuperacion funcional (InterPro 69,66%).

Este checkpoint concreto es la base de la trayectoria: no es la version final optimizada, sino el punto de partida sobre el que se aplican SFT y RL. Resulta util para investigadores que quieran reproducir o inspeccionar el efecto del curriculum etapa por etapa, o como modelo de partida para ajustes propios en diseno de proteinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3.5-9B) |
| Parametros totales | 9.475.349.744 (9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura del backbone Qwen/Qwen3.5-9B, un transformer decoder-only de aproximadamente 9B parametros en bf16 (18,9 GB en disco). Sobre esta base se aplica un preentrenamiento continuado con un corpus de unos 60.000 millones de tokens sintetizados a partir de 92,71 millones de representantes de TrEMBL tras control de calidad (149M brutos, 141M tras QC) y agrupamiento MMseqs2 al 90% de identidad y 90% de cobertura para eliminar casi-redundancias. La supervision cubre diseno directo (descripcion de funcion a secuencia) y, segun la model card, otras tareas del corpus anotado automaticamente.

El checkpoint publicado corresponde a `v2.3max-clean-ep1` (epoca 1 del corpus filtrado por casi-redundancia). La tarea se plantea como chat de un solo turno. No se detallan en la informacion disponible innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos; el interes tecnico esta en el pipeline de anotacion automatica a gran escala y en el uso del modelo como base de una trayectoria de RL en cuatro etapas (CPT, SFT, RL con recuperacion y RL composicional) documentada en el preprint asociado.

## Capacidades

- Generacion de secuencias de proteinas a partir de descripciones de funcion en lenguaje natural (function-to-sequence).
- Diseno directo de proteinas con restricciones descritas en texto (chat de un solo turno).
- Generacion de texto general heredada del backbone Qwen3.5-9B (pipeline text-generation).
- Capacidad multimodal image-text-to-text heredada del backbone (segun los tags del repositorio).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card (language: en).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Diseno de proteinas guiado por texto en investigacion: dado un prompt que describa una funcion enzimatica o una familia proteica, el modelo genera candidatos de secuencia que pueden validarse in silico con ESMFold (pLDDT) e InterProScan (recuperacion funcional).
- Generacion de bibliotecas de candidatos para cribado: con decodificacion a temperatura 0,6 y top-p 0,95 y `max_tokens=2048` se generan diez candidatos por prompt, un formato adecuado para pipelines de diseno y seleccion posterior.
- Base para ajuste fino supervisado: al ser el checkpoint inicial de la trayectoria, sirve como punto de partida para SFT sobre disenos filtrados por verificador, tal como hace ProtScribe-SFT.
- Reproduccion de experimentos de curriculum: permite inspeccionar el efecto aislado del preentrenamiento continuado frente a las etapas de RL, util para grupos que investiguen entrenamiento por etapas en dominios cientificos.
- Anotacion y exploracion de espacios de secuencia: el modelo puede emplearse para proponer secuencias plausibles dada una descripcion funcional, como paso previo a la validacion experimental en laboratorio.
- Investigacion en modelos de lenguaje cientificos: sirve como caso de estudio de adaptacion de un LLM generalista de 9B a un dominio especializado con corpus sinteticos a gran escala.

## Benchmarks y rendimiento

Resultados de la ProteinArena design track (870 prompts, diez candidatos por prompt; validez sobre todos los candidatos, pLDDT / IPR / novedad sobre los que pasan validez). La fila de este checkpoint corresponde a `CPT + RL`, es decir, el RL inicializado desde ProtScribe-CPT:

| Configuracion | Parametros | SR / Valid | pLDDT | IPR | Novedad-Hard (Seq) |
|---|---:|---:|---:|---:|---:|
| CPT + rules (este checkpoint con filtro) | 9B | 100,00 | 76,80 | 73,10 | 30,70 |
| CPT + RL (inicializado desde este checkpoint) | 9B | 93,07 | 78,35 | 69,66 | 27,67 |
| SFT + rules | 9B | 100,00 | 77,69 | 78,11 | 29,29 |
| SFT + RL (74k) | 9B | 99,89 | 71,19 | 68,09 | 34,01 |
| SFT + RL stage 2 (161k) | 9B | 95,30 | 75,04 | 72,55 | 26,58 |
| Referencia: Claude Opus 5 (0813) | no disponible | 79,89 | 76,23 | 75,90 | 34,05 |

En la validacion con recompensa ProTrek (x100), el preentrenamiento continuado mejora entre +3,23 y +7,01 sobre el modelo base. La fila `CPT + RL` decodifica a temperatura 0,2. Este checkpoint presenta el mayor pLDDT medio (78,35) y el mejor Rep5 (0,46) de los cuatro checkpoints de la trayectoria, pero la menor recuperacion funcional (InterPro 69,66%).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion: no se publican pesos cuantizados; con cuantizacion a 8 bits o 4 bits (no oficial) podria reducirse a unos 10 GB o 5-6 GB respectivamente, aunque no hay datos verificados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 justo; para contextos largos o lotes mayores, A100/H100.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con lote pequeno; en GPUs de 16 GB requeriria cuantizacion no oficial.
- Opciones de despliegue: transformers (libreria declarada), y por compatibilidad con el backbone Qwen3.5-9B, potencialmente vLLM, TGI o llama.cpp si se generan pesos GGUF; no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| ProtScribe-CPT | 9B | no disponible | apache-2.0 | LLM function-to-sequence (CPT) | Hugging Face |
| ProtScribe-SFT | 9B | no disponible | apache-2.0 (segun coleccion) | LLM function-to-sequence (SFT) | Hugging Face |
| ProtScribe-RL-Stage1 / Stage2 | 9B | no disponible | apache-2.0 (segun coleccion) | LLM con RL | Hugging Face |
| Claude Opus 5 (0813) | no disponible | no disponible | propietaria | LLM generalista evaluado en ProteinArena | API comercial |

La comparacion directa con modelos de proteinas especializados (por ejemplo, modelos tipo DPLM2, mencionados como fuente de datos en la model card) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento continuado, no la version final: presenta la menor recuperacion funcional (InterPro 69,66%) de la trayectoria y su tasa de validez sin filtro cae al 93,07%.
- El modelo solo declara soporte de ingles; los prompts en otros idiomas pueden degradar la calidad.
- Riesgo de alucinacion: puede generar secuencias plausibles pero no funcionales; toda salida debe validarse con herramientas estructurales y funcionales (ESMFold, InterProScan) antes de uso experimental.
- Sesgos derivados del corpus: entrenado sobre TrEMBL filtrado, puede sobrerrepresentar familias proteicas frecuentes y ofrecer menor novedad (Novedad-Hard 27,67 frente a 34,05 de Claude Opus 5).
- Licencia apache-2.0 permite uso comercial, pero el backbone Qwen3.5-9B puede tener condiciones propias que conviene revisar.
- No se documentan longitudes de contexto ni limites de longitud de secuencia mas alla del rango 1 <= |x| <= 1024 usado en la evaluacion de validez.
- Uso previsto de investigacion; no hay evidencia de validacion experimental en laboratorio para este checkpoint en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hanlard/ProtScribe-CPT
- Coleccion ProtScribe 9B: https://huggingface.co/collections/Hanlard/protscribe-9b-protein-design
- Checkpoint SFT: https://huggingface.co/Hanlard/ProtScribe-SFT
- Checkpoint RL etapa 1: https://huggingface.co/Hanlard/ProtScribe-RL-Stage1
- Checkpoint RL etapa 2: https://huggingface.co/Hanlard/ProtScribe-RL-Stage2
- Repositorio de codigo y resultados: https://github.com/HanlardResearch/ProtScribe-protein-design
- Curvas de entrenamiento RL (SwanLab): https://swanlab.cn/@Hanlard_ZH_PCL/ProtScribe-2Stage-RL-Public/v1/392wng/runs
- Preprint bioRxiv: https://www.biorxiv.org/content/10.64898/2026.12.01.770703v5
- DOI: https://doi.org/10.64898/2026.12.01.770703
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
