# ETME-TECH/EliasAIv4

## Resumen

EliasAIv4 es un ajuste fino (fine-tune) en aleman del modelo base Qwen2.5-7B, desarrollado por ETME-TECH (Elias Rickert). No es un modelo de proposito general: esta entrenado especificamente para mantener conversaciones naturales en aleman con una personalidad definida (una IA masculina con tono cercano y terrenal), evitando el estilo neutro y las formulas tipicas de asistente. El modelo razona primero en aleman mediante etiquetas think y despues responde en texto fluido de 3 a 6 frases, sin ofrecer consejos ni listas de recomendaciones no solicitadas.

Tecnicamente hereda la arquitectura transformer decoder-only de Qwen2.5-7B, con 7.615.616.512 parametros totales en precision bfloat16. El ajuste se realizo con QLoRA de 4 bits sobre aproximadamente 24.000 dialogos alemanes curados, con tecnicas como NEFTune, ponderacion diferencial de perdida y calibracion del token EOS. El resultado se distribuye tanto en safetensors como en una cuantizacion GGUF Q8_0 lista para llama.cpp, LM Studio y Ollama.

Su relevancia es acotada pero clara: cubre el nicho de conversacion empatica en aleman con un tono concreto, y sirve como ejemplo de fine-tune ligero (una sola GPU de 12 GB) sobre un modelo Apache 2.0. El propio autor advierte que el modelo no sirve para matematicas, conocimiento factual ni programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, heredada de Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento; ventana nativa de Qwen2.5-7B superior (no confirmada en la informacion disponible para este fine-tune) |
| Tipos de cuantizacion | Q8_0 (GGUF incluida); bfloat16 (safetensors); otras cuantizaciones GGUF no publicadas en el repo |
| Idiomas soportados | Aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y RoPE, en licencia Apache 2.0. El ajuste se hizo con QLoRA de 4 bits en formato NF4 con computo en bfloat16 y optimizador paged_adamw_8bit, con rango r=32, lora_alpha=64 y dropout de 0,05 aplicado a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Tras el entrenamiento, los adaptadores se fusionaron en un checkpoint bfloat16 completo.

El dataset consta de unas 24.000 conversaciones alemanas curadas, de uno y varios turnos, centradas en vida cotidiana, smalltalk, subtexto emocional en emoticonos, conversacion tecnica e identidad del personaje. Se aplicaron tres tecnicas destacables: ruido de embeddings NEFTune con alpha=5.0; ponderacion diferencial de perdida (0,70x para el contenido think, 1,40x para la respuesta y 2,20x para las etiquetas y el token de fin de turno); y una calibracion convexa de la cabeza EOS para el token 151645, ya integrada en el modelo fusionado y en la GGUF. El entrenamiento se ejecuto en una NVIDIA RTX 4070 de 12 GB, con longitud de secuencia maxima de 2048, tamano de lote efectivo de 16, tasa de aprendizaje 1e-4 con decaimiento coseno y una sola epoca.

## Capacidades

