# NEAR-AI/Kimi-K3.1-Pro-Mixed3b2b-NVFP4

## Resumen

`NEAR-AI/Kimi-K3.1-Pro-Mixed3b2b-NVFP4` es un checkpoint cuantizado y pre-permutado del modelo multimodal `moonshotai/Kimi-K3.1-Pro`, publicado por NEAR-AI. Se trata de una cuantizacion mixta de 3 y 2 bits en formato NVFP4, con rotacion ortogonal FWHT_16 por bloques de 16, disenada para servir los 2,78 billones de parametros completos del modelo base (896 de 896 expertos enrutados, sin poda) en un unico nodo de 8 GPU NVIDIA B200 con computacion confidencial activada (CC=ON).

El modelo conserva la arquitectura hibrida Latent-MoE multimodal del original (`KimiK3ForConditionalGeneration`), con 93 capas de transformer (1 densa y 92 Latent-MoE), 104B parametros activos y una ventana de contexto verificada de 327.680 tokens. Su relevancia practica radica en que permite desplegar un modelo de escala frontera en hardware de un solo nodo con un ahorro de disco del 32% respecto al checkpoint sin cuantizar (1,06 TB frente a 1,56 TB), manteniendo una calidad muy cercana al modelo original segun las metricas reportadas por el autor.

La ficha describe el checkpoint cuantizado; los datos sobre arquitectura, entrenamiento y capacidades del modelo base provienen de lo que el autor declara en la model card del checkpoint y del repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal Hybrid Latent-MoE (`KimiK3ForConditionalGeneration`); 93 capas (1 densa + 92 Latent-MoE): 69 KDA + 24 Gated DSA |
| Parametros totales | 2,78T (57,37B no enrutados en BF16/F32 + 2,72T en MoE enrutado) |
| Parametros activos | 104B |
| Longitud de contexto | 327.680 tokens (verificada) |
| Tipos de cuantizacion | NVFP4 mixto 3-bit/2-bit con FWHT_16 por bloques de 16, micro-escalas E4M3/16; 896/896 expertos conservados (0% poda) |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (licencia personalizada, etiqueta `other`) |
| Formato de pesos | safetensors pre-empaquetados en shards DEP8 SM100 Humming (64 shards) + 8 shards BF16/F32 no enrutados; libreria vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido multimodal con mezcla de expertos latente (Latent-MoE). Tiene 93 capas: una densa y 92 Latent-MoE, con atencion de dos tipos (69 capas KDA y 24 capas Gated DSA). La dimension latente del MoE es de 3.584, la intermedia de experto de 3.072 y la dimension oculta de atencion de 7.168. Cada una de las 92 capas MoE contiene 896 expertos enrutados, todos ellos conservados en este checkpoint (112 expertos locales por GPU bajo despliegue DEP8). El modelo incorpora decodificacion especulativa integrada con 7 borradores FP8 DSpark, con una longitud de aceptacion medida de 3,39 a concurrencia 160.

La cuantizacion aplica una rotacion ortogonal FWHT_16 por bloques de 16 y un esquema mixto de 3 bits (`B5_3b`) y 2 bits (`NF2`) en NVFP4 con micro-escalas E4M3/16. El reparto de precision por capas es: 4 capas con 112 expertos en 3 bits puros (L1, L2, L91, L92), 28 capas con 36 expertos en 3 bits y 60 capas con 24 expertos en 3 bits (media de 31,48 expertos en 3 bits por GPU, sin ninguna capa puramente de 2 bits). Los shards estan pre-empaquetados para carga directa mediante el fast-loader de vLLM por rango de expert parallelism, con una tasa de transferencia de 6,70 GiB/s y verificacion bit-exacta (`torch.equal` 100,000%) frente a la cuantizacion en tiempo de carga. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y resolucion de problemas de varios pasos.
- Soporte de tool calling / function calling (el autor reporta un 96,94% de Top-1 en tool-call).
- Capacidades de agente y razonamiento multi-paso.
- Decodificacion especulativa integrada con 7 borradores FP8 DSpark.
- Soporte de Multi-LoRA con proyecciones en BF16.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 327.680 tokens de ventana, manteniendo el hilo de una incidencia a lo largo de sesiones extensas sin truncar historial.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion de errores, con Multi-LoRA para adaptar el comportamiento a dominios especificos sin reentrenar.
- Analisis de documentos extensos con imagenes: al ser un modelo image-text-to-text, permite extraer y razonar sobre informacion de informes, contratos o documentacion tecnica que combine texto e imagenes dentro de una unica ventana de contexto.
- Agentes autonomos multi-paso: su soporte de razonamiento multi-paso y tool calling lo hace adecuado para orquestar tareas encadenadas (busqueda, calculo, escritura) en entornos de agente.
- Despliegue en entornos con requisitos de confidencialidad: el checkpoint esta disenado para ejecutarse dentro de una Confidential VM con AMD SEV-SNP y Blackwell CC=ON, lo que permite servir el modelo en escenarios regulados donde los datos no pueden salir de un entorno atestado.
- Servicio de inferencia de alto rendimiento en un solo nodo: con prefill paralelo de 57.787 tok/s y decode agregado de 7.400 tok/s a concurrencia 160, es adecuado para servir cargas de trabajo intensivas desde un unico nodo de 8 GPU B200.
- Evaluacion comparativa de cuantizacion: sirve como referencia para estudios de compresion de modelos MoE a gran escala, ya que el autor reporta metricas de divergencia KL, acuerdo Top-1 y contencion Top-10 frente a baselines podados.

## Benchmarks y rendimiento

