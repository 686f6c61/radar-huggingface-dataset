# jeffpeng3/Swift-Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple

## Resumen

Swift-Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple es un paquete de pesos cuantizados alojado por jeffpeng3 en Hugging Face que injerta la variante "Swift" del modelo Qwen4-35B-A3B (publicada por ukisai) dentro del pack VeloQ2-4.50bpw-bf16ple de doth4580, pensado para servirse con veloGB10 sobre hardware DGX Spark (GB10). No es un modelo entrenado desde cero: se trata de un trasplante de tensores (weight transplant) entre dos checkpoints derivados del mismo modelo base cuantizado.

El resultado es un artefacto de 74,0 GB con licencia Apache 2.0 que conserva intactos los expertos MoE cuantizados en formato `.tffp5`, el núcleo denso en Gold BF16, la cabecera MTP, el PLE y la torre de visión; únicamente se sustituyen 130 tensores de atención (30 capas GatedDeltaNet y 10 capas QSA) por sus equivalentes de Swift. La motivación declarada es combinar la reducción de tokens de razonamiento de Swift con el empaquetado ya optimizado para GB10.

Su relevancia es acotada: interesa a quienes ya operan veloGB10 en DGX Spark y quieren la variante Swift sin reconstruir el pack. El propio autor advierte de que la verificación es solo a nivel de tensor (130/130 tensores parcheados con SHA-256 coincidente) y que no se ha validado de extremo a extremo en hardware GB10 en el momento de la subida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (capas GatedDeltaNet y QSA) de la familia Qwen4; etiqueta `qwen4_moe` |
| Parametros totales | 35B según el nombre del checkpoint (recuento no verificado; el autor indica explícitamente que no se infiera el tamaño de los pesos a partir del recuento) |
| Parametros activos | A3B (3B activos según la nomenclatura del checkpoint; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VeloQ2 a 4,50 bits por peso (bpw), esquema `asym_tfq5_chalice_v1`; expertos MoE en `.tffp5`, núcleo denso, PLE, cabecera MTP y torre de visión en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 74,0 GB; incluye manifiesto `swift_patch_manifest.json`) |

## Arquitectura y entrenamiento