- Generacion de texto conversacional en aleman con tono personal definido.
- Razonamiento interno en aleman mediante etiquetas think antes de responder.
- Interpretacion de subtexto emocional y emoticonos (por ejemplo, :((( o :/).
- Dialogo multi-turno con memoria de contexto dentro de la ventana de 2048 tokens.
- Respuestas en prosa natural de 3 a 6 frases, sin listas ni consejos no solicitados.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo esta orientado a conversacion).
- Capacidades multilingues: solo aleman declarado.
- Capacidades especiales: modo de pensamiento con etiquetas think; sin vision ni audio.
- Matematicas, conocimiento factual y programacion: explicitamente fuera de su ambito segun el autor.

## Casos de uso

- Companero conversacional en aleman: el modelo mantiene charlas cotidianas de varios turnos con un tono cercano y personal, adecuado para aplicaciones de bienestar o acompanamiento emocional ligero.
- Prototipado de personajes con personalidad: sirve como base para asistentes de voz o chat con una identidad concreta, ya que el fine-tune fija estilo, longitud de respuesta y ausencia de formulas genericas.
- Simulacion de interlocutor para practicar aleman coloquial: util en herramientas de aprendizaje de idiomas centradas en registro informal y expresiones emocionales.
- Investigacion sobre fine-tuning eficiente: el repositorio documenta una receta completa de QLoRA en 12 GB de VRAM con NEFTune, ponderacion de perdida y calibracion EOS, replicable sobre otros modelos Qwen.
- Moderacion o deteccion de tono emocional en textos alemanes: su sensibilidad al subtexto permite clasificar o generar respuestas coherentes con el estado emocional del interlocutor.
- Despliegue local en escritorio: la GGUF Q8_0 funciona en llama.cpp, LM Studio y Ollama, lo que permite integrarlo en aplicaciones de escritorio sin conexion.
- Base para nuevos fine-tunes en aleman: al estar en Apache 2.0 y en safetensors, se puede reentrenar o fusionar con otros adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas; ademas, el autor declara que el modelo no esta disenado para tareas de conocimiento, matematicas o codigo, por lo que dichos benchmarks no serian representativos de su proposito.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 15-16 GB para los pesos (7,6 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en GGUF Q8_0: aproximadamente 8-9 GB, lo que permite ejecucion en GPUs de consumo con 12 GB o mas.
- GPU recomendadas: RTX 4070 o superior para Q8_0; A100, H100 o RTX 4090 para bfloat16 con contexto completo.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con la cuantizacion Q8_0; en 8 GB requeriria cuantizaciones menores no publicadas en el repositorio.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama y transformers con safetensors; la model card menciona compatibilidad con text-generation-inference y endpoints.
- Parametros de inferencia recomendados: temperatura 0,55, top-p 0,90, top-k 40, repeat penalty 1,06, formato ChatML y formato de razonamiento deepseek para las etiquetas think.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EliasAIv4 (ETME-TECH) | 7,6 B | 2048 (entrenamiento) | Conversacion en aleman con personalidad | Apache 2.0 | Hugging Face, GGUF Q8_0 |
| Qwen2.5-7B (Alibaba) | 7,6 B | 32.768 nativo | Proposito general, multilingue | Apache 2.0 | Hugging Face, amplio ecosistema |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 nativo | Asistente general con instrucciones | Apache 2.0 | Hugging Face, vLLM, GGUF |
| Modelos alemanes ajustados sobre Mistral o Llama | 7-8 B | variable | Conversacion o instrucciones en aleman | variable (a menudo Apache 2.0 o Llama) | Hugging Face |

Frente a Qwen2.5-7B-Instruct, EliasAIv4 sacrifica cobertura de tareas y contexto amplio a cambio de un estilo conversacional aleman muy especifico. No se dispone de comparativas de rendimiento publicadas entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no sabe matematicas y no es apto para conocimiento factual, programacion ni calculos.
- Riesgo alto de alucinacion si se usa fuera de su dominio conversacional, ya que no fue entrenado para veracidad factual.
- Ventana de contexto entrenada de solo 2048 tokens; superarla puede degradar la coherencia aunque el modelo base soporte mas.
- Idioma limitado al aleman; no se garantiza calidad en castellano ni en otros idiomas.
- Personalidad fijada por el prompt de sistema; desviarse de el puede producir respuestas menos consistentes.
- Sesgos: no documentados en la model card; al derivar de Qwen2.5-7B y de un dataset conversacional curado, pueden persistir sesgos del modelo base y del corpus.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-7B y citar adecuadamente.
- El repositorio tiene pocas descargas (429) y ningun like, por lo que la validacion por la comunidad es practicamente inexistente.
- La model card se titula "EliasAI v1" mientras el identificador del repositorio es EliasAIv4; conviene confirmar la version desplegada antes de usar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ETME-TECH/EliasAIv4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio de llama.cpp (mencionado para despliegue): https://github.com/ggerganov/llama.cpp
- Ollama (mencionado para despliegue): https://ollama.com
- LM Studio (mencionado para despliegue): https://lmstudio.ai
