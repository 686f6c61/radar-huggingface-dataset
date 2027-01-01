# companyjupiter/Muse-Glimmer-1.5-30B-CUDA-SingleBin

## Resumen
Muse-Glimmer-1.5-30B-CUDA-SingleBin es un empaquetado comunitario no oficial del modelo denso Muse-Glimmer-1.5 30B de Meta Superintelligence Labs (licencia Apache-2.0), publicado por el usuario companyjupiter en Hugging Face. La propuesta no es un nuevo checkpoint, sino un paquete de pesos cuantizados de forma mixta con pérdida (13,528 GiB en total) acompanado de tres binarios CLI autonomos de entre 0,76 y 1,01 MB para Windows (CUDA), Linux (CUDA) y macOS Apple Silicon (Metal), que ejecutan el modelo sin Python, sin PyTorch, sin llama.cpp/ggml y sin CUDA Toolkit en tiempo de ejecucion.

El paquete incluye el modelo principal (modelo denso de 30B con cuantizacion mixta: 4 bits en atencion, embeddings y LM head, y MLP de clase 3 bits), un drafter especulativo companion de 5 capas y el tokenizador. Su relevancia practica es que permite ejecutar un modelo de 30B en una GPU consumer de 16 GB (RTX 4080) con una tasa medida de 37,8-38,4 tok/s en decodificacion base y de 79,88 a 136,15 tok/s con decodificacion especulativa activada, asi como en un Apple M6 de 12 nucleos con 32 GB de RAM unificada (9,1-11,1 tok/s base y 21,45-46,77 tok/s especulativo).

