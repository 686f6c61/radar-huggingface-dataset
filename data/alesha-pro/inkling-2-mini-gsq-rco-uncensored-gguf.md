# alesha-pro/Inkling-2-Mini-GSQ-RCO-Uncensored-GGUF

## Resumen

Inkling 2 Mini GSQ-RCO Uncensored (GGUF) es un paquete de distribucion creado por el usuario alesha-pro que reune cuantizaciones GGUF del modelo Inkling 2 Mini de Thinking Machines, concretamente las versiones GSQ-RCO preparadas por ISTA-DASLab. El paquete anade, sobre el modelo base, un banco de direcciones de rechazo ("refusal directions") que permite activar un modo sin censura mediante un vector de control en tiempo de ejecucion, sin modificar los pesos.

El modelo original tiene 26.070.385.152 parametros segun los metadatos del Hub y una ventana de contexto completa de 262.144 tokens, segun la model card. El paquete incluye cuatro cuantizaciones (IQ3_S, IQ3_XXS, Q2_K_XL e IQ2_S), el proyector de vision en BF16, un drafter oficial DSpark en Q8_0 para decodificacion especulativa y los ficheros del tokenizador, con un tamano total de repositorio de 41,9 GB.

Su relevancia practica es que permite ejecutar el modelo completo, con vision y contexto de 256K, en una unica GPU de 24 GB (RTX 3090) mediante el motor Tundra v0.1.0, con un flujo de una sola bandera para alternar entre el comportamiento estandar y el modo sin censura. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos, segun la mencion a "MoE block" en la model card); detalles de capas y dimensiones no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, Q2_K_XL, IQ2_S (GGUF con imatrix); vision en BF16; drafter en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

La model card del paquete no describe en detalle la arquitectura del modelo base; unicamente menciona que los bloques MoE forman parte del grafo, ya que el banco de direcciones de rechazo se proyecta fuera del flujo residual despues de cada bloque MoE. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento.

La innovacion destacable de este paquete no es la arquitectura del modelo, sino el mecanismo de control en inferencia: el banco de direcciones de rechazo es un GGUF independiente de 885 KB que el motor Tundra proyecta fuera del flujo residual en la ventana de capas para la que fue ajustado. Los pesos permanecen intactos, de modo que quitar la bandera `--cvec` restaura el comportamiento original del modelo. Ademas, el paquete incorpora decodificacion especulativa mediante el drafter oficial DSpark en Q8_0 y un proyector de vision BF16, ambos integrados automaticamente por el script de configuracion.

## Capacidades

- Generacion de texto y conversational desde el endpoint compatible con OpenAI y Anthropic en `/v1`, con identificador de modelo `inkling`.
- Modo sin censura activable por bandera (`--cvec`) sin modificar los pesos, gracias a la proyeccion de direcciones de rechazo en tiempo de ejecucion.
- Capacidad de vision mediante el proyector multimodal BF16 (`mmproj`), incluido en el pack.
- Razonamiento con control de esfuerzo (`reasoning_effort`), segun el ejemplo de la model card.
- Ventana de contexto completa de 262.144 tokens mediante `--max-context 262144`.
- Decodificacion especulativa con el drafter oficial DSpark Q8_0, que acelera la generacion.
- Cuantizaciones multiples con imatrix: IQ3_S, IQ3_XXS, Q2_K_XL e IQ2_S, para ajustar memoria y calidad.
- Interfaz web de chat integrada en el servidor Tundra (puerto 8080).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en workstation con una sola RTX 3090 (24 GB): el pack esta disenado para ejecutar los quants IQ3_XXS (11,7 GB con vision y drafter incluidos) o IQ3_S en memoria de 24 GB, con 125-131 tok/s en decodificacion simple.
- Documentos largos de hasta 256K tokens: permite resumir, buscar o analizar contratos, informes o codebases completas en una sola pasada gracias a `--max-context 262144`.
- Atencion automatizada multimodal: el proyector BF16 integrado permite atender consultas con imagenes (tickets, capturas, documentos escaneados) a traves del nivel de chat del servidor.
- Investigacion sobre direcciones de rechazo y abliteracion: el formato de banco de direcciones separado (885 KB por quant) facilita estudiar el efecto de la intensidad del vector (`:1.0`) sin reentrenar.
- Despliegue de servicio semantica OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes sin cambiar codigo, usando el identificador `inkling`.
- Desarrollo de agentes con razonamiento controlado: el parametro `reasoning_effort` permite alternar entre respuestas directas y reasoning profundo segun la tarea.
- Evaluacion de cuantizacion: el pack contiene cuatro quants distintos del mismo modelo con el mismo proyector y drafter, lo que habilita comparativas de degradacion y memoria de forma controlada.

