# jcartu/Vanguard-Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-5.50bpw-FLARE-gb202

## Resumen

Vanguard-Muse-Glimmer-1.5-30B (variante BVT HYB-E4M3 a 5.50 bpw, rama FLARE-gb202) es una cuantizacion experimental publicada por el usuario jcartu sobre los checkpoints ya cuantizados de Eidonix (Derek Yates), que a su vez derivan del modelo base meta-models/Muse-Glimmer-1.5-30B. No es un modelo entrenado desde cero: es un artefacto de inferencia que empaqueta pesos HYB-E4M3 y anade kernels nativos para NVIDIA Blackwell SM120 (gb202) dentro del runtime Flare, junto con un sistema de steering por peticion denominado Vanguard (modos Blue y Red).

El problema que aborda es el despliegue de un modelo multimodal de 30B con contexto de 1M de tokens en una unica GPU de 96 GB (RTX PRO 6000 Blackwell), manteniendo en VRAM la torre de vision de 50 capas, la especulacion de borrador DFlash-2 y una cache KV FP8 de aproximadamente 11 millones de tokens sin volcado a RAM del host. La relevancia es acotada: se trata de un artefacto muy ligado a un hardware y a un runtime concretos, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision de 50 capas; detalles de atencion no disponibles |
| Parametros totales | 30B segun el nombre del modelo (recuento no verificado por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | HYB-E4M3 a 5.50 bpw; existe variante hermana a 4.00 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, empaquetado para la libreria flare (BVT v4) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base: no se indica numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otra fase de alineamiento. Lo que si se detalla es la capa de ingenieria anadida por el autor: kernels densos CuTeDSL para SM120 que ejecutan directamente los pesos HYB-E4M3 de Eidonix dentro del runtime con grafo CUDA de Flare. El autor reporta 0 errores del memory sanitizer, coseno de 1,000000 frente a un oraculo FP32 de referencia y una suite CUDA con 22 pruebas superadas, 0 fallidas y 5 omitidas.

Sobre esa base se anaden dos mecanismos propietarios. El primero es DFlash-2, un esquema de decodificacion especulativa con borrador. El segundo es Vanguard, un sistema de steering en vivo conmutado por peticion mediante el parametro nativo core_parameters de Flare, sin reinicio de proceso ni segunda copia del modelo. Vanguard solo expone dos modos: Blue, que segun el autor no aplica ningun steering de rechazo y preserva el comportamiento de seguridad original, y Red, orientado a ciberseguridad defensiva y analisis de vulnerabilidades mediante activacion condicional, con un filtro obligatorio de rechazo para dano severo en multiples categorias.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline image-text-to-text).
- Contexto largo de hasta 1M de tokens, con cache KV FP8 en VRAM.
- Razonamiento y generacion de codigo, segun los casos de uso declarados por el autor.
- Analisis de imagenes mediante torre de vision nativa de 50 capas, sin reentrenamiento de la torre (se mantiene en BF16).
- Decodificacion especulativa con DFlash-2.
- Steering por peticion con dos modos (Vanguard Blue y Vanguard Red) conmutables sin reiniciar el servidor.
- Soporte de tool calling, agentes y modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Estacion de trabajo de programacion asistida en una sola GPU: el modelo mantiene el contexto de repositorios extensos gracias a la ventana de 1M de tokens y a la cache KV FP8 en VRAM, sin salpicar a la memoria del host.
- Analisis de documentos tecnicos largos con imagenes intercaladas: la combinacion de torre de vision y contexto de 1M permite procesar informes, planos o capturas junto al texto completo en una unica pasada.
- Auditoria de seguridad defensiva: el modo Vanguard Red permite revisar codigo y superficie de ataque en tareas autorizadas de analisis de vulnerabilidades, con el filtro de rechazo para dano severo activo.
- Plataforma interna multiusuario: con unos 11 millones de tokens de cache KV FP8 en VRAM, un unico servidor puede sostener decenas de conversaciones largas concurrentes sin reiniciar entre perfiles Blue y Red.
- Evaluacion de inferencia en hardware Blackwell: util como banco de pruebas para medir kernels SM120, cuantizacion E4M3 por debajo de 6 bits y el impacto de la especulacion DFlash-2 en latencia.
- Prototipado de asistentes multimodales en entornos aislados: al estar licenciado bajo Apache 2.0, sirve para validar flujos de imagen-texto antes de migrar a un checkpoint de produccion.

## Benchmarks y rendimiento

Los datos publicados por el autor son de rendimiento de inferencia, no de calidad en tareas estandar. No hay resultados de MMLU, HumanEval, GSM8K ni similares.

