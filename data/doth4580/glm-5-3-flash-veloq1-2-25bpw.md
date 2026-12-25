# doth4580/GLM-5.3-Flash-VeloQ1-2.25bpw

## Resumen

GLM-5.3-Flash-VeloQ1-2.25bpw es un checkpoint cuantizado del modelo GLM-5.3-Flash de zai-org, publicado por el usuario doth4580 el 25 de diciembre de 2026. No es un modelo nuevo, sino un paquete de pesos modificados que comprime el checkpoint original de 305,8 GiB a 97,64 GiB en disco (3,13x mas pequeno) mediante la receta VeloQ1 a 2,25 bits por peso. El objetivo es hacer viable el servicio en una sola maquina con GPU NVIDIA GB10 de 128 GB de VRAM manteniendo 262.144 tokens de contexto, 65.536 tokens de salida maxima y hasta 32 peticiones concurrentes.

El modelo base combina atencion MLA comprimida, atencion lineal recurrente KDA en 34 capas, un indexador disperso DSA con kpool=4 y una capa MoE de 288 expertos distribuida entre las capas L03 y L45. La cuantizacion es muy agresiva pero asimetrica: los pesos densos (atencion, normas, embeddings y lm_head) se conservan en BF16 "Gold", mientras que los expertos enrutados de la MoE se almacenan en formato TFP5 calibrado con Hessianos.

Su relevancia ahora es practica: el repositorio solo es utilizable con el motor VeloEngine (velo_inference 0.9.0+), e incluye soporte para decodificacion especulativa lossless DFlash2 + LiteTree, paging VMM de KV cache y escalado de tensor paralelo TP=1..8 sobre RoCEv2. Es un artefacto dirigido a hardware Blackwell, no a GPU de consumo generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: MLA comprimida + DSA disperso (kpool=4) + atencion lineal recurrente KDA en 34 capas + MoE de 288 expertos (L03..L45) |
| Parametros totales | 8.708.971.358 segun metadatos del Hub; el checkpoint upstream ocupa 305,8 GiB |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | VeloQ1 a 2,25 bpw: Asym-TFQ5/TFP5 en los shards MoE enrutados + BF16 "Gold" en 12 shards no-MoE, empaquetados a bf12 sin perdida al arrancar |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | MIT |
| Formato de pesos | safetensors, shards propietarios tffp5 y bf12; libreria `custom` (VeloEngine) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina tres mecanismos de atencion: MLA comprimida, un indexador disperso DSA con agrupacion kpool=4 y 34 capas de atencion lineal recurrente KDA, mas una MoE de 288 expertos activa entre las capas L03 y L45. El checkpoint cuantizado no anade entrenamiento nuevo: aplica una receta de cuantizacion variable por tasa denominada VeloQ1, con calibracion basada en Hessianos (RTAQ, CMPQ y GHA sobre TFP5) que reduce los expertos enrutados a 2,25 bits por peso y mantiene en BF16 las partes sensibles (atencion densa, KDA, indexador MLA/DSA, normas, embeddings y lm_head). Los 12 shards no-MoE se empaquetan sin perdida en bf12 al iniciar el motor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de RLHF o DPO, ni para el base original ni para el proceso de cuantizacion. La innovacion tecnica destacable esta en el runtime: paging VMM de la KV cache, formatos KV `bf12`, `fp8` y `nvfp4`, y decodificacion especulativa lossless mediante el drafter complementario DFlash2 + LiteTree.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte para codigo.
- Seguimiento de contexto largo de hasta 262.144 tokens con salida maxima de 65.536 tokens.
- Atencion dispersa DSA para agilizar recuperacion de informacion en contextos extendidos (pruebas NIAH a 5,3K con arbol disperso).
- Decodificacion especulativa lossless con el modelo drafter DFlash2-LiteTree, que multiplica el throughput.
- Servicio concurrente de hasta 32 carriles (`--max-batch 32`) con prefix-cache opcional.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local en un DGX Spark (GB10) de 128 GB: con TP=1 se obtienen 41,8 tok/s en muestreo (T=0.6) y 38,2 tok/s en greedy, suficiente para asistencia conversacional monousuario o de equipo pequeno sin salida a la nube.
- Analisis de documentos largos con ventana de 256K: el modelo puede procesar contratos, informes o bases de codigo completas en una sola pasada y devolver salidas de hasta 64K tokens.
- Cluster de dos nodos GB10 para grupos de trabajo: con TP=2 el throughput sube a 71,6 tok/s (T=0.6) y 65,5 tok/s en greedy, adecuado para equipos con varias peticiones simultaneas.
- Despliegue en cluster de 8 nodos GB10 para mayor concurrencia: TP=8 alcanza 150,7 tok/s en muestreo y 155,0 tok/s en greedy, util para pipelines de generacion masiva de codigo o documentacion.
- Generacion de codigo en pipelines internos: el modelo esta etiquetado para codigo e ingles, y su licencia MIT permite su integracion en herramientas de CI/CD sin restricciones comerciales, siempre que se disponga de hardware Blackwell.
- Inferencia especulativa experimental: la combinacion del checkpoint cuantizado con DFlash2-LiteTree permite probar decodificacion especulativa lossless a bajo coste de memoria, util para equipos que investigan optimizaciones de serving.
- Evaluacion de cuantizacion extrema: comparar el comportamiento de un MoE con 288 expertos a 2,25 bpw frente al base BF16 es un caso de estudio para investigacion en compresion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas presentes son el rendimiento medido en VeloEngine v0.9.0 sobre DGX Spark GB10 con el drafter DFlash2-LiteTree:

