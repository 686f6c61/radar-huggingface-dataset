# Lucasgitguy-co/LvW-Ming-TTS-0.5B

## Resumen

LvW-Ming-TTS-0.5B es un ajuste fino (fine-tune) del modelo text-to-speech Ming-3.0-tts-0.5B desarrollado por inclusionAI, publicado por el usuario Lucasgitguy-co. El objetivo declarado era reducir la tasa de errores de palabra y las paradas defectuosas (colas de ruido al final del audio) mediante una ronda de autoentrenamiento con rejection sampling. La arquitectura, los ficheros y la interfaz de uso son identicos a los del modelo base.

El resultado, segun la propia model card, no cumple los criterios de calidad fijados antes del entrenamiento: el error medio empeora ligeramente (6,99 % en el modelo base frente a 7,11 % en este fine-tune), aparecen mas fallos de parada (3/420 frente a 2/420) y el espanol empeora de forma notable (WER del 0,94 % al 2,70 %). El autor publica el modelo tal cual para que el resultado pueda inspeccionarse y recomienda el modelo base para uso real.

Se trata, por tanto, de un modelo de 1.479 millones de parametros (segun safetensors), denso, con licencia MIT, soporte para siete idiomas (zh, en, de, es, fr, ko, ja) y capacidades de clonacion de voz. Su relevancia es mas documental que practica: ilustra un intento de autoentrenamiento sobre un TTS pequeno y los riesgos de degradar el rendimiento en idiomas concretos cuando se optimiza una metrica agregada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa, basada en Ming-3.0-tts-0.5B (text-to-speech); codigo de referencia en `modeling_bailingmm.py` |
| Parametros totales | 1.479.454.868 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, 8-bit y 4-bit (variantes MLX); GGUF para audio.cpp |
| Idiomas soportados | zh, en, de, es, fr, ko, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), ONNX, GGUF, MLX (bf16/8-bit/4-bit) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Ming-3.0-tts-0.5B de inclusionAI, un sistema TTS con componentes de agregador de audio, cabecera de flujo (flow head), cabecera de parada (stop head) y cabecera de hablante (speaker head), ademas de un transformer con proyecciones de atencion (q_proj, k_proj, v_proj, o_proj). El fine-tune se realizo con LoRA de rango 8 sobre esas cuatro proyecciones y entrenamiento completo de las cabeceras de audio, usando el codigo oficial `sft/` durante una epoca (67 pasos) en una GPU en la nube (Modal), con learning rate de 5e-6, weight decay de 0,01, gradient clipping de 1,0 y gradient checkpointing activado.

El procedimiento de autoentrenamiento consistio en generar audio con el propio modelo base a partir de frases de Common Voice (CC0) en los siete idiomas, transcribir cada clip con Whisper large-v3-turbo y conservar unicamente los clips con transcripcion perfecta (0 WER/CER), sin clipping, con parada limpia y velocidad de habla normal. De 2100 clips generados se conservaron 705 (1050 frases). No se utilizo audio externo. El LoRA se fusiono y los pesos se reescribieron en el mismo formato que la release original (mismos nombres, formas y dtypes de tensor).

## Capacidades

- Sintesis de voz multilingue en chino, ingles, aleman, espanol, frances, coreano y japones.
- Clonacion de voz mediante referencias de audio (`use_zero_spk_emb=True`).
- Voces integradas para ingles y chino (por ejemplo, `US_Emma` en la tarea `IP`).
- Control de tarea y controles paralinguisticos heredados del modelo base.
- Inferencia en CUDA y Apple silicon (MPS), con un parche necesario en `modeling_bailingmm.py` para MPS.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso: es un modelo TTS, no un LLM de proposito general.

## Casos de uso

- Evaluacion de pipelines de autoentrenamiento TTS: sirve como caso de estudio de rejection-sampling fine-tuning y de como una metrica agregada puede ocultar degradaciones por idioma (el espanol pasa de 0,94 % a 2,70 % de WER).
- Generacion de voz sintetica en prototipos de bajo coste: al ser un modelo de 1,5 B con licencia MIT, puede desplegarse en entornos de investigacion sin restricciones comerciales.
- Clonacion de voz para doblaje experimental: el modelo acepta referencias de hablante y permite generar audio en siete idiomas con la misma identidad vocal, aunque la similitud de hablante (SIM CAM++) ronda 0,84 de media.
- Pruebas de integracion en navegador: existe una variante `ming-wasm` publicada para ejecucion en el navegador, util para demos interactivas.
- Benchmarking de ASR y metricas TTS: los resultados publicados (WER/CER con Whisper large-v3-turbo, SIM con CAM++) sirven como referencia para comparar otros modelos TTS pequenos.
- Docencia y formacion: ilustra el flujo completo de generacion de datos sinteticos, filtrado por transcripcion y entrenamiento LoRA sobre un TTS existente.

