# KhawajaAfnan/voicecode-asr

## Resumen

VoiceCode ASR es un ajuste fino mediante LoRA del modelo Qwen3-ASR-1.7B, desarrollado por KhawajaAfnan, orientado a un nicho muy concreto: la transcripción de audio que contiene valores tecnicos que deben escribirse en su forma tipográfica exacta (rutas de fichero, comandos de shell, URLs, correos electrónicos, números de teléfono e identificadores de referencia). Los reconocedores de voz generalistas transcriben correctamente las palabras pero las escriben como se pronuncian, lo que inutiliza el resultado para pegarlo en una terminal o almacenarlo en una base de datos.

El modelo parte de la arquitectura Qwen3-ASR-1.7B (un transformer especializado en reconocimiento automático del habla) y se entrena con LoRA sobre una única GPU de consumo, lo que lo hace desplegable de forma completamente local y sin enviar audio a servidores externos. Cuenta con 2.038.052.480 parámetros y se distribuye en formatos safetensors y GGUF bajo licencia Apache 2.0.

Su relevancia radica en que demuestra que un ajuste fino pequeño y barato puede cerrar buena parte de la brecha con sistemas en la nube mucho más grandes en una tarea de formato estricto: según la benchmark propia del autor (VoiceCodeBench, 300 grabaciones reales), el modelo base obtiene un 50,0% y el ajuste fino alcanza un 61,7% con beam search, llegando al 64,3% en configuración de ensemble local, prácticamente empatado con los mejores sistemas propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para reconocimiento automático del habla (Qwen3-ASR) con adaptadores LoRA |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repositorio); otros tipos no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA sobre Qwen3-ASR-1.7B, un modelo de reconocimiento automático del habla de la familia Qwen3. No se especifica en la información disponible la arquitectura interna detallada del codificador de audio ni del decodificador, ni el número de tokens de entrenamiento empleados. El ajuste se realizó sobre una única GPU de consumo, lo que subraya la ligereza del procedimiento.

El objetivo del entrenamiento fue corregir errores de formato: el modelo base escucha correctamente los valores pero los transcribe como palabras ("five zero eight five five five...", "migration slash two zero two six..."). El ajuste enseña al modelo a emitir la forma tipográfica exacta (`508-555-0151`, `migrations/20260506_add_claim_index.sql`). Se mencionan varias versiones del ajuste (v8, v9, v12, v13a, v14, v15, v16w, v17), algunas entrenadas con hablantes reales clonados por voz. No se detalla la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

La receta de ensemble local combina diez decodificaciones de los distintos checkpoints LoRA (beam 4 y una greedy) para generar hasta diez transcripciones candidatas, que se puntúan mediante la log-verosimilitud que asignan cinco modelos ASR (v14, v16w, v17, v9 y el Qwen3-ASR-1.7B base) junto con un prior de texto calculado con Qwen3-8B-Base (peso 1, sin ajustar). Gana el candidato con menor puntuación total.

## Capacidades

- Transcripción de audio a texto con formato tipográfico exacto de valores técnicos: rutas de fichero, comandos de shell, URLs, correos electrónicos, números de teléfono e identificadores de referencia.
- Reconocimiento de voz general con una tasa de error de palabra del 2,8% en LibriSpeech (300 enunciados reservados), sin degradación respecto al modelo base.
- Decodificación con beam search (4 haces) y decodificación greedy.
- Funcionamiento completamente offline, sin salida de audio de la máquina.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio de entrada adicional: no disponible.

## Casos de uso

- Dictado de tickets de soporte técnico: el modelo transcribe conversaciones donde aparecen correos, números de teléfono e identificadores de referencia, escribiéndolos en su forma exacta para que puedan copiarse directamente al sistema de ticketing sin corrección manual.
- Generación de mensajes de commit por voz: un desarrollador dicta la descripción del cambio incluyendo rutas de fichero; el modelo devuelve `migrations/20260506_add_claim_index.sql` en lugar de la versión deletreada, lista para pegar en Git.
- Documentación de comandos de terminal: al dictar instrucciones como `npm test -- --grep auth`, el transcriptor preserva los guiones, dobles guiones y argumentos exactos, lo que permite incorporarlos a guías y runbooks sin retoques.
- Atención al cliente con datos de contacto: en llamadas de soporte donde el cliente dicta su correo o teléfono, el modelo genera valores listos para almacenar en el CRM, con una mejora medida de 0/35 a 24/35 números de teléfono correctos en 35 hablantes no vistos.
- Transcripción de notas de reuniones técnicas: reuniones de ingeniería donde se citan URLs, identificadores de incidencias y rutas de repositorio; el modelo produce un acta con los valores en formato utilizable.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sobre una GPU de consumo, es adecuado para organizaciones que no pueden enviar audio a servicios en la nube por motivos regulatorios o de confidencialidad.
- Herramienta de accesibilidad para desarrolladores: dictado por voz de código y comandos para profesionales con movilidad reducida, sin depender de conexión a internet.

## Benchmarks y rendimiento

