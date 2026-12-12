# ElDiabolo/BioAcoustics-Gemma-4-E4B-SoundWel

## Resumen

BioAcoustics-Gemma-4-E4B-SoundWel es un adaptador LoRA (PEFT) sobre el modelo multimodal `google/gemma-4-E4B-it`, entrenado para clasificación y razonamiento sobre audio bioacústico de ganado porcino. Lo desarrolla el usuario ElDiabolo en el marco de la competición White Circle Halo (pista `ft-gemma`, equipo liderado por `@lorenzpfei`). El modelo resuelve tareas de etiquetado acústico estructurado: frecuencia de vocalización, clase de edad, valencia de bienestar, contexto conductual y sexo del animal, a partir de forma de onda nativa.

El adaptador se entrena con el framework Halo 1.3.0 mediante su ruta de SFT de audio nativo (`audio_sft: true`), manteniendo congelado el `audio_tower` USM-Conformer del modelo base y aplicando LoRA únicamente al modelo de lenguaje (`r=16, alpha=32`, BF16, 1× H100 vía Modal). El repositorio pesa 0,1 GB, lo que confirma que se distribuyen solo los pesos del adaptador, no el modelo completo.

Su relevancia es doble: por un lado, demuestra que un adaptador LoRA pequeño sobre un modelo multimodal abierto puede superar ampliamente al modelo base en una tarea de dominio estrecho (46,7% → 79,6% en precisión global de cinco tareas); por otro, cuantifica explícitamente el coste de la especialización, con una caída en audio humano no verbal (ESC-50) del 72,5% al 50,0%. Es un caso de estudio útil sobre especialización de dominio y olvido catastrófico en modelos de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Gemma 4 (torre de audio USM-Conformer congelada + LM) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,1 GB; el modelo base no se distribuye en este repo) |
| Parametros activos | No disponible (el modelo base E4B es de tipo eficiente; no se detalla el desglose) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado y publicado en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponible (la tarea es de clasificación acústica, no de generación multilingüe) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-E4B-it`, un modelo multimodal audio-texto. La torre de audio (USM-Conformer) permanece congelada durante el entrenamiento y el ajuste se limita al modelo de lenguaje mediante LoRA con rango 16 y alpha 32, en precisión BF16 sobre una única GPU H100. El entrenamiento usa la ruta de SFT de audio nativo del framework Halo 1.3.0, que consume directamente la forma de onda en lugar de características preextraídas, lo que permite condicionar la respuesta a la señal acústica real.

El conjunto de datos es `ElDiabolo/SoundWel-QA`, derivado de la SoundWel Database (Briefer et al., *Scientific Reports*, 2022; CC BY 4.0). La evaluación se realiza sobre 450 ejemplos retenidos con separación por fecha de equipo (`team-date-disjoint`) para evitar fuga de información. Se entrenaron tres semillas (42, 123, 456) y se reportan media y desviación típica, lo que aporta una estimación de robustez poco habitual en adaptadores de este tipo. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación acústica estructurada de vocalizaciones porcinas en cinco tareas: `frequency`, `age` (3 clases), `welfare` (valencia), `context` y `sex`.
- Procesamiento de audio nativo en forma de onda (ruta `audio_sft`), sin depender de features preextraídos.
- Razonamiento audio-texto: el modelo recibe audio y devuelve respuestas textuales sobre el contenido acústico.
- Retención de capacidades textuales del modelo base: ARC-Challenge pasa de 89,0% a 92,0% tras el ajuste, sin olvido catastrófico en texto.
- Conservación de rechazos de seguridad veterinaria del modelo base.
- Conmutación del adaptador: puede desactivarse para audio no porcino, recuperando el comportamiento del modelo base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo thinking en la información disponible.

## Casos de uso

- Monitorización de bienestar animal en explotaciones porcinas: el modelo clasifica la valencia de bienestar a partir de vocalizaciones (76,0% en el mejor seed), lo que permite detectar situaciones de estrés de forma automatizada y continua sobre streams de audio.
- Etiquetado semiautomático de grandes archivos bioacústicos: con un 98,0% en clasificación de frecuencia y 80,0% en clase de edad, sirve como preetiquetador para revisión humana en estudios de comportamiento.
- Investigación en bioacústica: clasificación de contexto conductual (73,3%) y sexo (68,0%) para análisis poblacionales y estudios de estructura social.
- Auditoría de proveedores y certificación de bienestar: uso como componente de un sistema de evidencia acústica que complemente inspecciones presenciales.
- Filtrado y enrutado de audio en pipelines de granja inteligente: el adaptador puede activarse solo para segmentos identificados como porcinos y desactivarse para el resto, aprovechando la conmutación documentada.
- Base para adaptadores de dominio en otras especies: la receta (torre de audio congelada + LoRA en el LM + SFT de audio nativo) es reutilizable con datasets bioacústicos equivalentes.
- Evaluación de olvido catastrófico en multimodalidad: útil como referencia metodológica por su control de intercambio de audio y su evaluación multi-semilla.

## Benchmarks y rendimiento

Resultados sobre `ElDiabolo/SoundWel-QA` retenido (n=450, separación por fecha de equipo). Se muestran el modelo base, el mejor seed y la media de tres semillas.

| Tarea (n) | Base E4B-it | Solo duración | Mejor seed 42 | Media 3 semillas ± std | Silencio |
|---|---:|---:|---:|---:|---:|
| Global 5 tareas (450) | 46,7% | — | 79,6% | 77,3 ± 2,1% | 46,7% |
| `frequency` (100) | 50,0% | 79,0% | 98,0% | 96,7 ± 1,2% | 50,0% |
| `age` 3 clases (90) | 33,3% | 26,7% | 80,0% | 81,5 ± 1,7% | 33,3% |
| `welfare` valencia (100) | 50,0% | 60,0% | 76,0% | 74,0 ± 2,0% | 50,0% |
| `context` (60) | 50,0% | 38,3% | 73,3% | 72,2 ± 1,0% | 50,0% |
| `sex` (100) | 50,0% | 70,0% | 68,0% | 60,7 ± 6,7% | 50,0% |

Controles adicionales reportados por el autor:

| Control | Resultado |
|---|---|
| ARC-Challenge (100 preguntas solo texto) | 89,0% → 92,0% (+3,0 pts) |
| Intercambio de audio (audio swap) | 79,6% → 18,2% |
| ESC-50 humano no verbal (`laughing` vs `crying_baby`, n=80) | 72,5% → 50,0% |

## Requisitos de hardware

- El adaptador LoRA pesa 0,1 GB; el requisito real lo marca el modelo base `google/gemma-4-E4B-it`, cuyos pesos no se incluyen en este repositorio.
- Entrenamiento documentado: 1× H100 en BF16 mediante Modal.
- VRAM de inferencia: no disponible en la información proporcionada; depende del tamaño del modelo base y de la cuantización elegida.
- GPU consumer: no se confirma compatibilidad; el adaptador es ligero, pero la viabilidad en RTX 4090 u otras consumer depende del modelo base y de su cuantización, dato no documentado.
- Despliegue: al ser un adaptador PEFT en safetensors, requiere cargar el modelo base y aplicar el adaptador con la librería `peft`. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación más directa disponible es contra el propio modelo base y contra la línea base de solo duración, ya recogidas en la tabla de benchmarks.

| Modelo | Relación | Global 5 tareas | Licencia | Disponibilidad |
|---|---|---:|---|---|
| `google/gemma-4-E4B-it` (base) | Modelo base sin ajuste | 46,7% | Gemma | Hugging Face |
| Solo duración (baseline) | Heurística de duración | No reportado en global | — | — |
| BioAcoustics-Gemma-4-E4B-SoundWel | Adaptador LoRA especializado | 79,6% (mejor seed) | Gemma | Hugging Face |

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado solo con audio porcino; en audio humano no verbal (ESC-50) cae del 72,5% al 50,0%. El autor recomienda desactivar el adaptador para audio no porcino.
- La tarea de sexo es la más débil y la más inestable: 60,7 ± 6,7% de media en tres semillas, frente a 68,0% en el mejor seed.
- El control de silencio se sitúa en el 46,7% global, lo que indica que parte del rendimiento depende de la señal acústica y no de sesgos del prompt, pero no elimina el riesgo de respuestas espurias en entradas degeneradas.
- Riesgo de alucinación no cuantificado: no se documentan métricas de calibración ni de abstención fuera de las cinco tareas entrenadas.
- Idiomas soportados no documentados; el modelo está orientado a clasificación acústica, no a generación multilingüe.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, con obligaciones de atribución y restricciones de uso aceptable. Es un fine-tune comunitario independiente, no afiliado ni respaldado por Google.
- El dataset de origen (SoundWel) es CC BY 4.0; conviene verificar las condiciones de atribución al redistribuir derivados.
- Sin datos de benchmarks en tareas generales de audio más allá de los controles reportados; no debe asumirse un rendimiento generalista.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElDiabolo/BioAcoustics-Gemma-4-E4B-SoundWel
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/ElDiabolo/SoundWel-QA
- SoundWel Database (Briefer et al., Scientific Reports, 2022): https://doi.org/10.5281/zenodo.8252482
