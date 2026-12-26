# karwin7664/AX-NemoChonk-Flash-422B-Uncensored-Pruned-FITQ

## Resumen

AX-NemoChonk-Flash-422B-Uncensored-Pruned-FITQ es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, extensión `.fitq`) del modelo base Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, a su vez una variante sin censura del Mistral NemoChonk-Flash-422B-A24B-Preview. Lo publica el usuario karwin7664 en Hugging Face y se distribuye como pesos empaquetados de 172,15 GB (160,32 GiB), lo que supone una reducción considerable frente a los 422.000 millones de parámetros totales del modelo original.

Se trata de un modelo de arquitectura MoE (Mezcla de Expertos) con 422.000 millones de parámetros totales y 24.000 millones activos por token, podado y cuantizado a una tasa objetivo media de 3,35 bits por peso (bpw) en el tronco. El objetivo de la conversión es obtener un checkpoint hardware-portable que se ejecute sin reconversión específica en GPUs NVIDIA desde Volta (sm_70) hasta Blackwell (sm_120) y en Apple Metal, mediante el ecosistema CUDAXceed y sus bifurcaciones por arquitectura.

Es relevante ahora porque propone una vía práctica para servir un MoE de escala de cientos de miles de millones de parámetros en un único formato determinista de 172 GB, con verificación SHA-256 end-to-end y sin necesidad de adaptar los pesos a cada generación de GPU. El modelo está orientado a generación de texto en inglés, coreano, chino y japonés, y se publica bajo la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos), tipo transformer, según los tags del repositorio |
| Parametros totales | 422.000 millones (422B) |
| Parametros activos | 24.000 millones (24B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization, mixed-precision) a 3,35 bpw objetivo en el tronco; encoder de visión omitido |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | FITQ 1.0 (`model.fitq`), 172.145.477.126 bytes; 56.873 tensores; 4 claves; datos en offset 21.460.544 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 422B parámetros totales y 24B activos, heredada de la familia Mistral NemoChonk Flash. La variante publicada es una versión sin censura (Uncensored) del checkpoint base de Xylolabs, es decir, se ha eliminado o reducido el filtrado de contenido del modelo original. Sobre esa variante se ha aplicado poda (pruning) y un proceso de cuantización FITQ 1.0 con alineación a 128.

La receta exacta de conversión publicada es: `prune_flash_422b_for_fitq.py --align 128 && fitq quantize --bpw 3.35 --prefer-speed --cards 2 --vision omit --mtp omit --quality fast --effort keep256`. Destaca que se ha omitido el encoder de visión (`--vision omit`) y la cabeza de predicción multi-token (`--mtp omit`), por lo que el checkpoint resultante no incluye capacidades de visión ni decodificación especulativa MTP. La cuantización se realizó con `fitq v1.0.2` en modo de calidad rápida y con un objetivo de 3,35 bpw, lo que explica el tamaño de 172 GB para un modelo de 422B parámetros. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni ajuste con RLHF o DPO.

## Capacidades

- Generación de texto en inglés, coreano, chino y japonés.
- Modelo de mezcla de expertos con 24B parámetros activos por token, lo que reduce el coste computacional por token frente a un denso de 422B.
- Variante sin censura: el filtrado de contenido del checkpoint original se ha eliminado o reducido, permitiendo generar contenido que el modelo base rechazaría.
- Cuantización trellis determinista y portable entre arquitecturas CUDA (sm_70 a sm_120) y Apple Metal mediante CUDAXceed.
- No incluye encoder de visión (`--vision omit`): sin capacidad de procesamiento de imágenes.
- No incluye cabeza MTP (`--mtp omit`): sin decodificación especulativa nativa en el checkpoint.
- No se documentan capacidades de tool calling, function calling, uso de agentes ni modo de razonamiento extendido en la información disponible.
- Etiquetas think: la model card no las menciona para este modelo.

## Casos de uso

