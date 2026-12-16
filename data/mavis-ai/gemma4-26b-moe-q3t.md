# mavis-ai/Gemma4-26B-MoE-Q3T

## Resumen

Gemma4-26B-MoE-Q3T es una derivacion cuantizada del modelo multimodal Gemma 4 26B A4B de Google DeepMind, publicada por mavis-ai para su uso dentro de R.E.V.I.S., un sistema operativo cognitivo local orientado a IA multiagente en Mac con Apple silicon. El modelo mantiene la arquitectura MoE original (30 capas, tamano oculto 2816, 128 expertos enrutados con 8 activos, contexto de 262 144 tokens) y acepta texto, imagenes y video como entrada.

La particularidad de esta build es el formato Q3T: los expertos enrutados se almacenan como tensores con codificacion trellis de 3 bits (K3) y el resto de proyecciones lineales en 6 bits afines con grupo 64 (N6), todo sin datos de calibracion. El paquete pesa 12,53 GB e incluye dos borradores de decodificacion especulativa (MTP y DFlash) en 8 bits.

Su relevancia es doble: por un lado, demuestra un enfoque de cuantizacion data-free para modelos MoE grandes; por otro, su formato propietario de expertos (`.trellis`, `.suh`, `.svh`) lo ata a los kernels de Q.E.L.V.A.R.I., el motor de inferencia de R.E.V.I.S., lo que limita seriamente su portabilidad fuera de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), 30 capas, hidden size 2816, 128 expertos enrutados con 8 activos |
| Parametros totales | 26B (segun nombre del modelo base); recuento no verificado |
| Parametros activos | 4B (segun nombre del modelo base); recuento no verificado |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | Q3T: expertos enrutados K3 (trellis, 3 bits/peso, codebook MCG, rotacion Hadamard de 128 puntos); proyecciones densas, MLP denso y embeddings (LM head atado) en 6 bits afines g64; routers, normas y torre de vision en BF16; KV cache en 8 bits en tiempo de ejecucion |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a licencia Gemma 4 de Google) |
| Formato de pesos | safetensors (1 fichero core + 6 ficheros de expertos con formato trellis propietario); borradores MTP y DFlash en 8 bits afines g64 |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B A4B, un transformer multimodal con mezcla de expertos: 30 capas, dimension oculta de 2816, 128 expertos enrutados de los que se activan 8 por token. La torre de vision y su proyeccion multimodal se conservan en BF16, igual que los routers (`router.proj`, `router.scale`, `router.per_expert_scale`), las normas y los escalares de capa. Los expertos tienen ancho 704, que no es multiplo de 128, y se almacenan con relleno hasta 768.

La cuantizacion Q3T es una receta fija y data-free: no se ha aplicado calibracion, redondeo tipo Hessian, importance matrix ni QAT. Los expertos se codifican como bloques trellis de 16x16 con codebook MCG, rotacion Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`), minimizando el error cuadratico medio sobre pesos rotados. El resto de lineales se cuantiza con `mx.quantize` (redondeo al mas cercano) desde el checkpoint BF16. El paquete incluye dos borradores de decodificacion especulativa: un drafter MTP (Q8, con ProposalHead) y un drafter de bloques DFlash (Q8) de Z-Lab, que suman 1,11 GB.

## Capacidades

- Generacion de texto conversacional multimodal: texto, imagenes y video como entrada.
- Razonamiento y generacion de codigo y matematicas (capacidades heredadas del modelo base Gemma 4 26B A4B).
- Contexto largo de 262 144 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa integrada mediante los borradores MTP y DFlash incluidos en el paquete.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible; depende de lo que exponga el modelo base y de R.E.V.I.S.
- Capacidades multilingues: no disponible (los idiomas no se listan).
- Modo thinking, audio u otras modalidades adicionales: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo esta pensado para R.E.V.I.S., un sistema operativo cognitivo multiagente 100% local en Apple silicon; su contexto de 262 144 tokens permite mantener sesiones largas sin truncar historial.
- Analisis de documentos e imagenes en local: la entrada image-text-to-text permite procesar capturas, PDFs renderizados o figuras junto con texto, sin enviar datos a la nube.
- Orquestacion multiagente: R.E.V.I.S. lo usa como modelo principal dentro de flujos de agentes; la decodificacion especulativa con MTP y DFlash reduce la latencia en generaciones largas.
- Prototipado de investigacion sobre cuantizacion MoE: el paquete documenta manifiestos (`q4t_manifest.json`, `q4t-split-lineage.json`) y lineage de conversion, util para estudiar recetas data-free tipo trellis en modelos de 26B.
- Evaluacion de decodificacion especulativa: los borradores MTP y DFlash incluidos permiten medir ganancias de throughput frente a decodificacion autoregresiva estandar en el motor Q.E.L.V.A.R.I.
- Despliegue en entornos con memoria unificada limitada: con 12,53 GB de pesos, cabe en Mac con 32 GB o mas de memoria unificada, algo inviable para el modelo en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de benchmarks, pero el contenido proporcionado se corta antes de mostrar cifras.

## Requisitos de hardware

- VRAM/memoria estimada: 12,53 GB de pesos (11,7 GiB) mas KV cache en 8 bits en tiempo de ejecucion; el consumo total dependera de la longitud de contexto y del motor.
- GPU recomendadas: Apple silicon (requisito practico, dado que el motor Q.E.L.V.A.R.I. y los kernels trellis estan orientados a Mac). No hay soporte documentado para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no aplica en el estado actual; no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o posterior, con su motor Q.E.L.V.A.R.I. para los kernels de decodificacion trellis.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-26B-MoE-Q3T | 26B totales / 4B activos (segun nombre) | 262 144 | safetensors con expertos trellis propietarios | apache-2.0 | Solo en R.E.V.I.S. >= v1.3.4 |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (segun nombre) | 262 144 | safetensors BF16 | licencia Gemma 4 | Ecosistema estandar (transformers, etc.) |
| mavis-ai/Gemma4-26B-MoE-Q4T (mencionado en la card) | mismos que el base | 262 144 | K4 + N6 | apache-2.0 | Solo en R.E.V.I.S. |
| mavis-ai/Gemma4-26B-MoE-Q5T (mencionado en la card) | mismos que el base | 262 144 | K5 + N8 | apache-2.0 | Solo en R.E.V.I.S. |

## Limitaciones y advertencias

- Compatibilidad muy restringida: los expertos usan tensores trellis (`.trellis`, `.suh`, `.svh`) que requieren los kernels de Q.E.L.V.A.R.I.; el modelo no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- Cuantizacion agresiva a 3 bits en expertos: la receta es data-free, sin calibracion ni QAT, por lo que puede haber degradacion de calidad frente al checkpoint BF16; no hay benchmarks publicados que la cuantifiquen.
- El recuento de parametros no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir del nombre del modelo.
- `q4t_manifest.json` registra `runtime_forward_verified: false`: la conversion verifico los pesos efectivos, no una pasada forward completa en Q.E.L.V.A.R.I.
- El tokenizador fue modificado respecto al publicado por Google (se anadieron 70 piezas de etiquetas HTML como tokens adicionales `special: false`); puede afectar a la reproducibilidad exacta respecto al modelo base.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue concreta.
- Licencia: el paquete se redistribuye como apache-2.0, pero enlaza a la licencia Gemma 4 de Google; conviene revisar los terminos de uso del modelo base antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion proporcionada; aplican los riesgos generales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Gemma4-26B-MoE-Q3T
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Perfil en X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado (arXiv): https://arxiv.org/abs/2602.06036
- Paper referenciado (arXiv): https://arxiv.org/abs/2607.02770