| Metrica | 5.50 bpw / 4.00 bpw (segun variante) |
|---|---|
| Precarga en frio a 32K | 2.424 tok/s (+17,7 % frente a la compilacion previa de 4,50 bpw) |
| Precarga a 128K | 2.139 tok/s (+12,2 %) |
| Decodificacion C=8 a 0K | 524,8 tok/s (+25,0 %) |
| Decodificacion C=8 a 64K | 531,2 tok/s (+24,7 %) |
| Decodificacion C=16 a 64K | 757,2 tok/s (+13,1 %) |
| Decodificacion C=16 a 0K | 793,0 tok/s |
| Media / pico en C1 (Tetris) | 196,33-200,43 / 282,10-290,15 tok/s, 11/11 PASS |
| Arranque en frio | 5,6 s, 24,18 GiB de VRAM en el nucleo de 4,00 bpw |

Advertencia: estas cifras mezclan variantes (4,00 bpw y 5,50 bpw) y comparan contra una compilacion anterior del mismo autor, no contra otros modelos.

## Requisitos de hardware

- GPU objetivo declarada: 1x NVIDIA RTX PRO 6000 Blackwell de 96 GB (SM120, GB202). El modelo esta compilado para esa arquitectura; no se garantiza ejecucion en generaciones anteriores.
- El nucleo de 4,00 bpw ocupa 24,18 GiB de VRAM y deja 69,62 GiB libres, que el autor traduce en 11.075.584 tokens de KV FP8 en VRAM pura con 0,0 GiB de volcado a host.
- Tamaño del repositorio: 28,5 GB.
- Encaje en GPU de consumo: no disponible; el requisito de SM120 y el runtime Flare apuntan a uso en estaciones profesionales, no a RTX 4090.
- Despliegue: exclusivamente mediante la libreria Flare (Flare v0.7.10 o superior, comando flare run). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks y rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Soportes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vanguard-Muse-Glimmer-1.5-30B 5.50 bpw (este) | 30B segun nombre, no verificado | 1.048.576 | Flare, SM120 unicamente | Apache 2.0 | Publico, 0 descargas |
| eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-5.50bpw | 30B segun nombre | no disponible | Flare | no disponible | Checkpoint previo del que deriva este |
| eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-4.00bpw | 30B segun nombre | no disponible | Flare | no disponible | Variante de menor peso |
| meta-models/Muse-Glimmer-1.5-30B | 30B segun nombre | no disponible | no disponible | no disponible | Modelo base original |

Las diferencias entre estas entradas son de empaquetado y cuantizacion, no de arquitectura o entrenamiento declarados.

## Limitaciones y advertencias

- El autor indica expresamente que el recuento de parametros es un alcance sin verificar: no se debe inferir el tamaño real de los pesos ni la VRAM a partir del sufijo "30B".
- Rendimiento y comportamientos declarados (11/11 PASS, cos=1,000000, 300/300 gates) provienen del propio autor y no de evaluacion independiente.
- Dependencia total de cuatro factores concretos: runtime Flare v0.7.10+, kernel SM120, GPU Blackwell GB202 y pesos HYB-E4M3. Cualquier desviacion invalida las garantias publicadas.
- No hay datos de idiomas: el soporte multilingue no esta confirmado. Tampoco hay benchmarks de calidad que permitan estimar el riesgo de alucinacion.
- El steering Vanguard se presenta como "enterprise-ready" pero no se publican evaluaciones de terceros sobre la eficacia de la delimitacion entre tareas defensivas y dano real; conviene validarlo antes de usarlo con apertura al publico.
- Aunque la licencia del repositorio es Apache 2.0, no se documentan las condiciones de los modelos base (meta-models/Muse-Glimmer-1.5-30B y los checkpoints de Eidonix), por lo que el uso comercial deberia comprobarse en cadena antes de producir.
- Estado de adopcion nulo en el momento de la consulta: 0 descargas y 0 likes, sin comunidad ni incidencias reportadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jcartu/Vanguard-Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-5.50bpw-FLARE-gb202
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 4.00 bpw: https://huggingface.co/eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-4.00bpw
- Variante 5.50 bpw: https://huggingface.co/eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-5.50bpw
- WARMIND Hub (GitHub): https://github.com/jcartu/WARMIND
- Resultado lil-bench de 4.00 bpw: https://docker.local-inference-lab.ai/bench/runs/fc_0Hq1sR1h6
- Resultado lil-bench de 5.50 bpw: https://docker.local-inference-lab.ai/bench/runs/hNjvmj1R6a3u
