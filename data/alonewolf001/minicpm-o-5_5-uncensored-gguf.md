# alonewolf001/MiniCPM-o-5_5-Uncensored-GGUF

## Resumen

MiniCPM-o 5.5 Uncensored GGUF es una cuantización en formato GGUF del modelo multimodal openbmb/MiniCPM-o 5_5, publicada por alonewolf001 y cuantizada por el equipo de AtomicChat a partir del modelo base de OpenBMB. El modelo es any-to-any (texto, imagen y voz) y activa el pipeline full-duplex, pensado para conversaciones locales de voz y vídeo.

Se distribuye como un paquete modular: un único fichero de lenguaje GGUF en nueve variantes de cuantización (desde LCO IQ1_S de 7,76 GB hasta AD-Q5_K_M de 26,25 GB) más directorios compartidos de audio (2,39 GB), visión (3,50 GB) y conversión token2wav. La variante está marcada como "uncensored", lo que implica que se han retirado o relajado las capas de rechazo del modelo base.

El modelo tiene 13,4 mil millones de parámetros según los metadatos del Hub y arquitectura MoE, y requiere el runtime llama.cpp-omni de OpenBMB para producir voz. Su relevancia radica en ofrecer conversación de voz y vídeo de baja huella de memoria en hardware local sin GPU dedicada de gran tamaño.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (any-to-any), decodificación full-duplex según el modelo base |
| Parametros totales | 13.436.809.856 (13,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: LCO IQ1_S+Q4_K, GSQ-RCO-IQ2_M, AD-IQ2_M, LCO AD-IQ2_M, GSQ-RCO-IQ3_S, AD-IQ3_S, LCO AD-IQ3_S, Q4_K_M, AD-Q5_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo cuantizado) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts multimodal con soporte any-to-any desarrollado por OpenBMB. La cuantización no modifica la arquitectura: se mantienen el codificador de visión, el stack de audio y el decodificador de voz token2wav, empaquetados en directorios separados (`vision`, `audio`, `tts`, `token2wav-gguf`).

El autor de la cuantización no publica información sobre el conjunto de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el proceso original. Tampoco se detalla el método de calibración de las cuantizaciones AD (posiblemente "Adam"/actividad-dinámica, no disponible) ni las diferencias exactas entre las variantes GSQ-RCO y AD. El modelo está marcado como "uncensored", lo que implica la eliminación de las capas de rechazo, pero no se documenta el procedimiento.

## Capacidades

- Generación de texto y conversación multi-turno.
- Comprensión de imagen (requiere directorio `vision`).
- Entrada y salida de audio, con síntesis de voz mediante token2wav.
- Conversación full-duplex: entradas y salidas simultáneas de voz y vídeo.
- Modo any-to-any: acepta y produce combinaciones de texto, imagen y audio.
- Ejecución local con runtime llama.cpp-omni de OpenBMB.
- Compatible con endpoints (tag `endpoints_compatible`).
- Guardrails de seguridad reducidos o eliminados ("uncensored").
- Tool calling / function calling: no disponible en la información.
- Razonamiento multi-paso o modo think: no disponible en la información.

## Casos de uso

- Asistentes de voz locales sin GPU externa: con LCO IQ1_S (10,15 GB con audio), se puede desplegar un asistente conversacional en un equipo de 12 GB de RAM, aunque el autor advierte que no está verificado en Mac de 12 GB; se usa cuando se necesita voz natural sin coste de API.
- Atención al cliente por voz en español: el modelo gestiona conversaciones full-duplex con interrupciones, adecuado para banca o soporte en tiempo real, siempre que se añada el paquete de audio.
- Transcripción y respuesta en videollamadas: con visión activa y full-duplex, el modelo puede comentar lo que ve el usuario en cámara durante una llamada, útil para asistencia remota.
- Prototipado de agentes multimodales: con soporte `endpoints_compatible`, se puede servir vía API y comparar respuestas frente a modelos en la nube.
- Investigación de robustez y seguridad: al estar en modo "uncensored", sirve para estudiar comportamientos sin filtros, riesgos de alucinación o sesgo en condiciones controladas.
- Transcripción y transcripción inversa (voice-to-voice) en dispositivos con SSD: las variantes LCO de expert streaming permiten cargar solo los expertos necesarios desde disco, útil en portátiles con memoria limitada.
- Evaluación comparativa de cuantizaciones: la tabla del autor con porcentajes de acuerdo con BF16 (por ejemplo, AD-IQ3_S retiene 91,58 %) permite medir el impacto de la cuantización en tareas de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Únicamente se documenta una métrica interna del autor: AD-IQ3_S retiene el 91,58 % de acuerdo con la salida BF16 en la primera token predicho en su test de texto, y Q4_K_M es el valor por defecto recomendado; AD-Q5_K_M es el más cercano a BF16 en su test. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de voz públicas en la documentación proporcionada.

