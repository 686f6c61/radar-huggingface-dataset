# karwin7664/Qwen4-35B-A3B-KO-DFlash2-B16

## Resumen

Qwen4-35B-A3B-KO-DFlash2-B16 es un modelo drafter (borrador) de decodificación especulativa por difusión de bloques, destilado a partir de Qwen/Qwen4-35B-A3B y RadixArk/Qwen4-35B-A3B-Dflash2 por el autor karwin7664. No es un modelo generativo autónomo: es un componente auxiliar de 5 capas y 790 MB (81 tensores BF16) que propone bloques de hasta 16 tokens en paralelo para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B.

Su relevancia reside en que extiende el horizonte de bloque de `block_size = 8` a `block_size = 16`, lo que según la model card permite alcanzar un número esperado de tokens aceptados `E[τ] = 9.1–10.7` en cargas estructuradas y de código, con hasta 799,8 tok/s en estricto sin pérdida sobre `2× A100-SXM4-80GB` (4,2bpw, T=0,0, `--no-relax`) y 1.314 tok/s en modo por lotes C8. Está especializado en coreano e inglés y se distribuye con licencia Apache 2.0.

El modelo está pensado para ejecutarse en el ecosistema de motores de inferencia del autor (CUDAXceed y sus variantes por arquitectura como AmpereXceed), con soporte de copia cero en la misma GPU, selección compacta de cabecera de vocabulario (128K EN+KO o 64K KO) y compresión opcional Q4_0 en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2: drafter de difusión de bloques en paralelo de 5 capas (transformer con atención de ventana deslizante), `block_size = 16`, `H = 2048`, `intermediate = 6144`, 16 cabezas de atención, 2 cabezas KV, `sliding_window = 2048`, `target_layer_ids = [19, 23, 27, 31, 35]` |
| Parametros totales | 395.158.784 (según metadatos del Hub; 81 tensores BF16, 790 MB) |
| Parametros activos | no disponible (el drafter no es MoE; el modelo base Qwen4-35B-A3B sí lo es, pero no se detalla en la información) |
| Longitud de contexto | no disponible (ventana deslizante de 2048 en las capas del drafter) |
| Tipos de cuantizacion | BF16 nativo; compresión opcional Q4_0 en tiempo de ejecución (`VX_DFLASH2_Q4=2`) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (81 tensores BF16) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash2 de 5 capas que opera mediante difusión de bloques en paralelo: en lugar de predecir tokens de forma autorregresiva, propone un bloque completo de hasta 16 tokens candidatos que el modelo objetivo Qwen4-35B-A3B verifica. El drafter atiende a las activaciones de las capas `[19, 23, 27, 31, 35]` del modelo objetivo, con una dimensión oculta H = 2048, intermedio de 6144, 16 cabezas de atención, 2 cabezas KV y ventana deslizante de 2048. Incluye una selección compacta de vocabulario (128K para EN+KO o 64K para KO) que reduce el coste de la cabecera de salida.

Según la model card, se trata de un drafter destilado específicamente para Qwen4-35B-A3B (etiqueta `qwen4exp`) y para el motor AmpereXceed v0.3.0 o superior, dentro del ecosistema CUDAXceed. No se proporcionan detalles sobre el corpus de destilación, el número de tokens de entrenamiento, la composición de los datos ni si se emplearon técnicas de refuerzo como RLHF o DPO. La model card destaca la extensión del horizonte de bloque a B = 16 y la compatibilidad con Pure-PCIe Auto-TP (`--stages auto`) para repartir el trabajo entre varias GPU conectadas por PCIe.

## Capacidades

- Decodificación especulativa por difusión de bloques en paralelo con horizonte B = 16 para Qwen4-35B-A3B.
- Verificación de bloques de hasta 16 tokens candidatos contra el modelo objetivo, con modos de pérdida estricta (`--no-relax`) y con relajación.
- Selección automática de vocabulario compacto: 128K para inglés y coreano (`qwen4_enko_vocab128k_ids.txt`) o 64K para coreano (`qwen4_ko_vocab64k_ids.txt`).
- Soporte bilingüe coreano-inglés en la propuesta de tokens.
- Compresión opcional Q4_0 de los pesos del drafter en tiempo de ejecución.
- Copia cero en la misma GPU (sin GPU auxiliar) y soporte multi-GPU mediante Pure-PCIe Auto-TP.
- Ejecución en Linux y Windows sobre GPU Ampere (`sm_80` / `sm_86`), y sobre otras arquitecturas mediante los forks de CUDAXceed.
- Alto rendimiento en cargas estructuradas y de código, donde el horizonte de bloque se aprovecha más (`E[τ] = 9.1–10.7`).
- No es un modelo de propósito general: no genera respuestas por sí mismo ni soporta tool calling, agentes o razonamiento multi-paso de forma independiente.

## Casos de uso