El modelo base hereda la arquitectura híbrida de Qwen4-35B-A3B: 30 capas GatedDeltaNet (atención lineal/SSM híbrida) y 10 capas QSA (atención cuadrática estándar), con bloques de expertos MoE. Según la model card, Swift se diferencia de la versión stock en exactamente 130 tensores de atención: `in_proj_qkv`, `in_proj_z` y `out_proj` en las 30 capas GatedDeltaNet, y `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 10 capas QSA. Los expertos, el PLE, la cabecera MTP, los embeddings y la torre de visión son idénticos bit a bit.

El proceso de construcción consistió en parchear esos 130 tensores dentro de los shards BF16 que el pack VeloQ2-4.50bpw-bf16ple conserva sin cuantizar, aplicando el delta de `theideaisthere/Qwen4-35B-A3B-Swift-Delta` con suma en BF16 y un único redondeo nearest-even. El autor reporta aproximadamente un 99,98 % de exactitud bit a bit frente al BF16 completo de Swift tras el redondeo. El delta se extrajo de los pesos BF16 actualizados de Swift-Qwen4-35B-A3B del 11 de diciembre de 2026 (con MTP y visión, shards PLE separados y la corrección de MTP del 8 de diciembre). No hay información sobre volúmenes de entrenamiento, composición del dataset ni procesos de RLHF o DPO; el modelo reutiliza el conocimiento de sus predecesores.

## Capacidades

- Generación de texto y razonamiento en modo de esfuerzo `reasoning_effort="xhigh"`, para el que Swift está ajustado.
- Reducción del número de tokens de razonamiento (etiquetas think) respecto al Qwen4-35B-A3B stock, según declara el autor.
- Herencia de capacidades multimodales del pack original: la torre de visión se mantiene sin cambios.
- Cabecera MTP (multi-token prediction) presente para decodificación especulativa, opcionalmente con el drafter DWarp-v2.
- Compatibilidad con el ecosistema de servicio veloGB10, igual que el pack stock.
- No se documentan en la información disponible capacidades de tool calling, agentes, multilingüismo concreto ni cifras de rendimiento por tarea.

## Casos de uso

- Inferencia local en DGX Spark (GB10): desplegar el pack con veloGB10 para obtener un modelo MoE de 35B con núcleo denso en BF16 y expertos en 4,50 bpw, aprovechando la memoria unificada del chasis.
- Sustitución directa del pack VeloQ2 stock: quien ya sirve `doth4580/Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple` puede cambiar a este artefacto sin tocar la configuración de servicio, ya que comparten formato y disposición de shards.
- Razonamiento con presupuesto de tokens ajustado: el ajuste de Swift para `reasoning_effort="xhigh"` con menos tokens de pensamiento reduce coste y latencia en tareas de razonamiento largo.
- Decodificación especulativa en cliente, emparejando la cabecera MTP heredada con el drafter DWarp-v2 sobre el runtime veloGB10.
- Escenarios multimodales heredados: la torre de visión intacta permite reutilizar flujos de imagen-describe si el runtime veloGB10 los expone.
- Investigación en cuantización y trasplante de pesos: el manifiesto `swift_patch_manifest.json` con hashes por tensor permite validar metodologías de parcheo de checkpoints cuantizados.
- Prototipado offline en entornos con un único GB10: 74,0 GB de repo en disco y 4,50 bpw reducen el requisito de memoria frente a un BF16 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta verificación a nivel de tensor (130/130 tensores parcheados, SHA-256 coincidente con el manifiesto delta de Swift-VeloQ1, ~99,98 % bit-exacto tras redondeo) y no ofrece cifras de MMLU, HumanEval, GSM8K ni latencia.

## Requisitos de hardware

- Hardware objetivo declarado: DGX Spark con GB10, mediante el runtime veloGB10. No se publican requisitos para otras GPU.
- VRAM estimada: no disponible de forma fiable. El repo ocupa 74,0 GB; el recuento de parámetros figura como no verificado y el autor pide no inferir el tamaño de los pesos a partir de él, por lo que la estimación de memoria de inferencia no debe calcularse por regla de tres.
- GPU recomendadas: no disponible; solo se cita GB10 de DGX Spark.
- Cabe en GPU de consumo: no disponible; no hay confirmación del autor.
- Opciones de despliegue: veloGB10 (con soporte opcional del drafter DWarp-v2). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jeffpeng3/Swift-Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple (este) | 35B (no verificado) | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Swift injertado en pack VeloQ2; verificación solo a nivel de tensor |
| doth4580/Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple | 35B (no verificado) | no disponible | no disponible en la información | Hugging Face | Pack stock; este modelo conserva sus expertos `.tffp5`, PLE, MTP y visión sin cambios |
| ukisai/Swift-Qwen4-35B-A3B | 35B (no verificado) | no disponible | no disponible en la información | Hugging Face | Variante Swift en BF16; origen de los 130 tensores de atención |
| theideaisthere/Qwen4-35B-A3B-Swift-Delta | no disponible (delta de 130 tensores) | no disponible | no disponible en la información | Hugging Face | Delta BF16 usado para parchear; no es un modelo desplegable por sí mismo |

No se dispone de datos de rendimiento para estas alternativas, por lo que la comparativa se limita a origen, formato y licencia.

## Limitaciones y advertencias

- Validación incompleta: el autor declara que el trasplante está verificado tensor a tensor pero no validado de extremo a extremo en hardware GB10 en el momento de la subida.
- Sin benchmarks: no hay evidencias publicadas de que el pack parcheado reproduzca el rendimiento de Swift o del stock en inferencia real.
- Recuento de parámetros sin verificar: el autor advierte de que no se infiera el tamaño de los pesos ni la memoria necesaria a partir del número de parámetros del checkpoint.
- Contexto, cuantizaciones alternativas e idiomas soportados no documentados; no se recomienda asumir la ventana de contexto de Qwen4 stock sin comprobarla.
- Ecosistema restringido: la model card solo referencia veloGB10, esquema de cuantización `asym_tfq5_chalice_v1` y un runtime concreto; la compatibilidad con herramientas estándar no está indicada.
- Licencia Apache 2.0 declarada en el paquete, pero no se especifica si impone condiciones adicionales a los pesos derivados de Qwen4 ni a las cuantizaciones subyacentes; conviene revisar las licencias de los modelos base.
- Riesgo de alucinación, sesgos y comportamiento en idiomas distintos del original: no hay información específica para este artefacto.
- Tracción nula: 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de uso en producción.
- La reducción de tokens think es una afirmación del autor sin mediciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeffpeng3/Swift-Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Pack VeloQ2 base: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple
- Delta de Swift: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Swift-Delta
- Runtime veloGB10: https://github.com/sf-stav/veloGB10
