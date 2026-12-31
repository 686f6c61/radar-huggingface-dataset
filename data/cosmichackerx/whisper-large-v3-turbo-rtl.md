# cosmichackerx/whisper-large-v3-turbo-rtl

## Resumen

`cosmichackerx/whisper-large-v3-turbo-rtl` es un modelo de reconocimiento automático del habla (ASR) derivado de `openai/whisper-large-v3-turbo` mediante un ajuste fino con LoRA (PEFT) fusionado posteriormente en pesos FP16 en formato safetensors. Lo desarrolla el usuario de Hugging Face `cosmichackerx` y está especializado exclusivamente en seis idiomas con escritura de derecha a izquierda: arabe (`ar`), urdu (`ur`), persa/farsi (`fa`), hebreo (`he`), pashto (`ps`) y sindhi (`sd`).

El modelo parte de la arquitectura Whisper large-v3-turbo (32 capas de encoder, 4 capas de decoder, 128 bins mel) y aplica un ajuste LoRA de rango 32 y alpha 64 durante 250 pasos sobre 5.400 ejemplos, combinando `google/fleurs` como corpus principal y `fixie-ai/common_voice_17_0` como corpus suplementario para arabe, urdu y persa. El objetivo es ofrecer transcripcion rapida de clase turbo para audio RTL sin degradar el rendimiento de Whisper estandar en idiomas de izquierda a derecha, para lo cual el autor propone un enrutado explicito: enviar audio RTL a este modelo y mantener el Whisper original para el resto.

