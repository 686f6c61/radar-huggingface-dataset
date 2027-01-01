# karwin7664/VX-NemoChonk-Flash-422B-Uncensored-VTQ-mixed-160g

## Resumen
VX-NemoChonk-Flash-422B-Uncensored-VTQ-mixed-160g es una cuantización GGUF v3 en formato VTQ 1.0 (perfil `mixed-160g`) del modelo MoE multimodal NemoChonk-Flash-422B-A24B-Preview, publicada por karwin7664. El punto de partida es la variante sin censura de Xylolabs, derivada a su vez del modelo base de Mistral AI. El resultado son 11 archivos GGUF que suman 165,63 GB (154,26 GiB) en el repositorio, orientados a ejecución nativa en GPUs Volta (`sm_70`) y Turing (`sm_75`) mediante el ecosistema CUDAXceed / VoltaXceed.

El modelo cubre la modalidad image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto. El nombre indica una arquitectura MoE con 422B parámetros totales y 24B activos, aunque el recuento de parámetros del Hub está marcado como no verificado y no se debe inferir el tamaño en VRAM a partir de él. La cuantización aplica poda de neuronas muertas por experto (`ragged-dead-prune`) y empaquetado `pad128`, lo que reduce el peso sin recalibración.

Es relevante porque combina tres cosas poco habituales: un MoE multimodal de gran escala, una licencia de pesos abiertos del ecosistema Mistral 5 y un toolchain de cuantización (VTQ) pensado para GPUs de generaciones antiguas que no tienen soporte nativo en las pilas de inferencia convencionales. Para equipos con V100, T4 o RTX 2080 Ti, esto abre la puerta a ejecutar modelos de este tamaño sin depender de Hopper o Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text); el nombre indica familia NemoChonk/Mistral 5 con componente vision Pixtral; el detalle de capas y número de expertos no está disponible |
| Parametros totales | 422B (según el nombre del modelo; recuento del Hub **no verificado**) |
| Parametros activos | 24B (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0, perfil `mixed-160g` (GGUF v3, cuantización vectorial/lattice sin calibración); sidecar de visión en BF16 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`, texto en `LICENSE.md`) |
| Formato de pesos | GGUF v3 (11 archivos, 165,63 GB / 154,26 GiB) más `SHA256SUMS.txt` |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con capacidad multimodal, tal y como indican los tags `moe`, `pixtral` y `ragged-moe`. La conversión publicada no reentrena el modelo: aplica una poda de neuronas muertas por experto con alineación `pad128` y cuantización VTQ 1.0 en modo `mixed-160g`, con un objetivo de 136 GiB de VRAM. La receta exacta documentada es `convert_mistral5_flash_vtq.py --tiers mixed-160g --target-vram-gib 136 --ragged-dead-prune --stream-layers --no-auto-rebalance`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si el modelo base usó RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa o atención lineal. Lo único verificable es la integridad del GGUF: cabeceras v3, alineación, escalas de bloque finitas y no nulas, y `layout check: OK (every tensor fits its slot, shard sizes add up)`.

## Capacidades
- Generación de texto y razonamiento en cuatro idiomas (inglés, coreano, chino y japonés).
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`), con componente de visión Pixtral y sidecar BF16 separado.
- Variante sin censura (`uncensored`): el autor elimina las restricciones de contenido del modelo base, lo que amplía el rango de respuestas pero reduce las salvaguardas.
- Ejecución de MoE disperso con enrutado por experto sobre GPUs Volta y Turing mediante kernels nativos de CUDAXceed / VoltaXceed.
- No hay información sobre soporte de tool calling, function calling, agentes o modos de razonamiento explícito (`thinking`).