| Topologia | T=1.0, top_p=0.95 | T=0.6, top_p=0.95 | NIAH DSA 5,3K | Greedy T=0.0 | Arranque en caliente |
|---|---|---|---|---|---|
| TP=1 (1x GB10) | 27,3-28,6 tok/s | 41,8 tok/s | 39,2 tok/s | 38,2 tok/s | 17,2 s |
| TP=2 (2x GB10) | 47,5-51,3 tok/s | 71,6 tok/s | 60,0 tok/s | 65,5 tok/s | 13,9 s |
| TP=4 (4x GB10) | 74,9-87,3 tok/s | 107,2 tok/s | 94,8 tok/s | 94,6 tok/s | 9,5 s |
| TP=8 (8x GB10) | 99,3-117,5 tok/s | 150,7 tok/s | 132,0 tok/s | 155,0 tok/s | 8,4 s |

## Requisitos de hardware

- VRAM: el checkpoint cuantizado ocupa 97,64 GiB (104,84 GB) en disco y requiere 128 GB de VRAM para TP=1 en un GB10; con TP=2, TP=4 o TP=8 se reparte entre nodos.
- GPU recomendadas: NVIDIA GB10 (DGX Spark), hasta 8 nodos en red; tambien GPUs RTX Blackwell discretas segun la model card, incluido streaming en niveles de expertos MoE (L1 VRAM + L2 DDR5).
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer convencionales; el autor solo menciona el GB10 y RTX Blackwell.
- Opciones de despliegue: exclusivamente VeloEngine (`velo_inference v0.9.0+`), con el drafter opcional DFlash2-LiteTree. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 41,8 tok/s en TP=1 y T=0.6; hasta 150,7 tok/s en TP=8; arranque en caliente entre 17,2 s y 8,4 s segun topologia.
- Concurrencia: hasta 32 peticiones simultaneas con `--max-batch 32`, y paging VMM de KV cache con prefix-cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-VeloQ1-2.25bpw | 8.708.971.358 (metadatos); 305,8 GiB original | 262.144 | 41,8 tok/s TP=1; 150,7 tok/s TP=8 (VeloEngine) | MIT | Hugging Face, solo VeloEngine |
| zai-org/GLM-5.3-Flash (BF16) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| doth4580/GLM-5.3-Flash-DFlash2-LiteTree (drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| incoai/GLM-5.3-Flash-DFlash2 (drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de la misma categoria fuera del ecosistema GLM-5.3-Flash.

## Limitaciones y advertencias

- Dependencia total de VeloEngine: el repositorio usa la libreria `custom` y formatos propietarios (`tffp5`, `bf12`), por lo que no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni transformers estandar.
- Hardware especifico: esta disenado para GB10 y RTX Blackwell; no cabe en GPU de consumo de 24 GB ni en hardware Ampere o Hopper sin soporte confirmado.
- Cuantizacion extrema a 2,25 bpw: no hay benchmarks de calidad publicados que cuantifiquen la degradacion frente al modelo BF16 original.
- Idiomas limitados a ingles, chino y codigo; no hay soporte declarado para castellano ni otros idiomas.
- Sesgos y alucinacion: no hay informacion sobre sesgos del modelo base ni sobre la tasa de alucinacion tras la cuantizacion.
- Licencia MIT heredada del modelo base, pero el artefacto contiene pesos modificados; la atribucion a zai-org y a Stav Katsoulis (VeloEngine) debe mantenerse.
- El modelo base debe descargarse tambien el drafter DFlash2-LiteTree para aprovechar la decodificacion especulativa; sin el, el rendimiento esperado es menor.
- Requiere comprobar compatibilidad de licencia y de version de VeloEngine (>= 0.9.0) antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/GLM-5.3-Flash-VeloQ1-2.25bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Drafter recomendado: https://huggingface.co/doth4580/GLM-5.3-Flash-DFlash2-LiteTree
- Drafter alternativo: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Motor de inferencia VeloEngine: https://github.com/sf-stav/VeloEngine
