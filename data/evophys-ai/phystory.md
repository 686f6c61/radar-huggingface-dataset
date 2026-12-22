# EvoPhys-AI/PhyStory

## Resumen

PhyStory es un modelo del mundo (world model) egocéntrico de 5.570 millones de parámetros desarrollado por EvoPhys AI, orientado a la generación de vídeo condicionada por visión y acción para IA encarnada (embodied AI). A diferencia de los modelos texto-a-vídeo convencionales, PhyStory no acepta prompts de texto: se condiciona exclusivamente mediante poses de cabeza 6DoF y esqueletos bimanuales de manos de 21 articulaciones, generando secuencias egocéntricas a 30 fps con `CFG = 1.0`.

Su innovación central es la gestión de memoria cronológica persistente: cada fragmento activo se condiciona sobre un historial no podado de hasta 2.048 observaciones archivadas a 2 fps (aproximadamente 17 minutos, más de 160.000 tokens a 480×640), mediante una arquitectura Delta–Sparse Hybrid DiT con 23 bloques de atención lineal exacta FlowDelta y 7 bloques de atención dispersa en bloques con enrutado de memoria. El modelo se destila además en una variante de streaming en tiempo real de 3 pasos (CausalStream) capaz de emitir fragmentos de 16 fotogramas cada 533,3 ms.

