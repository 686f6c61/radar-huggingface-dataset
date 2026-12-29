# iamrlufe/GigaAM-Multilingual-v2-sherpa-onnx

## Resumen

GigaAM-Multilingual-v2-sherpa-onnx es un paquete de conversión a ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM Multilingual v2 de ai-sage, preparado para su ejecución con sherpa-onnx. Lo publica el usuario iamrlufe y su utilidad principal es ofrecer versiones cuantizadas y listas para producción del modelo original, reduciendo el peso del repo a 463 MB en cuantización 4 bits o 793 MB en 8 bits frente a los 1,6 GB de los pesos originales. El modelo soporta kazajo (kk), ruso (ru) y e inglés (en).

La relevancia actual reside en que permite desplegar un modelo ASR multilingüe de calidad (WER por debajo del 5 % en los tres idiomas sobre FLEURS) en entornos con recursos limitados, móviles y sistemas embebidos, sin sacrificar apenas precisión gracias a una cuantización 4-bit simétrica en bloques de 64 aplicada solo a las matrices del encoder. La arquitectura es un transducer de NeMo (`nemo_transducer`) exportado a ONNX, con licencia MIT y disponible en formato safetensors/ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer de NeMo (`nemo_transducer`), exportado a ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MatMulNBits, bloque 64, simetrica, solo pesos MatMul del encoder); 8 bits; original sin cuantizar |
| Idiomas soportados | Kazajo (kk), ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (sherpa-onnx), safetensors en el repo original; 4-bit: 463 MB, 8-bit: 793 MB, original: 1,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente GigaAM Multilingual v2 emplea una arquitectura de transducer de NeMo, un esquema encoder-decoder con red de predicción que emite transcripciones de forma conjunta. En esta versión, el encoder se exporta a ONNX y sus operaciones MatMul se cuantizan a 4 bits con MatMulNBits (tamaño de bloque 64, simétrico), mientras que el decodificador y la malla de unión permanecen intactos. El paquete incluye además una copia sin cambios del modelo 8-bit de Gramjr y una copia sin cuantizar del original de ai-sage.

No se dispone en la información proporcionada de datos sobre la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable del paquete es la cuantización 4-bit del encoder con una pérdida de precisión mínima (WER prácticamente idéntico al 8-bit) y el uso de MatMulNBits que, combinado con onnxruntime compilado con KleidiAI, acelera la inferencia en ARM.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en kazajo, ruso e inglés.
- Transcripción de audio en tiempo real o por lotes con sherpa-onnx.
- Decodificación transducer (encoder-decoder con red de predicción).
- No se documentan capacidades de traducción, síntesis de voz, diarización, timestamps ni diarización en la información disponible.
- No se menciona soporte de tool calling ni razonamiento multi-paso; es un modelo puramente ASR.

## Casos de uso

- Transcripción de audio en dispositivos móviles: la versión 4-bit (463 MB) permite ejecutar ASR offline en iOS/Android mediante sherpa-onnx, con un WER del 2,5 % en ruso y 4,8 % en inglés sobre FLEURS, adecuado para apps de notas de voz o dictado sin conexión.
- Atención al cliente multilingüe en regiones de Asia Central: el soporte de kazajo y ruso permite transcribir llamadas o chats de voz de usuarios en esos idiomas y volcarlos a sistemas CRM.
- Generación de subtítulos y transcripción de contenidos en ruso: el bajo WER (2,3 % en la versión 8-bit) lo hace apto para subtitulado de vídeo, pódcast o reuniones corporativas con pipelines automatizados.
- Sistemas embebidos y edge computing: el tamaño de 463-793 MB y la aceleración por KleidiAI en ARM permiten desplegarlo en Raspberry Pi, dispositivos con NPU ARM o cajas domésticas para asistentes de voz locales.
- Accesibilidad y dictado para desarrolladores: integración en editores de código o herramientas de accesibilidad para dictar en ruso, kazajo o inglés en entornos de red restringida donde no se quiere depender de APIs en la nube.
- Pipeline de datos para entrenamiento de TTS: transcripción automática de corpus de audio multilingüe con verificación de calidad (WER controlado) para construir datasets de texto ajustados al audio.
- Transcripción de reuniones y archivado legal: el original sin cuantizar (1,6 GB) se puede desplegar en servidores con GPU para transcripciones de mayor fidelidad cuando la precisión prima sobre el coste.

