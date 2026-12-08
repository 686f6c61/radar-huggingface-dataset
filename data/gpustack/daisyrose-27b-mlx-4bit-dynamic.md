# gpustack/DaisyRose-27B-MLX-4bit-dynamic

## Resumen

DaisyRose-27B-MLX-4bit-dynamic es una cuantizacion de 4 bits con calibracion AWQ y precision mixta del modelo multimodal RadixArk/DaisyRose-27B, construido a su vez sobre Qwen3.8-27B. La publica el equipo de gpustack como checkpoint nativo para MLX, pensado especificamente para ejecutarse en Apple Silicon. El modelo original resuelve tareas de imagen-a-texto y conversacion multimodal, y esta version rebaja los requisitos de memoria manteniendo intactos el torre de vision en BF16 y la cabeza de prediccion multi-token (MTP).

La relevancia de esta ficha esta en el empaquetado: no se trata de una cuantizacion uniforme, sino de una asignacion por modulo (8, 6, 4 bits y BF16 segun sensibilidad), con escalas AWQ plegadas offline sobre 256 muestras de calibracion. El resultado son aproximadamente 17,27 GiB de pesos en 4 shards, con 27.781.427.952 parametros totales y licencia Apache-2.0.

El checkpoint esta pensado para el motor Genie de gpustack, un binario unico para macOS que enruta kernels Metal y gestiona cache de prefijos. Su publico natural son desarrolladores que quieren probar un modelo multimodal de 27B en un Mac sin renunciar a la torre de vision ni a la cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal GDN (gated delta network) y atencion completa, torre de vision multimodal y cabeza MTP; empaquetado MLX affine |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit dinamico con AWQ y precision mixta: Q8G64 (98 modulos), Q6G64 (123 modulos), Q4G64 (285 modulos), BF16 preservado (693 modulos); group_size = 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (4 shards, ~17,27 GiB) |

## Arquitectura y entrenamiento

El modelo base combina capas de atencion completa con capas de atencion lineal del tipo GDN (gated delta network), segun se deduce de los modulos `linear_attn.in_proj_{qkv,z,a,b}` y `linear_attn.out_proj` presentes en la configuracion de cuantizacion. Incorpora ademas una cabeza de prediccion multi-token (`mtp.*`) de una capa, que el autor conserva en la cuantizacion, y una torre de vision (`model.visual.*`) que se mantiene integramente en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. Respecto a la cuantizacion, la model card detalla que se aplico AWQ offline con plegado de escalas sobre 256 muestras de longitud 1024 procedentes de `bartowski-v3`, calibrando 128 de 128 grupos RMSNorm con un `mean_alpha` de 0,3887 y sin operaciones extra en tiempo de ejecucion. La asignacion de precision es selectiva: embeddings, lm_head y las proyecciones `in_proj_a`/`in_proj_b` quedan en 8 bits; las proyecciones de atencion y las MLP de la primera y ultima capa en 6 bits; y las MLP interiores en 4 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato image-text-to-text.
- Comprension de imagenes: la torre de vision se conserva en BF16, por lo que la calidad visual no se degrada por la cuantizacion.
- Razonamiento y generacion de codigo, heredados de la base Qwen3.8-27B (sin cifras publicadas en la informacion disponible).
- Prediccion multi-token mediante la cabeza MTP conservada, orientada a acelerar la decodificacion especulativa.
- Orientacion a uso como agente, segun la etiqueta `agent` de la model card.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente multimodal local en Mac: servir el checkpoint con Genie permite conversar sobre imagenes sin enviar datos a la nube, aprovechando que la torre de vision se mantiene en BF16.
- Prototipado de agentes en Apple Silicon: la etiqueta `agent` y la cabeza MTP sugieren un uso orientado a flujos multi-paso, con la decodificacion especulativa reduciendo latencia en generaciones largas.
- Analisis de capturas y documentos escaneados: el pipeline image-text-to-text permite extraer y resumir informacion de imagenes en local, util para equipos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: el checkpoint sirve para medir la perdida de calidad de una receta AWQ de precision mixta frente al modelo BF16 original en tareas de vision y texto.
- Desarrollo de herramientas CLI: el binario Genie expone `serve`, `start` y `generate`, lo que facilita integrar el modelo en scripts y pipelines de automatizacion en macOS.
- Demos y pruebas de concepto en portatiles: con ~17,27 GiB de pesos, un Mac con memoria unificada suficiente puede ejecutar el modelo sin GPU dedicada, algo inviable con el checkpoint BF16 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~17,27 GiB solo de pesos; con cache KV y contexto adicional, se recomienda un Mac con 24 GB de memoria unificada como minimo y 32 GB o mas para contextos largos.
- Hardware objetivo: Apple Silicon exclusivamente (MLX); no es ejecutable en GPU NVIDIA o AMD sin conversion previa.
- GPU dedicadas: no aplica; el checkpoint esta empaquetado para Metal.
- Cabe en consumer: si, en Mac con memoria unificada suficiente; no en GPUs de consumo con 8-16 GB.
- Opciones de despliegue: Genie (recomendado por el autor, con kernels Metal y cache de prefijos), y en general el ecosistema MLX / mlx-vlm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-MLX-4bit-dynamic | 27,78 B | no disponible | MLX safetensors 4-bit mixto | Apache-2.0 | Solo Apple Silicon, vision en BF16, cabeza MTP |
| RadixArk/DaisyRose-27B (original) | 27,78 B | no disponible | BF16 | Apache-2.0 | Referencia de calidad; requiere mucha mas memoria |
| Qwen3.8-27B (base) | ~27 B | no disponible | BF16 | no disponible | Arquitectura origen del modelo |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: el formato MLX no es portable a CUDA ni a CPU convencional sin conversion.
- La cuantizacion de 4 bits en las MLP interiores puede introducir degradacion en tareas de razonamiento o codigo; no hay benchmarks publicados que la cuantifiquen.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos: no documentados en la informacion disponible.
- Idiomas soportados no declarados; conviene validar el comportamiento en castellano antes de produccion.
- Longitud de contexto no disponible; planificar pruebas de contexto largo antes de desplegar.
- El checkpoint depende en gran medida de Genie para rendimiento optimo; otros runners MLX pueden funcionar pero sin las optimizaciones del autor.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar la licencia del modelo base Qwen3.8-27B por si impone condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/DaisyRose-27B-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Genie (motor de inferencia): https://github.com/gpustack/genie
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
