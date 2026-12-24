# HengjieZhu/VistaSpec

## Resumen
VistaSpec es un conjunto de ocho checkpoints de rectificadores de características residuales, de rango 64 y con puerta visual, desarrollados por Hengjie Zhu, Bo Wang, Dayan Wu y colaboradores. No es un modelo generativo independiente: se acopla a un modelo objetivo (target) de visión-lenguaje de 7B a 12B parámetros y a un modelo borrador (drafter) de decodificación especulativa para evitar la degradación de velocidad típica en agentes multimodales de horizonte largo (entre 50 y 64 turnos, con contextos que superan los 40.000 tokens).

El problema que resuelve es concreto: los borradores de decodificación especulativa (HiViS, MSD, EAGLE-3, DFlash, MMFlash) pierden tasa de aceptación conforme la memoria visual y textual del agente se acumula. VistaSpec inserta un adaptador minúsculo (0,47–0,53 M de parámetros, unos 15,5 MB en total para los ocho checkpoints) que rectifica las características ocultas del borrador sin modificar los pesos del modelo objetivo ni del borrador, manteniendo la verificación voraz estrictamente lossless token a token.

Los modelos objetivo cubiertos son Qwen2.5-VL-7B-Instruct, Qwen3-VL-8B-Instruct, Gemma 4 12B IT y Qwen3.5-9B. La relevancia actual radica en que los agentes multimodales de largo horizonte son costosos y la decodificación especulativa es uno de los pocos métodos sin pérdida de calidad disponibles; VistaSpec la hace viable en producción sin reaprender los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual de rango 64 con puerta escalar anclada en cero (`za_env`, variante `gate_mode: "za_env"`) sobre borradores de decodificación especulativa |
| Parametros totales | 0,47–0,53 M por checkpoint (466.322 para Qwen2.5-VL-7B; 533.490 para Qwen3-VL-8B; 496.546 para Gemma 4 12B; 529.570 para Qwen3.5-9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; los experimentos evalúan trayectorias con contextos superiores a 40.000 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`), según metadatos de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), con `manifest.json` que incluye hashes SHA-256 |

## Arquitectura y entrenamiento
VistaSpec combina dos componentes. El primero es un compactado de contexto consciente del turno (*turn-aware context compaction*), que conserva el prompt de sistema, los K turnos completos más recientes y la observación actual en una caché KV contigua y sin huecos para el borrador, reduciendo el pico de caché KV del borrador entre un 89,7 % y un 92,0 %. El segundo es un módulo de rectificación de características condicionado visualmente (`za_env`), que aplica un adaptador residual de rango 64 r_θ(h_t, z) con una puerta escalar anclada en cero.

La formulación de la puerta es u = log(1 + m/ε), z = u/ρ_u y g(z) = tanh(w_αᵀ u) · σ(W_g z + b_g), condicionada a las masas de atención de imagen y texto del historial oculto. Cuando el historial oculto es cero (turno 1 o VQA de un solo turno), la puerta se anula de forma idéntica, lo que garantiza cero degradación exacta; a medida que se acumula historial visual, la puerta se abre de forma suave. Las dimensiones del adaptador varían por modelo objetivo: d=3584 y s=56 para Qwen2.5-VL-7B; d=4096 y s=72 para Qwen3-VL-8B; d=3840 y s=16 para Gemma 4 12B; d=4096 y s=16 para Qwen3.5-9B.

No se ha publicado en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La innovación técnica principal es el anclaje en cero de la puerta, que evita penalizar un solo token en escenarios cortos mientras recupera el rendimiento del borrador en trayectorias largas.

## Capacidades
- Decodificación especulativa lossless sobre modelos objetivo de visión-lenguaje (Qwen2.5-VL-7B-Instruct, Qwen3-VL-8B-Instruct, Gemma 4 12B IT, Qwen3.5-9B) sin modificar los pesos del objetivo ni del borrador.
- Rectificación de características del borrador condicionada a la atención de imagen y texto del historial, con apertura gradual según crece la memoria visual.
- Compactado de contexto consciente del turno que recorta el pico de caché KV del borrador entre un 89,7 % y un 92,0 %.
- Compatibilidad con cinco familias de borradores: HiViS, MSD (MNN), EAGLE-3, DFlash y MMFlash.
- Mantenimiento de la verificación voraz token a token en contextos superiores a 40.000 tokens.
- Soporte de inferencia multimodal de tipo imagen-texto a texto (pipeline `image-text-to-text`).
- Conjunto de solo ocho pares de checkpoints ligeros (15,5 MB totales) que cubren cuatro familias de modelos objetivo.

## Casos de uso
- Agentes de escritorio y navegación web (OSWorld-Verified): VistaSpec está evaluado específicamente en este dominio y sostiene entre 2,53× y 3,38× de velocidad de decodificación en trayectorias largas, de modo que un agente puede completar más pasos por unidad de tiempo sin cambiar la salida final.
- Planificación en entornos de juego (BALROG, VAGEN Sokoban, Crafter): los experimentos cubren subsets de estos benchmarks; el compactado de contexto mantiene la caché KV del borrador manejable a lo largo de 50–64 turnos, donde los borradores nativos se degradan.
- Despliegue de VQA multi-turno en producción sobre Qwen2.5-VL-7B: en el primer turno la puerta anclada en cero garantiza cero degradación, por lo que el adaptador puede dejarse activo sin penalizar cargas cortas.
- Aceleración de asistentes que procesan capturas de pantalla iterativamente: el adaptador de rango 64 añade solo entre 0,47 y 0,53 M de parámetros (1,79–2,04 MB por checkpoint), despreciable frente a los 7B–12B del modelo objetivo.
- Investigación en decodificación especulativa para VLM: los ocho checkpoints cubren HiViS, MSD, EAGLE-3, DFlash y MMFlash sobre cuatro modelos objetivo, sirviendo como punto de partida reproducible con SHA-256 verificables en `manifest.json`.
- Integración en pipelines existentes de decodificación especulativa: al no modificar los pesos del objetivo ni del borrador, basta con cargar el adaptador correspondiente del par (target, drafter) y la puerta anclada en cero no altera la igualdad de salida en escenarios sin historial.

## Benchmarks y rendimiento
Evaluados sobre 50 trayectorias de horizonte largo reservadas (400 peticiones por par) en BALROG, VAGEN Sokoban, Crafter y OSWorld-Verified. Los valores se expresan como longitud aceptada / aceleración de decodificación frente a decodificación autorregresiva.

| Modelo objetivo y método | BALROG subset | VAGEN Sokoban | Crafter | OSWorld-Verified |
|---|---|---|---|---|
| Qwen2.5-VL-7B · HiViS nativo | 3,42 / 1,42× | 2,83 / 1,31× | 2,91 / 1,22× | 2,73 / 1,42× |
| Qwen2.5-VL-7B · HiViS + VistaSpec | 5,42 / 2,65× | 5,36 / 2,60× | 5,50 / 2,65× | 5,23 / 2,69× |
| Qwen2.5-VL-7B · MSD nativo | 2,23 / 1,03× | 1,48 / 0,83× | 1,72 / 0,87× | 1,99 / 1,13× |
| Qwen2.5-VL-7B · MSD + VistaSpec | 4,94 / 2,34× | 4,87 / 2,35× | 5,30 / 2,54× | 4,90 / 2,53× |
| Qwen3-VL-8B · EAGLE-3 MNN nativo | 3,61 / 1,14× | 3,33 / 0,99× | 2,56 / 0,85× | — |
| Qwen3-VL-8B · EAGLE-3 MNN + VistaSpec | 4,62 / 1,81× | 4,96 / 1,80× | 4,46 / 1,72× | — |
| Gemma 4 12B · EAGLE-3 nativo | 5,68 / 2,25× | 5,85 / 2,23× | 5,85 / 1,84× | 3,62 / 2,40× |
| Gemma 4 12B · EAGLE-3 + VistaSpec | 5,86 / 4,54× | 5,67 / 4,42× | 5,87 / 4,27× | 3,23 / 2,81× |
| Gemma 4 12B · DFlash nativo | 5,44 / 4,39× | 5,29 / 4,10× | 5,20 / 3,79× | 3,28 / 3,14× |
| Gemma 4 12B · DFlash + VistaSpec | 5,85 / 5,87× | 5,80 / 5,80× | 5,75 / 5,42× | 2,88 / 3,38× |
| Qwen3.5-9B · EAGLE-3 nativo | 6,07 / 2,42× | 5,50 / 2,18× | 5,36 / 1,89× | 4,91 / (dato truncado en la model card) |

El dato de OSWorld-Verified para Qwen3.5-9B con EAGLE-3 nativo aparece truncado en la información disponible. No se han publicado resultados adicionales de benchmarks como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- Los rectificadores son ligeros: 1,79–2,04 MB por checkpoint, con 466.322–533.490 parámetros, lo que añade un consumo de VRAM despreciable (del orden de megabytes) sobre el modelo objetivo y el borrador.
- El requisito dominante es el del modelo objetivo (Qwen2.5-VL-7B, Qwen3-VL-8B, Gemma 4 12B o Qwen3.5-9B) más el borrador. La VRAM estimada para inferencia en cuantización de 16 bits en modelos de 7B–12B ronda 14–24 GB, y en cuantización de 8 bits ronda 8–14 GB; estos valores son estimaciones orientativas y no proceden de la información proporcionada.
- GPU recomendadas: las pruebas del artículo emplean trayectorias cuyos contextos superan 40.000 tokens, lo que sugiere GPUs de clase A100 o H100; para los modelos de 7B–9B caben configuraciones en GPU de consumo como RTX 4090 (24 GB) si se cuantiza.
- Despliegue: al ser adaptadores PyTorch sobre borradores específicos, el despliegue depende del entorno del borrador (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible).
- Latencia y throughput: no disponible como cifras absolutas; solo se documentan aceleraciones relativas de 1,42× a 5,87× frente a la decodificación autorregresiva según el par y el benchmark.

## Comparativa con modelos similares

| Criterio | VistaSpec | HiViS nativo | EAGLE-3 nativo | DFlash nativo |
|---|---|---|---|---|
| Función | Rectificador de características sobre borrador | Borrador de decodificación especulativa | Borrador de decodificación especulativa | Borrador de decodificación especulativa |
| Parámetros del componente | 0,47–0,53 M | No disponible | No disponible | No disponible |
| Aceleración en Qwen2.5-VL-7B (BALROG) | 2,65× | 1,42× | No aplica | No aplica |
| Aceleración en Gemma 4 12B (BALROG) | 4,54× (EAGLE-3) y 5,87× (DFlash) | No aplica | 2,25× | 4,39× |
| Modifica pesos del modelo objetivo | No | No | No | No |
| Licencia | Apache 2.0 | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada |

VistaSpec no es un sustituto de los borradores, sino un complemento: su ganancia se mide frente al mismo borrador sin rectificar. La comparativa más directa es HiViS, MSD, EAGLE-3 y DFlash con y sin VistaSpec, con las cifras de la tabla de benchmarks.

## Limitaciones y advertencias
- Solo hay checkpoints para los ocho pares (target, drafter) listados; otros borradores o modelos objetivo no están cubiertos.
- Los idiomas soportados declarados son únicamente inglés; no se documenta soporte multilingüe del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero los modelos objetivo subyacentes (Qwen, Gemma) tienen sus propias licencias que deben verificarse por separado.
- No modifica los pesos del objetivo ni del borrador, de modo que no corrige sesgos o alucinaciones propias de esos modelos; la verificación voraz lossless garantiza la misma salida que el objetivo sin especulación.
- No disponible información sobre sesgos conocidos, comportamiento fuera de los dominios evaluados ni sobre robustez con contextos que superen el límite del modelo objetivo.
- El adaptador se condiciona a masas de atención de imagen y texto; en escenarios con poca memoria visual (turnos iniciales) su aportación es nula por diseño, lo que es una limitación práctica en conversaciones cortas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un recurso de investigación reciente (publicado el 9 de diciembre de 2026) sin validación comunitaria extendida.
- El dato de OSWorld-Verified para Qwen3.5-9B con EAGLE-3 nativo está truncado en la model card; conviene consultar el artículo original antes de extraer conclusiones sobre ese par.

## Enlaces
- Hugging Face: https://huggingface.co/HengjieZhu/VistaSpec
- Paper (arXiv): https://arxiv.org/abs/2612.14598
- Repositorio oficial en GitHub: https://github.com/Senmo996/VistaSpec-official-code
- Modelo objetivo Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Borrador HiViS: https://huggingface.co/Irisssme/HiViS-Qwen2.5-VL-7B-Instruct
- Borrador MSD: https://huggingface.co/Cloudriver/MSD-Qwen2.5-VL-7B-Instruct
- Borrador EAGLE-3 para Qwen3-VL-8B: https://huggingface.co/taobao-mnn/Qwen3-VL-8B-Instruct-Eagle3
- Borrador EAGLE-3 para Gemma 4 12B: https://huggingface.co/deepseek-ai/eagle3_gemma4_12b_ttt7
- Borrador DFlash para Gemma 4 12B: https://huggingface.co/deepseek-ai/dflash_gemma4_12b_block7
- Borrador EAGLE-3 para Qwen3.5-9B: https://huggingface.co/yuyijiong/Qwen3.5-9B-Eagle3
- Borrador DFlash para Qwen3.5-9B: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- Borrador MMFlash para Qwen3.5-9B: https://huggingface.co/FSCCS/Qwen3.5-9B-MMFlash
