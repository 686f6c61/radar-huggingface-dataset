# karwin7664/VX-Qwen3-32B-VTQ

## Resumen

VX-Qwen3-32B-VTQ es una cuantización GGUF del modelo Qwen/Qwen3-32B producida por el usuario karwin7664 y pensada para ejecutarse con el motor de inferencia VoltaXceed-Dense (`vxd`), del ecosistema CUDAXceed. El modelo no introduce arquitectura nueva: parte del checkpoint denso original de Qwen3-32B y lo convierte a cuantización vectorial VTQ 1.0 (lattice/vector quantization sin calibración), acompañándolo de artefactos opcionales de decodificación especulativa.

El objetivo del paquete es permitir inferencia de un modelo de 32B parámetros completamente en VRAM en GPUs Volta (V100 de 16 y 32 GB), con la variante T3 de 12,46 GiB y la T4 de 15,74 GiB, y acelerar la decodificación mediante un drafter DFlash de 5 capas y bloque 16 (1,23 GiB) más un "companion" Qwen3-0.6B (299 MiB). Todo el ecosistema está orientado a hardware NVIDIA antiguo (`sm_70` como objetivo principal, con forks para Turing, Ampere, Ada y Blackwell), un nicho donde las herramientas estándar de cuantización y servido tienen menos soporte nativo.

