# ggufvault/VoxCPM2-GGUF

## Resumen

VoxCPM2-GGUF es la version cuantizada en formato GGUF de VoxCPM2, un modelo de sintesis de voz (text-to-speech) con soporte de clonacion de voz y diseno de voz, desarrollado originalmente por OpenBMB (modelo base `openbmb/VoxCPM2`). Esta variante la publica el usuario ggufvault y convierte los pesos originales a cuantizaciones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) mediante `llama.cpp`, pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo combina un componente de difusion con arquitectura de tipo transformer para la generacion de audio, y esta orientado a la produccion de voz multilingue en ocho idiomas (chino, ingles, arabe, birmano, danes, neerlandes, finlandes y frances). Su relevancia actual reside en que permite desplegar un sistema TTS con clonacion y diseno de voz en hardware de consumo, gracias a un tamano de pesos reducido: el repo ocupa 4,9 GB en total y la cuantizacion Q4_K_M pesa solo 0,95 GB.

La ficha se centra en el artefacto GGUF; los detalles de entrenamiento, datasets originales y resultados de evaluacion del modelo base no estan documentados en la informacion disponible de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS basado en difusion (etiqueta `diffusion`, `audio`); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 1.471.744.128 segun metadatos del Hub (la model card indica 2,29B; discrepancia no resuelta en la informacion disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos de ejecucion usan `-c 8192` y `num_ctx 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iQuant en `ggufvault/VoxCPM2-i1-GGUF` |
| Idiomas soportados | zh, en, ar, my, da, nl, fi, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp); modelo base en safetensors presumiblemente, no confirmado |
| Plantilla de chat | ChatML, con tokens de parada `<|im_end|>` y `<|im_start|>` |
| Tamano del repositorio | 4,9 GB (todos los ficheros) |
| Calibracion | Corpus `bartowski_v6` combinado (chat, tool, codigo y CoT); ~20.480 tokens de calibracion (`--chunks 40`, `--chunk 512`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un sistema de text-to-speech con capacidades de clonacion de voz, diseno de voz y componente de difusion, etiquetado en el Hub con `pipeline_tag: text-generation`. No se documentan en la informacion disponible el tipo exacto de backbone (transformer, difusion sobre latentes o hibrido), el numero de capas, la dimension de los estados ocultos ni la estrategia de generacion de audio.

Respecto al entrenamiento, no hay datos sobre tokens, composicion del dataset, uso de RLHF o DPO aplicado al modelo base. Lo unico documentado es el proceso de cuantizacion: la conversion a GGUF mediante llama.cpp con cuantizaciones estaticas K-Quant y un corpus de calibracion hibrido de dominio multiple (`Bartowski calibration_datav5.txt` + `teknium/OpenHermes-2.5` + `openai/gsm8k` + `iamtarun/python_code_instructions_18k_alpaca`), con unos 20.480 tokens de calibracion. Esta calibracion, orientada a chat, tool calling, matematicas y codigo, no esta adaptada especificamente a audio, lo cual es un punto a tener en cuenta para el rendimiento real del TTS.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue en ocho idiomas: chino, ingles, arabe, birmano, danes, neerlandes, finlandes y frances.
- Clonacion de voz: la model card incluye la etiqueta `voice-cloning`.
- Diseno de voz: la model card incluye la etiqueta `voice-design`.
- Generacion de audio mediante difusion (etiqueta `diffusion` y `audio`).
- Conversacional: la model card incluye la etiqueta `conversational`, con plantilla ChatML.
- Plantilla Jinja2 embebida en el GGUF y soporte de `--jinja` para motores de inferencia.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, vision, ni modo thinking.
- El etiquetado `text-generation` en el Hub es probablemente un artefacto del empaquetado como GGUF de un modelo de audio; no implica que el modelo realice generacion de texto generica.

## Casos de uso

- **Audiolibros y narracion local**: sintesis de texto en varios idiomas con control de voz mediante diseno de voz, ejecutable en un portatil con una cuantizacion Q4_K_M (0,95 GB) en Ollama o llama.cpp, sin dependencia de servicios en la nube.
- **Clonacion de voz para accesibilidad**: generar la voz de un usuario a partir de muestras y usarla en interfaces de lectura en pantalla o asistentes personales, aprovechando la etiqueta `voice-cloning` del modelo.
- **Doblaje y localizacion de contenido**: producir locuciones en los ocho idiomas soportados con una misma herramienta y perfil de voz, util en flujos de creacion de contenido con presupuesto limitado.
- **Prototipado de asistentes conversacionales**: integrar el GGUF mediante el servidor OpenAI-compatible de llama.cpp (`llama-server`) para probar agentes de voz locales junto a un LLM, con la plantilla ChatML ya incluida.
- **Integracion en LM Studio, Jan o Open WebUI**: usar el formato GGUF estandar para despliegue sin conversiones adicionales en entornos de escritorio, con offload completo a GPU (`-ngl 99`) y Flash Attention.
- **Generacion de avisos y respuestas automatizadas en aplicaciones**: sintetizar mensajes cortos en tiempo real en aplicaciones embebidas o servicios internos, donde el tamano reducido (entre 0,95 y 1,57 GB por cuantizacion) permite cargar el modelo en memoria sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones de MOS (mean opinion score), WER, similitud de voz, latencia ni comparaciones numericas con otros sistemas TTS.

## Requisitos de hardware

- VRAM/RAM estimada segun la cuantizacion (cifras indicadas en la model card):
  - Q8_0: 1,57 GB de fichero; ~2,2 GB minimos de RAM/VRAM.
  - Q6_K: 1,25 GB de fichero; ~1,9 GB minimos.
  - Q5_K_M: 1,09 GB de fichero; ~1,7 GB minimos.
  - Q4_K_M: 0,95 GB de fichero; ~1,5 GB minimos.
- Cabe en GPU de consumo de forma holgada: cualquier GPU con 4 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4090) puede cargar las cuatro cuantizaciones; incluso CPU con suficiente RAM es viable.
- Para GPU de datacenter (A100, H100, L40S) no hay datos especificos de throughput publicados; el modelo es muy pequeno para esas tarjetas y quedarian desaprovechadas, salvo en escenarios de alta concurrencia.
- Opciones de despliegue documentadas: `llama serve`, `llama-cli`, `llama-server` (con `--jinja` y `-c 8192`), Ollama (`ollama run hf.co/ggufvault/VoxCPM2-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada (ni otros TTS cuantizados en GGUF del mismo autor ni alternativas de OpenBMB con datos de rendimiento). El propio autor referencia `ggufvault/VoxCPM2-i1-GGUF` como variante alternativa del mismo modelo con cuantizaciones iQuant ponderadas (`IQ4_NL`, `IQ4_XS`, `IQ3_M`), pero sin datos comparativos de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato | Rentabilidad comparativa |
|---|---|---|---|---|---|
| VoxCPM2-GGUF (este) | 1,47B (metadatos) / 2,29B (model card) | No disponible (ejemplos con 8192) | Apache 2.0 | GGUF | — |
| VoxCPM2-i1-GGUF | Mismo base | No disponible | Apache 2.0 | GGUF (iQuant) | No disponible |
| Otros TTS locales | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Inconsistencia en el numero de parametros**: los metadatos del Hub indican 1.471.744.128 parametros, mientras que la model card afirma 2,29B; conviene verificar cual es el tamano real antes de dimensionar despliegues.
- **Calibracion no orientada a audio**: el corpus de calibracion esta compuesto por texto de chat, tool calling, matematicas y codigo; la perdida de calidad introducida por la cuantizacion en el componente de audio no esta medida.
- **Etiquetado confuso en el Hub**: el pipeline declarado es `text-generation`, lo que puede provocar que herramientas de terceros intenten usar el modelo como LLM de texto y fallen o produzcan resultados incorrectos.
- **Documentacion tecnica escasa**: no se detallan la arquitectura interna, los datos de entrenamiento, el numero de muestras de audio ni el proceso de evaluacion.
- **Riesgo de uso indebido de clonacion de voz**: la capacidad de clonacion exige control de consentimiento y cumplimiento normativo (proteccion de datos y derechos de imagen/voz) en cualquier despliegue en produccion.
- **Cobertura idiomatica desigual**: se soportan ocho idiomas, pero no hay datos de calidad por idioma; el birmano o el finlandes pueden tener un rendimiento inferior al chino o el ingles.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar los terminos del modelo base `openbmb/VoxCPM2` y posibles restricciones adicionales no reflejadas en la model card.
- **Alucinacion inaplicable en sentido estricto**: al ser un modelo de audio, el riesgo principal no es de alucinacion textual sino de artefactos acusticos, mala pronunciacion o inestabilidad en la generacion, no cuantificados en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VoxCPM2-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Variante iQuant: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero recomendado Q4_K_M: https://huggingface.co/ggufvault/VoxCPM2-GGUF/resolve/main/VoxCPM2-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
