# kalcy0n/inkling-humanizer

## Resumen

Inkling 2 Mini Humanizer es un conjunto de adaptadores LoRA en formato GGUF publicados por kalcy0n sobre el modelo base `unsloth/Inkling-2-Mini-GGUF`. Su objetivo es la edición de texto en inglés: reescribir borradores para que resulten más naturales o humanos, decidiendo si conviene eliminar la primera frase de un párrafo o reparar referencias ambiguas tras ese corte. El autor lo presenta como un release experimental de investigación, no como un modelo de propósito general.

El repositorio incluye un adaptador principal de edición (`Inkling-IQ1-RevisionLab-LoRA.gguf`), un adaptador experimental completo entrenado con REINFORCE, entrenamiento supervisado y DPO (`Inkling-IQ1-Human200-LoRA.gguf`), además de módulos auxiliares de lector (rango 16) y escritor (rango 8) y clasificadores JSON para comprobaciones de significado. Todos los adaptadores requieren el mismo modelo base fijado, de 7,76 GB, y un runtime llama.cpp compatible con la arquitectura `inkling2`.

Su relevancia es acotada pero concreta: muestra un flujo de edición textual con validación semántica y evaluación ciega sobre 68 casos sintéticos, donde el enfoque de edición mínima pasó 54 de 68 frente a 32 del borrador sin cambios. Los datos disponibles no indican el número de parámetros del modelo base ni la longitud de contexto nativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el base requiere runtime con soporte para la arquitectura `inkling2`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible como spec del modelo; el ejemplo de despliegue usa `-c 1536` |
| Tipos de cuantización | adaptadores en GGUF sobre base `Inkling-2-Mini-UD-IQ1_S.gguf` (IQ1_S); otras cuantizaciones no verificadas |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptadores LoRA GGUF); clasificadores auxiliares en JSON |

## Arquitectura y entrenamiento

El release se estructura como adaptadores LoRA sobre un modelo base GGUF de 7,76 GB. El adaptador principal funciona como editor por defecto; el adaptador Human200 lo sustituye por completo e incorpora los pesos aprendidos del adaptador padre tras un entrenamiento en tres fases: REINFORCE, entrenamiento supervisado y DPO. Los módulos experimentales de lector y escritor se entrenan por separado (rango 16 y rango 8 respectivamente) y se ejecutan en pasadas distintas, no simultáneamente.

El flujo de edición mínima usa el párrafo precedente y un borrador de al menos dos frases. El lector decide entre mantener el borrador, eliminar la primera frase o pedir una referencia más clara tras el corte; en ese último caso el escritor propone una sintagma nominal que el editor contrasta con la apertura original. La verificación de significado emplea DeBERTa (`MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli`) junto con parámetros JSON ajustados. El cliente Python incluido aplica la plantilla nativa sin modo de razonamiento (etiquetas think desactivadas), selecciona el canal visible del asistente y decodifica de forma codiciosa. No se dispone de datos sobre volumen de tokens de entrenamiento ni composición del dataset del modelo base.

## Capacidades

- Edición y reescritura de texto en inglés para mejorar naturalidad, con instrucciones de revisión específicas.
- Edición mínima guiada por lector: decisión de conservar, eliminar la primera frase o solicitar una referencia más explícita.
- Propuesta de sintagmas nominales de reemplazo mediante el módulo escritor.
- Verificación de cambios de significado mediante clasificadores DeBERTa y reglas numéricas.
- Ejecución en modo sin razonamiento con decodificación codiciosa reproducible.
- No se documentan capacidades de código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Edición de borradores en inglés para publicaciones: el cliente local toma un `draft.txt`, aplica el adaptador de revisión y devuelve una versión revisada sin sobrescribir el original, útil para flujos editoriales con revisión humana posterior.
- Limpieza de aperturas redundantes en párrafos: el lector decide si la primera frase aporta información tras el párrafo previo o si debe eliminarse, reduciendo repeticiones en textos técnicos.
- Reparación de referencias tras un corte: cuando se elimina la primera frase, el escritor propone un sintagma nominal que se contrasta con la apertura original para evitar referencias huérfanas.
- Revisión asistida con control de significado: el verificador basado en DeBERTa marca posibles cambios semánticos para revisión manual, adecuado en entornos donde una reescritura no puede alterar el contenido.
- Experimentación en investigación sobre edición textual: el release ofrece adaptadores comparables (principal, Human200, lector, escritor) y resultados de evaluación ciega para reproducir o contrastar métodos.
- Despliegue local en GPU de consumo: el ejemplo del autor está diseñado para una GPU NVIDIA de 6 GiB colocando expertos seleccionados en CPU mediante `llama-server`, lo que permite probar el editor en estaciones de trabajo modestas.

