# ggufvault/VoxCPM2-GGUF

## Resumen

VoxCPM2-GGUF es la version cuantizada en formato GGUF del modelo VoxCPM2 de openbmb, una arquitectura orientada a text-to-speech (TTS) con capacidades de clonacion de voz y diseno de voz, empaquetada por ggufvault para su uso con llama.cpp, Ollama, LM Studio y otros runtimes compatibles. El modelo base tiene aproximadamente 2,29 mil millones de parametros segun la model card (los metadatos del Hub reportan 1.471.744.128 pesos completos), y esta disponible bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de sintesis de voz multilingue (chino, ingles, arabe, birmano, danes, neerlandes, finlandes y frances) en hardware de consumo, gracias a cuantizaciones K-Quant estaticas que reducen el peso de 1,57 GB (Q8_0) hasta 0,95 GB (Q4_K_M). El repositorio incluye plantilla de chat ChatML y configuraciones listas para servidores OpenAI-compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona difusion y TTS, sin detallar la arquitectura interna) |
| Parametros totales | 2,29B (segun model card); 1.471.744.128 pesos completos segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma oficial; los ejemplos de ejecucion usan `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado |
| Idiomas soportados | zh, en, ar, my, da, nl, fi, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de las etiquetas de la model card, que indican que se trata de un modelo de difusion aplicado a TTS con capacidades de clonacion y diseno de voz. El pipeline declarado en el Hub es `text-generation`, aunque las etiquetas y la descripcion lo vinculan claramente a sintesis de voz y audio.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Lo que si se documenta es el proceso de cuantizacion: ggufvault utilizo una conversion K-Quant estatica via llama.cpp con un corpus de calibracion denominado `bartowski_v6` (mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo), con `--chunks 40` y `--chunk 512`, lo que supone aproximadamente 20.480 tokens de calibracion. La plantilla de chat es ChatML, copiada del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue en ocho idiomas: chino, ingles, arabe, birmano, danes, neerlandes, finlandes y frances.
- Clonacion de voz a partir de muestras de referencia.
- Diseno de voz (voice design), segun las etiquetas del modelo.
- Generacion de audio mediante difusion.
- Conversacion multi-turno (etiqueta `conversational` y plantilla ChatML).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`).
- Soporte de function calling y tool calling inferido del formato ChatML y del corpus de calibracion orientado a herramientas.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan, Open WebUI y KoboldCpp.

## Casos de uso

- **Generacion de audiolibros y narracion**: el modelo puede sintetizar texto en varios idiomas con voces personalizadas mediante clonacion de voz, lo que permite producir narraciones consistentes a lo largo de un libro sin depender de servicios en la nube.
- **Asistentes de voz locales**: integrado en un pipeline con Whisper u otro ASR, VoxCPM2 puede cerrar el ciclo de conversacion en aplicaciones de escritorio o domoticas que requieran privacidad total, ya que corre en GPU de consumo con cuantizacion Q4_K_M.
- **Atencion al cliente automatizada con voz**: la plantilla ChatML y el soporte de tool calling permiten conectar el modelo a un backend de gestion de incidencias, generando respuestas habladas en tiempo real en ingles, chino, arabe o frances.
- **Accesibilidad**: conversion de texto a voz para personas con discapacidad visual o lectura de contenido en aplicaciones moviles y de escritorio, aprovechando el bajo peso del Q4_K_M (0,95 GB) para despliegue embebido.
- **Prototipado de interfaces conversacionales**: investigadores pueden evaluar rapidamente variantes de voz (voice design) y clonacion sin entrenar modelos propios, usando el repositorio de cuantizaciones IQ como alternativa de menor huella de memoria.
- **Generacion de contenido multimedia**: doblaje y localizacion de videos cortos en los ocho idiomas soportados, con control de la voz mediante muestras de referencia.
- **Integracion en pipelines CI/CD de audio**: el servidor OpenAI-compatible de llama.cpp permite exponer el modelo como microservicio para pruebas automatizadas de calidad de sintesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre ~1,5 GB (Q4_K_M) y ~2,2 GB (Q8_0) segun la tabla de la model card, incluyendo overhead.
- **GPU recomendadas**: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- **Cabe en GPU consumer**: si, en practicamente cualquier GPU con 4 GB o mas; tambien es viable en CPU con llama.cpp.
- **Opciones de despliegue**: llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/VoxCPM2-GGUF:Q4_K_M`), LM Studio, Jan, Open WebUI, KoboldCpp.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VoxCPM2-GGUF | 2,29B (card) / 1,47B (Hub) | No disponible (ejemplos con 8192) | Apache 2.0 | GGUF | TTS multilingue, clonacion y diseno de voz |
| Modelos TTS comparables | No disponible | No disponible | No disponible | No disponible | No se proporcionan alternativas en la informacion |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponibles en la informacion proporcionada; al ser un modelo TTS, es esperable que la calidad varie segun idioma y acento, pero no hay datos concretos.
- **Riesgo de alucinacion**: no documentado; en TTS el riesgo se traduce en prosodia o pronunciacion incorrecta, no verificable con los datos disponibles.
- **Limitaciones de contexto o idioma**: solo ocho idiomas declarados; el contexto maximo no esta especificado oficialmente (los ejemplos usan 8192 tokens).
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base openbmb/VoxCPM2 por si impone condiciones adicionales.
- **Caveats para produccion**: la model card no documenta evaluaciones de calidad ni latencias; el pipeline declarado (`text-generation`) no refleja la naturaleza TTS del modelo, lo que puede causar confusion en integraciones automaticas. La cuantizacion Q4_K_M reduce precision respecto a BF16, algo critico en sintesis de voz.
- **Etiquetas think**: no se mencionan en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VoxCPM2-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Repositorio de cuantizaciones IQ: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
