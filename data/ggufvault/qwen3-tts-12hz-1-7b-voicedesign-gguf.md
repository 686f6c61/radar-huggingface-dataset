# ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign es la variante de síntesis de voz (text-to-speech) de la familia Qwen3-TTS, un modelo de 1,7B parámetros desarrollado por el equipo Qwen de Alibaba. Con un muestreo interno de 12 Hz y una arquitectura específica para generación condicional de audio, el modelo convierte texto en voz y permite diseñar el timbre de la voz resultante (VoiceDesign).

El repositorio analizado es una conversión comunitaria a GGUF realizada por ggufvault, que publica los pesos cuantizados en formatos Q8_0, Q6_K, Q5_K_M y Q4_K_M para su ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Esto permite desplegar el modelo en GPUs de consumo sin depender de servicios en la nube.

Su relevancia actual radica en que ofrece TTS de calidad alta con licencia Apache 2.0, un peso reducido (1,2 GB en Q4_K_M) y compatibilidad con ecosistemas de inferencia locales ampliamente usados, lo que facilita integrar síntesis de voz en aplicaciones offline, agentes conversacionales y pipelines de generación de contenido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (qwen3_tts), generación condicional para audio |
| Parámetros totales | 1,92B (metadatos del Hub: 1.733.157.888 pesos) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa -c 8192, pero no se documenta como contexto oficial) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos vía llama.cpp) |
| Idiomas soportados | no disponible (etiqueta "multilingual" en los tags, sin lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors en el repositorio de Qwen) |

Tamaños de archivo por cuantización (según la model card):

| Cuantización | Tamaño | RAM/VRAM mínima |
|---|---|---|
| Q8_0 | 1,85 GB | ~2,5 GB |
| Q6_K | 1,51 GB | ~2,1 GB |
| Q5_K_M | 1,35 GB | ~2,0 GB |
| Q4_K_M | 1,20 GB | ~1,8 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3TTSForConditionalGeneration, una implementación de generación condicional orientada a síntesis de voz con una frecuencia de muestreo de 12 Hz, según indica el nombre del modelo. El repositorio cuantizado no documenta detalles sobre el número de capas, la dimensionalidad de atención, el mecanismo de atención ni el tokenizador de audio empleado.

Tampoco se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del repositorio GGUF únicamente recoge los valores por defecto de generación del modelo original: temperature 0.9, top_p 1.0, top_k 50 y repetition_penalty 1.05. No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada, con muestreo de audio a 12 Hz.
- Diseño de voz (VoiceDesign): la variante permite definir o condicionar el timbre de la voz generada.
- Soporte multilingüe según la etiqueta "multilingual" del repositorio, aunque no se detalla la lista de idiomas.
- Compatibilidad con el formato de prompt ChatML, con tokens de parada `<|im_end|>` y `<|im_start|>`.
- Soporte de tool calling / function calling según la plantilla de prompt documentada (bloque `<tools>` y `<tool_call>`).
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Etiquetas think: no se mencionan en la información disponible.
- Capacidades de visión o audio de entrada: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede convertir las respuestas de un chatbot en voz sintética para IVR o asistencia telefónica, con la ventaja de ejecutarse en local y evitar el envío de datos a servicios externos.
- Generación de audiolibros y narración de contenidos: la variante VoiceDesign permite ajustar el timbre de la voz para distintos personajes o estilos narrativos, y el tamaño reducido (1,2 GB en Q4_K_M) facilita el procesado por lotes en una sola GPU.
- Accesibilidad y lectura de textos: integración en aplicaciones que leen en voz alta documentos, correos o notificaciones para usuarios con discapacidad visual, usando llama.cpp u Ollama como backend local.
- Integración en agentes conversacionales: al soportar tool calling y ChatML, el modelo puede formar parte de un pipeline de agente que decide acciones y verbaliza las respuestas al usuario.
- Creación de contenido para vídeo y podcast: generación de locuciones para prototipos, demos o piezas de audio en producción, con control del estilo de voz mediante VoiceDesign.
- Sistemas embebidos y edge computing: al caber en ~1,8 GB de VRAM/RAM, puede desplegarse en mini-PC, portátiles con GPU de consumo o dispositivos con aceleración moderada para aplicaciones de voz offline.
- Pruebas de integración continua de pipelines de audio: usar el modelo en tests automatizados que verifican la generación de voz en flujos de CI/CD, aprovechando su formato GGUF y su compatibilidad con llama-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada según la model card: ~1,8 GB con Q4_K_M, ~2,0 GB con Q5_K_M, ~2,1 GB con Q6_K y ~2,5 GB con Q8_0.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~2 GB de VRAM libre para Q4_K_M; también puede ejecutarse en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El repositorio ocupa 5,9 GB en total, incluyendo todas las cuantizaciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (GGUF, ggufvault) | 1,92B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Modelos TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo TTS, pueden aparecer sesgos de acento, género o estilo en las voces generadas.
- Riesgo de alucinación: no aplica en el sentido habitual de texto, pero la síntesis puede producir artefactos, pronunciaciones incorrectas o prosodia anómala en entradas fuera de distribución.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; la etiqueta "multilingual" no garantiza cobertura uniforme. La longitud de contexto oficial no se documenta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el repositorio es una cuantización comunitaria (ggufvault), no oficial de Qwen; la calidad puede degradarse respecto al modelo base en BF16, especialmente en Q4_K_M. El pipeline declarado en el Hub es "text-generation", lo que puede confundir a herramientas que esperan un modelo de texto; conviene verificar la integración real de audio en el runtime elegido.
- Los valores de sampling por defecto (temperature 0.9, top_p 1.0, top_k 50, repetition_penalty 1.05) deben respetarse para reproducir el comportamiento esperado.
- No se documentan requisitos de hardware oficiales ni latencias medidas; las cifras de VRAM son estimaciones de la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q4_K_M.gguf
- Archivo Q5_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q5_K_M.gguf
- Archivo Q6_K: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q6_K.gguf
- Archivo Q8_0: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q8_0.gguf
