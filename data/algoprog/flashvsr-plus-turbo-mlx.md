# algoprog/FlashVSR-Plus-Turbo-MLX

## Resumen
FlashVSR-Plus-Turbo-MLX es la version Turbo del modelo de superresolucion y restauracion de video FlashVSR+, creada por el autor algoprog, que la adapta al ecosistema MLX de Apple Silicon para poder ejecutarla en ordenadores Mac. El modelo original procede de rulchangyao (FlashVSR+) y de los autores de OpenImagingLab, y esta construido sobre Wan2.1-T2V-1.3B con un decoder derivado de TAEHV. La adaptacion combina el transformer DiT, la proyeccion de entrada de baja calidad y el decoder en un unico fichero safetensors de 1,9 GB con pesos cuantizados en 8 bits (grupos de 64) y el resto en punto flotante de 16 bits.

El modelo resuelve la tarea de video-to-video: ampliar videos de baja resolucion y regenerar detalles faltantes mediante un modelo de difusion de un solo paso (un unico time step precalculado). Es relevante para desarrolladores que quieran superresolucion de video en Mac sin GPU dedicada, ya que la carga de memoria se mantiene en torno a 6 GB a 1280x720 y 9 GB a 1920x1080, y un Mac con 16 GB de RAM resulta suficiente.

La cuantizacion 8-bit y la fusion en un solo fichero reducen la complejidad de despliegue, aunque el fichero no es compatible directamente con diffusers ni mlx-video: requiere un runtime especifico, concretamente beryl-redraw del reproductor Beryl.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DiT con proyeccion causal convolucional de entrada y decoder basado en TAEHV; modo de difusion de un solo paso (Turbo) |
| Parametros totales | no disponible (fichero de 1.891.631.104 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de video; procesa bloques de 16 fotogramas) |
| Tipos de cuantizacion | 8 bits (MLX `mx.quantize`, grupos de 64: `weight`, `scales`, `biases`) para matrices grandes; punto flotante de 16 bits para el resto |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; prompt fijo de 62 tokens) |
| Licencia | Apache-2.0 (TAEHV bajo licencia MIT) |
| Formato de pesos | safetensors (`flashvsr-plus-turbo-8bit.safetensors`), formato MLX |

## Arquitectura y entrenamiento
La arquitectura se compone de tres bloques empaquetados en un solo fichero: un modulo `proj.*` de dos convoluciones causales que leen la imagen de baja calidad (desplegadas en nueve matrices cada una); un transformer DiT (`patch`, `context`, `b0` a `b29`) de 30 bloques con el time step ya incorporado a `mod`; y una cabeza de salida (`head`, `dec.*`) con decoder de convoluciones (orden altura, anchura, entrada) donde `dec.u1` a `dec.u3` fusionan el escalado y la convolucion posterior en un solo paso. El contexto de prompt queda fijado en 62 palabras tras su embedding de texto.

El modelo Turbo de FlashVSR+ opera en un unico paso de difusion, por lo que el prompt fijo, el time step y el factor de escalado dentro del decoder estan precalculados. No se ha entrenado nada para esta version MLX: los pesos provienen del modelo original `ruchangyao/FlashVSR_plus` (revision 1168fe35adad72cd7d4d51a0289591d6b0186f3e), cuantizados en 8 bits y reempaquetados. El modelo base esta construido sobre Wan2.1-T2V-1.3B y el decoder proviene de TAEHV. El proceso de conversion es reproducible con el script `convert_flashvsr.py` incluido en el repositorio.

## Capacidades
- Superresolucion de video a partir de video de baja calidad en modo un solo paso (una unica iteracion de difusion).
- Restauracion de detalle en video, incluyendo reconstruccion de texturas y bordes, aunque con riesgo de invencion de contenido.
- Procesamiento en bloques de 16 fotogramas a la vez.
- Escalado configurable a resoluciones objetivo (ejemplo de la documentacion: `--box 1280x720`).
- Ejecucion nativa en Apple Silicon a traves de MLX, con soporte de carga mapeada por paginas de memoria (cada etapa alineada a 16 KB).
- Reanudacion de conversiones cortadas mediante un directorio de piezas (`--pieces`), lo que permite flujos de procesamiento incremental.
- Video-to-video como pipeline principal (tag `video-to-video`).
- No dispone de tool calling, capacidades de agente, razonamiento textual ni procesamiento de lenguaje, al no ser un modelo de lenguaje.

## Casos de uso
- **Mejora de videos de aficionados en un Mac**: convertir grabaciones de movil o de camara antigua a 1280x720 o 1920x1080 directamente en un Mac con Apple Silicon, sin GPU dedicada, gracias a que el pico de memoria se situa en torno a 6-9 GB.
- **Restauracion de archivo familiar**: recuperar videos domesticos comprimidos o de baja resolucion con regeneracion de texturas, aceptando que el modelo puede inventar pequenos detalles que no estaban en la fuente original.
- **Previsualizacion en reproductor de escritorio**: integracion en Beryl para convertir videos bajo demanda en el momento de reproducirlos, aprovechando la carga por paginas y la reanudacion de partes procesadas.
- **Reescalado por lotes de clips cortos**: en un M2 Pro con 19 nucleos graficos el modelo tarda unos 0,4 s por bloque de 128x128 px, lo que permite procesar colecciones de clips cortos en minutos.
- **Pipeline de postproduccion ligero en macOS**: usar `beryl-redraw` como paso intermedio de un flujo de edicion local en Mac, manteniendo el proceso en el equipo sin subir material sensible a servicios en la nube.
- **Prototipado de investigacion sobre difusion de un paso**: servir como implementacion reproducible en MLX para experimentar con la arquitectura FlashVSR+ Turbo en hardware Apple y comparar frente a la version PyTorch original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La documentacion del modelo proporciona unicamente una comparacion de fidelidad frente a la implementacion original en PyTorch sobre un clip neutro de 29 fotogramas a 512x384: 58,8 dB de PSNR en los primeros fotogramas y 46,4 dB en los posteriores (la diferencia mayor en los ultimos es intencional, porque cada bloque ve todos sus vecinos). El paper de FlashVSR+ contiene resultados sobre benchmarks publicos para el modelo original.

