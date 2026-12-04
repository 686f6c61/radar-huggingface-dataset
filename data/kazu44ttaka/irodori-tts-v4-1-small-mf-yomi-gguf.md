# kazu44ttaka/Irodori-TTS-v4.1-Small-MF-Yomi-GGUF

## Resumen

Irodori-TTS-v4.1-Small-MF-Yomi-GGUF es una cuantizacion Q8_0 en formato GGUF de un modelo de sintesis de voz (text-to-speech) en japones, publicado por el usuario kazu44ttaka y pensado para su uso con el motor de inferencia speech.cpp. No se trata de un modelo entrenado desde cero, sino de una fusion de pesos: combina el muestreador de pocos pasos del modelo Irodori-TTS-v4.1-Small-MF (destilado con MeanFlow) con la ruta de codificacion de texto mejorada del modelo Irodori-TTS-v4.1-Small-Yomi, que corrige lecturas de kanji problematicos. El resultado es un TTS de aproximadamente 866 millones de parametros que genera audio en pocos pasos y lee mejor ciertas palabras japonesas de dificil pronunciacion.

El modelo base Irodori-TTS esta desarrollado por Aratako y emplea una arquitectura de tipo DiT (Diffusion Transformer) con un codec neural Semantic-DACVAE-Japanese-32dim; la variante MF incorpora destilacion MeanFlow para reducir el numero de pasos de muestreo necesarios. La variante Yomi, de takuma104, afina unicamente la ruta de texto (las 4 capas superiores de un codificador ModernBERT de 25 capas, la normalizacion final y los proyectores de texto y caption).