## Benchmarks y rendimiento

Word error rate sobre 261 clips de test de FLEURS sin dígitos (57 en kazajo, 88 en ruso, 116 en inglés):

| Versión | kk | ru | en |
|---|---|---|---|
| 8-bit | 3,8 % | 2,3 % | 4,5 % |
| 4-bit | 3,7 % | 2,5 % | 4,8 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4-bit ≈ 463 MB + overhead de onnxruntime (aprox. 600-900 MB total); 8-bit ≈ 793 MB + overhead (aprox. 1-1,2 GB); original ≈ 1,6 GB (aprox. 2-2,5 GB en inferencia).
- GPU recomendadas: no disponible; el modelo está orientado a CPU/ARM y a despliegue en edge, no se especifican requisitos de GPU.
- Compatibilidad con consumer GPU: cabe en cualquier GPU con más de 1 GB de VRAM (por ejemplo GTX 1050 o superior), pero no se documenta soporte CUDA específico en la información disponible.
- Opciones de despliegue: sherpa-onnx (principal), onnxruntime (con KleidiAI para máximo rendimiento en ARM), paquetes iOS precompilados (advertencia: pueden no incluir KleidiAI).
- Latencia y throughput: no disponible. Se indica únicamente que la versión 4-bit es rápida en ARM solo si onnxruntime se compila con KleidiAI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| GigaAM-Multilingual-v2-sherpa-onnx (4bit) | No disponible | No disponible | kk, ru, en | MIT | ONNX | WER 3,7 / 2,5 / 4,8 % |
| GigaAM-Multilingual-v2 (original ai-sage) | No disponible | No disponible | kk, ru, en | MIT | safetensors | No disponible |
| Gramjr/GigaAM-Multilingual-v2-sherpa-onnx (8bit) | No disponible | No disponible | kk, ru, en | MIT | ONNX | WER 3,8 / 2,3 / 4,5 % |
| Whisper (modelos OPEN AI) | No disponible | No disponible | Multilingüe (109 idiomas según el original) | MIT | variado | No disponible en esta ficha |

No hay en la información proporcionada datos suficientes de otros modelos ASR comparables (como Whisper, Vosk o NeMo Conformer) para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar entrenado por ai-sage con foco en ruso, puede verse penalizado en variedades dialectales o acentos no representados.
- Riesgo de alucinación: como todo ASR, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con solapamiento de voces; no hay indicación de confianza o puntuaciones por palabra en la info disponible.
- Limitaciones de idioma: solo kk, ru y en; no se soportan otros idiomas oficiales.
- Restricciones de licencia: MIT, uso comercial permitido; se debe conservar el aviso de copyright y la licencia. La licencia del modelo base también es MIT.
- Caveat importante: la versión 4-bit solo es rápida en ARM si onnxruntime está compilado con KleidiAI; los paquetes iOS precompilados pueden carecer de esa optimización y resultar lentos.
- El archivo 4-bit mantiene el nombre `encoder.int8.onnx` por compatibilidad, lo que puede llevar a confusión si se selecciona a mano, aunque está pensado para sustituir al 8-bit.
- No se documenta el contexto máximo ni el tamaño de ventana de audio que maneja el transducer.
- El número de descargas y likes es 0, y la fecha de creación es reciente (29-12-2026); no hay validación comunitaria amplia todavía.
- Los benchmarks se limitan a 261 clips sin dígitos de FLEURS, una muestra pequeña; el rendimiento con cifras o audio real puede diferir.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/iamrlufe/GigaAM-Multilingual-v2-sherpa-onnx
- Modelo base (ai-sage): https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio 8-bit relacionado (Gramjr): https://huggingface.co/Gramjr/GigaAM-Multilingual-v2-sherpa-onnx
- Repositorio GigaAM (salute-developers): https://github.com/salute-developers/GigaAM
- sherpa-onnx: no disponible en la información proporcionada.
- Paper de GigaAM: no disponible en la información proporcionada.
