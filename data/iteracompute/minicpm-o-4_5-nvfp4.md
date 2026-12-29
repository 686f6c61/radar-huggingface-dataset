# IteraCompute/MiniCPM-o-4_5-NVFP4

## Resumen

MiniCPM-o-4_5-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo omni-modal MiniCPM-o-4_5 de OpenBMB, publicada por IteraCompute. El modelo base combina un LLM Qwen3-8B con un encoder de vision SigLip2 de 27 capas, un encoder de audio Whisper-medium de 24 capas, un componente TTS CosyVoice2 de 20 capas y un resampler, con soporte de conversacion full-duplex. El resultado es una arquitectura de 9B parametros del tipo any-to-any (texto, imagen, audio y habla).

La relevancia de esta variante es de despliegue: reduce el checkpoint de 17,46 GiB en BF16 a 10,18 GiB (un 41,7% menos) y lo lleva al rango de una unica GPU de consumo de 12-16 GB, algo inviable con el modelo original en BF16. Solo se cuantizan las 108 proyecciones lineales del bloque FFN del LLM mediante NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3; el resto de subsistemas permanece en BF16 nativo.

La cuantizacion se orienta a los aceleradores NVIDIA Blackwell (RTX 50-series, PRO 6000, B200), con una variante hermana en MXFP4 para plataformas Hopper/Ampere con Marlin y ROCm de AMD. La licencia es Apache-2.0 y los pesos estan pensados para servirse con vLLM mediante compressed-tensors y custom code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any: LLM Qwen3-8B + vision SigLip2 (27 capas) + audio Whisper-medium (24 capas) + TTS CosyVoice2 (20 capas) + resampler; cuantizacion NVFP4 W4A16 en proyecciones FFN |
| Parametros totales | 9B (denominacion del modelo base); recuento detallado no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 E2M1 con group_size=16, escalas FP8-E4M3 y weight_global_scale FP32; 108 proyecciones FFN cuantizadas; resto en BF16 nativo; repo etiquetado tambien como 8-bit y compressed-tensors |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (3 shards, 1.630 tensores); tambien assets ONNX para token2wav |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint openbmb/MiniCPM-o-4_5, no un entrenamiento nuevo. El bloque LLM sigue la arquitectura Qwen3-8B con 36 capas de self-attention, token embedding y lm_head. Sobre ese tronco se anaden los modulos de modalidad: encoder SigLip2 de 27 capas para imagen, encoder Whisper-medium de 24 capas para audio, resampler y projection layer para audio, y el subsistema CosyVoice2 de 20 capas para sintesis de voz. El modelo admite streaming full-duplex, lo que exige alineacion temporal precisa en los modulos de audio y atencion.

La cuantizacion aplica NVFP4 unicamente a las 108 proyecciones lineales gate, up y down del FFN (llm.model.layers.*.mlp.*), con group_size=16, escalas FP8-E4M3 por bloque y escala global FP32 co-fusionada. El resto de modulos se conserva en BF16 nativo, incluidos self_attn (36 capas), vpm, apm, tts, resampler, audio_projection_layer, embed_tokens, lm_head y todas las RMSNorms. Segun la model card, la fidelidad de la cuantizacion es de 20,463 dB de SQNR medio (minimo 20,43 dB, RMSE aproximado del 9,48%). No se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con el tronco Qwen3-8B.
- Comprension de imagenes mediante el encoder SigLip2 integrado.
- Comprension de audio con Whisper-medium: transcripcion, comprension de voz y sonidos.
- Sintesis de voz con CosyVoice2 (TTS) y assets token2wav incluidos en el repositorio.
- Conversacion full-duplex, con streaming de entrada y salida.
- Pipeline any-to-any: entrada de texto, imagen y audio con salida de texto y audio.
- Soporte multilingue en ingles, chino y otros idiomas (etiqueta multilingual).
- Compatible con vLLM mediante compressed-tensors y custom_code (trust_remote_code=True).
- Tool calling y razonamiento multi-paso: no se documenta explicitamente en la informacion disponible.

## Casos de uso