Su relevancia practica radica en que demuestra un caso de fusion modular de pesos sin reentrenamiento para obtener lo mejor de dos variantes, y en que ofrece latencias bajas (primer audio en 73-100 ms y frase completa en 198-227 ms en una GPU de portatil) que lo hacen apto para dialogo hablado en tiempo real, tal como lo emplea el proyecto MaAI-SDS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con destilacion MeanFlow, codificador de texto ModernBERT (25 capas) y codec Semantic-DACVAE-Japanese-32dim |
| Parametros totales | 865.924.994 (~866 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT (codigo y pesos); codec base facebook/dacvae bajo Apache-2.0 |
| Formato de pesos | GGUF (fichero `Irodori-TTS-866M-MF-v4.1-Yomi-Q8_0.gguf`, 1,21 GB) |

## Arquitectura y entrenamiento

El modelo es un TTS de difusion basado en un Diffusion Transformer (DiT) que genera latentes de audio a partir de texto y un codec neural. La variante MF aplica destilacion MeanFlow sobre el modelo v4.1 Small manteniendo congelados los codificadores de condicion y el predictor de duracion, lo que permite muestrear con 4 o 6 pasos en lugar de los 12 que requiere la referencia en PyTorch. La variante Yomi, por su parte, solo afina la ruta de codificacion de texto: las 4 capas superiores de las 25 del ModernBERT, la normalizacion final y los proyectores de texto y caption, dejando intactos el DiT, el predictor de duracion, el codificador de hablante y el codec.

Esta version GGUF no implica entrenamiento alguno. Se parte del GGUF Q8_0 de MF publicado por sakasegawa y se sobrescriben 53 tensores GGUF (correspondientes a los 41 tensores que Yomi modifica, con el `Wqkv` fusionado dividido en q/k/v y el `Wi` en act/gate) con los valores de Yomi, manteniendo los mismos tipos (Q8_0 para matrices, F32 para normalizaciones y sesgos). El resto, incluidos los metadatos, procede del GGUF original de MF. La idea ya se habia publicado en PyTorch como summerAIO/Irodori-TTS-v4.1-Small-LUNA, cuyos pesos DiT son identicos bit a bit a los de este fichero.

## Capacidades

- Sintesis de voz en japones a partir de texto, con generacion de audio en pocos pasos de muestreo (4 o 6).
- Clonacion de voz mediante audio de referencia WAV; sin referencia, la voz puede variar entre frases.
- Lectura mejorada de kanji de dificil pronunciacion (se comprobaron 屡々, 踵, 樋, 百舌鳥, 股引, 滾々).
- Soporte de captions y otras opciones equivalentes al modelo MF original.
- Integracion con el motor speech.cpp (version 0.11.1 probada) mediante la CLI `speech tts`.
- Pensado para dialogo hablado en tiempo real (uso en MaAI-SDS).
- No dispone de tool calling, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Dialogo hablado en tiempo real: integrado en sistemas conversacionales como MaAI-SDS, donde la latencia de primer audio (73-100 ms) y de frase completa (198-227 ms) permite respuestas fluidas sin esperas perceptibles.
- Asistentes de voz para japones en dispositivos con GPU de consumo: el fichero Q8_0 de 1,21 GB cabe en GPUs de portatil (probado en una RTX 5070 Ti Laptop) y se ejecuta con speech.cpp sobre Vulkan.
- Lectura de textos con kanji complejos: nombres propios, toponimos o terminos medicos que los TTS genericos suelen leer mal, gracias a la ruta de texto de Yomi.
- Generacion de audiolibros o locuciones en japones con voz consistente: usando un WAV de referencia para mantener timbre estable entre frases.
- Prototipado de interfaces de voz sin depender de servicios en la nube: al ser MIT y ejecutable localmente, permite iterar en entornos de desarrollo cerrados.
- Doblaje o narracion automatizada de contenido japones en pipelines de produccion de video, con la ventaja de la licencia permisiva y el bajo coste computacional.

## Benchmarks y rendimiento

Datos medidos por el autor en una GPU de portatil RTX 5070 Ti con speech.cpp 0.11.1 sobre Vulkan, con voz de referencia y transcripcion mediante ReazonSpeech, sobre seis frases con palabras de lectura dificil:

| Configuracion (speech.cpp, GPU) | Primer audio | Frase completa | Palabras dificiles correctas |
|---|---:|---:|---:|
| v4.1 Small MF, 4 pasos | 122 ms | 313 ms | 1 / 6 |
| v4.1 Small MF, 6 pasos | 114 ms | 248 ms | 1 / 6 |
| Este modelo, 4 pasos | 73 ms | 198 ms | 4 / 6 |
| Este modelo, 6 pasos | 100 ms | 227 ms | 4 / 6 |

Con el codigo de referencia en PyTorch (FP32) los mismos pesos fusionados leen 5/6 a 6 pasos y 6/6 a 12 pasos, por lo que parte del error restante (屡々, 樋) podria atribuirse a la cuantizacion Q8_0. El autor advierte que es una comprobacion puntual, no un benchmark, y cita que el benchmark propio de LUNA encontro el MF simple ligeramente mejor en su conjunto de 10 frases dificiles (CER 24,6 % frente a 28,1 %), por lo que la mejora no esta consolidada.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 1,21 GB; con overhead de contexto y codec, cabe holgadamente en GPUs con 4 GB o mas.
- GPU recomendadas: cualquier GPU con soporte Vulkan (probado en RTX 5070 Ti Laptop); GPUs de gama media como RTX 3060/4060 son suficientes; A100/H100 no son necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna e incluso en iGPU con Vulkan.
- Opciones de despliegue: speech.cpp (CLI `speech tts`); el modelo base tambien puede ejecutarse en PyTorch (referencia FP32).
- Latencia y throughput: primer audio de 73-100 ms y frase completa de 198-227 ms a 4-6 pasos en RTX 5070 Ti Laptop (Vulkan).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MF + Yomi, Q8_0 GGUF) | ~866 M | no disponible | 4/6 palabras dificiles; 73-100 ms primer audio | MIT | GGUF para speech.cpp |
| Irodori-TTS-v4.1-Small-MF (Aratako) | ~866 M | no disponible | 1/6 palabras dificiles; 114-122 ms primer audio | MIT | pesos originales / GGUF de sakasegawa |
| Irodori-TTS-v4.1-Small-Yomi (takuma104) | ~866 M | no disponible | lecturas de kanji mejoradas (sin datos de latencia en la informacion disponible) | MIT | pesos PyTorch |
| Irodori-TTS-v4.1-Small-LUNA (summerAIO) | ~866 M | no disponible | CER 28,1 % en su set de 10 frases; 5/6 a 6 pasos en FP32 | MIT | pesos PyTorch |

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues.
- La cuantizacion Q8_0 introduce errores de lectura en algunas palabras dificiles (屡々, 樋) que desaparecen en FP32.
- La mejora en lectura de kanji no esta consolidada: el benchmark de LUNA sugiere que el MF simple puede ser mejor en promedio (CER 24,6 % frente a 28,1 %).
- Sin audio de referencia, la voz puede cambiar de una frase a otra; se recomienda usar un WAV de referencia para estabilidad.
- Riesgo de alucinacion o artefactos en la sintesis ante entradas atipicas; no se documentan sesgos especificos.
- Restricciones eticas de los modelos de origen: no clonar ni imitar la voz de ninguna persona sin su consentimiento explicito, y no generar discursos destinados a enganar o difundir desinformacion.
- La licencia MIT permite uso comercial, pero el codec base facebook/dacvae es Apache-2.0 y conviene revisar ambas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kazu44ttaka/Irodori-TTS-v4.1-Small-MF-Yomi-GGUF
- Modelo base MF: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Modelo base Yomi: https://huggingface.co/takuma104/Irodori-TTS-v4.1-Small-Yomi
- GGUF de MF de referencia: https://huggingface.co/sakasegawa/Irodori-TTS-v4.1-Small-MF-GGUF
- Fusion previa en PyTorch (LUNA): https://huggingface.co/summerAIO/Irodori-TTS-v4.1-Small-LUNA
- Motor speech.cpp: https://github.com/nyosegawa/speech.cpp
- Proyecto MaAI-SDS: https://github.com/MaAI-Kyoto/MaAI-SDS
- Codec Semantic-DACVAE-Japanese-32dim: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Codec base facebook/dacvae: https://github.com/facebookresearch/dacvae
