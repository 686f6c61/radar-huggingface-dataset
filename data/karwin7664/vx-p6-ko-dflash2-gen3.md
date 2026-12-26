# karwin7664/vx-p6-ko-dflash2-gen3

## Resumen

vx-p6-ko-dflash2-gen3 es un borrador especulativo paralelo DFlash2 de 5 capas y 603 millones de parámetros, desarrollado por el usuario karwin7664 y publicado en Hugging Face. No es un modelo de lenguaje generativo independiente: es un drafter que se acopla a Qwen3.8-Flash-Next (y a su variante no censurada orcarouter/Qwen3.8-Flash-Next-Uncensored) para proponer bloques de hasta 16 tokens futuros en una única pasada de denoising paralelo, acelerando la decodificación especulativa del modelo objetivo.

El modelo lee las activaciones (hidden states) de cinco capas intermedias del objetivo, concretamente las capas 5, 15, 25, 35 y 45, y genera propuestas que el modelo objetivo verifica después de forma exacta, con cero discrepancias. Está optimizado para coreano, inglés, código y salida estructurada, y se integra con el motor VoltaXceed orientado a GPU Volta (V100 y Titan V) mediante una especulación híbrida que combina el módulo MTP oficial del objetivo con DFlash2. Con 652 descargas, un repositorio de 1,2 GB y datos de rendimiento publicados, es relevante para equipos que sirvan Qwen3.8-Flash-Next en hardware Volta y busquen mejorar el throughput sin añadir GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2, borrador especulativo paralelo de 5 capas con taps de hidden state del modelo objetivo (capas 5, 15, 25, 35 y 45); block_size = 16 |
| Parametros totales | 603.065.600 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el drafter trabaja sobre el contexto del modelo objetivo Qwen3.8-Flash-Next) |
| Tipos de cuantizacion | Q8_0 en tiempo de ejecucion (runtime quantization) con vocabulario reducido vocab64k_ko_en.txt |
| Idiomas soportados | ko (coreano), en (ingles) |
| Licencia | qwen-community-1.0 (etiquetada como other) |
| Formato de pesos | safetensors; repositorio de 1,2 GB |

## Arquitectura y entrenamiento

vx-p6-ko-dflash2-gen3 implementa la arquitectura DFlash2, un drafter especulativo que en lugar de predecir tokens de forma autoregresiva uno a uno, consume las representaciones internas de cinco capas intermedias del modelo objetivo (L5, L15, L25, L35 y L45) y predice simultaneamente hasta 16 tokens futuros en una sola pasada paralela. Segun la model card, una pasada tarda aproximadamente 1,4 ms en una V100 con cuantizacion Q8_0 en tiempo de ejecucion y el vocabulario vocab64k_ko_en.txt. Se complementa con el modulo MTP de una sola capa del modelo objetivo, que gestiona continuaciones cortas (d = 1..2), y con la tecnica Layer-45 Early-Tap Streaming de VoltaXceed, que solapa la ingesta de contexto de DFlash2 con las capas 46 y 47 del objetivo con un adelanto de unos 0,99 ms y una tasa de acierto declarada del 100 %.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO. El modelo deriva de Qwen/Qwen3.8-Flash-Next y orcarouter/Qwen3.8-Flash-Next-Uncensored y esta optimizado declaradamente para coreano, ingles, codigo y salida estructurada. Toda propuesta del drafter se valida con verificacion exacta contra el modelo objetivo, de modo que la decodificacion especulativa no altera la distribucion de salida: los datos publicados reportan 0 discrepancias.

## Capacidades