## Requisitos de hardware
- **VRAM/memoria estimada**: hasta aproximadamente 6 GB a 1280x720 y aproximadamente 9 GB a 1920x1080; un Mac con 16 GB de memoria unificada es suficiente.
- **GPU recomendadas**: Apple Silicon con MLX (el ejemplo documentado usa un M2 Pro con 19 nucleos graficos). No se ha probado en GPUs NVIDIA ni AMD con esta version MLX.
- **Compatibilidad con GPU consumer**: si, en gama Apple Silicon (M1, M2, M3 y posteriores) con al menos 16 GB de memoria unificada. No es ejecutable en GPUs NVIDIA/AMD mediante este fichero.
- **Opciones de despliegue**: `beryl-redraw` del proyecto Beryl (C++ con MLX); no es compatible como drop-in con `diffusers` ni con `mlx-video`. El script de conversion `convert_flashvsr.py` permite regenerar el fichero desde los pesos originales.
- **Latencia y throughput estimados**: aproximadamente 0,4 s por bloque de 128x128 px en un M2 Pro con 19 nucleos graficos; alrededor de 40 minutos de procesamiento por cada minuto de video a 24 fps en 1280x720. El tiempo depende solo de la resolucion de salida.

## Comparativa con modelos similares
No se dispone de datos de comparacion con modelos alternativos en la informacion proporcionada. Las unicas referencias disponibles son el modelo original `ruchangyao/FlashVSR_plus` en PyTorch (del que este deriva por cuantizacion y reempaquetado) y el modelo base Wan2.1-T2V-1.3B, sobre el que se construye el DiT.

| Modelo | Parametros | Contexto/fotogramas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashVSR-Plus-Turbo-MLX | no disponible (fichero 1,9 GB) | bloques de 16 fotogramas | 58,8/46,4 dB PSNR frente a PyTorch en clip interno | Apache-2.0 | Hugging Face, MLX |
| FlashVSR+ original (ruchangyao/FlashVSR_plus) | no disponible | no disponible | resultados en el paper arXiv:2610.17552 | Apache-2.0 | Hugging Face, PyTorch |
| Wan2.1-T2V-1.3B | 1,3 B | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- **Invencion de detalles**: el modelo regenera contenido plausible pero no fiel a la fuente original. La documentacion advierte explicitamente de no usarlo para identificar personas ni para leer texto; la escritura pequena suele aparecer convertida en otras letras.
- **Sesgos**: no hay informacion publicada sobre sesgos del modelo; al ser un modelo de restauracion de imagen, puede heredar sesgos del dataset de entrenamiento del modelo base.
- **Riesgo de alucinacion visual**: los detalles sintetizados no constituyen evidencia forense ni documental.
- **Limitaciones de contexto y procesamiento**: procesa 16 fotogramas por bloque; los fotogramas posteriores a los primeros muestran mayor divergencia respecto a la implementacion PyTorch (46,4 dB frente a 58,8 dB en el clip de prueba), de forma intencional por la vision completa de vecinos.
- **Compatibilidad**: el fichero no es un drop-in para `diffusers` ni `mlx-video`; requiere `beryl-redraw` u otro runtime compatible con el formato MLX descrito.
- **Licencia**: Apache-2.0, con el decoder TAEHV bajo licencia MIT; los avisos figuran en `LICENSE` y `licenses/taehv.txt`. No hay restricciones adicionales para uso comercial indicadas en la informacion disponible, pero deben respetarse las condiciones de ambas licencias.
- **Caveat de produccion**: el modelo no ha sido validado en benchmarks publicos en esta version MLX; su uso en produccion deberia acompanarse de validacion sobre el dominio concreto.

## Enlaces
- [Hugging Face: algoprog/FlashVSR-Plus-Turbo-MLX](https://huggingface.co/algoprog/FlashVSR-Plus-Turbo-MLX)
- [Modelo base: ruchangyao/FlashVSR_plus](https://huggingface.co/ruchangyao/FlashVSR_plus)
- [Repositorio FlashVSR_Plus](https://github.com/OpenImagingLab/FlashVSR_Plus)
- [Paper: arXiv:2610.17552 (FlashVSR+)](https://arxiv.org/abs/2610.17552)
- [Reproductor Beryl](https://github.com/algoprog/beryl)
- [Runtime beryl-redraw](https://github.com/algoprog/beryl/tree/main/engine/src/redraw)
- [TAEHV](https://github.com/madebyollin/taehv)
- [Wan2.1-T2V-1.3B](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B)
- [MLX](https://github.com/ml-explore/mlx)