## Benchmarks y rendimiento

La model card incluye datos de rendimiento medidos en el motor Tundra sobre una RTX 3090 a 300 W:

| Metrica | Valor |
|---|---|
| Decodificacion simple | 125-131 tok/s |
| Decodificacion con drafter DSpark | 183-231 tok/s |
| Prefill | 2.511-2.572 tok/s |
| Memoria del quant IQ3_XXS con vision y drafter | 11,7 GB |
| Tamano del banco de direcciones de rechazo | 885 KB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: el quant por defecto IQ3_XXS ocupa 11,7 GB en total (pesos, vision, drafter y tokenizador); los quants restantes IQ3_S, Q2_K_XL e IQ2_S estan incluidos en el pack, pero sus tamanos individuales no estan detallados en la informacion disponible.
- GPU recomendadas: la model card indica que el pack esta disenado para una unica RTX 3090 (24 GB) y menciona tarjetas `sm_86` como RTX 30 series y RTX A6000. No se proporciona informacion sobre H100, A100 ni RTX 4090 en la model card.
- Cabe en GPU de consumo: si, segun la model card, en una RTX 3090 con el quant por defecto.
- Opciones de despliegue: el pack esta publicado especificamente para el motor Tundra v0.1.0 (binarios Linux x86_64 y Windows 10/11 x64 con CUDA 12.8), con interfaz web y endpoint compatible con OpenAI/Anthropic. No se detallan otros motores en la model card.
- Latencia y throughput: 125-131 tok/s en decodificacion simple, 183-231 tok/s con el drafter DSpark y 2.511-2.572 tok/s de prefill en una RTX 3090 a 300 W.
- Requisitos de software: driver NVIDIA reciente, Python 3.10+ y runtime de CUDA 12.8; Linux con glibc 2.34+ o Windows 10/11 x64.
- Contexto: el perfil generado arranca en 8K tokens por rapidez y se amplia a 262.144 con `--max-context 262144`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini GSQ-RCO Uncensored (GGUF) | 26.070.385.152 | 262.144 | Apache 2.0 | Hugging Face (este repo) |
| Inkling 2 Mini (thinkingmachines) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Inkling 2 Mini GSQ-RCO (ISTA-DASLab) | no disponible | no disponible | no disponible | Hugging Face (quants base) |

## Limitaciones y advertencias

- El modo sin censura elimina direcciones de rechazo en tiempo de ejecucion; el contenido generado queda bajo responsabilidad del usuario y puede incluir material no filtrado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks en la informacion disponible.
- Los cuants IQ2_S y Q2_K_XL, al ser de 2 bits, pueden degradar la calidad respecto a IQ3_S o al modelo en BF16; no se incluyen datos de KLD en la informacion proporcionada.
- No se especifican los idiomas soportados; la model card esta redactada en ingles y no documenta calidad multilingue.
- El pack esta orientado al motor Tundra v0.1.0 con binarios solo para Linux x86_64 y Windows x64 con CUDA 12.8; otros entornos requieren verificar compatibilidad de los GGUF por separado.
- La ventana completa de 262.144 tokens no esta activada por defecto (el perfil arranca en 8K); su uso puede aumentar de forma notable el consumo de VRAM.
- Aunque la licencia declarada es Apache 2.0, la model card no detalla condiciones adicionales de uso comercial; convien revisar tambien la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de produccion.
- Las medidas de rendimiento provienen del motor Tundra; el rendimiento en otros motores no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alesha-pro/Inkling-2-Mini-GSQ-RCO-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Quants base GSQ-RCO: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Motor Tundra: https://github.com/alesha-pro/Tundra
- Release Tundra v0.1.0: https://github.com/alesha-pro/Tundra/releases/tag/v0.1.0
- Binario Linux x86_64 CUDA 12.8: https://github.com/alesha-pro/Tundra/releases/download/v0.1.0/tundra-0.1.0-linux-x86_64-cuda12.8.tar.gz
- Binario Windows x86_64 CUDA 12.8: https://github.com/alesha-pro/Tundra/releases/download/v0.1.0/tundra-0.1.0-windows-x86_64-cuda12.8.zip