- Prediccion especulativa paralela de hasta 16 tokens futuros por pasada (block_size = 16).
- Decodificacion especulativa asistida en chino, coreano, inglés y codigo, con enfasis en coreano e ingles.
- Integracion con el modulo MTP oficial del objetivo para especulacion hibrida (MTP para pasos cortos, DFlash2 para bloques largos).
- Verificacion exacta contra el modelo objetivo (0 discrepancias declaradas).
- Soporte de cuantizacion en tiempo de ejecucion Q8_0 en GPU Volta.
- Compatible con los motores de la familia Xceed: CUDAXceed, VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed.
- No es un modelo conversacional: no dispone de capacidades propias de generacion de texto, razonamiento, tool calling ni agentes; su funcion es exclusivamente acelerar inferencia del modelo objetivo.
- No dispone de vision, audio ni modo de razonamiento propio.

## Casos de uso

- Servicio de chat en coreano sobre Qwen3.8-Flash-Next: usar vx-p6-ko-dflash2-gen3 como drafter en VoltaXceed para servir conversaciones multi-turno en coreano con mayoria de tokens generados a mayor throughput, apropiado porque esta optimizado para coreano y verifica exactamente contra el objetivo.
- Generacion de codigo asistida en produccion: acoplar el drafter al objetivo para escribir codigo en coreano e inglés con aceleracion especulativa; los datos publicados muestran 305,6 tok/s en coreano de codigo frente a 282,4 tok/s con solo el MTP oficial.
- Salida estructurada (JSON, registros, plantillas): el drafter rinde especialmente en salida estructurada (359,0 tok/s en coreano estructurado frente a 324,2 tok/s con solo MTP), por lo que encaja en pipelines que generan respuestas con formato fijo.
- Despliegue en flotas de GPU Volta (V100): equipos con V100 NVLink pueden obtener hasta 2,78x de aceleracion frente a inferencia sin MTP, evitando invertir en hardware más nuevo.
- Inferencia de bajo presupuesto en servidores academicos: el drafter cuesta apenas 1,2 GB de pesos y se ejecuta en V100/Titan V, por lo que reduce la latencia de un servicio de Qwen3.8-Flash-Next sin añadir GPUs.
- Procesamiento por lotes de documentacion en coreano e inglés: tareas de reescritura, resumen o generacion de plantillas se benefician del bloque paralelo de 16 tokens en documentos largos donde la especulacion se amortiza.
- Comparacion y ajuste de motores especulativos: servir como referencia de drafter DFlash2 en pruebas A/B frente a mtp.vxd, san-digital-dflash2 e incoai-dflash2 en un motor compatible.

## Benchmarks y rendimiento

Datos en la tabla publicada en la model card (4+1 V100 NVLink a 1.053 MHz, 12 prompts, 512 tokens, relax 0.30, 0 discrepancias):

| Objetivo | Drafter | Total (tok/s) | Aceleracion vs sin MTP | Media coreano | Media ingles | Coreano prosa | Coreano codigo | Coreano estructurado |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Base | Sin MTP | 114,50 | 1,00x | 114,0 | 115,0 | 113,7 | 114,7 | 113,7 |
| Base | mtp.vxd oficial | 295,50 | 2,58x | 264,0 | 335,5 | 211,1 | 282,4 | 324,2 |
| Base | san-digital-dflash2 (B=16) | 289,77 | 2,53x | 278,2 | 302,4 | 228,5 | 287,2 | 341,7 |
| Base | incoai-dflash2 (B=16) | 317,38 | 2,77x | 284,8 | 358,4 | 230,4 | 299,2 | 350,6 |
| Base | vx-p6-ko-dflash2-gen3 | 318,64 | 2,78x | 290,7 | 352,5 | 234,7 | 305,6 | 359,0 |
| Uncensored | Sin MTP | 115,22 | 1,00x | 114,9 | 115,6 | 114,9 | 114,7 | 115,0 |
| Uncensored | mtp.vxd oficial | 297,48 | 2,58x | 276,5 | 321,9 | 219,8 | 293,9 | 254,1 |