## Requisitos de hardware

- Tamaño de descarga según variante: desde 7,76 GB (modelo LCO IQ1_S) hasta 26,25 GB (AD-Q5_K_M), sin contar audio (2,39 GB) y visión (3,50 GB).
- Memoria recomendada para voz y vídeo: ~24,5 GB con Q4_K_M; ~16,1 GB con AD-IQ2_M; ~10,2 GB con LCO IQ1_S (solo voz).
- GPU: no se especifican modelos concretos. Con 17–21 GB (IQ2/IQ3) encaja en RTX 4090 (24 GB) o A6000; con Q5_K_M o Q4_K_M+visión (~25–29 GB) se recomienda A100 40 GB, H100 o doble GPU.
- Consumo en GPU de consumo: sí cabe en RTX 4090 (24 GB) en variantes IQ2/IQ3; en RTX 3090 (24 GB) igual. El autor no verifica un Mac de 12 GB con LCO IQ1_S.
- Opciones de despliegue: llama.cpp-omni de OpenBMB (obligatorio para voz), llama.cpp estándar para texto solo. vLLM, TGI y Ollama no están documentados para el paquete multimodal.
- Latencia y throughput: no disponibles. Las variantes LCO están pensadas para streaming de expertos desde SSD, con penalización de latencia dependiente del disco.
- El fichero de lenguaje solo no produce voz; hay que añadir los directorios `audio`, `tts` y `token2wav-gguf`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Modalidad | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 Uncensored GGUF (este) | 13,4 B (MoE) | no disponible | apache-2.0 | any-to-any | GGUF en HF |
| openbmb/MiniCPM-o 5_5 (base) | 13,4 B (MoE) | no disponible | apache-2.0 | any-to-any | safetensors en HF |
| Qwen3.8-27B GGUF (referenciado por el mismo cuantizador) | 27 B | no disponible | no disponible | texto | GGUF en HF |
| Otros modelos any-to-any cuantizados | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente al modelo base, esta versión añade cuantizaciones GGUF con streaming de expertos y la eliminación de los filtros de seguridad; el comportamiento de evaluación no es directamente comparable al no publicar benchmarks. El resto de alternativas de la misma categoría (any-to-any local con voz) no están documentadas en la información disponible.

## Limitaciones y advertencias

- Etiqueta "uncensored": el modelo puede generar contenido sensible o inapropiado que el modelo base rechazaría; no se documenta el alcance de la modificación.
- Riesgo de alucinación: no hay evaluaciones de fidelidad ni benchmarks; la cuantización añadida a un modelo multimodal suele degradar más la precisión en visión y voz que en texto.
- Contexto e idiomas no documentados: la ficha no indica la ventana de contexto ni los idiomas cubiertos; el pipeline any-to-any del modelo base no garantiza calidad multilingüe en español.
- Calidad de voz dependiente del runtime: el fichero de lenguaje no produce voz por sí solo y las variantes LCO requieren carga de expertos desde SSD, lo que puede aumentar la latencia.
- Las variantes extremas (IQ1_S, IQ2_M) muestran degradación en la primera palabra del test del autor; en voz, según el README, GSQ-RCO-IQ2_M "añadió palabras tras la interrupción".
- Licencia Apache 2.0: permite uso comercial con atribución; el modelo base también es Apache 2.0.
- El autor no ha verificado esta edición en la app Atomic Chat ni en un Mac de 12 GB.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; no existe validación comunitaria previa.
- Tamaño del repo: 153,1 GB, lo que implica múltiples variantes descargables; elegir una sola de lenguaje.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/alonewolf001/MiniCPM-o-5_5-Uncensored-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Cuantizador AtomicChat (repositorio referenciado): https://huggingface.co/AtomicChat/MiniCPM-o-5_5-Uncensored-GGUF
- Runtime llama.cpp-omni: https://github.com/OpenBMB/llama.cpp-omni
- Aplicación Atomic Chat: https://atomic.chat/
- GitHub Atomic Bot: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord del autor: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- API no censurada: https://aimlapi.com/uncensored-ai
- Directorios de audio/visión/tts del repo: https://huggingface.co/AtomicChat/MiniCPM-o-5_5-Uncensored-GGUF/tree/main