Se trata de una version preliminar de ingenieria: el propio autor advierte de que la calidad de la cuantizacion (perplejidad en WikiText-2 y divergencia KL frente al checkpoint BF16 original) no se ha medido todavia, y la compatibilidad de plataformas esta limitada a las arquitecturas CUDA sm_86 y sm_89 y a Metal 4 en macOS 26 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5 30B) + drafter especulativo companion de 5 capas |
| Parametros totales | 30B (modelo principal, denso); 5 capas en el drafter especulativo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta con perdida: 4 bits en atencion, embeddings y LM head; clase 3 bits en MLP. Tamano del banco: 13,528 GiB (model_bank.bin 11,87 GiB + draft_bank.bin 1,63 GiB) |
| Idiomas soportados | No disponible (la model card muestra ejemplos de codigo y chat en matematicas en coreano; no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio de "bank" binario (bank/model_bank.bin, bank/draft_bank.bin), no safetensors ni GGUF; se distribuye junto a binarios CLI ejecutables |

## Arquitectura y entrenamiento
El modelo original es un transformer denso de 30B parametros del linaje Muse-Glimmer-1.5 de Meta Superintelligence Labs, segun declara el campo base_model de la repo. El empaquetado incorpora ademas un drafter especulativo companion de 5 capas (draft_bank.bin, 1,63 GiB) que se usa para decodificacion especulativa en modo greedy: el modelo base propone y el drafter verifica tokens, con tasas de aceptacion medias de 3,53 a 5,91 tokens por paso medidos en RTX 4080 y de hasta 4,34x de velocidad en Apple M6.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO en la documentacion disponible. El autor indica explicitamente que la cuantizacion aplicada es una transformacion con perdida y que ni la perplejidad (WikiText-2) ni la divergencia KL frente al checkpoint BF16 original han sido evaluadas todavia. Los pesos se ofrecen en un banco binario propio con indices binarios de 38 KiB, sin dependencias de red ni de ejecucion externa: los binarios importan solo bibliotecas del sistema (ntdll/KERNEL32 en Windows, libc/libdl/ld-linux en Linux, frameworks Metal/Foundation/IOKit en macOS) y presentan cero simbolos de red o ejecucion segun la auditoria nm del autor.

## Capacidades
- Generacion de texto y chat conversacional en modo greedy (la model card no documenta modos de muestreo adicionales).
- Ejecucion de codigo y prompts de especificacion largos (probado con prompts de hasta 144 tokens y generaciones de hasta 96 tokens).
- Razonamiento matematico y chat multilingue (ejemplo medido con chat de matematicas en coreano).
- Decodificacion especulativa integrada con drafter de 5 capas, con resultados identicos al modo base en modo greedy (diferencia 0 tokens en las pruebas repetidas 3 veces).
- Ejecucion sin dependencias: sin Python, PyTorch, llama.cpp/ggml ni CUDA Toolkit en runtime.
- Gestion de memoria defensiva: salida limpia con codigo 2 ante arquitectura no soportada y codigo 3 ante VRAM/RAM insuficiente.
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de pensamiento: no disponibles.

## Casos de uso
- Inferencia local en estacion de trabajo con RTX 4080 16 GB: el paquete esta medido y verificado en esta GPU (CUDA sm_89), residente en VRAM completa, con 37,8-38,4 tok/s en decodificacion base y hasta 136,15 tok/s activando el drafter en prompts largos, por lo que sirve para asistentes de codigo locales sin infraestructura cloud.
- Prototipado rapido sin entorno de Python: los binarios de 0,76-1,01 MB permiten desplegar el modelo en maquinas donde no se puede instalar PyTorch ni CUDA Toolkit, util para entornos corporativos con requisitos de instalacion minimos.
- Asistencia de codigo con prompts de especificacion largos: el caso medido de prompt de 144 tokens y generacion de 64 tokens a 136,15 tok/s (3,58x sobre la base) encaja en tareas de autocompletado y reescritura de codigo con especificaciones extensas.
- Chat de matematicas en coreano desde Mac con Apple Silicon: el modo especulativo alcanza 23,17 tok/s en M6 con 32 GB de RAM unificada, adecuado para un asistente de resolucion de problemas matematicos en portatil.
- Evaluacion de cuantizacion mixta 4/3 bits: investigadores que quieran medir la degradacion (PPL, KL) de la cuantizacion lossy en un 30B frente al checkpoint BF16 Apache-2.0 original pueden usar este paquete como punto de partida reproducible.
- Despliegue en equipo con multiples sistemas operativos: un mismo banco de 13,528 GiB sirve para Windows, Linux y macOS, lo que simplifica la distribucion a equipos mixtos con binarios especificos de cada SO.

## Benchmarks y rendimiento

Rendimiento medido por el autor en RTX 4080 16 GB (Windows 11, CUDA sm_89, greedy, prompt <= 144t, generacion <= 96t, 3 repeticiones):

| Carga de trabajo | Prompt / Gen | Base (tok/s) | Especulativo (tok/s) | Ganancia | Aceptacion media | Diferencia greedy |
|---|---|---|---|---|---|---|
| Prompt de codigo corto | 29t / 64t | 38,25 (mediana) | 79,88 (mediana) | 2,09x | 3,53 | 0 |
| Prompt de especificacion largo | 144t / 64t | 38,00 (mediana) | 136,15 (mediana) | 3,58x | 5,91 | 0 |
| Chat de matematicas en coreano | 103t / 55t | 38,07 | 128,88 | 3,39x | 5,89 | 0 |
| Estres sostenido 10x | codigo / 96t | — | 62,08 promedio (61,67-63,48) | — | 2,57-2,83 | — |

Rendimiento medido en Apple M6 12 nucleos GPU, 32 GB de RAM unificada (macOS 27.3.1, Metal 4):

| Carga de trabajo | Base (tok/s) | Especulativo (tok/s) | Ganancia |
|---|---|---|---|
| Prompt de codigo corto | 9,1-11,1 | 21,45 (mediana) | — |
| Chat de matematicas en coreano | — | 23,17 | — |
| Prompt de especificacion largo | — | 43,50 (mediana, pico 46,77) | 4,34x |
| Estres sostenido 5x | — | 17,85 promedio | drift_toks=0 |

Tiempo de carga en RTX 4080 con NVMe 980 PRO: 10,47-17,24 s (3 repeticiones, dato parcial en la informacion disponible). No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; la perplejidad WikiText-2 y la divergencia KL frente al BF16 original quedan explicitamente sin medir.

## Requisitos de hardware
- VRAM estimada: los pesos ocupan 13,528 GiB (11,87 GiB del modelo principal mas 1,63 GiB del drafter); las pruebas en RTX 4080 16 GB con VRAM completa residente muestran vram_delta=0 B en estres sostenido 10x.
- GPU verificadas: RTX 4080 16 GB (Windows 11, CUDA sm_89) y Apple M6 12 nucleos GPU con 32 GB de RAM unificada (macOS 26+). GPU de arquitectura compatible pero no verificadas en vivo: RTX 4090, 4080 SUPER, 4060 Ti 16 GB (sm_89) y Apple M5/M6 Pro/Max de 24-128 GB.
- Compilado pero no ejecutado en vivo: RTX 3090 / 3090 Ti 24 GB (sm_86) y Linux x86_64 con glibc >= 2.28 (sm_86/sm_89).
- No soportadas en v1.0.1: RTX 5080 y 5090 (sm_120, sin CUBIN incluido), H100/H200 (sm_90), y cualquier GPU con <= 12 GB de VRAM (RTX 3080 10 GB, 3080 Ti 12 GB), con salida limpia por codigo 2 o 3. Apple M1-M4 o macOS < 26 no verificados (el drafter usa matmul2d de Metal 4 y puede fallar).
- Opciones de despliegue: exclusivamente los binarios CLI incluidos en la release (Windows PE, Linux ELF, macOS arm64); no hay soporte para vLLM, llama.cpp, Ollama, TGI ni formato GGUF.
- Latencia y throughput: 37,8-38,4 tok/s base y 79,88-136,15 tok/s especulativo en RTX 4080; 9,1-11,1 tok/s base y 21,45-46,77 tok/s especulativo en Apple M6; carga del banco en 10,47-17,24 s desde NVMe.
- Huella de los ejecutables: Windows 1.055.232 bytes, Linux 963.024 bytes, macOS 795.728 bytes; cero simbolos de red.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-CUDA-SingleBin (este) | 30B denso, cuantizacion mixta 4/3 bits | No disponible | 80-136 tok/s en RTX 4080 con especulativo; calidad sin medir | Apache-2.0 | Hugging Face, 0 descargas, 1 like |
| Muse-Glimmer-1.5 (checkpoint BF16 original, MetaSuperintelligenceLabs) | 30B denso | No disponible | No disponible | Apache-2.0 | Hugging Face (modelo base) |
| Otras builds cuantizadas del mismo modelo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se ha identificado en la informacion proporcionada ningun otro modelo comparable de la misma categoria con datos verificables para una comparacion cuantitativa; la unica alternativa documentada es el checkpoint BF16 original del que deriva este paquete, que no tiene tasas de rendimiento publicadas en esta ficha.

## Limitaciones y advertencias
- Calidad sin verificar: la cuantizacion es con perdida y el autor no ha medido perplejidad (WikiText-2) ni divergencia KL frente al BF16 original; debe tratarse como version preliminar de ingenieria hasta que se publiquen metricas de calidad.
- Pese al mismo resultado greedy en las pruebas (diferencia 0 tokens), no hay evaluacion de calidad en tareas reales; el estres sostenido 10x en RTX 4080 indica una aceptacion media menor (2,57-2,83) y el autor remite a una nota numerica no incluida en el extracto.
- Cobertura de hardware muy restringida: sin soporte para Blackwell (sm_120), Hopper (sm_90) ni GPUs de 12 GB o menos; Apple M1-M4 y macOS < 26 no verificados.
- Compatibilidad Linux y RTX 3090/3090 Ti solo compilada y auditada, no ejecutada en vivo; riesgo de fallos en produccion sobre esas plataformas.
- La implementacion es no oficial y no esta afiliada ni respaldada por Meta Platforms, Meta Superintelligence Labs, NVIDIA ni Apple.
- Uso comercial: la licencia Apache-2.0 del modelo base se declara, pero la cuantizacion y los binarios son un empaquetado comunitario; conviene revisar derechos de redistribucion de los binarios y del banco de pesos antes de un uso comercial.
- Idiomas soportados no declarados; solo existe evidencia empirica de ingles (prompts de codigo) y coreano (chat de matematicas), por lo que no se debe asumir soporte fiable de castellano.
- Longitud de contexto no publicada; las pruebas solo cubren prompts de hasta 144 tokens, sin evidencia de rendimiento con contextos largos.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas.
- No hay soporte documentado de tool calling, function calling ni agentes; la generacion se documenta en modo greedy.

## Enlaces
- Hugging Face (repo del paquete): https://huggingface.co/companyjupiter/Muse-Glimmer-1.5-30B-CUDA-SingleBin
- Modelo base en Hugging Face: https://huggingface.co/MetaSuperintelligenceLabs/Muse-Glimmer-1.5
- Otros enlaces (paper, blog, repositorio de codigo, demo): no disponibles en la informacion proporcionada.
