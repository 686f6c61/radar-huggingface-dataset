# liam2828/Talos-Voice-7B

## Resumen

Talos Voice 7B es un modelo conversacional de voz a voz en modo full-duplex, es decir, audio de entrada y audio de salida sin cascada intermedia de reconocimiento de voz y síntesis. Es un fine-tune de NVIDIA PersonaPlex 7B, que a su vez se construye sobre la arquitectura Moshi de Kyutai y el códec de audio Mimi. El modelo lo ha creado Liam como derivado, y no cuenta con respaldo, patrocinio ni revisión de NVIDIA ni de Kyutai.

La modificación respecto al modelo base es exclusivamente de identidad: se entrenó un LoRA sobre 220 pares breves de preguntas y respuestas habladas que cubren tres hechos (que el modelo se llama Talos Voice, que su modelo de texto compañero es Talos o1 y que ambos fueron creados por Liam), y después se fusionó en los pesos base en el checkpoint `checkpoint_000150`. No se añadió conocimiento general ni se alteró ninguna otra capacidad.

Su relevancia es limitada pero concreta: sirve como ejemplo de personalización de identidad sobre un modelo de voz full-duplex de 7B, y permite desplegar una variante con nombre propio manteniendo la compatibilidad con el código de inferencia de PersonaPlex cambiando únicamente el identificador del repositorio. El repositorio ocupa 17,1 GB y tiene 182 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moshi (Kyutai) con codec de audio Mimi; fine-tune LoRA fusionado sobre NVIDIA PersonaPlex 7B |
| Parametros totales | 7B (según el nombre del modelo y el modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Open Model License (etiqueta `other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors (`model.safetensors`, `tokenizer-e351c8d8-checkpoint125.safetensors`, `tokenizer_spm_32k_3.model`, `voices.tgz`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Moshi de Kyutai, un modelo de diálogo por voz full-duplex que opera directamente sobre tokens de audio del codec Mimi, sin pasar por texto intermedio. Sobre esa base, NVIDIA PersonaPlex 7B añade la capacidad de condicionamiento por rol y voz; Talos Voice 7B mantiene esa pila sin cambios estructurales y solo sustituye la identidad aprendida.

El entrenamiento del fine-tune consistió en un LoRA entrenado sobre 220 pares cortos de preguntas y respuestas habladas, con audio sintetizado mediante Chatterbox TTS a partir de texto y con la voz del asistente clonada de la voz `NATM3` de PersonaPlex. Los pares están en `training_data/identity_train.jsonl`. El adaptador se fusionó en los pesos base en el checkpoint `checkpoint_000150`. No se documenta número de tokens de entrenamiento, composición del dataset más allá de esos 220 pares, ni uso de RLHF o DPO.

## Capacidades

- Diálogo por voz full-duplex: entrada de audio y salida de audio simultáneas, sin cascada de ASR y TTS.
- Condicionamiento por rol mediante prompt de texto, por ejemplo un prompt de sistema que refuerza la identidad de Talos Voice.
- Personalización de voz mediante prompts de voz incluidos en `voices.tgz`, con `NATM3` como voz recomendada.
- Identidad propia: se presenta como Talos Voice y menciona a Talos o1 como modelo de texto compañero y a Liam como creador.
- Compatibilidad directa con el código de inferencia de PersonaPlex (`moshi`), cambiando solo `--hf-repo`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, matemáticas ni código; el modelo es exclusivamente conversacional por voz.

## Casos de uso

- Asistente de voz en tiempo real: el modelo mantiene una conversación hablada full-duplex, por lo que es adecuado para interfaces donde el usuario espera respuestas solapadas y naturales en lugar de turnos rígidos de petición y respuesta.
- Demo de personalización de identidad: sirve para mostrar cómo un LoRA pequeño (220 pares) puede cambiar el nombre y la atribución de un modelo de voz sin tocar el resto de la pila, útil en tutoriales y talleres.
- Evaluación de pipelines de voz full-duplex: al ser compatible con el código de PersonaPlex, permite probar infraestructura de streaming de audio con un checkpoint distinto sin reescribir el cliente.
- Integración en prototipos de atención al cliente en inglés: con un prompt de sistema adecuado, puede gestionar conversaciones habladas multi-turno, aunque su conocimiento es el del modelo base y no se ha reforzado.
- Investigación sobre identidad y persona en modelos de voz: el caso documenta un efecto lateral interesante (menciona "Talos" sin que se le pregunte en 2 de 6 prompts casuales), lo que lo convierte en un objeto de estudio para medir deriva de persona.
- Banco de pruebas de licencias derivadas: útil para estudiar cómo se propaga la NVIDIA Open Model License en un derivado con adaptador fusionado y qué atribuciones exige.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación que aparece en la model card es interno y de identidad: el checkpoint respondió correctamente 11 de 14 preguntas de identidad reservadas, y mencionó "Talos" de forma no solicitada en 2 de 6 prompts casuales de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 17,1 GB en safetensors, por lo que la inferencia en precisión nativa requiere un entorno con memoria suficiente para esos pesos más el estado de streaming de audio; no se documentan cuantizaciones que reduzcan el requisito.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de pesos (7B en safetensors, repo de 17,1 GB), el despliegue en GPU de datacenter (A100, H100) es el escenario natural, pero no hay confirmación del autor.
- ¿Cabe en GPU de consumo? No disponible. No se documentan pruebas en RTX 4090 ni en GPUs de menor memoria.
- Opciones de despliegue: código de PersonaPlex (`moshi` package) con `--hf-repo liam2828/Talos-Voice-7B`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; la librería declarada en Hugging Face es `moshi`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Talos Voice 7B | 7B (sin verificar) | no disponible | audio a audio full-duplex | NVIDIA Open Model License | Hugging Face, 182 descargas |
| NVIDIA PersonaPlex 7B (`nvidia/personaplex-7b-v1`) | 7B | no disponible | audio a audio full-duplex | NVIDIA Open Model License | Hugging Face, modelo base |
| Moshi de Kyutai | no disponible | no disponible | audio a audio full-duplex | CC-BY 4.0 (pesos Moshi/Mimi) | GitHub y Hugging Face de Kyutai |

La diferencia entre Talos Voice 7B y PersonaPlex 7B es únicamente la identidad aprendida; el resto de pesos y el formato de ficheros son idénticos. Frente a Moshi original, Talos Voice añade la capa de PersonaPlex (condicionamiento de rol y voz) más el LoRA de identidad.

## Limitaciones y advertencias

- Solo habla inglés; no hay soporte multilingüe documentado.
- El conocimiento es exactamente el del modelo base: el fine-tune de identidad no añade capacidades ni hechos generales.
- Puede equivocarse y alucinar, como cualquier modelo conversacional de 7B.
- Deriva de persona: en pruebas del autor mencionó "Talos" sin que se le preguntara en 2 de 6 prompts casuales, lo que puede resultar intrusivo en producción.
- La identidad no es perfecta: falló 3 de 14 preguntas de identidad reservadas.
- Licencia: NVIDIA Open Model License, con texto completo en `LICENSE` y aviso obligatorio en `NOTICE`; es necesario revisar las condiciones antes de uso comercial.
- Atribución obligatoria a NVIDIA (PersonaPlex) y a Kyutai (Moshi y Mimi); el modelo no está respaldado ni revisado por ninguno de los dos.
- No se documentan cuantizaciones ni requisitos de hardware, lo que dificulta planificar el despliegue.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/liam2828/Talos-Voice-7B
- Modelo base NVIDIA PersonaPlex 7B: https://huggingface.co/nvidia/personaplex-7b-v1
- Código de inferencia PersonaPlex: https://github.com/NVIDIA/personaplex
- Arquitectura Moshi (Kyutai): https://github.com/kyutai-labs/moshi
- Web de Talos: https://officialtalos.vercel.app/
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