- Asistente conversacional por voz en tiempo real: el modo full-duplex y el TTS integrado permiten mantener una conversacion oral con streaming, adecuado para interfaces de voz de baja latencia desplegadas en una unica GPU de consumo.
- Atencion al cliente multimodal: el modelo puede recibir texto, imagenes (capturas de pantalla, fotos de producto) y audio en una misma sesion gracias a los encoders SigLip2 y Whisper integrados.
- Transcripcion y analisis de reuniones: el encoder de audio Whisper-medium transcribe y comprende la grabacion, y el LLM genera resumenes y acciones sobre ese contenido.
- Accesibilidad: lectura de documentos o imagenes en voz alta combinando vision, texto y TTS en un unico pipeline, sin orquestar modelos separados.
- Analisis de contenido audiovisual en local: con 10,18 GiB de checkpoint cabe en GPUs de 12-16 GB, lo que permite procesar grabaciones sensibles sin enviar datos a la nube.
- Prototipado de agentes multimodales con vLLM: el soporte compressed-tensors y custom_code facilita integrar el modelo en servidores OpenAI-compatible para pruebas de agentes que combinen vision y voz.
- Demo de voz en escritorio: el ecosistema IteraBot de IteraCompute apunta a asistentes de escritorio; el modelo pueder servir de motor TTS/VLM completo en ese escenario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de este checkpoint cuantizado en la informacion disponible.

| Modelo | SQNR medio (lineal) | Tamano safetensors | Reduccion vs BF16 |
|---|---:|---:|---:|
| openbmb/MiniCPM-o-4_5 (BF16) | Referencia | 17,46 GiB | - |
| IteraCompute/MiniCPM-o-4_5-NVFP4 | 20,463 dB (min 20,43 dB, RMSE ~9,48%) | 10,18 GiB | -41,7% |
| IteraCompute/MiniCPM-o_4-MXFP4 | Medido en su repositorio | ~10,0 GiB | ~-42,5% |

La model card cita ademas un 77,6 de media en OpenCompass para el modelo base original; no se indica el resultado del checkpoint cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 10,18 GiB; con overhead de ejecucion en vLLM se recomienda una GPU de 12-16 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, PRO 6000, B200) para aprovechar las instrucciones NVFP4; el modelo base BF16 requeria 24 GB (RTX 4090).
- Cabe en GPU de consumo: si, en tarjetas Blackwell de 12-16 GB; en Hopper/Ampere con Marlin y en AMD ROCm se recomienda la variante MXFP4 hermana.
- Opciones de despliegue: vLLM con compressed-tensors y trust_remote_code; las etiquetas incluyen onnx y safetensors, pero no se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/MiniCPM-o-4_5-NVFP4 | 9B (base) | No disponible | Safetensors NVFP4 W4A16 + BF16 | Apache-2.0 | Hugging Face |
| IteraCompute/MiniCPM-o_4-MXFP4 | 9B (base) | No disponible | Safetensors MXFP4 | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM-o-4_5 (BF16) | 9B | No disponible | Safetensors BF16 | Apache-2.0 | Hugging Face |
| Otros modelos any-to-any de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las tres variantes del mismo modelo base, ya que no se dispone de datos de arquitecturas o resultados de modelos omni-modales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint solo ha sido validado por el autor en Blackwell; en GPUs Hopper o Ampere depende de kernels Marlin y en AMD de ROCm, con rendimiento no documentado.
- Sesgos conocidos del modelo base: no se detallan en la informacion disponible.
- Riesgo de alucinacion: propio de los LLM; no se aportan mediciones especificas tras la cuantizacion.
- Idiomas: la documentacion principal se centra en ingles y chino; el rendimiento en otros idiomas multilingues no esta verificado.
- La cuantizacion NVFP4 reduce la fidelidad numerica en las proyecciones FFN (RMSE ~9,48%); en tareas sensibles a precision conviene validar frente al modelo BF16.
- Requiere trust_remote_code=True y una version de vLLM con soporte compressed-tensors y el commit de codigo remoto indicado (fb09628e98b1f55d8d5b863e0eccfcdd11bff499).
- Incluye assets de voz y codigo de terceros; revisar SHA256SUMS y los terminos de Apache-2.0 para uso comercial.
- El navegador de la ficha original esta en parte truncado en la informacion disponible; datos como la longitud de contexto no se pueden confirmar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/MiniCPM-o-4_5-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Variante hermana MXFP4: https://huggingface.co/IteraCompute/MiniCPM-o_4-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Paper y demos oficiales: no disponibles en la informacion proporcionada.
