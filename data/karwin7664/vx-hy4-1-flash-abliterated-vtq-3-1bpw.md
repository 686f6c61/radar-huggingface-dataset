# karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-3.1bpw

## Resumen

VX-Hy4.1-flash-Abliterated-VTQ-3.1bpw es una conversion cuantizada en formato GGUF v3 del modelo multimodal Hy4.1-flash en su variante abliterada (sin rechazos), publicada por el usuario karwin7664. El modelo base es `mazinb/Hy4.1-flash-Abliterated`, derivado a su vez del `tencent/Hy4.1-flash` original, y ha sido procesado con el cuantizador VTQ 1.0 en modo sin calibracion a 3,1 bits por peso (bpw).

La relevancia de esta publicacion radica en que reduce un modelo MoE multimodal de aproximadamente 155.000 millones de parametros a un conjunto de pesos de 66,4 GB repartidos en cuatro shards GGUF, pensado para ejecutarse con los motores CUDAXceed y VoltaXceed en GPUs NVIDIA desde Volta (sm_70) hasta Blackwell (sm_121a). La pipeline declarada es `image-text-to-text`, por lo que el modelo procesa imagenes y texto de entrada y genera texto, con soporte para ingles, coreano, chino y japones.

Al tratarse de una cuantizacion derivada de un modelo abliterado, su interes principal es la evaluacion de inferencia local de un MoE multimodal grande con requisitos de VRAM reducidos respecto al modelo original en BF16, asi como el estudio del impacto de la cuantizacion a 3,1 bpw sobre calidad y comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con backbone MLA/dense (segun descripcion del autor: `Q8_0` MLA/dense backbone; arquitectura exacta no disponible) |
| Parametros totales | 155.577.737.805 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 a 3,1 bpw; backbone MLA/dense en Q8_0; embeddings y cabeza en BF16 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | tencent-hy-license (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF v3 en 4 shards (66,40 GB / 61,84 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de `mazinb/Hy4.1-flash-Abliterated`, que a su vez deriva de `tencent/Hy4.1-flash`. Los metadatos del Hub indican una arquitectura de tipo Mezcla de Expertos (MoE) con componente multimodal, coherente con la pipeline `image-text-to-text`. La conversion emplea el recetario `convert_hy41_abliterated_vtq.py --mode tiers --tiers 3.1bpw --source-repo mazinb/Hy4.1-flash-Abliterated`, que produce pesos GGUF v3 con cuantizacion vectorial/enrejado VTQ 1.0 sin calibracion, manteniendo el backbone MLA/dense en Q8_0 y los embeddings y la cabeza en BF16.

El autor indica que se han realizado comprobaciones de integridad independientes sobre la cabecera GGUF v3, la alineacion y las escalas de bloque finitas y no nulas de todos los ficheros, junto con sumas SHA-256 publicadas para cada shard. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La variante "Abliterated" implica que el modelo base ha sido modificado para eliminar mecanismos de rechazo, si bien no se detalla la metodologia empleada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento multimodal de entrada image-text-to-text (imagenes y texto).
- Capacidades de razonamiento y generacion de codigo propias del modelo base (no verificadas en esta ficha).
- Soporte multilingue en ingles, coreano, chino y japones.
- Comportamiento sin rechazos (abliterated), orientado a respuestas directas sin filtros de contenido.
- Compatibilidad con los motores CUDAXceed, VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed.
- Uso de cuantizacion VTQ 1.0 con verificacion SHA-256 por shard.

## Casos de uso

- Inferencia local de un MoE multimodal de gran tamano en GPUs Volta o Turing: gracias a la cuantizacion a 3,1 bpw y al reparto en cuatro shards, el modelo puede cargarse en entornos con 64-96 GB de VRAM combinada mediante los forks VoltaXceed y TuringXceed, escenario inviable con el modelo original en BF16.
- Evaluacion comparativa de cuantizacion: investigar el impacto de VTQ 1.0 a 3,1 bpw frente a otras cuantizaciones (Q4_K_M, Q5_K_M, Q8_0) sobre tareas de vision-lenguaje y generacion de texto multilingue.
- Procesamiento de documentos multilingues con imagenes: extraer texto o describir figuras en documentos en ingles, coreano, chino o japones combinando entrada de imagen y texto.
- Investigacion sobre modelos abliterados: analizar diferencias de comportamiento entre el modelo con rechazos y la variante abliterada en tareas de seguridad y alineamiento.
- Despliegue experimental en pipelines de investigacion que requieran endpoints compatibles (`endpoints_compatible` en los tags) con motores CUDAXceed.
- Prototipado de asistentes conversacionales multimodales en entornos con GPUs de datacenter antiguas (V100, A100) aprovechando los forks nativos de VoltaXceed y AmpereXceed.
- Validacion de integridad de pesos en produccion: el repositorio publica `SHA256SUMS.txt` y un `manifest.json` de conversion, utiles para pipelines de verificacion automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia discusiones y benchmarks en el repositorio CUDAXceed (`github.com/wjsghk7664/CUDAXceed/discussions`), pero no se incluyen cifras concretas en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 62 GiB solo para pesos (66,4 GB), mas overhead de KV cache, activaciones y buffers de ejecucion; se recomienda un minimo de 72-80 GB de VRAM total.
- GPUs recomendadas: H100 80GB, B200, RTX PRO 6000, A100 80GB.
- Multi-GPU: dado que los pesos se reparten en cuatro shards GGUF, es posible dividirlos entre varias GPUs (por ejemplo, 2x A100 40GB no es suficiente; 2x A100 80GB o 4x V100 32GB si el motor soporta sharding).
- GPUs de consumo: no cabe en una RTX 4090 (24 GB), RTX 3090 (24 GB) ni RTX 5090 (32 GB); requeriria offload parcial a CPU/RAM con penalizacion severa de latencia.
- Motores de despliegue recomendados: CUDAXceed (hub unificado), VoltaXceed (V100), AmpereXceed (A100/RTX 30), AdaXceed (RTX 40/L40S), BlackwellXceed (B200/RTX 50). No se menciona soporte para llama.cpp, vLLM, TGI ni Ollama en la informacion disponible, aunque el formato GGUF podria ser compatible con llama.cpp si soporta la arquitectura Hy4.1-flash (no verificado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Hy4.1-flash-Abliterated-VTQ-3.1bpw | 155,6 B totales (MoE) | no disponible | GGUF v3 (3,1 bpw) | tencent-hy-license | Hugging Face (0 descargas) |
| mazinb/Hy4.1-flash-Abliterated | no disponible (modelo base) | no disponible | safetensors (presumible) | tencent-hy-license | Hugging Face |
| tencent/Hy4.1-flash | no disponible | no disponible | no disponible | tencent-hy-license | Hugging Face |

No se dispone de informacion en la fuente proporcionada sobre modelos comparables de otros autores con las mismas caracteristicas, por lo que la comparativa se limita a la cadena de derivacion del propio modelo.

## Limitaciones y advertencias

- La cuantizacion a 3,1 bpw introduce perdida de calidad respecto al modelo original en BF16, especialmente en tareas de razonamiento y vision; el autor no publica evaluaciones comparativas.
- La variante "Abliterated" elimina los mecanismos de rechazo del modelo original, lo que implica riesgo de generar contenido inapropiado o potencialmente peligroso; no debe usarse en aplicaciones de produccion orientadas al publico sin filtros adicionales.
- Licencia `tencent-hy-license` (marcada como `other`): es necesario revisar el texto completo de la licencia para conocer las restricciones de uso comercial y las obligaciones de atribucion antes de cualquier despliegue.
- Riesgo de alucinacion no cuantificado en la informacion disponible, agravado por la cuantizacion agresiva.
- El modelo solo declara soporte para ingles, coreano, chino y japones; no hay garantia de calidad en castellano ni en otros idiomas.
- Longitud de contexto no disponible; no puede confirmarse que el modelo mantenga contexto largo tras la cuantizacion.
- Requisitos de hardware muy elevados (~62 GiB solo para pesos): no es ejecutable en GPUs de consumo individual.
- Repositorio con 0 descargas y 0 likes: modelo sin validacion comunitaria ni evaluacion independiente publicada.
- La ejecucion requiere los motores CUDAXceed/VoltaXceed y sus forks, un ecosistema poco extendido frente a vLLM o llama.cpp; la portabilidad no esta garantizada.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-3.1bpw
- Modelo base abliterado: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Modelo original tencent/Hy4.1-flash: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Repositorio AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Repositorio AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador interactivo de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks en CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X (Twitter) del proyecto: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
