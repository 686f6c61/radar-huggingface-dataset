# Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.45bpw-SM120

## Resumen

Qwen3.8-Flash-Next-WV-v6.3-2.45bpw-SM120 es una cuantizacion extrema del modelo Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario independiente Grawnch bajo el formato propietario "Weave" (WV-v6.3). Se trata de un modelo MoE de 180.000 millones de parametros totales con 48 capas hibridas GDN/QSA, 512 expertos enrutados mas uno compartido y un esquema de atencion multi-cabecera en 4 flujos (mHC). La cuantizacion reduce los pesos en GPU a 42,97 GB con una tasa media de 2,45 bits por peso, manteniendo el modelo completo en 71,77 GB incluyendo el componente N-Gram PLE en Q4_0 y un drafter especulativo DFlash2 embebido.

El modelo base resuelve generacion de texto y conversacion de proposito general con contexto largo, y esta cuantizacion busca hacerlo desplegable en GPUs Blackwell de gama profesional (RTX PRO 6000 de 96 GB) e incluso en consumer de gama alta (RTX 5090 de 32 GB mediante DMA hibrida). La relevancia actual reside en que demuestra que un MoE de 180B puede comprimirse a 2,45 bpw con una perdida de perplejidad de solo +0,0710 respecto al BF16 puro, un resultado que historicamente requeria 4 bits o mas.

La publicacion incluye metricas verificadas de calidad (KLD, acuerdo top-1, perplejidad) y de rendimiento (throughput con y sin decodificacion especulativa) sobre hardware sm_120a, lo que la convierte en una referencia util para quien evalue tecnicas de cuantizacion agresiva en modelos MoE grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas GDN/QSA, 4-stream mHC |
| Parametros totales | 180.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion (el runtime se probo con max-seq 8192 y needle recall a 16,7K) |
| Tipos de cuantizacion | WV-v6.3 2,45 bpw (VQ-4096 4D en expertos calientes, VQ8 4-Coset en expertos frios, SVD Top-24, lm_head BF16 PQ-1); PLE en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado, requiere runtime wv_runtime) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 48 capas que alternan mecanismos GDN (probablemente una variante de atencion lineal o de estado) y QSA (atencion cuadratica estandar), con 512 expertos enrutados mas uno compartido y un esquema de atencion multi-cabecera en 4 flujos denominado mHC. Esta cuantizacion se construye end-to-end desde pesos BF16 puros aplicando una combinacion de vector quantization de 4096 entradas en 4 dimensiones para los expertos mas activos, VQ8 de 4 cosets para los expertos frios, un preludio L00..L07 que mantiene al menos 3,00 bpw, descomposicion SVD de rango 24 y un lm_head en BF16 puro con cuantizacion PQ-1.

Sobre esa base se aplica una fase de co-destilacion global E2E en etapa 3 contra el profesor BF16 puro, con 524.000 tokens y una epoca, sin coste adicional de overhead en el artefacto final. El paquete incluye tambien un drafter especulativo DFlash2 autocontenido y un componente N-Gram PLE de 28,80 GB en Q4_0, lo que explica la diferencia entre los 42,97 GB de pesos en GPU y los 71,77 GB totales del repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.8-Flash-Next.
- Razonamiento y matematicas: el benchmark SelfGen_MathCode reporta un acuerdo top-1 del 92,62% frente al BF16, lo que indica preservacion alta en dominios de matematicas y codigo.
- Generacion de codigo y JSON: el throughput especulativo medido incluye categorias Code y JSON, lo que confirma soporte practico para estos formatos.
- Contexto largo: needle recall 3/3 a 16,7K tokens en las pruebas del autor.
- Decodificacion especulativa integrada mediante DFlash2, que acelera la inferencia sin drafter externo.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada (el pipeline declarado es text-generation).

## Casos de uso

- Despliegue de un MoE de 180B en una unica GPU profesional: con 42,97 GB de pesos en GPU, el modelo cabe en una RTX PRO 6000 de 96 GB dejando margen para KV cache y contexto largo, lo que permite servir un modelo de esta escala sin infraestructura multi-GPU.
- Inferencia interactiva de baja latencia: con decodificacion especulativa DFlash2 se alcanzan 311,50 tok/s medios en B=1, adecuado para asistentes conversacionales en tiempo real donde el tiempo hasta el primer token y la velocidad de generacion son criticos.
- Servicio por lotes de alto rendimiento: el bucle especulativo en C++ con B=16 alcanza 1.003,19 tok/s agregados, apropiado para pipelines de generacion masiva (resumen, extraccion, clasificacion) donde el coste por token es la metrica principal.
- Razonamiento matematico y generacion de codigo en produccion: el acuerdo top-1 del 92,62% en SelfGen_MathCode y el throughput medido en categorias Code y JSON indican que la cuantizacion preserva calidad suficiente para tareas de programacion y salida estructurada.
- Procesamiento de documentos largos: el needle recall 3/3 a 16,7K tokens y el prefill de 5.826-7.209 tok/s en el rango 2K-32K permiten usar el modelo para analisis de contratos, informes o bases de codigo con contexto extendido.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparen metodos de compresion extrema pueden usar esta ficha y sus metricas KLD/PPL como referencia reproducible frente a alternativas como Unsloth UD-Q2_0.
- Prototipado en consumer de gama alta: la simulacion de DMA hibrida en RTX 5090 de 32 GB con 96,5% de hit rate reporta 284,9 tok/s en Math y 162,3 tok/s en Prose, lo que hace viable experimentar con un modelo de 180B en una GPU de escritorio.

