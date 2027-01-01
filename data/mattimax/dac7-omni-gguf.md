# Mattimax/DAC7-Omni-GGUF

## Resumen

DAC7-Omni-GGUF es la distribucion en formato GGUF de DAC7-Omni-168M, un modelo de lenguaje de 168 millones de parametros desarrollado por Mattimax y entrenado desde cero ("from-scratch"). El modelo original emplea una arquitectura de transformer con bucles (looped transformer) compuesta por 4 capas de entrada, 4 capas centrales repetidas en 2 bucles y 4 capas de salida; para garantizar compatibilidad plena con el ecosistema GGUF, el autor ha desenrollado esa estructura en 16 capas estandar de tipo Llama (LlamaForCausalLM) con atencion GQA de 16 cabezas de consulta y 4 de clave/valor, activaciones SwiGLU y normalizacion RMSNorm.

Ademas del modelo de texto, el repositorio incluye proyectores multimodales independientes en formato `mmproj`: un proyector de vision basado en CLIP-ViT-B/32 (5,25 MB), uno de audio basado en Whisper-tiny (4,85 MB) y uno de video con embeddings temporales de 4 fotogramas (0,01 MB), lo que habilita inferencia multimodal en llama.cpp con un modelo de menos de 450 MB.

Su relevancia practica radica en que permite ejecutar un modelo conversacional con soporte de italiano e ingles en hardware muy modesto, incluidas CPU sin GPU, mediante llama.cpp, Ollama o LM Studio. La licencia Apache 2.0 facilita su uso comercial y su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (original) desenrrollado a LlamaForCausalLM de 16 capas; GQA 16/4, SwiGLU, RMSNorm |
| Parametros totales | 168M segun el nombre del modelo base (no verificado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP16, Q8_0 (solo texto); proyectores multimodales en F16/F32 |
| Idiomas soportados | Italiano (it) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, motores compatibles) |

## Arquitectura y entrenamiento

El modelo base DAC7-Omni-168M se entrena desde cero y su arquitectura original es un transformer con pesos compartidos entre iteraciones (looped transformer): 4 capas de "stem" iniciales, un nucleo de 4 capas aplicado dos veces consecutivas y 4 capas de "tail" finales. Para exportar a GGUF, el autor desenrolla los dos bucles del nucleo en 16 capas convencionales de Llama, manteniendo atencion con consultas agrupadas (16 cabezas de consulta por 4 de clave/valor), SwiGLU y RMSNorm. Los proyectores multimodales son componentes separados: CLIP-ViT-B/32 para vision, Whisper-tiny para audio y un proyector temporal de 4 fotogramas para video.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni sobre tecnicas de decodificacion especulativa. El repositorio GGUF incluye unicamente cuantizaciones de los pesos originales, sin reentrenamiento adicional.

## Capacidades

- Generacion de texto conversacional en italiano e ingles.
- Inferencia multimodal: vision mediante CLIP-ViT-B/32, audio mediante Whisper-tiny y video con embeddings temporales de 4 fotogramas, siempre que se cargue el proyector `mmproj` correspondiente.
- Ejecucion nativa en llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo "thinking": no disponibles o no documentadas en la informacion proporcionada.

## Casos de uso

- Ejecucion local en portatiles sin GPU: el modelo Q8_0 ocupa unos 228 MB, por lo que puede correr en CPU con llama.cpp como asistente conversacional offline en italiano o ingles.
- Prototipado rapido en Ollama: creando un Modelfile con temperatura 0.6, top-p 0.9 y repeat-penalty 1.18 (los valores sugeridos por el autor), se obtiene un endpoint local para producir dialogos breves o generacion de texto de baja latencia.
- Asistente embebido para microcontroladores o dispositivos de borde con RAM limitada: la version Q8_0 de 228 MB y los proyectores de 10 MB permiten integraciones ligeras en aplicaciones de demostracion.
- Investigacion sobre transformers con pesos compartidos: el par base GGUF permite comparar el comportamiento de la version "desenrollada" frente a la arquitectura original con bucles.
- Pipeline multimodal de baja potencia: con el proyector de vision o de audio se pueden hacer descripciones basicas de imagenes o transcripciones-resumenes en aplicaciones de accesibilidad, siempre dentro de las limitaciones del tamano.
- Fines educativos: como ejemplo de publicacion y cuantizacion de un modelo entrenado desde cero y su distribucion en GGUF con proyectores multimodales separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB con BF16/FP16 (427 MB de pesos) y alrededor de 0,3 GB con Q8_0 (228 MB), mas el espacio de activaciones y de contexto.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 lo ejecutan con holgura, aunque el modelo esta mas orientado a CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con >=1 GB de VRAM.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, LM Studio y motores compatibles con GGUF.
- Latencia y throughput estimados: no disponibles. El autor no publica numeros de velocidad; por el tamano (168M de parametros), es razonable esperar baja latencia en CPU, pero no hay cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Disponibilidad |
|---|---|---|---|---|---|
| DAC7-Omni-168M (GGUF) | 168M | no disponible | Apache 2.0 | Si | Hugging Face, llama.cpp, Ollama |
| SmolLM2-135M | 135M | no disponible en esta ficha | Apache 2.0 | Si (comunidad) | Hugging Face |
| Qwen2.5-0.5B | 500M | no disponible en esta ficha | Apache 2.0 | Si (comunidad) | Hugging Face |

Nota: los datos de contexto de los modelos comparados no se han verificado en la informacion disponible; la comparacion se limita a tamano, licencia y disponibilidad en GGUF.

## Limitaciones y advertencias

- Tamano de 168M parametros: la calidad, el conocimiento del mundo y la coherencia en tareas complejas son limitados; riesgo alto de alucinacion en preguntas factuales.
- Soporte idiomatico restringido a italiano e ingles; otros idiomas pueden degradarse gravemente.
- La longitud de contexto no esta documentada; no se recomienda asumir ventanas largas.
- Solo hay cuantizaciones BF16, FP16 y Q8_0; no se ofrecen variantes Q4/Q5 de menor peso.
- Los proyectores multimodales no se han reportado como evaluados con benchmarks; su calidad es incierta.
- El despliegue con proyectores `mmproj` depende de soporte multimodal en la version de llama.cpp o LM Studio utilizada.
- Licencia Apache 2.0: permite uso comercial y redistribucion con las condiciones habituales de atribucion y avisos.
- El modelo es de reciente publicacion (diciembre de 2026) y tiene pocas descargas e interacciones, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mattimax/DAC7-Omni-GGUF
- Modelo base: https://huggingface.co/Mattimax/DAC7-Omni-168M
- Llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com/