El autor reporta las siguientes metricas comparativas frente a un despliegue de un solo nodo con poda del 30% de expertos (627/896):

| Metrica | Este checkpoint (896/896) | Baseline podado 30% (627/896) | Diferencia |
|---|---|---|---|
| Precision KVV de Moonshot | 77,68% | 68,12% | +9,57% |
| Divergencia KL Forward | 0,1943 | 0,3197 | -39,2% |
| Acuerdo Top-1 | 87,11% | no disponible | +4,26% |
| Contencion Top-10 del base | 98,95% | no disponible | no disponible |
| Tool-call Top-1 | 96,94% | no disponible | no disponible |
| Tokens de salida totales | 67.846 | 88.509 | -23,3% (menos verboso) |
| p95 de longitud de salida | 488 | 543 | -10,1% |
| Bucles desbocados | 0 | 1 (bucle de 32K) | no disponible |
| Prefill paralelo (8x43K) | 57.787 tok/s | no disponible | +25,8% |
| Prefill paralelo (8x32K) | 57.513 tok/s | no disponible | no disponible |
| TTFT a 32K | 2,5-2,6 s | no disponible | -23,5% |
| TTFT a 128K | 10,7 s | no disponible | -20,1% |
| Decode agregado (c=160) | 7.400,0 tok/s | no disponible | 97,9% de bare-metal |
| Longitud de aceptacion especulativa | 3,39 | no disponible | no disponible |

El autor indica tambien que el modelo esta formalmente verificado en Lean 4 (36 teoremas, 0 `sorry`), aunque no se detalla el alcance de dicha verificacion.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 1.061,28 GB (988,39 GiB) en disco; el despliegue de referencia usa un nodo de 8 GPU NVIDIA B200 con 112 expertos locales por GPU bajo DEP8.
- GPU recomendadas: 8x NVIDIA B200 (Blackwell, SM100, CC=ON). El formato NVFP4 y los shards DEP8 SM100 estan especificamente disenados para esta plataforma.
- Compatibilidad con GPU de consumo: no disponible. El tamano del checkpoint (1,06 TB) y el requisito de SM100/NVFP4 hacen inviable el despliegue en GPU de consumo.
- Opciones de despliegue: vLLM con el fast-loader de shards DEP8 Humming por rango de expert parallelism; soporta Multi-LoRA con proyecciones BF16 y ejecucion dentro de Confidential VM (AMD SEV-SNP + Blackwell CC=ON).
- Latencia y throughput: TTFT de 2,5-2,6 s a 32K y 10,7 s a 128K; prefill paralelo de 57.787 tok/s (8x43K); decode agregado de 7.400,0 tok/s a concurrencia 160 (97,9% del rendimiento bare-metal, con 0,0% de sobrecoste de proxy ECDSA).
- Arranque en frio: el autor reporta un arranque en frio aproximadamente 5 veces mas rapido y un footprint de disco menor que el baseline podado al 30% en MXFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEAR-AI/Kimi-K3.1-Pro-Mixed3b2b-NVFP4 | 2,78T totales / 104B activos | 327.680 tokens | NVFP4 mixto 3b/2b, 896/896 expertos | `kimi-k3.1-pro` | Hugging Face |
| moonshotai/Kimi-K3.1-Pro (base) | 2,78T totales / 104B activos | no disponible en la informacion | BF16 (1,56 TB) | `kimi-k3.1-pro` | Hugging Face |
| Baseline podado 30% (627/896 expertos, MXFP4) | 2,78T totales con 30% de expertos podados | no disponible | MXFP4 (~1,1 TB) | no disponible | no disponible |

No se han publicado resultados de benchmarks de modelos alternativos de la misma categoria en la informacion disponible; la comparativa se limita al modelo base y al baseline podado citados por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para este checkpoint; al tratarse de una cuantizacion agresiva a 3/2 bits, existe riesgo adicional de degradacion en tareas sensibles a la precision numerica.
- Limitaciones de contexto o idioma: el contexto verificado es de 327.680 tokens; no se dispone de informacion sobre idiomas soportados ni sobre el comportamiento en contextos superiores.
- Restricciones de licencia: la licencia `kimi-k3.1-pro` es una licencia personalizada (`other`); deben revisarse sus terminos en el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Requisitos de hardware muy especificos: el checkpoint esta disenado para 8x NVIDIA B200 (SM100) con NVFP4 y shards DEP8; no es portable a otras plataformas sin reconversion.
- Dependencia de vLLM: la carga de los shards pre-empaquetados depende del fast-loader de vLLM por rango de expert parallelism; otros motores de inferencia no estan soportados segun la informacion disponible.
- El badge de parametros de Hugging Face muestra 57,37B porque `model.safetensors.index.json` solo indexa los 8 shards no enrutados; los 2,72T restantes estan en `dep8_prequant/`. Herramientas que lean solo el indice raiz pueden interpretar erroneamente el tamano del modelo.
- Verificacion formal en Lean 4: el autor declara 36 teoremas sin `sorry`, pero no se detalla que propiedades del modelo cubre dicha verificacion.
- Estado del repositorio: 0 descargas y 1 like en el momento de la consulta; el checkpoint es reciente (creado el 17 de diciembre de 2026) y no cuenta con validacion independiente de la comunidad.

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/NEAR-AI/Kimi-K3.1-Pro-Mixed3b2b-NVFP4
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia: https://huggingface.co/NEAR-AI/Kimi-K3.1-Pro-Mixed3b2b-NVFP4/blob/main/LICENSE
- Shards pre-cuantizados DEP8: https://huggingface.co/NEAR-AI/Kimi-K3.1-Pro-Mixed3b2b-NVFP4/tree/main/dep8_prequant