Es relevante porque aborda uno de los cuellos de botella de los world models para robótica y agentes encarnados: mantener coherencia visual y geométrica en horizontes de varios minutos sin heurísticas de solapamiento de cámara ni ventanas deslizantes, y hacerlo con un presupuesto de cómputo apto para bucles cerrados en tiempo real. Se publica bajo licencia Apache-2.0 con pesos en safetensors y código de inferencia con kernels CUDA/MUSA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Delta–Sparse Hybrid DiT (23 bloques FlowDelta de atención lineal exacta + 7 bloques de atención dispersa en bloques con enrutado de memoria), acoplada a un VAE 3D BF16 de Wan2.2-TI2V-5B |
| Parametros totales | 5.573.893.678 (1.453 tensores: 1.384 pesos BF16 y 69 parámetros FP32 de estado/compuerta FlowDelta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.048 observaciones archivadas a 2 fps (~17 min, >160.000 tokens a 480×640); en Streaming 5B, archivo paginado de dos niveles con M = 160 o 256 slots activos |
| Tipos de cuantizacion | No disponible (checkpoints publicados en BF16) |
| Idiomas soportados | No disponible (modelo sin condicionamiento por texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11,15 GB por checkpoint; 22,3 GB de tamaño total del repo) |

## Arquitectura y entrenamiento

PhyStory emplea un backbone DiT de 30 bloques que alterna 23 bloques FlowDelta de atención lineal exacta con 7 bloques de atención dispersa en bloques enrutada por memoria, eliminando por completo la atención densa. La memoria cronológica se archiva a 2 fps sin poda y se inyecta en cada fragmento activo de 30 fps, lo que evita las heurísticas de solapamiento de cámara y las ventanas deslizantes habituales en modelos de vídeo. El VAE 3D es el BF16 sin modificar de Wan-AI/Wan2.2-TI2V-5B.

Se publican dos checkpoints: PhyStory Base 5B, con horizonte K = 8 (32 fotogramas), 25 pasos de muestreo y `shift = 5.0`; y PhyStory Streaming 5B, destilado mediante CausalStream a 3 NFE (`σ = [1.0, 0.80, 0.34]`) con K = 4 (16 fotogramas, 533,3 ms) y un archivo paginado de dos niveles. Ambos operan con `CFG = 1.0`. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; el repositorio EvoPhys-AI/WMData contiene las herramientas de estandarización y curación de datos.

## Capacidades

- Generación de vídeo egocéntrico condicionada por pose de cabeza 6DoF y esqueletos bimanuales de manos de 21 articulaciones, sin prompts de texto.
- Memoria cronológica persistente de hasta 2.048 observaciones (~17 minutos) con coherencia a largo plazo en bucles cerrados.
- Streaming en tiempo real: la variante Streaming 5B emite fragmentos de 16 fotogramas cada 533,3 ms con 3 NFE.
- Modelado del mundo físico: geometría de objetos, contacto mano-objeto y dinámica de escena egocéntrica.
- Condicionamiento de acción directa (señales de movimiento de cabeza y manos) apto para políticas de IA encarnada.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües, al no existir interfaz de texto.
- No dispone de modo de razonamiento explícito ni de entrada de audio.

## Casos de uso

- Simulación de entornos para entrenamiento de políticas robóticas: el modelo genera observaciones egocéntricas realistas condicionadas por las acciones de cabeza y manos del agente, permitiendo entrenar políticas por refuerzo en un simulador neuronal con memoria de hasta 17 minutos.
- Teleoperación asistida y aumentada: dado un flujo de poses 6DoF y esqueletos de manos capturados con un dispositivo de seguimiento, PhyStory sintetiza la vista egocéntrica correspondiente para previsualización o generación de datos de demostración.
- Generación de datos sintéticos para visión egocéntrica: la variante Base 5B produce clips de 32 fotogramas con coherencia geométrica (0,793 en Object Geometry de WorldMemBench), útiles para aumentar datasets de manos y manipulación.
- Evaluación de modelos de mundo y benchmarks de memoria: el checkpoint Streaming 5B sirve como referencia reproducible en LotusTea-Bench (Memory Score 73,79) y WorldOracle para comparar políticas de memoria cronológica.
- Bucles cerrados en tiempo real sobre hardware de consumo o edge: la variante Streaming 5B, con 3 NFE y 533,3 ms por fragmento, está pensada para integrarse en pipelines de control donde la latencia de un fragmento condiciona la siguiente acción.
- Investigación en atención lineal y memoria a largo plazo: los bloques FlowDelta y el archivo paginado de dos niveles son componentes reutilizables para estudiar atención lineal exacta en modelos generativos de vídeo.
- Análisis de interacción mano-objeto en primera persona: la condición bimanual de 21 articulaciones permite generar contraejemplos controlados de agarre y contacto para estudiar el drift de contacto en rollouts prolongados.

## Benchmarks y rendimiento

| Benchmark | Metrica | PhyStory Base 5B | PhyStory Streaming 5B (3-NFE) | Baselines de referencia |
|---|---|---:|---:|---|
| LotusTea-Bench (649 casos de mano humana) | Memory Score ↑ | 73,77 | 73,79 | 54,79 (Seedance 2.0, Text-Control); 33,68 (GE-SIM 2B, Direct-Action); 3,31 (RynnWorld 5B, Visual-Signal) |
| WorldOracle Human Hand, Core (30 s) | Overall ↑ | 61,23 | 60,47 | 52,53 (JCV); 51,62 (OSCAR) |
| WorldOracle Human Hand, Long (~2 min) | Overall ↑ | 50,77 | 50,40 | 40,71 (OSCAR); 39,07 (JCV) |
| WorldMemBench (210 trayectorias) | Object Geometry ↑ | 0,793 | — | 0,761 (HY-WorldPlay 8B); 0,518 (Matrix-Game 3, 5B) |
| WorldMemBench | Object Appearance ↑ | 0,786 | — | 0,879 (HY-WorldPlay 8B) |
| LotusTea-Bench | Gate | 94,45 % | 97,23 % | — |
| LotusTea-Bench | M@P | 78,10 | 75,89 | — |
| LotusTea-Bench | LPIPS | 0,111 | 0,117 | — |
| LotusTea-Bench | MS-SSIM | 0,863 | 0,856 | — |
| WorldOracle | Visual | — | 35,34 (frente a 38,79 en Base) | — |

Protocolos: los resultados de Streaming 5B usan pesos de streaming sin adaptar con prefill exacto por fragmento a M = 256. LotusTea-Bench evalúa 649 casos por embodiment (1.947 instancias en tres embodiments; PhyStory se evalúa en los 649 de mano humana). WorldMemBench se evalúa zero-shot sobre Base 5B. WorldOracle se evalúa sobre 20 episodios de validación (4 tareas × 5 episodios) con un juez VLM oficial compartido.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint pesa 11,15 GB en BF16, por lo que la carga del backbone requiere al menos ~12 GB de VRAM; el VAE 3D BF16 de Wan2.2-TI2V-5B añade varios GB adicionales. No se ha publicado una estimación oficial de VRAM pico con activaciones y memoria cronológica.
- GPU recomendadas: no disponible de forma explícita en la información proporcionada; los kernels publicados son CUDA y MUSA, lo que implica GPUs NVIDIA y hardware MUSA (Moore Threads).
- Encaje en GPU de consumo: no confirmado por el autor. Con 11,15 GB de pesos BF16, el modelo no cabe en GPUs de 8 GB; en GPUs de 16 GB o más (por ejemplo, RTX 4080/4090) sería necesario verificar el pico de memoria con activaciones, que no está documentado.
- Opciones de despliegue: el código de inferencia, las definiciones del modelo y los kernels CUDA/MUSA están en el repositorio GitHub EvoPhys-AI/PhyStory. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la variante Streaming 5B emite 16 fotogramas cada 533,3 ms con 3 NFE, lo que equivale a 30 fps en régimen de streaming. La variante Base 5B usa 25 pasos de muestreo y su latencia no está documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria | Rendimiento (LotusTea Memory Score) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyStory Base 5B | 5,57 B | Hasta 2.048 observaciones (~17 min) | 73,77 | Apache-2.0 | Pesos abiertos en Hugging Face |
| PhyStory Streaming 5B | 5,57 B | Archivo paginado M = 160/256 slots | 73,79 | Apache-2.0 | Pesos abiertos en Hugging Face |
| Seedance 2.0 (Text-Control) | No disponible | No disponible | 54,79 | No disponible | Cerrado |
| GE-SIM 2B (Direct-Action) | ~2 B | No disponible | 33,68 | No disponible | No disponible |
| RynnWorld 5B (Visual-Signal) | ~5 B | No disponible | 3,31 | No disponible | No disponible |
| HY-WorldPlay 8B | ~8 B | No disponible | No disponible (Object Geometry 0,761; Object Appearance 0,879) | No disponible | No disponible |
| Matrix-Game 3 (5B) | ~5 B | No disponible | No disponible (Object Geometry 0,518) | No disponible | No disponible |

En WorldOracle Human Hand, PhyStory Base 5B obtiene 61,23 (Core, 30 s) y 50,77 (Long, ~2 min), frente a 52,53/39,07 de JCV y 51,62/40,71 de OSCAR.

## Limitaciones y advertencias

- Capacidad compacta de 5B: la tokenización de memoria de baja densidad (80 tokens de memoria frente a 300 tokens de fragmento por latente) y un backbone sin texto sacrifican texturas finas, texto pequeño y ángulos de cámara verticales pronunciados frente a modelos de 8B–33B o modelos de vídeo cerrados.
- La compresión a 3 NFE reduce la nitidez visual en rollouts de 2 minutos: WorldOracle Visual cae de 38,79 (Base) a 35,34 (Streaming).
- El archivado uniforme a 2 fps puede inframuestrear movimiento rápido sub-segundo entre fronteras de fragmento.
- Los rollouts en bucle cerrado de varios minutos sin reanclaje 3D externo acumulan deriva residual de pose y de contacto.
- El condicionamiento se limita a pose de cabeza 6DoF y esqueletos bimanuales de 21 articulaciones: no hay instrucciones en lenguaje, movimiento de cuerpo completo ni retroalimentación de fuerza o tacto.
- El prefill no amortizado del paso 0 escala linealmente con el número de slots activos O(N), lo que exige paginación con slots acotados o prefill amortizado en sesiones extendidas.
- No se dispone de datos sobre sesgos, alucinación en sentido textual ni comportamiento multilingüe, al no existir entrada de texto.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de sus términos; el VAE 3D procede de Wan-AI/Wan2.2-TI2V-5B y conviene verificar su licencia original antes de redistribuir pesos combinados.
- En el momento de la consulta el repositorio registra 0 descargas y 0 likes, por lo que no existe validación comunitaria independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/EvoPhys-AI/PhyStory
- Página del proyecto: https://evophys.com/models/phystory/
- Informe técnico: https://evophys.com/research/phystory/
- PDF del informe técnico: https://evophys.com/research/phystory/PhyStory.pdf
- GitHub (PhyStory): https://github.com/EvoPhys-AI/PhyStory
- GitHub (WMData): https://github.com/EvoPhys-AI/WMData
- LotusTea-Bench: https://github.com/EvoPhys-AI/LotusTea
- X (EvoPhys Team): https://x.com/EvoPhysTeam
- VAE 3D de referencia: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Licencia: https://huggingface.co/EvoPhys-AI/PhyStory/blob/main/LICENSE
- Contacto: contact@evophys.com