## Benchmarks y rendimiento

Calidad (16.376 tokens no vistos frente a BF16 puro):

| Metrica | WV-v6.3 2,45 bpw + E2E | WV-v6 anterior | Unsloth UD-Q2_0 |
|---|---:|---:|---:|
| Tamano GPU / total con PLE | 42,97 GB / 71,77 GB | 50,74 GB / 79,54 GB | ~70+ GB |
| KLD All_Val_16384 | 0,176124 (-43,6% vs v6) | 0,312510 | 0,194990 |
| PPL All_Val_16384 (BF16 = 2,8962) | 2,9672 (dPPL +0,0710) | no disponible | no disponible |
| Acuerdo top-1 | 88,01% | no disponible | no disponible |
| KLD / top-1 WT2_2048 | 0,274454 / 86,33% | no disponible | no disponible |
| KLD / dPPL External_HeldOut | 0,119304 / -0,2406 | no disponible | no disponible |
| KLD / top-1 SelfGen_MathCode | 0,036284 / 92,62% | no disponible | no disponible |

Rendimiento en Blackwell (RTX PRO 6000 96 GB, sm_120a, v22.9.0):

| Benchmark | Medido |
|---|---|
| Paridad greedy (96 pasos) | 96/96 PASS |
| Decode CUDA Graph B=1 | 119,26 tok/s (46,84 GiB VRAM residente) |
| Decode especulativo DFlash2 B=1 | 311,50 tok/s medio (Math 389,4; 512-tok 408,7; JSON 341,8; Code 280,2; Prose 234,6) |
| Bucle especulativo C++ B=16 | 1.003,19 tok/s agregados |
| Prefill TC (2K / 8K / 16,7K / 32K) | 5.826 / 7.209 / 6.969 / 7.058 tok/s |
| Needle recall a 16,7K | 3/3 PASS |
| Simulacion RTX 5090 32 GB DMA hibrida (96,5% hit) | Math 284,9 / Code 221,0 / Prose 162,3 tok/s |

## Requisitos de hardware

- VRAM para inferencia: 42,97 GB de pesos en GPU mas KV cache y overhead; el autor reporta 46,84 GiB residentes en decode B=1. El total del repositorio es 71,77 GB, de los cuales 28,80 GB corresponden al N-Gram PLE en Q4_0.
- GPU recomendadas: RTX PRO 6000 de 96 GB (Blackwell, sm_120a) para el despliegue completo con contexto largo; RTX 5090 de 32 GB en modo DMA hibrida (con 96,5% de hit rate simulado); GPUs sm_86 y sm_89 soportadas por el runtime universal.
- Cabe en consumer GPU: si, en RTX 5090 de 32 GB mediante DMA hibrida segun la simulacion del autor, con throughput reducido frente a la RTX PRO 6000.
- Opciones de despliegue: exclusivamente mediante wv_runtime v1.5.3 (instalador pip desde Grawnch/wv-runtime-binaries), con CLI `wv_runtime.serve`. No compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: 119,26 tok/s sin especulacion y 311,50 tok/s con DFlash2 en B=1; 1.003,19 tok/s agregados en B=16; prefill de 5.826-7.209 tok/s en el rango 2K-32K.
- Plataformas: Linux y Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD (All_Val_16384) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WV-v6.3 2,45 bpw (este) | 180B totales | no disponible | 0,176124 | Apache 2.0 | Hugging Face, runtime wv_runtime |
| WV-v6 2,45 bpw | 180B totales | no disponible | 0,312510 | Apache 2.0 | Hugging Face (version anterior del mismo autor) |
| Unsloth UD-Q2_0 | 180B totales | no disponible | 0,194990 | Apache 2.0 | Hugging Face (formato Unsloth) |
| Qwen3.8-Flash-Next BF16 | 180B totales | no disponible | 0 (referencia) | Apache 2.0 | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Formato propietario: los pesos solo son utilizables con wv_runtime, un runtime cerrado del mismo autor; no hay soporte en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y aumenta el riesgo de dependencia de un unico mantenedor.
- Perdida de calidad medible: dPPL de +0,0710 y acuerdo top-1 del 88,01% frente al BF16 implican degradacion no nula; en tareas de alta precision (matematicas formales, codigo critico) conviene validar contra el modelo completo.
- Idiomas no declarados: la model card no especifica cobertura linguistica, por lo que el rendimiento en castellano u otros idiomas distintos del ingles no esta verificado.
- Contexto maximo no documentado: aunque se probo needle recall a 16,7K y el CLI admite max-seq 8192, no se indica la ventana nativa del modelo base ni el comportamiento mas alla de 32K.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion agresiva; no se han publicado evaluaciones de factualidad.
- Sesgos: no se han publicado analisis de sesgo especificos para esta cuantizacion ni para el modelo base en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el runtime wv_runtime es un componente separado cuyo licenciamiento no se detalla en la informacion proporcionada; conviene verificar antes de un despliegue en produccion.
- Repositorio con 148 descargas y 0 likes: validacion externa practicamente inexistente; las metricas proceden unicamente del autor.
- El paquete incluye un drafter especulativo y un componente PLE que elevan el total a 71,77 GB, por lo que el requisito real de almacenamiento es muy superior al de pesos en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.45bpw-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime wv_runtime (binarios): https://huggingface.co/Grawnch/wv-runtime-binaries
- Perfil del autor: https://huggingface.co/Grawnch
