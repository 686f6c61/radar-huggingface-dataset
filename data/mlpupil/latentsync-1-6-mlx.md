# mlpupil/latentsync-1.6-mlx

## Resumen

LatentSync 1.6 MLX es una conversión nativa para Apple Silicon del U-Net 3D de 512 px del modelo LatentSync 1.6, desarrollado originalmente por ByteDance. El modelo resuelve el problema de la sincronización labial (lip-sync) en vídeo: dado un vídeo y una pista de audio, genera fotogramas donde los labios del hablante se mueven de forma coherente con el audio. La conversión la firma el usuario mlpupil y está pensada para su uso dentro de la herramienta `lipsync-rs`.

El artefacto publicado no es un modelo completo autónomo, sino únicamente los pesos del U-Net 3D en FP16 estricto (1.318 tensores, unos 2,42 GiB), empaquetados en safetensors y optimizados para el framework MLX de Apple. Para funcionar necesita los codificadores compartidos `sd-vae-ft-mse` y `whisper-tiny` procedentes de `mlx-community/MuseTalk-1.5-fp16`.

Su relevancia es acotada pero concreta: permite ejecutar inferencia de lip-sync de 512 px de forma nativa en hardware Apple Silicon (chips M-series) sin depender de CUDA, algo que el repositorio upstream de ByteDance no ofrece de serie. El repositorio tiene 0 descargas y 0 likes, lo que indica que es un artefacto reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (difusion latente) para sincronizacion labial, 512 px |
| Parametros totales | no disponible (1.318 tensores, ~2,42 GiB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion sobre video, no de texto) |
| Tipos de cuantizacion | FP16 estricto (unica precision publicada) |
| Idiomas soportados | no disponible (depende del audio de entrada; el codificador whisper-tiny es multilingue) |
| Licencia | CreativeML OpenRAIL++ (etiquetada como `other` / `creativeml-openrail-m`) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El componente publicado es el U-Net 3D del pipeline LatentSync 1.6 de ByteDance, un modelo de difusion latente que opera en el espacio latente de un autoencoder VAE (`sd-vae-ft-mse`) y condiciona la generacion en representaciones de audio extraidas con `whisper-tiny`. El U-Net procesa secuencias de fotogramas (de ahi la naturaleza 3D de sus convoluciones) para producir coherencia temporal entre la boca y el audio a resolucion de 512 px.

La conversion a MLX se limita a trasladar los pesos a FP16 estricto y al formato safetensors para su ejecucion en Apple Silicon; no se ha reentrenado ni ajustado el modelo. No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada. El repositorio excluye explicitamente los 4,3 GB de checkpoints de entrenamiento y evaluacion del upstream, por lo que solo contiene pesos de inferencia.

## Capacidades

- Sincronizacion labial en video: genera fotogramas donde la boca del hablante se ajusta a una pista de audio dada.
- Resolucion de salida de 512 px (variante 1.6 del modelo upstream).
- Coherencia temporal gracias al U-Net 3D sobre secuencias de fotogramas.
- Condicionamiento por audio mediante el codificador `whisper-tiny`.
- Integracion con la herramienta `lipsync-rs` para pipelines de lip-sync en Rust.
- Ejecucion nativa en Apple Silicon mediante MLX.
- No soporta tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingues: no documentadas para este artefacto; dependen del audio de entrada.

## Casos de uso

- Doblaje y localizacion de video: sustituir la pista de voz de un video por una traduccion manteniendo la sincronizacion labial, usando el U-Net para regenerar la region de la boca fotograma a fotograma.
- Postproduccion en estudios pequenos con hardware Apple: editar lip-sync en un Mac con chip M-series sin necesidad de GPU NVIDIA, gracias a la conversion MLX.
- Prototipado de avatares parlantes: generar videos de presentadores virtuales a partir de un clip base y un audio TTS.
- Correccion de desajustes en contenido grabado: realinear labios y voz cuando el audio se ha reemplazado o retrasado en montaje.
- Investigacion en generacion de video: usar el U-Net como componente de un pipeline de difusion latente para experimentos academicos sobre coherencia audio-visual.
- Herramientas de accesibilidad: regenerar video con sincronizacion labial para contenido doblado a lengua de signos o versiones audiodescritas.
- Integracion en `lipsync-rs`: construir aplicaciones de escritorio o CLI en Rust que ejecuten lip-sync localmente en macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: los pesos del U-Net ocupan ~2,42 GiB en FP16; el consumo total de inferencia debe sumar los codificadores `sd-vae-ft-mse` y `whisper-tiny` y los latentes de video, por lo que se recomienda al menos 8-16 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No esta pensado para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con chip M-series con memoria unificada suficiente; no aplica a GPUs NVIDIA/AMD de consumo por la dependencia de MLX.
- Opciones de despliegue: MLX y la herramienta `lipsync-rs`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| LatentSync 1.6 MLX (este) | ~2,42 GiB U-Net FP16 | 512 px | CreativeML OpenRAIL++ | Hugging Face, MLX |
| ByteDance/LatentSync-1.6 (upstream) | no disponible | 512 px | CreativeML OpenRAIL++ | Hugging Face, PyTorch/CUDA |
| MuseTalk 1.5 (mlx-community) | no disponible | no disponible | no disponible | Hugging Face, MLX |
| Wav2Lip | no disponible | 96 px | no disponible | Repositorio original, PyTorch |

La comparativa se limita a senalar que este artefacto es una conversion del upstream de ByteDance y que comparte codificadores con MuseTalk 1.5 en el ecosistema MLX. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de inferencia parcial: no incluye los codificadores VAE ni Whisper, que deben obtenerse por separado de `mlx-community/MuseTalk-1.5-fp16`.
- Dependencia exclusiva de MLX y Apple Silicon; no es portable a CUDA ni a CPU generica sin conversion adicional.
- Solo se publica FP16; no hay variantes cuantizadas a 8 o 4 bits, lo que limita el ahorro de memoria.
- Licencia CreativeML OpenRAIL++ con restricciones de uso responsable: prohibe usos daninos y exige cumplir los terminos del upstream de ByteDance.
- Riesgo de deepfake: la tecnologia de lip-sync puede emplearse para suplantacion de identidad; el uso comercial y la distribucion de contenido generado requieren consentimiento y divulgacion.
- Sin datos de sesgos, alucinacion o evaluacion cualitativa publicados para esta conversion.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni garantias de mantenimiento.
- No apto para tareas de texto, codigo, razonamiento o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/mlpupil/latentsync-1.6-mlx
- Modelo base upstream: https://huggingface.co/ByteDance/LatentSync-1.6
- Repositorio `lipsync-rs`: https://github.com/tyrchen/lipsync-rs
- Codificadores compartidos: https://huggingface.co/mlx-community/MuseTalk-1.5-fp16
- Licencia upstream: https://huggingface.co/ByteDance/LatentSync-1.6
