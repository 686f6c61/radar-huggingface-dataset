# goodmai/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-PV-MACaQ-3bit-MLX

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-PV-MACaQ-3bit-MLX es una cuantizacion de 3 bits del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por el usuario goodmai. El checkpoint original es un modelo de lenguaje de NVIDIA con arquitectura hibrida nemotron_h que combina Mamba-2, atencion con Grouped-Query Attention y una capa de mezcla de expertos (MoE) de 128 expertos con activacion Squared-ReLU. El modelo base declara 30B parametros totales con 3B activos por token; el checkpoint safetensors de esta version cuantizada registra 23.862.312.704 parametros reales.

La relevancia de esta publicacion es practica: comprime el checkpoint BF16 original (63,16 GB) hasta 13,94 GB mediante la tecnica PV-MACaQ (Model Agnostic Calibrated Quantization, arXiv:2611.10649), lo que permite ejecutar un modelo de 30B en un Mac con 24 GB de memoria unificada. Para ello emplea el runtime Basalt sobre MLX y Metal, con kernels nativos de Walsh-Hadamard. Es, por tanto, una ficha orientada a inferencia en Apple Silicon, no a entrenamiento ni a despliegue en GPU convencional.

La ficha describe el checkpoint cuantizado y su modelo base cuando la informacion lo permite. Los datos de rendimiento proceden de la model card del autor y estan medidos en un Apple M4 Pro de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h: Mamba-2 + Grouped-Query Attention + MoE de 128 expertos con Squared-ReLU (relu2) |
| Parametros totales | 23.862.312.704 (segun safetensors del checkpoint); el modelo base se denomina 30B-A3B |
| Parametros activos | 3B (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PV-MACaQ 3-bit affine (g=64, B=64, alpha=0.75, pasos P/V alternos); el modelo base dispone de variante 8-bit affine (g=64) en mlx-community |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea la familia de arquitecturas nemotron_h, que combina capas de espacio de estado Mamba-2 con atencion de tipo Grouped-Query Attention y una capa MoE de 128 expertos con activacion Squared-ReLU (relu2). El checkpoint cuantizado conserva esa estructura: la model card indica que se cuantizaron 116 proyecciones 2D (Mamba-2, GQA y expertos compartidos) y 46 tensores 3D apilados de tipo SwitchLinear correspondientes a los expertos enrutados (128 expertos con fc1 y fc2). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO.

La innovacion tecnica esta en la cuantizacion, no en el entrenamiento. PV-MACaQ combina el equilibrio de canales de MACaQ (alpha = 0.75), una transformacion de Walsh-Hadamard por bloques de Sylvester de orden 64 y un refinamiento de codigos por descenso de coordenadas sobre la Hessiana (active-set). El proceso alterno de pasos P y V aplico 399.118.886 actualizaciones monotonas de escala y sesgo (P-step) y 608.748.454 inversiones discretas de codigo (V-step), usando la segunda potencia de la activacion ReLU cuadratica como calibracion de la Hessiana en los expertos enrutados. La verificacion de integridad de Basalt reporta intact = true y quantizationMode = "macaq". El runtime utiliza un kernel Metal nativo de Walsh-Hadamard de un solo simdgroup y sin barreras (macaq_single_simd_wht) junto con quantizedMM de Apple Silicon.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento aritmetico y algebraico basico, segun los resultados de la bateria Ladder to the Moon (algebra, fibonacci).
- Traduccion a varios idiomas: la prueba de translation etiqueta correctamente 3 de 3 idiomas objetivo.
- Resolucion de problemas numericos: raices de ecuaciones bicuadradas reales y complejas con residuo inferior a 1e-9, y calculo de factor de friccion de Colebrook con residuo inferior a 1e-5.
- Capacidad de generacion extensa: en la prueba lunar genero 6144 tokens manteniendo un ritmo de unos 83 tok/s.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; la prueba lunar sugiere dificultades para completar invariantes multiples.
- Capacidades multilingues: solo consta la prueba de traduccion; no hay lista de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un modelo de 30B-A3B en un Mac con 24 GB de memoria unificada, algo imposible con el checkpoint BF16 (63,16 GB) o el 8-bit (33,56 GB), que no caben en ese equipo.
- Asistente de desarrollo en portatil: usar Basalt para lanzar el modelo en local y generar explicaciones de codigo o documentacion tecnica sin conexion, con un TTFT medido de 0,124 s.
- Traduccion y etiquetado linguistico: aprovechar la prueba de translation superada para tareas de clasificacion de idioma o traduccion de textos cortos en local.
- Resolucion de ecuaciones y calculos de ingenieria: el modelo resuelve ecuaciones bicuadradas con residuo inferior a 1e-9 y el factor de friccion de Colebrook, adecuado para asistencia en calculos de ingenieria civil o mecanica de fluidos.
- Prototipado de agentes con contexto largo: con una tasa de generacion de unos 92 tok/s y capacidad de generar 6144 tokens, sirve para experimentar con cadenas de razonamiento largas en local antes de pasar a infraestructura mayor.
- Demos y evaluacion de tecnicas de cuantizacion: el checkpoint permite reproducir la bateria Ladder to the Moon y comparar PV-MACaQ frente a otras cuantizaciones en el mismo hardware.
- Educacion e investigacion: ejecutar un MoE hibrido Mamba-2 + GQA en un equipo de consumo para estudiar su comportamiento sin acceso a GPU de datacenter.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Apple M4 Pro de 24 GB:

| Checkpoint | Cuantizacion | Tamano | Velocidad de decodificacion | TTFT | Memoria activa | Ladder to the Moon |
|---|---|---:|---:|---:|---:|---:|
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | BF16 | 63,16 GB | OOM en 24 GB | — | > 24 GB | — |
| mlx-community/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-8bit | 8-bit affine (g=64) | 33,56 GB | OOM residente en 24 GB | — | > 24 GB | — |
| goodmai/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-PV-MACaQ-3bit-MLX | PV-MACaQ 3-bit | 13,94 GB | 92,91 tok/s | 0,124 s | 13.275 MB | 3/5 |

Desglose de la bateria Ladder to the Moon (3/5 escalones superados, calentamiento 3/3):

| Etapa | Veredicto | Tokens | Velocidad | Detalle |
|---|---|---:|---:|---|
| algebra | PASS | 173 | 68,7 tok/s | x = 5 |
| fibonacci | PASS | 398 | 81,9 tok/s | fibonacci(10,20,30) = [55, 6765, 832040] |
| translation | PASS | 82 | 73,5 tok/s | 3/3 idiomas objetivo etiquetados |
| biquad-real | PASS | 182 | 74,7 tok/s | 5/5 casos, incluidos vacio, repetido y raices cero |
| biquad-complex | PASS | 386 | 82,6 tok/s | 4 casos x 4 raices, residuo < 1e-9 |
| fourier | FAIL | 885 | 84,6 tok/s | f(x)=x: b_1=-2,0000, se esperaba 2,0000 |
| pump | PASS | 1784 | 86,6 tok/s | 3/3 casos, residuo de Colebrook < 1e-5 |
| lunar | FAIL | 6144 | 83,4 tok/s | 4/6 invariantes; falta frenado lunar y aterrizaje suave |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13.275 MB de memoria activa medidos en inferencia con el checkpoint de 13,94 GB.
- GPU recomendadas: Apple M4 Pro de 24 GB (medido). No hay datos de otros chips.
- Cabe en GPU de consumo: si, en Apple Silicon con al menos 24 GB de memoria unificada; no cabe en GPUs NVIDIA de 24 GB con los runtimes habituales segun la informacion disponible.
- Opciones de despliegue: Basalt (runtime especifico sobre MLX y Metal) con el comando `basalt run goodmai/...`; tambien existe un Space de Hugging Face (run-with-basalt) para ejecutarlo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 92,91 tok/s de media (min 92,47, max 93,51, desviacion 0,44) y TTFT de 0,124 s (desviacion 0,000) en M4 Pro de 24 GB, con 64 tokens de generacion y 3 iteraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-PV-MACaQ-3bit-MLX | 23,86B totales / 3B activos | no disponible | 13,94 GB | openmdw-1.1 | MLX/Basalt, Apple Silicon |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | 63,16 GB | openmdw-1.1 | BF16, requiere > 24 GB |
| mlx-community/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-8bit | 30B totales / 3B activos | no disponible | 33,56 GB | no disponible | MLX, no cabe en 24 GB |

No se dispone de datos de rendimiento de benchmarks estandar para comparar con modelos de otros desarrolladores.

## Limitaciones y advertencias

- El checkpoint es una cuantizacion de 3 bits: la perdida de precision es apreciable. En la bateria del autor falla la prueba de Fourier (signo invertido en el coeficiente) y no completa los invariantes de la prueba lunar.
- Riesgo de alucinacion y de errores de calculo en tareas de razonamiento largo o con multiples pasos, como muestra el fallo en la etapa lunar con 6144 tokens generados.
- La informacion sobre idiomas soportados no esta disponible; no se debe asumir cobertura multilingue amplia.
- La longitud de contexto no esta documentada, lo que impide planificar cargas con ventanas largas.
- Licencia openmdw-1.1: es necesario revisar sus terminos (enlace en la model card) antes de cualquier uso comercial; la etiqueta de Hugging Face figura como "other".
- Solo se documenta ejecucion mediante Basalt sobre MLX y Metal; no hay soporte verificado para vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue en servidores GPU.
- Los datos de rendimiento proceden de un unico equipo (Apple M4 Pro de 24 GB) y de la model card del autor; no hay validacion independiente.
- El checkpoint tiene 84 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-PV-MACaQ-3bit-MLX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Paper de MACaQ: https://arxiv.org/abs/2611.10649
- Repositorio Basalt: https://github.com/goodmai/basalt
- Sitio web de Basalt: https://bas-alt.vercel.app
- Space para ejecutar con Basalt: https://huggingface.co/spaces/goodmai/run-with-basalt?model=goodmai%2FNVIDIA-Nemotron-3.5-Lightning-30B-A3B-PV-MACaQ-3bit-MLX
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