## Casos de uso
- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto y responder en inglés, coreano, chino o japonés. Es adecuado por su modalidad image-text-to-text, aunque la longitud de contexto no está documentada y habría que validarla antes de llevarlo a producción.
- Análisis de documentos escaneados: extracción de información de facturas o formularios en imagen y generación de resúmenes estructurados. El sidecar de visión en BF16 mantiene la calidad del encoder visual mientras el cuerpo MoE va cuantizado.
- Generación de contenido sin filtros editoriales: útil para investigación sobre comportamiento de modelos sin censura, evaluación de sesgos o generación creativa en dominios donde las restricciones del modelo base resultan limitantes.
- Evaluación de cuantización: el repositorio publica hashes SHA-256 por archivo y comprobaciones de integridad, lo que lo convierte en un caso de estudio para medir el impacto de VTQ 1.0 en un MoE de 422B.
- Despliegue en infraestructura legacy: organizaciones con V100 o T4 que no pueden optar a Hopper o Blackwell pueden ejecutar este modelo con VoltaXceed o TuringXceed, siempre que dispongan de al menos 136 GiB de VRAM agregada según el objetivo de la receta.
- Investigación multilingüe en asiático oriental: el soporte de coreano, chino y japonés permite probar transferencia entre idiomas en un modelo entrenado principalmente en inglés.
- Prototipado de asistentes con visión en entornos aislados: al ser archivos GGUF locales, se puede desplegar sin conexión a APIs externas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: la receta apunta a un objetivo de 136 GiB para el perfil `mixed-160g`, que es la referencia más fiable. El repositorio ocupa 165,63 GB en disco.
- GPU recomendadas: el modelo está construido específicamente para Volta (`sm_70`, como V100 y Titan V) y Turing (`sm_75`, como Quadro RTX 6000/8000, RTX 2080 Ti y T4). Los forks de CUDAXceed cubren también Ampere (`sm_80/86`), Ada (`sm_89`), Hopper (`sm_90a`) y Blackwell (`sm_100a/103a/120a/121a`).
- No cabe en una GPU de consumo individual: 136 GiB de objetivo supera la VRAM de cualquier RTX 4090 (24 GB) o RTX 5090 (32 GB). Requiere configuración multi-GPU o nodos con múltiples V100/T4.
- Opciones de despliegue: el motor principal es CUDAXceed (hub unificado) y sus forks por arquitectura; el cuantizador es VTQ. No hay mención a vLLM, llama.cpp, Ollama ni TGI en la model card, por lo que su compatibilidad con esas pilas no está confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| VX-NemoChonk-Flash-422B-Uncensored-VTQ-mixed-160g | 422B totales / 24B activos (no verificado) | no disponible | image-text-to-text | mistral-5-ecosystem-open-weight-license | Cuantización VTQ 1.0 para Volta/Turing, 165,63 GB |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | image-text-to-text | licencia Mistral (no detallada aquí) | Modelo base oficial |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422B / 24B | no disponible | image-text-to-text | no disponible | Variante sin censura de la que deriva esta conversión |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- El recuento de parámetros del Hub está marcado como no verificado; no se debe dimensionar infraestructura a partir de él sin medir los tensores reales.
- La variante `uncensored` elimina salvaguardas de contenido: no es adecuada para aplicaciones orientadas al público sin una capa de moderación propia.
- El modelo solo cubre en, ko, zh y ja; no hay soporte declarado de castellano.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other": hay que leer `LICENSE.md` antes de cualquier uso comercial, ya que puede imponer restricciones de atribución o de despliegue.
- La longitud de contexto no está documentada, lo que impide planificar aplicaciones de contexto largo.
- La compatibilidad con pilas de inferencia estándar (vLLM, llama.cpp, Ollama, TGI) no está confirmada; el modelo depende del ecosistema CUDAXceed, mantenido por el mismo autor.
- El objetivo de 136 GiB de VRAM implica costes de hardware elevados y una latencia no medida.
- Riesgo de alucinación inherente a los modelos generativos: no hay evaluación publicada que lo cuantifique.
- La poda de neuronas muertas y la cuantización VTQ sin calibración pueden degradar calidad respecto al modelo base; no se publican comparativas de perplexity ni de benchmarks.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Flash-422B-Uncensored-VTQ-mixed-160g
- Modelo base (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelo base sin censura (Xylolabs): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork Volta): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed (fork Turing): https://github.com/wjsghk7664/TuringXceed
- AmpereXceed (fork Ampere): https://github.com/wjsghk7664/AmpereXceed
- AdaXceed (fork Ada): https://github.com/wjsghk7664/AdaXceed
- HopperXceed (fork Hopper): https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed (fork Blackwell): https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Cuenta X del proyecto: https://x.com/CudaXceed