- Servicio de chat de producción en varios idiomas (inglés, coreano, chino y japonés) en GPU NVIDIA desde Volta until Blackwell sin reconversión de pesos, gracias a la portabilidad del formato FITQ 1.0 entre sm_70 y sm_120.
- Generación de contenido creativo sin filtros editoriales: la variante Uncensored permite producir narrativa, guiones o material de ficción que los modelos censurados rechazan, útil para herramientas de escritura con control editorial propio.
- Evaluación de investigación sobre cuantización trellis a baja precisión (3,35 bpw): el checkpoint es un caso práctico para medir la degradación de calidad de un MoE de 422B frente al modelo original.
- Inferencia de alto rendimiento con 24B parámetros activos: el coste por token es el de un denso de 24B, lo que resulta adecuado para servicios con alta concurrencia que necesitan calidad de un modelo de 422B en un formato manejable.
- Pruebas de infraestructura GPU con CUDAXceed, AmpereXceed, VoltaXceed, TuringXceed, AdaXceed o BlackwellXceed: el modelo sirve como benchmark de rendimiento por arquitectura y como validación de los forks por familia de GPU.
- Aplicaciones multilingües en asiático-oriental: el soporte de coreano, chino y japonés lo hace adecuado para chatbot y traducción/parafraseo en esos mercados, siempre que se asuma el riesgo de contenido no filtrado.
- Reproducibilidad en investigación: la verificación SHA-256 y las sumas de comprobación publicadas permiten validar la integridad de los pesos en entornos experimentales con un formato determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 172,15 GB en disco (160,32 GiB); en un MoE con 24B activos la VRAM mínima debe alojar como poco los pesos activos más el estado de la capa de atención, pero para inferencia completa de todos los expertos disponibles se necesita aproximadamente la capacidad del fichero (unos 160 GiB de VRAM o más).
- GPU recomendadas: NVIDIA A100 80GB, H100 80GB o configuraciones multi-GPU, dado que el modelo supera la VRAM de una sola tarjeta de gama alta; también AMD/Apple no aplica en este caso, aunque Metal está soportado vía CUDAXceed con RAM unificada suficiente.
- Cabe en consumer GPU: no cabe en una GPU de consumo tipo RTX 4090 (24 GB) sin offloading a memoria del sistema, ya que el checkpoint de 160 GiB excede enormemente esa capacidad. Con múltiples RTX 4090 o RTX 5090 y offloading parcial sí podría ejecutarse, aunque con penalización de latencia.
- Opciones de despliegue: CUDAXceed (hub principal) y los forks VoltaXceed, AmpereXceed, TuringXceed, AdaXceed y BlackwellXceed para ejecución nativa en CUDA; el formato FITQ no es compatible con vLLM, llama.cpp, Ollama ni TGI en la información disponible. El cuantizador/verificador es fitq-Volta (`fitq v1.0.2`).
- Latencia y throughput estimados: no disponibles; la model card no publica medidas de latencia ni tokens por segundo.
- Requisitos de memoria en inferencia: al tener 24B parámetros activos, el pico de cómputo se parece al de un modelo denso de 24B, pero la memoria debe contener los expertos relevantes para cada batch; se recomienda planificación de memoria GPU en función del tamaño completo del checkpoint y del esquema de offloading.

## Comparativa con modelos similares

| Modelo | Parámetros activos | Contexto | Licencia | Formato/disponibilidad | Estado |
|---|---|---|---|---|---|
| AX-NemoChonk-Flash-422B-Uncensored-Pruned-FITQ | 24B (422B totales, MoE) | no disponible | mistral-5-ecosystem-open-weight-license | FITQ 1.0, 172 GB | Publicado |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 24B (422B totales, MoE) | no disponible | no disponible | no especificado (base del presente) | Publicado |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 24B (422B totales, MoE) | no disponible | no disponible | no especificado | Publicado (base no censurada) |

No hay más datos de modelos comparables de la misma categoría en la información proporcionada; no disponibles.

## Limitaciones y advertencias

- El modelo es una variante Uncensored: puede generar contenido sensible, ofensivo o inapropiado que el checkpoint original rechazaría; se recomienda filtrado externo en producción.
- Riesgo de alucinación: no hay datos publicados de evaluación, por lo que no se conoce su comportamiento en tarea de razonamiento y factualidad; en general, los modelos cuantizados a 3,35 bpw sufren degradación de calidad frente a los de precisión completa.
- Cuantización agresiva (3,35 bpw, `--quality fast`, poda): la calidad puede ser inferior a la del modelo base no cuantizado, y el checkpoint no incluye encoder de visión ni cabeza MTP, lo que limita tareas multimodales y decodificación especulativa.
- La ausencia de datos de benchmarks y de longitud de contexto publicados impide garantizar prestaciones concretas; cualquier uso en producción debe validarse con evaluación propia.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` con etiqueta `other`; hay que revisar `LICENSE.md` antes de uso comercial, especialmente por las condiciones de la familia Mistral 5.
- El formato FITQ no es estándar y requiere el ecosistema CUDAXceed o sus forks; no se puede servir con vLLM, llama.cpp, Ollama ni TGI en la información disponible, lo que limita la portabilidad a infraestructura externa.
- Soporta solo inglés, coreano, chino y japonés; el castellano no está listado entre los idiomas del modelo, por lo que su calidad en español no está garantizada.
- Al no incluir objetivo de contexto publicado, las conversaciones largas y el uso de ventanas extensas deben considerarse no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/AX-NemoChonk-Flash-422B-Uncensored-Pruned-FITQ
- Modelo base (Xylolabs, Uncensored): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- fitq-Volta (cuantizador/verificador FITQ): https://github.com/wjsghk7664/fitq-Volta
- Simulador y configuración interactiva de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) de CudaXceed: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