Es relevante ahora porque demuestra que una cuantización específica puede mantener verificación sin pérdida con decodificación especulativa sobre GPU Volta, con ganancias medidas de hasta 6,8 veces en throughput respecto a auto-regresivo puro. El autor declara que los artefactos están verificados en hardware físico y publica sumas de comprobación en SHA256SUMS.txt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-32B), cuantización vectorial VTQ 1.0 |
| Parametros totales | 32B (según modelo base Qwen/Qwen3-32B; recuento de parametros del repo sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VTQ_T3 (FFN) + VTQ_T3P5 (Atención) + VTQ_T4 (Cabeza); VTQ_T4 uniforme a ~4,13 bpw (SQNR 22,3 dB); drafter DFlash en VTQ_T4; companion Qwen3-0.6B en VTQ_T4 |
| Idiomas soportados | No disponibles en la ficha de HF; el autor reporta generación coherente en inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (VTQ), safetensors no incluido |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del checkpoint original `Qwen/Qwen3-32B`, un transformer denso de 32 mil millones de parámetros. El proceso aplica VTQ 1.0, un cuantizador vectorial/lattice GGUF v3 sin calibración desarrollado por el propio autor (repositorio VTQ). La variante T3 usa precisión mixta: VTQ_T3 en las capas FFN, VTQ_T3P5 en atención y VTQ_T4 en la cabeza de salida, lo que permite comprimir el modelo a 12,46 GiB. La variante T4 aplica ~4,13 bits por peso de forma uniforme con un SQNR de 22,3 dB, ocupando 15,74 GiB. No se ha hecho fine-tuning ni se ha alterado la capacitación del modelo base; el autor describe la conversión como hecha "directamente desde Qwen3-32B (Original Oficial)".

El paquete incorpora decodificación especulativa: un drafter DFlash de 5 capas con bloque de 16 (`AICP-Labs/qwen3-32b-dflash-en-zh`) y un modelo companion Qwen3-0.6B, ambos empaquetados en GGUF VTQ_T4. El autor indica que la verificación especulativa es lossless (sin pérdida respecto a la generación auto-regresiva base). No se han publicado detalles sobre composición del dataset, tokens de entrenamiento, RLHF ni DPO, porque el modelo base no se ha reentrenado; para esos datos habría que consultar la ficha de Qwen/Qwen3-32B.

## Capacidades

- Generación de texto, razonamiento, código, matemáticas e instrucciones, heredadas de la arquitectura y el entrenamiento de Qwen3-32B (etiquetas think del modelo base para modo de razonamiento, si se activa en el motor de inferencia).
- Moderación de contexto y generación multilingüe según las capacidades del modelo base; el autor verifica generación coherente en inglés y coreano.
- Decodificación especulativa mediante DFlash y modelo companion, integrada en el motor VoltaXceed-Dense.
- Inferencia completamente en VRAM con cuantización VTQ en GPUs Volta (V100 16 GB y 32 GB), Turing, Ampere, Ada y Blackwell mediante los repositorios compatibles del ecosistema CUDAXceed.
- Ejecución con auto-regresivo puro o con decodificación especulativa; el autor reporta verificación sin pérdida.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este paquete; depende de que el motor de inferencia lo implemente sobre el prompt del modelo base.
- Capacidad de agentes y razonamiento multi-paso: no disponible en la información proporcionada para este paquete.

## Casos de uso

- Inferencia local en V100 16 GB: el paquete T3 (12,46 GiB) más el drafter DFlash (1,23 GiB) permite cargar un modelo de 32B completo en una V100 de 16 GB sin offloading a CPU, escenario común en laboratorios universitarios y servidores antiguos.
- Servicio de chat y asistencia técnica con un 32B en GPUs de gama vieja: en una V100 32 GB o RTX 3090 24 GB, la variante T4 (15,74 GiB) cabe completa en VRAM y deja margen para el contexto de conversación, lo que permite atender peticiones interactivas en un único dispositivo.
- Generación de código en CI/CD sobre hardware legado: con decodificación especulativa activada y prompts estructurados, el autor reporta 221,80 tok/s en la suite EN Structured, lo que posibilita completar borradores de test o documentación en pipelines que ya disponen de V100.
- Tareas de JSON estructurado y extracción de campos: la suite EN Free JSON del autor alcanza 122,70 tok/s con DFlash, útil para pipelines de extracción de datos a partir de texto y llamadas a APIs a través de salida JSON.
- Despliegue de agentes de código o análisis estático sobre documentos largos: Qwen3-32B conserva las capacidades del modelo base de razonamiento y código; el paquete permite ejecutarlo en servidores de hardware antiguo con la propia infraestructura CUDA de la empresa.
- Investigación sobre cuantización y decodificación especulativa: el autor publica scripts, sumas de comprobación y benchmarks en GitHub, de modo que el paquete sirve para reproducir experimentos de VTQ y DFlash sobre GPU física.
- Servicio multilingüe inglés-coreano: el autor verifica generación coherente en ambos idiomas y publica la suite sparkDash-KO, por lo que el paquete es adecuado para prototipos bilingües en esos dos idiomas.

## Benchmarks y rendimiento

El autor reporta benchmarks propios (suite `sparkDash` EN y `sparkDash-KO`, mejor de 3 ejecuciones) sobre V100 32 GB con temperatura 0.0:

| Configuracion | Suite | Throughput (tok/s) | E[tau] / Notas |
|---|---|---:|---|
| V100 32GB · VTQ_T4 (AR puro) | sparkDash EN Code | 32,48 | 1,00 (baseline) |
| V100 32GB · VTQ_T4 + DFlash | sparkDash EN Structured (1→200) | 221,80 | E[tau]=11,59, sin pérdida |
| V100 32GB · VTQ_T4 + DFlash | sparkDash EN Code (binary_search) | 131,98 | E[tau]=7,08, sin pérdida |
| V100 32GB · VTQ_T4 + DFlash | sparkDash EN Prose (hash-map) | 65,54 | E[tau]=3,49, sin pérdida |
| V100 32GB · VTQ_T4 + DFlash | sparkDash EN Free JSON | 122,70 | E[tau]=6,54, sin pérdida |
| V100 32GB · VTQ_T4 + DFlash | sparkDash-KO Structured | 208,51 | E[tau] no disponible |

No se han publicado resultados de benchmarking estándar (MMLU, HumanEval, GSM8K) en la información proporcionada. Los benchmarks anteriores son privados del autor y miden throughput, no calidad; no son comparables con las cifras publicadas por Qwen para el modelo base sin una evaluación reproducida.

## Requisitos de hardware

- VRAM estimada: T3 = 12,46 GiB más overhead (~13–14 GiB con el drafter de 1,23 GiB); T4 = 15,74 GiB más overhead (~17–18 GiB con drafter).
- GPU recomendadas por el autor: V100 16 GB (T3 + DFlash, todo en VRAM), V100 32 GB (T4 + DFlash, medido en sus benchmarks), RTX 3090 24 GB (T4).
- Caben en GPU de consumo: RTX 3090 24 GB (T4 + drafter), RTX 4090 24 GB y RTX 5090 32 GB vía el fork AdaXceed/BlackwellXceed. En tarjetas de 16 GB solo cabe T3.
- Familias soportadas: Volta (`sm_70`, objetivo primario), Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`) y Blackwell (`sm_120a/121a`) mediante los forks del ecosistema.
- Motores de despliegue: VoltaXceed-Dense (`vxd`) y el resto de repositorios CUDAXceed; VTQ como herramienta de cuantización. Compatibilidad con llama.cpp, vLLM, Ollama o TGI: no disponible en la información proporcionada, y el tag `gguf` no garantiza compatibilidad con implementaciones estándar porque el formato emplea cuantización vectorial VTQ.
- Latencia y throughput: 32,48 tok/s en AR puro sobre V100 32 GB con T4; hasta 221,80 tok/s con DFlash en la suite estructurada. Los valores son del autor y dependen de la suite, no representan rendimiento universal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen3-32B-VTQ (T3/T4) | 32B denso | No disponible | Hasta 221,8 tok/s con DFlash en V100 32 GB (auto-reportado) | Apache 2.0 | Hugging Face (1.413 descargas), motor CUDAXceed propio |
| Qwen/Qwen3-32B (oficial) | 32B denso | Según ficha del modelo base | Referencia de calidad; no disponible en este documento | Apache 2.0 | Hugging Face, safetensors estándar |
| Cuantizaciones GGUF estándar de Qwen3-32B (p. ej. Q4_K_M) | 32B denso | Igual que el base | No disponible para comparar; compatibles con llama.cpp, Ollama, etc. | Apache 2.0 | Amplia disponibilidad |
| Qwen/Qwen3-0.6B | 0,6B denso | Según ficha oficial | Uso como companion/drafter en este paquete | Apache 2.0 | Hugging Face |

La comparativa cuantitativa con alternativas cuantizadas está limitada porque el autor no publica comparaciones directas en la model card. Las cifras solo son comparables dentro de su propia suite.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado y la ficha de Hugging Face no declara idiomática; la información sobre idiomas proviene de una afirmación del autor (inglés y coreano).
- La cuantización a ~4,13 bpw con SQNR de 22,3 dB introduce degradación respecto al checkpoint original; cualquier evaluación de calidad debe rehacerse sobre esta variante y no extrapolarse desde Qwen3-32B.
- Los benchmarks son auto-reportados, de una sola configuración de hardware (V100 32 GB) y suites propias; no equivalen a MMLU, HumanEval ni GSM8K.
- El formato GGUF emplea cuantización vectorial VTQ y requiere el motor VoltaXceed-Dense o forks CUDAXceed; no está indicado en la información disponible que sea compatible con llama.cpp, vLLM, Ollama o TGI. Esto limita la portabilidad y la adopción en producción convencional.
- El drafter especulativo DFlash está entrenado para inglés-chino (`qwen3-32b-dflash-en-zh`); la que sea "verificación sin pérdida" no impide que la ganancia real de throughput disminuya fuera de las suites medidas, como el propio autor refleja en la suite de prosa (65,54 tok/s frente a 221,80 en estructurado).
- La licencia Apache 2.0 permite uso comercial, pero el ecosistema CUDAXceed y los repositorios del autor son proyectos personales; conviene revisar la licencia de los repositorios de código antes de redistribuirlos, y el estado de mantenimiento.
- Riesgo de alucinación y sesgos propios de un modelo de 32B cuantizado: la cuantización añade ruido numérico sobre los sesgos ya presentes en el modelo base. No hay auditorías ni evaluaciones de seguridad publicadas para este paquete.
- No se publican especificaciones de la longitud de contexto máxima del modelo cuantizado ni del soporte de modo "thinking" en el motor VoltaXceed-Dense.
- La información sobre soporte de tool calling, agentes y razonamiento multi-paso no está disponible; no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen3-32B-VTQ
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Companion: https://huggingface.co/Qwen/Qwen3-0.6B
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Motor VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Repositorio de patrocinio: https://github.com/sponsors/wjsghk7664