Los datos para la variante Uncensored con DFlash2 y con los drafter publicos no aparecen completos en la informacion disponible. El drafter propio lidera la media coreana, la prosa, el codigo y la salida estructurada en el objetivo Base, mientras que incoai-dflash2 supera ligeramente la media inglesa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,2 GB, por lo que el drafter cabe en cualquier GPU con al menos 2 GB libres; la mayoria de la VRAM corresponde al modelo objetivo Qwen3.8-Flash-Next.
- GPU recomendadas: el entorno de pruebas documentado es 4+1 NVIDIA V100 con NVLink a 1.053 MHz; la familia Xceed declara soporte de sm_61 a sm_121a, incluyendo Titan V, Quadro RTX, A100, RTX 30/40/50, L40S, B200 y DGX Spark.
- Cabe en GPU de consumo: si, en tarjetas modestas siempre que el modelo objetivo quepa; el drafter por si solo es de 1,2 GB.
- Opciones de despliegue: VoltaXceed (objetivo nativo para V100), CUDAXceed (hub unificado) y los forks TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed. No se documenta soporte para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: una pasada paralela de DFlash2 tarda aproximadamente 1,4 ms en V100 con cuantizacion Q8_0; con la especulacion hibrida se alcanzan 318,64 tok/s de media en el objetivo Base y 290,7 tok/s en coreano (4+1 V100 NVLink).

## Comparativa con modelos similares

| Drafter | Tipo | Bloque | Aceleracion total (objetivo Base) | Media coreano | Ingles | Licencia / disponibilidad |
|---|---|---|---:|---:|---:|---|
| vx-p6-ko-dflash2-gen3 | DFlash2, 5 capas | 16 | 2,78x | 290,7 | 352,5 | qwen-community-1.0, publico |
| mtp.vxd oficial | MTP, 1 capa | secuencial | 2,58x | 264,0 | 335,5 | incluido con el objetivo |
| san-digital-dflash2 | DFlash2, 5 capas | 16 | 2,53x | 278,2 | 302,4 | publico (datos de la model card) |
| incoai-dflash2 | DFlash2, 5 capas | 16 | 2,77x | 284,8 | 358,4 | publico (datos de la model card) |

Los datos de los drafters de la comunidad provienen de la model card del autor y no se han verificado de forma independiente. No se dispone de comparativa con drafters de otros ecosistemas (por ejemplo, eagle o medusa para otros objetivos) en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion publicada sobre sesgos; al ser un drafter que hereda la distribucion del objetivo, cualquier sesgo de Qwen3.8-Flash-Next o de la variante uncensored se traslada a la salida verificada.
- Riesgo de alusion: la verificacion exacta contra el objetivo elimina el riesgo de que las propuestas erroneas del drafter lleguen al usuario; el riesgo residual depende del modelo objetivo, no del drafter.
- Limitaciones de contexto e idioma: el drafter esta especializado en coreano e ingles y en los dominios codigo y salida estructurada; el rendimiento en otros idiomas puede degradarse y no esta documentado.
- Restricciones de licencia: qwen-community-1.0 (etiqueta "other") impone condiciones de uso comunitario; conviene revisar el archivo LICENSE antes de uso comercial. La dependencia de Qwen3.8-Flash-Next y su variante uncensored implica cumplir ademas las licencias de los modelos objetivo.
- Caveat de produccion: el drafter no es autonomo; requiere un motor compatible de la familia Xceed (no hay soporte documentado en vLLM, TGI, llama.cpp ni Ollama). Los resultados publicados se obtuvieron en un entorno muy concreto (4+1 V100 NVLink) y con una cuantizacion especifica; deben reproducirse en el hardware objetivo.
- Los datos de comparacion frente a otros drafters proceden del propio autor y no cuentan con verificacion independiente.
- El vocabulario se restringe a vocab64k_ko_en.txt, disenado para coreano e ingles; usarlo con otros idiomas puede penalizar la tasa de acierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base no censurado: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (V100/Titan V): https://github.com/wjsghk7664/VoltaXceed
- Simulador y configuracion interactiva de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta del autor en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