## Benchmarks y rendimiento

Evaluación ciega sobre 68 casos sintéticos retenidos, con revisores de IA a ciegas; se exige preservar significado, sonar natural y tratar correctamente la apertura:

| Método | Aprobados de 68 |
|---|---:|
| Dejar el borrador sin cambios | 32 |
| Lector anterior | 54 |
| Escritor completo sin consejo del lector | 21 |
| Escritor completo con consejo del lector | 28 |
| Lector nuevo con ediciones mínimas del escritor | 54 |

La edición mínima empató con el lector anterior: preservó 13 de 16 repeticiones útiles y acertó la reparación prevista en solo 3 de 12 casos ambiguos.

Verificador de significado sobre una réplica separada de 64 casos: el modelo contextual aceptó 18 de 32 reescrituras fieles y aceptó erróneamente 6 de 32 reescrituras con cambios; una regla de comparación numérica añadida tras inspeccionar errores redujo esos falsos positivos a 2 en una repetición retrospectiva.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: el ejemplo de despliegue está diseñado para una GPU NVIDIA de 6 GiB, colocando expertos de los bloques 0-5 y 18-23 en CPU. El tamaño del adaptador no representa el uso total de memoria: hay que sumar pesos base (7,76 GB en IQ1_S), buffers del runtime y contexto.
- Modelo base fijado: `unsloth/Inkling-2-Mini-GGUF`, revisión `ae9327c5fbc7333116ba32eee78bb5d2bbefae4f`, archivo `Inkling-2-Mini-UD-IQ1_S.gguf`.
- Runtime: llama.cpp con soporte para la arquitectura `inkling2`. El autor fija el build de Windows CUDA 12 `Unsloth b12588-mix-c0c3de8`; un build genérico sin `inkling2` no carga el base.
- Opciones de despliegue: `llama-server` con `--lora`, parámetros de ejemplo `-np 1 -c 1536 -b 128 -ub 16 -t 2 -tb 2 -fa on -ngl 99 -fit off --cache-ram 0 --no-warmup --no-webui` y regla `-ot` para expertos en CPU.
- Latencia y throughput: no disponibles.
- Cargar un solo adaptador GGUF a la vez con escala 1.0; lector y escritor se usan en pasadas separadas.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de edición textual con adaptadores LoRA GGUF y verificación semántica.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Humanizer | no disponible | no disponible | 54/68 en edición mínima (evaluación ciega) | Apache 2.0 | Hugging Face, adaptadores GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Release experimental de investigación: el autor no garantiza fidelidad semántica automática; indica revisar cada salida.
- Solo inglés; no hay soporte multilingüe documentado.
- El verificador de significado aceptó erróneamente 6 de 32 reescrituras cambiadas antes de la regla numérica y 2 de 32 tras ella en repetición retrospectiva.
- En casos ambiguos, la edición mínima solo acertó la reparación en 3 de 12; hay que comprobar nombres, humor y repeticiones intencionadas antes de aceptar un corte.
- Compatibilidad muy restringida: solo se verifica una cuantización del base (`Inkling-2-Mini-UD-IQ1_S.gguf`) y un runtime concreto; otras cuantizaciones y runtimes no están verificadas.
- Solo se puede cargar un adaptador a la vez con escala 1.0.
- Tras un fallo de archivo, los pesos individuales se recuperaron y verificaron contra sus hashes; la reproducibilidad numérica se comprobó para las decisiones del lector.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias (runtime, DeBERTa) tienen sus propias condiciones que deben revisarse.
- No hay datos de parámetros, contexto nativo, sesgos ni tasas de alucinación del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kalcy0n/inkling-humanizer
- Modelo base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Revisión fijada del base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/tree/ae9327c5fbc7333116ba32eee78bb5d2bbefae4f
- Runtime llama.cpp (Unsloth, Windows CUDA 12): https://github.com/unslothai/llama.cpp/releases/tag/b12588-mix-c0c3de8
- DeBERTa usado por el verificador: https://huggingface.co/MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli/tree/6f5cf0a2b59cabb106aca4c287eed12e357e90eb