## Benchmarks y rendimiento

Resultados sobre 420 clips held-out (30 frases por idioma, 2 semillas, mismas semillas y voces para ambos modelos). WER para en/de/es/fr; CER para zh/ja/ko; SIM es similitud coseno CAM++ con el clip de referencia.

| Idioma | Metrica | Base | Este modelo | Fallos de parada base | Fallos de parada este modelo | SIM base | SIM este modelo |
|---|---|---|---|---|---|---|---|
| de | WER | 1,54 % | 1,70 % | 0/60 | 0/60 | 0,8645 | 0,8625 |
| en | WER | 3,68 % | 3,68 % | 0/60 | 1/60 | 0,8198 | 0,8139 |
| es | WER | 0,94 % | 2,70 % | 0/60 | 0/60 | 0,8638 | 0,8638 |
| fr | WER | 19,39 % | 19,16 % | 0/60 | 0/60 | 0,8315 | 0,8286 |
| ja | CER | 6,76 % | 5,81 % | 0/60 | 0/60 | 0,8717 | 0,8624 |
| ko | CER | 7,07 % | 6,67 % | 0/60 | 0/60 | 0,8431 | 0,8376 |
| zh | CER | 9,58 % | 10,01 % | 2/60 | 2/60 | 0,8201 | 0,8151 |
| ALL | MIXED | 6,99 % | 7,11 % | 2/420 | 3/420 | 0,8449 | 0,8406 |

El autor declara explicitamente que la release gate fallo en las tres reglas fijadas antes del entrenamiento: error medio no inferior al base, fallos de parada no superiores y ninguna lengua mas de un 10 % (+0,5 puntos) peor. El espanol incumple esta ultima condicion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1,48 B de parametros, en bf16 el peso ronda 3 GB y en 8-bit aproximadamente 1,5 GB, mas overhead de activaciones y cabeceras de audio.
- GPU recomendadas: no especificadas por el autor; el codigo usa `device="cuda:0"` por defecto y el entrenamiento se hizo en Modal (GPU en la nube no detallada).
- Compatibilidad con GPU de consumo: probable en tarjetas con 6-8 GB o mas en cuantizacion 8-bit o 4-bit, aunque no hay cifras oficiales.
- Opciones de despliegue: codigo oficial Ming-3.0-tts (PyTorch), variantes MLX (bf16, 8-bit, 4-bit) para Apple silicon, GGUF para audio.cpp y variante WASM para navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Estado |
|---|---|---|---|---|
| LvW-Ming-TTS-0.5B (este) | 1,48 B | 7 | MIT | Fine-tune con release gate fallida; error medio 7,11 % |
| inclusionAI/Ming-3.0-tts-0.5B (base) | 0,5 B (nominal) | 7 | no disponible en la informacion | Modelo base; error medio 6,99 %, recomendado por el autor |
| Alternativas TTS de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor declara que este fine-tune no supera al modelo base en el test held-out y recomienda usar el base para produccion.
- El espanol se degrada de forma significativa (WER del 0,94 % al 2,70 %), lo que lo hace inadecuado para aplicaciones en castellano sin validacion adicional.
- El frances presenta un WER muy alto en ambos modelos (19,39 % base, 19,16 % este), lo que limita su uso en ese idioma.
- Los datos de entrenamiento no contenian digitos y la normalizacion de texto estaba desactivada durante la generacion de datos.
- La similitud de hablante (SIM) es inferior a la precision de contenido, limitacion heredada del modelo base.
- La evaluacion se hizo con un unico modelo ASR (Whisper large-v3-turbo) sobre 210 frases held-out, por lo que no constituye un benchmark completo.
- Riesgo de alucinacion y sesgos: no documentados especificamente; se heredan las advertencias del modelo base sobre clonacion de voz y voces integradas.
- Licencia MIT permite uso comercial, pero la clonacion de voz conlleva riesgos de suplantacion y requiere consentimiento de las voces de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B
- Codigo oficial Ming-3.0-tts: https://github.com/inclusionAI/Ming-3.0-tts
- Variante MLX bf16: https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B-MLX-bf16
- Variante MLX 8-bit: https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B-MLX-4bit
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B-GGUF
- Variante web (WASM): https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B-web
- Modal (plataforma de entrenamiento): https://modal.com