- Aceleración de servidores de inferencia con Qwen4-35B-A3B: el drafter se carga junto al modelo objetivo en AmpereXceed v0.3.0 y reduce el coste por token generado al aceptar varios tokens por paso de verificación.
- Generación de código asistida: con `E[τ] = 9.1–10.7` en cargas de código y estructura, el drafter aprovecha el horizonte B = 16 para predecir bloques de tokens de código con alta tasa de aceptación.
- Despliegue en clústeres PCIe económicos: la integración con Pure-PCIe Auto-TP (`--stages auto`) permite repartir el modelo objetivo y el drafter entre varias GPU unidas por PCIe, sin requerir NVLink.
- Servicio de chat bilingüe coreano-inglés: la selección automática de vocabulario compacto (128K EN+KO o 64K KO) adapta la cabecera al idioma de la carga y reduce el coste de verificación.
- Inferencia en estaciones de trabajo con RTX 30 (Ampere): el soporte nativo de `sm_80`/`sm_86` en AmpereXceed permite usar el drafter en GPU de consumo de la generación Ampere junto al modelo objetivo cuantizado a 4,2bpw.
- Procesamiento por lotes de alta concurrencia: en modo C8 por lotes estructurado alcanza 1.314 tok/s según la model card, adecuado para pipelines de generación masiva de texto estructurado.
- Evaluación de técnicas de decodificación especulativa: útil para investigadores que comparan estrategias de borrador (B = 8 frente a B = 16) sobre una misma arquitectura objetivo.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de la model card, medidos en el motor AmpereXceed:

| Metrica | Valor | Condiciones |
|---|---|---|
| Tokens esperados aceptados E[τ] | 9,1–10,7 | Cargas estructuradas y de código |
| Throughput | 799,8 tok/s | `2× A100-SXM4-80GB`, 4,2bpw, T=0,0, `--no-relax` estricto sin pérdida |
| Throughput por lotes | 1.314 tok/s | Modo C8, carga estructurada por lotes |
| Tamano del drafter | 790 MB (81 tensores BF16) | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores miden la aceleración del drafter, no la calidad del modelo objetivo Qwen4-35B-A3B.

## Requisitos de hardware

- VRAM del drafter: 790 MB en BF16; aproximadamente 200 MB con compresión Q4_0 en tiempo de ejecución (`VX_DFLASH2_Q4=2`). La VRAM del modelo objetivo Qwen4-35B-A3B (4,2bpw en los ejemplos de la model card) se suma a esta cifra.
- GPU recomendadas: según la model card, `2× A100-SXM4-80GB` para las cifras de 799,8 tok/s; el ecosistema CUDAXceed cubre GPU NVIDIA desde `sm_61` hasta `sm_121a` (Volta, Turing, Ampere, Ada, Blackwell).
- Soporte nativo declarado: Ampere (`sm_80` / `sm_86`), es decir, A100, CMP 170HX, RTX 30 y T4 en el fork TuringXceed.
- GPU de consumo: sí, en RTX 30 (Ampere) mediante AmpereXceed; en RTX 40 y RTX 50 mediante AdaXceed y BlackwellXceed.
- Opciones de despliegue: AmpereXceed v0.3.0+ y forks CUDAXceed (`vx pull`, `vx serve`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Compatibilidad de sistema: Linux y Windows.
- Latencia y throughput: hasta 799,8 tok/s en el escenario indicado y 1.314 tok/s en modo C8 por lotes; no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DFlash2-B16 | Drafter DFlash2, B = 16 | 395.158.784 | ventana deslizante 2048; bloque de 16 tokens | Apache 2.0 | Hugging Face, 381 descargas |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash2 base (modelo padre) | no disponible | B = 8 según la model card | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo objetivo generativo | no disponible (35B totales, A3B activos por nombre) | no disponible | no disponible | Hugging Face |

La model card no incluye comparativas con otros drafters de decodificación especulativa (por ejemplo, EAGLE o Medusa) ni con otros motores de inferencia, por lo que no se dispone de datos comparativos adicionales.

## Limitaciones y advertencias

- No es un modelo generativo independiente: solo funciona como drafter acoplado a Qwen4-35B-A3B. Usarlo de forma aislada no produce texto útil.
- El rendimiento depende fuertemente del motor: la model card lo vincula a AmpereXceed v0.3.0+ y a los forks de CUDAXceed; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Soporte lingüístico limitado a coreano e inglés; no hay datos sobre otros idiomas.
- Sesgos y riesgo de alucinación: no se publica información sobre sesgos ni sobre tasas de error del drafter; en decodificación especulativa con relajación (`--no-relax` desactivado) la distribución de salida puede diferir de la del modelo objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B y el drafter paterno RadixArk/Qwen4-35B-A3B-Dflash2 tienen licencias no verificadas en esta ficha; conviene comprobar sus términos antes de un despliegue comercial.
- El modelo es de diciembre de 2026 (creado el 14 de diciembre de 2026, actualizado el 26 de diciembre de 2026) y tiene 0 likes y 381 descargas; el código y el modelo se presentan como experimentales (`qwen4exp`).
- Los repositorios asociados (CUDAXceed y forks) son del mismo autor y no se dispone de auditoría independiente de su código.
- La model card contiene enlaces y comandos propios que deben tratarse como documentación del autor, no como instrucciones verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DFlash2-B16
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter paterno: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Configurador y simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Paper, blog y demo: no disponibles en la información proporcionada.