Es relevante porque los idiomas RTL de bajos recursos (pashto, sindhi, hebreo) suelen quedar relegados en los ajustes multilingues generalistas, y este modelo publica metricas WER/CER medias sobre FLEURS test en los seis idiomas, con licencia MIT y un script auxiliar `rtl_router.py` para el enrutado automatico por codigo de idioma y script Unicode.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer, 32 capas encoder / 4 capas decoder, 128 bins mel) |
| Parametros totales | no disponible (el autor indica ~1,54 GB en safetensors FP16 para los pesos del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors; compatible con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | ar, ur, fa, he, ps, sd (solo RTL) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de `openai/whisper-large-v3-turbo`, con 32 capas de encoder, 4 capas de decoder y 128 bins mel, disenada para transcripcion rapida con coste de decodificacion reducido frente a large-v3. Sobre esa base se aplico un ajuste fino con PEFT LoRA de rango 32 y alpha 64, entrenado durante 250 pasos sobre 5.400 ejemplos, con los adaptadores fusionados en los pesos FP16 finales en safetensors.

Los datos de entrenamiento provienen de `google/fleurs` (splits `ar_eg`, `he_il`, `ur_pk`, `fa_ir`, `sd_in`, `ps_af`, campo `raw_transcription`) como corpus principal, complementado con `fixie-ai/common_voice_17_0` para arabe, urdu y persa, y opcionalmente `imvladikon/hebrew_speech_kan` para hebreo. Los seis idiomas cuentan con token de idioma nativo en el tokenizer de Whisper (`<|ar|>`, `<|he|>`, `<|ur|>`, `<|fa|>`, `<|sd|>`, `<|ps|>`). El autor excluye explicitamente el kurdo sorani (`ckb`) por carecer de token en el tokenizer y el yiddish (`yi`) por falta de corpus publico no restringido, y recomienda mapear el codigo heredado `iw` a `he`.

## Capacidades

- Transcripcion de voz a texto (ASR) en seis idiomas RTL: arabe, urdu, persa/farsi, hebreo, pashto y sindhi.
- Deteccion y uso de tokens de idioma nativos de Whisper para los seis idiomas soportados.
- Enrutado automatico mediante el script `rtl_router.py`, que selecciona el modelo segun el codigo de idioma y el script Unicode del texto.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers` y con endpoints de Hugging Face.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es un modelo especializado unicamente en ASR.
- No incluye modo thinking ni capacidades de audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en arabe o persa: el modelo procesa audio en ventanas de 30 s con la velocidad de la variante turbo, adecuado para volcado masivo de grabaciones a texto en centros de contacto.
- Subtitulado de contenido audiovisual en urdu y hebreo: integrado en un pipeline de `transformers` que segmenta el audio y genera transcripciones con marcas temporales, reduciendo el coste frente a modelos multilingues generalistas.
- Enrutado hibrido en un sistema ASR multilingue: combinando `rtl_router.py` con Whisper large-v3-turbo original, se dirige el audio RTL a este modelo y el audio LTR al modelo base, manteniendo la precision en ambos flujos.
- Archivado y busqueda de grabaciones en pashto y sindhi: transcripcion de corpus de audio historico o de campo para hacerlos consultables, un caso donde las alternativas disponibles son escasas.
- Accesibilidad para hablantes de arabe o farsi: generacion de transcripciones en tiempo casi real para aplicaciones de subtitulado en directo o lectura de voz, aprovechando el menor coste de decodificacion de la arquitectura turbo.
- Evaluacion comparativa de ASR en idiomas RTL: uso como linea base reproducible con metricas WER/CER publicadas sobre FLEURS test para medir mejoras de futuros ajustes.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre splits de test de `google/fleurs` (WER y CER normalizados, n=60 muestras por idioma, no verificados):

| Idioma | Config FLEURS | WER normalizado | CER normalizado |
|---|---|---|---|
| Arabe | `ar_eg` | 9,96 | 2,73 |
| Persa | `fa_ir` | 19,68 | 5,83 |
| Hebreo | `he_il` | 27,78 | 11,07 |
| Urdu | `ur_pk` | 21,74 | 7,67 |
| Sindhi | `sd_in` | 47,21 | 16,78 |
| Pashto | `ps_af` | 59,22 | 23,76 |

No se han publicado en la informacion disponible resultados comparativos frente a Whisper large-v3-turbo original ni frente a otros modelos ASR.

## Requisitos de hardware

- VRAM estimada: el autor indica ~1,54 GB en safetensors FP16 para los pesos; con overhead de inferencia de Whisper large-v3-turbo se estima un consumo de entre 2 y 4 GB en FP16, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; adecuada para RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas consumer con 4 GB o mas de VRAM en FP16.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`, endpoints de Hugging Face; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor destaca la velocidad de clase turbo de la arquitectura base sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas RTL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cosmichackerx/whisper-large-v3-turbo-rtl` | no disponible (~1,54 GB FP16) | 30 s por ventana | ar, ur, fa, he, ps, sd | MIT | Hugging Face |
| `openai/whisper-large-v3-turbo` | ~809 M | 30 s por ventana | multilingue general | MIT | Hugging Face |
| `openai/whisper-large-v3` | ~1,55 B | 30 s por ventana | multilingue general | MIT | Hugging Face |

No se dispone de datos comparativos de WER entre estos modelos en la informacion proporcionada; la comparativa se limita a arquitectura, cobertura de idiomas y licencia.

## Limitaciones y advertencias

- Especializacion estricta en RTL: el autor advierte que el modelo no debe usarse para idiomas LTR (ingles, europeos, CJK, indicos) y recomienda mantener Whisper large-v3-turbo original para esos casos.
- Rendimiento desigual entre idiomas: el WER en pashto (59,22) y sindhi (47,21) es notablemente alto, lo que limita su uso en produccion para esos dos idiomas sin revision humana.
- Evaluacion con muestras pequenas: las metricas se calcularon con n=60 por idioma y no estan verificadas, por lo que la varianza puede ser elevada.
- Riesgo de alucinacion propio de Whisper en segmentos de silencio o audio ruidoso, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: licencia MIT, sin restricciones documentadas para uso comercial.
- Excluye kurdo sorani y yiddish por falta de token o de corpus publico; el codigo heredado `iw` debe mapearse a `he`.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosmichackerx/whisper-large-v3-turbo-rtl
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset principal: https://huggingface.co/datasets/google/fleurs
- Dataset suplementario: https://huggingface.co/datasets/fixie-ai/common_voice_17_0
- Script de enrutado incluido en el repo: `rtl_router.py` (dentro del repositorio del modelo)
