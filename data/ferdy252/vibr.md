# ferdy252/vibr

## Resumen

vibr v1.0 es un modelo generativo de restauracion de voz a 48 kHz desarrollado por ferdy252, publicado bajo licencia Apache 2.0. Su proposito es convertir grabaciones de voz con ruido, reverberacion, viento, ruido de cafeteria, trafico o roces de microfono de solapa en audio limpio de calidad de estudio, ejecutandose de forma 100 % local en Apple Silicon (MPS), NVIDIA (CUDA) o CPU.

El modelo cuenta con 144 millones de parametros y se distribuye en un unico fichero `vibr-v1.safetensors` en FP32. Se entrenó exclusivamente con conjuntos de datos seguros para uso comercial (LibriTTS-R, VCTK 0.92, Hi-Fi TTS, RIRS_NOISES y DEMAND), lo que resulta relevante para equipos que necesitan una alternativa de restauracion de audio sin restricciones derivadas de datasets con licencias ambiguas.

La relevancia actual radica en que la mayoria de soluciones de restauracion de voz de alta calidad son servicios en la nube o modelos con licencias restrictivas; vibr ofrece una opcion local, ligera (0,6 GB de repositorio) y con salida a 48 kHz, frecuencia poco habitual en modelos de enhancement que suelen limitarse a 16 o 24 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de restauracion de voz (detalles de arquitectura no disponibles) |
| Parametros totales | 144M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en FP32 safetensors) |
| Idiomas soportados | No disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) |
| Frecuencia de salida | 48 kHz |
| Tamano del repositorio | 0,6 GB |
| Libreria | vibr (propia) |
| Hardware soportado | Apple Silicon MPS, NVIDIA CUDA, CPU |

## Arquitectura y entrenamiento

La model card describe vibr v1.0 como un modelo generativo de restauracion de voz a 48 kHz, pero no detalla la arquitectura interna (tipo de red, mecanismo de difusion o GAN, diseno del encoder/decoder, etc.). Tampoco se especifica el numero de tokens, horas de audio o regimen de entrenamiento.

Lo que si se indica es la composicion del dataset de entrenamiento, formado exclusivamente por conjuntos seguros para uso comercial: LibriTTS-R, VCTK 0.92, Hi-Fi TTS, RIRS_NOISES y DEMAND. Esta combinacion cubre voces limpias de referencia, respuestas al impulso de salas y ruidos ambientales diversos, lo que encaja con las tareas declaradas de denoising y dereverberation. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Restauracion de voz: elimina ruido de fondo (viento, trafico, cafeteria) y reverberacion de grabaciones.
- Eliminacion de ruido de roce de microfono de solapa.
- Salida a 48 kHz, frecuencia adecuada para produccion de video y audio profesional.
- Procesamiento 100 % local, sin llamadas a servicios externos.
- Ejecucion en Apple Silicon (MPS), NVIDIA (CUDA) y CPU.
- Interfaz de linea de comandos (`vibr clean`) y libreria Python instalable desde GitHub.
- No se documentan capacidades de tool calling, agentes, vision, audio bidireccional ni modo de razonamiento, ya que no es un modelo de lenguaje.

## Casos de uso

- Limpieza de audio para video: el comando `vibr clean my-video.mov` procesa directamente un fichero de video y devuelve la pista de voz restaurada a 48 kHz, integrándose en flujos de postproduccion sin salir del equipo local.
- Restauracion de entrevistas y podcasts grabados en entornos ruidosos: el modelo elimina reverberacion y ruido ambiental de microfonos de solapa, mejorando la inteligibilidad antes de la publicacion.
- Preprocesado para transcripcion automatica: al reducir ruido y reverberacion, el audio limpio mejora la precision de sistemas ASR (Whisper, etc.) en grabaciones de campo.
- Doblaje y locucion: permite recuperar tomas con viento o ruido de trafico y llevarlas a calidad de estudio sin rehacer la grabacion.
- Archivo y preservacion de audio historico o de campo: restauracion de grabaciones con ruido de fondo para su conservacion y escucha.
- Produccion en entornos con requisitos de privacidad: al ejecutarse en local (MPS/CUDA/CPU), permite tratar audio sensible sin enviarlo a terceros.
- Integracion en pipelines de Python: la libreria `vibr` puede invocarse desde scripts para procesar lotes de grabaciones en un flujo automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Parametros: 144M en FP32, lo que corresponde a aproximadamente 0,58 GB de pesos en memoria.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo, cabe holgadamente en GPUs consumer, aunque no se documenta el pico de memoria real durante la generacion.
- GPU recomendadas: no especificadas. La model card indica soporte para Apple Silicon (MPS), NVIDIA (CUDA) y CPU.
- Compatibilidad con GPU consumer: si, dado el tamano de 144M de parametros; no se detallan modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: paquete `vibr` instalable via `pip install git+https://github.com/ferdy252/vibr.git`, con CLI `vibr clean`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas de restauracion de voz.

## Limitaciones y advertencias

- La model card no documenta sesgos, dominios de fallo ni tasas de alucinacion o artefactos generativos.
- No se especifican los idiomas cubiertos por los datasets de entrenamiento (LibriTTS-R, VCTK, Hi-Fi TTS son mayoritariamente en ingles), por lo que el comportamiento con voces en castellano u otros idiomas no esta garantizado.
- No hay benchmarks publicados que respalden las afirmaciones de calidad de estudio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un proyecto muy reciente y poco validado por la comunidad.
- La arquitectura interna no se documenta, lo que dificulta evaluar riesgos de artefactos o comportamiento fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar el cumplimiento de las licencias de los datasets de entrenamiento citados (la model card afirma que son comercialmente seguros, sin aportar detalle juridico).
- Depende de una libreria propia (`vibr`) distribuida solo via GitHub, sin version en PyPI ni documentacion de API detallada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ferdy252/vibr
- Repositorio GitHub: https://github.com/ferdy252/vibr