Resultados en VoiceCodeBench (300 grabaciones humanas reales; un clip cuenta solo si todos sus valores son exactos). La puntuación se realizó con un scorer local que coincide con los juicios oficiales de GPT-5.5 en el 95% de 34.086 veredictos de valores; el autor indica que no ha ejecutado el juez oficial sobre sus salidas.

| Sistema | VoiceCodeBench (300 clips) |
|---|---:|
| OpenAI GPT-Transcribe | 65,0% |
| OpenAI GPT Live (streaming) | 64,7% |
| VoiceCode ASR, ensemble local | 64,3% |
| xAI Grok Voice 2.0 | 60,3% |
| Google Chirp 3 | 60,0% |
| Mistral Voxtral Mini Transcribe 2 | 59,7% |
| AssemblyAI Universal 3.5 Pro | 58,7% |
| OpenAI Whisper large-v3 | 57,3% |
| Qwen3-ASR-1.7B base (sin ajuste) | 50,0% |
| Deepgram Nova-3 | 49,7% |
| NVIDIA Parakeet TDT 0.6B v3 | 42,7% |

Variantes individuales del ajuste:

| Variante | VoiceCodeBench | 35 hablantes no vistos (alfanumérico) |
|---|---:|---:|
| v14, greedy | 59,3% | 72,4% |
| v14, beam search (4 haces) | 61,7% | no disponible |
| v17 (hablantes reales clonados), greedy | 58,7% | 81,9% |
| Ensemble local | 64,3% | no disponible |
| Qwen3-ASR-1.7B base | 50,0% | 32,4% |

Otras comprobaciones reportadas: frente al modelo base, el modelo individual mejora +9,3 puntos (40 clips corregidos, 12 empeorados; p < 0,001; IC 95% [+4,7, +13,7]). En selección honesta (elegir la mejor ejecución en una mitad y reportar la otra) la mejora media es de +7,4 puntos en 20 particiones aleatorias. En LibriSpeech la tasa de error de palabra es del 2,8%, sin cambios respecto al base. En números de teléfono hablados por 35 hablantes no vistos se pasa de 0/35 a 24/35 correctos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.038 millones de parámetros, en fp16 requiere aproximadamente 4 GB solo para pesos, y en cuantización GGUF de 4 bits alrededor de 1,2-1,5 GB, más overhead de activaciones y del codificador de audio.
- GPU recomendadas: el autor indica que el ajuste fino se realizó en una única GPU de consumo; para inferencia basta una GPU de consumo moderna con suficiente VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090). GPU de datacenter como A100 o H100 no son necesarias.
- Cabe en GPU de consumo: sí, según la model card ("runs offline on a normal PC").
- Opciones de despliegue: transformers (librería indicada), GGUF para llama.cpp u Ollama; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles. El ensemble local requiere diez decodificaciones y la puntuación con cinco modelos ASR más un prior de texto con Qwen3-8B-Base, lo que multiplica el coste computacional frente a una sola pasada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VoiceCodeBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoiceCode ASR | 2.038 M | no disponible | 64,3% (ensemble) / 61,7% (individual) | Apache 2.0 | Hugging Face, local |
| Qwen3-ASR-1.7B base | 1.700 M (aprox., según nombre) | no disponible | 50,0% | no disponible en la información | Hugging Face |
| OpenAI Whisper large-v3 | no disponible | no disponible | 57,3% | no disponible en la información | API / local |
| OpenAI GPT-Transcribe | no disponible | no disponible | 65,0% | propietaria | API en la nube |

La comparación se limita a la benchmark propia del autor; no se dispone de resultados en benchmarks estándar como MMLU o HumanEval, que no aplican a un modelo ASR.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se garantiza su comportamiento en castellano u otros idiomas.
- La benchmark VoiceCodeBench es propiedad del autor y el scorer local solo coincide con el juez oficial en el 95% de los veredictos; el juez oficial no se ha ejecutado sobre las salidas del modelo.
- La receta de ensemble se eligió tras probar varios selectores sobre el mismo conjunto de test; el propio autor advierte que el 64,3% puede ser optimista en aproximadamente un punto. Los números del modelo individual no dependen de esa elección.
- La diferencia con OpenAI GPT-Transcribe (193 clips frente a 195) está dentro del ruido estadístico en 300 clips, por lo que no debe interpretarse como una ventaja.
- Riesgo de alucinación en valores: si el audio es ambiguo, el modelo puede emitir un valor con formato correcto pero contenido incorrecto; conviene validación posterior en producción.
- No se documentan sesgos específicos del ajuste; al heredar el modelo base, puede arrastrar los sesgos de Qwen3-ASR-1.7B en acentos y condiciones acústicas.
- No hay información sobre tool calling, agentes ni contexto largo; no debe asumirse su disponibilidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR-1.7B tiene su propia licencia que conviene verificar antes de desplegar en producción.
- El ensemble local multiplica el coste de inferencia (diez decodificaciones y puntuación con seis modelos), lo que puede ser inviable en entornos con latencia estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhawajaAfnan/voicecode-asr
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Código y demo: https://huggingface.co/KhawajaAfnan/voicecode-asr (según la model card, el repositorio incluye modelo, ficheros GGUF, código y demo)
