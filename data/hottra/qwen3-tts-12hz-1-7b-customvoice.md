# Hottra/Qwen3-TTS-12Hz-1.7B-CustomVoice

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice es un modelo de sintesis de voz (text-to-speech) publicado por el equipo Qwen (Alibaba) y redistribuido en Hugging Face por el usuario Hottra. Forma parte de la familia Qwen3-TTS, que cubre 10 idiomas principales (chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano) ademas de perfiles de voz dialectales. La variante CustomVoice ofrece control de estilo sobre timbres objetivo mediante instrucciones en lenguaje natural y soporta 9 timbres premium que combinan genero, edad, idioma y dialecto.

El modelo emplea una arquitectura de lenguaje discreta con multiples codebooks, construida sobre el tokenizador propio Qwen3-TTS-Tokenizer-12Hz, que realiza compresion acustica y modelado semantico de alta dimension de la senal de voz. Frente a los esquemas tradicionales LM+DiT, esta arquitectura end-to-end evita cuellos de botella de informacion y errores en cascada, lo que se traduce en mayor eficiencia de generacion y mejor techo de rendimiento.

Su rasgo mas destacado es la generacion en streaming de baja latencia: gracias a una arquitectura hibrida de doble pista (Dual-Track), un unico modelo soporta generacion con y sin streaming, con salida del primer paquete de audio tras introducir un solo caracter y una latencia de sintesis extremo a extremo de hasta 97 ms. Esto lo hace relevante para aplicaciones interactivas en tiempo real, asistentes conversacionales y sistemas de atencion automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM discreta con multiples codebooks (end-to-end), sobre tokenizador Qwen3-TTS-Tokenizer-12Hz |
| Parametros totales | 1.916.676.352 (1,7B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol, italiano (mas perfiles dialectales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura de lenguaje discreta con multiples codebooks que modela la voz de extremo a extremo. A diferencia de los esquemas en cascada LM+DiT, esta aproximacion evita las perdidas de informacion entre etapas y los errores acumulados, integrando la comprension semantica del texto y la generacion acustica en un unico modelo. El tokenizador Qwen3-TTS-Tokenizer-12Hz realiza la compresion acustica y el modelado semantico de alta dimension, preservando informacion paralinguistica y caracteristicas del entorno acustico, y permite una reconstruccion de alta fidelidad mediante una arquitectura ligera no-DiT.

La generacion utiliza una arquitectura hibrida de doble pista (Dual-Track) que permite, con un mismo modelo, producir audio en modo streaming y no streaming. El modelo integra comprension contextual del texto para adaptar de forma adaptativa el tono, la velocidad de habla y la expresion emocional segun las instrucciones y la semantica del texto, y muestra una robustez notablemente mejorada frente a texto de entrada ruidoso. Los detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset y el uso de RLHF/DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) en 10 idiomas principales y multiples perfiles dialectales.
- Control de estilo mediante instrucciones en lenguaje natural sobre timbre, emocion y prosodia.
- 9 timbres premium que cubren combinaciones de genero, edad, idioma y dialecto.
- Generacion en streaming y no streaming con el mismo modelo.
- Baja latencia: primer paquete de audio tras un solo caracter y hasta 97 ms de latencia extremo a extremo.
- Comprension contextual del texto para ajuste adaptativo de tono, ritmo y emocion.
- Robustez frente a texto de entrada ruidoso.
- Preservacion de informacion paralinguistica y del entorno acustico en la reconstruccion.
- Soporte de clonacion de voz rapida en 3 segundos: no disponible en esta variante (corresponde a las variantes Base).

## Casos de uso

- Asistentes de voz en tiempo real: la latencia de hasta 97 ms y la generacion en streaming permiten respuestas habladas casi instantaneas en agentes conversacionales interactivos.
- Atencion al cliente automatizada: el control de estilo por instrucciones permite ajustar tono y emocion segun el contexto de la conversacion y el perfil del cliente.
- Audiolibros y narracion: los 9 timbres premium y el control de prosodia permiten asignar voces distintas a personajes y secciones, con ajuste de ritmo y emocion.
- Localizacion de contenidos multimedia: el soporte de 10 idiomas facilita doblaje y versionado de audio para mercados internacionales desde un unico modelo.
- Interfaces de voz para aplicaciones accesibles: sintesis de alta fidelidad para lectores de pantalla y sistemas de asistencia con voces naturales y controlables.
- Generacion de audio para entornos de baja latencia (IVR, kioscos, dispositivos IoT): el modo streaming y la arquitectura ligera no-DiT reducen los requisitos de computo frente a esquemas LM+DiT.
- Prototipado de voces para videojuegos y contenido interactivo: la seleccion de timbres por genero, edad, idioma y dialecto permite cubrir varios personajes sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,7B parametros en safetensors y un repo de 4,5 GB, la inferencia en precision completa requiere aproximadamente 4 GB o mas de VRAM, sin contar el tokenizador ni los buffers de audio.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria esperar GPUs consumer de gama media-alta, aunque no se confirma.
- Cabe en GPU consumer: probablemente si, dado el tamano de 1,7B, pero no confirmado en la informacion disponible.
- Opciones de despliegue: el paquete qwen-tts y vLLM (mencionados en la model card); descarga de pesos via ModelScope o Hugging Face CLI. Otras opciones (llama.cpp, Ollama, TGI) no disponibles.
- Latencia y throughput: latencia extremo a extremo de hasta 97 ms en streaming; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Streaming | Control por instrucciones | Licencia |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice | 1,7B | 10 + dialectos | Si | Si | Apache 2.0 |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign | 1,7B | 10 | Si | Si (diseno de voz por descripcion) | Apache 2.0 |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B | 10 | Si | No | Apache 2.0 |
| Qwen3-TTS-12Hz-0.6B-CustomVoice | 0,6B | 10 | Si | No | Apache 2.0 |

No se dispone de datos de benchmarks para comparar el rendimiento frente a modelos de otras familias; la comparativa se limita a las variantes de la propia familia Qwen3-TTS descritas en la model card.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos; al ser un modelo de voz, puede reproducir sesgos de genero, edad o dialecto asociados a los timbres predefinidos.
- Riesgo de alucinacion o de prosodia incorrecta en textos ambiguos, ruidosos o fuera de dominio; la model card afirma robustez frente a ruido, pero no cuantifica el error.
- Longitud de contexto no disponible, lo que limita planificar sintesis de textos muy largos sin fragmentacion.
- Cobertura idiomatica declarada de 10 idiomas; no se detalla el rendimiento por idioma ni la calidad en lenguas distintas de chino e ingles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los timbres premium y de los datos de entrenamiento, no detalladas.
- El repositorio es una redistribucion (autor Hottra) con solo 34 descargas y 0 likes; conviene verificar la integridad de los pesos frente al repositorio oficial Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice.
- No se especifican requisitos de hardware ni cuantizaciones soportadas, lo que dificulta el despliegue en produccion sin pruebas previas.
- La fecha de creacion del repositorio (2026-12-01) y la referencia arXiv 2601.15621 deben tomarse con cautela hasta confirmar la publicacion oficial.

## Enlaces

- Hugging Face (redistribucion): https://huggingface.co/Hottra/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Repositorio oficial en Hugging Face: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Tokenizador oficial: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2601.15621
- Imagen de introduccion de la familia: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/qwen3_tts_introduction.png
- Diagrama de arquitectura: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/overview.png
