# jesdga/DeepSeek-V4.1-Flash-1017-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-Basalt es un empaquetado en formato propio `.basalt` del modelo DeepSeek-V4.1-Flash-1017 (arquitectura MoE, desarrollado por DeepSeek), preparado por el usuario jesdga para su motor de inferencia local Basalt. Basalt es un engine de inferencia para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic, diseñado para ejecutar modelos MoE grandes repartiendo expertos entre VRAM, una segunda GPU peer y RAM del sistema.

El repositorio publica tres packs autocontenidos (pesos, tabla Engram, proyector de visión, tokenizador y drafter DSpark): dos con cuantización Unsloth Dynamic V3.1 (UD-IQ1_M de 260 GB y UD-IQ2_XXS de 285 GB) y uno NVFP4 de 428 GB derivado del checkpoint de NVIDIA. El contexto máximo anunciado es de hasta 1.048.576 tokens y el modelo soporta visión, tool calling y modo de razonamiento con etiquetas think.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo (RTX 5090 + RTX 5060 Ti como peer), con decodificación especulativa integrada (DSpark) y cifras de rendimiento publicadas por el autor: hasta 179 tok/s en modo estructurado con el pack UD-IQ1_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; inferencia mediante motor Basalt |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-context`) |
| Tipos de cuantizacion | UD-IQ1_M, UD-IQ2_XXS (Unsloth Dynamic V3.1), NVFP4; proyector de visión en BF16, drafter DSpark en Q8_0, tabla Engram MXFP4 en el pack NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo, cuantización Unsloth y motor Basalt) |
| Formato de pesos | `.basalt` (packs autocontenidos: pesos, tabla Engram, proyector de visión, tokenizador y drafter DSpark) |

Tamaños de los packs:

| Fichero | Tamano | Expertos |
|---|---:|---|
| `DeepSeek-V4.1-Flash-1017-UD-IQ1_M.basalt` | 260 GB | UD-IQ1_M: más rápido, más parte del modelo cabe en RAM |
| `DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS.basalt` | 285 GB | UD-IQ2_XXS: más cercano a BF16, más lento cuando los expertos caen a disco |
| `DeepSeek-V4.1-Flash-1017-NVFP4.basalt` | 428 GB | NVFP4 (checkpoint de NVIDIA): requiere ~320 GB de RAM o más |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un MoE de DeepSeek. La model card del empaquetado no detalla el número de parámetros totales ni activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones del entrenamiento en esta ficha.

Lo que sí se documenta es la arquitectura del empaquetado para Basalt: cada pack incluye pesos, una tabla Engram, un proyector de visión en BF16, el tokenizador y un drafter DSpark en Q8_0. El motor Basalt no recuantiza los pesos: cada tensor se almacena tal como lo publica el GGUF de origen. La decodificación especulativa DSpark funciona por defecto en ventanas de 3 tokens, reteniendo los 32 expertos más enrutados de cada etapa (2,4 GB de VRAM); los tokens redactados se verifican, de modo que la salida es la del propio modelo. Se puede desactivar con `--spec 0`. El motor lee del fichero el formato de chat, la sintaxis de tool calling y el interruptor de razonamiento.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento con etiquetas think gestionado por el motor.
- Tool calling y function calling: el motor lee la sintaxis de llamadas a herramientas del propio fichero.
- Sesiones agénticas de varios pasos: el autor reporta sesiones largas de programación agéntica a ~85 tok/s de media.
- Visión: las imágenes se procesan con `--vision dynamic`, codificadas dentro del motor a partir del proyector incluido en el pack.
- Contexto largo de hasta 1.048.576 tokens.
- Decodificación especulativa integrada (DSpark) con verificación de tokens.
- API compatible con OpenAI y Anthropic expuesta por el servidor Basalt.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Programación agéntica local: el modelo puede mantener sesiones largas de edición de código con tool calling y contexto extenso; el autor reporta ~85 tok/s en sesiones agénticas de programación con DSpark activado, lo que lo hace viable para bucles de edición y ejecución de herramientas en local.
- Análisis de repositorios completos: con hasta 1.048.576 tokens de contexto, se pueden cargar ficheros y documentación de un proyecto grande en una sola ventana para tareas de revisión, refactorización o auditoría.
- Asistente con imágenes: gracias al proyector de visión incluido y a `--vision dynamic`, se pueden pasar capturas de pantalla, diagramas o documentos escaneados junto con preguntas de texto.
- Servidor local compatible con OpenAI/Anthropic: el motor expone una API compatible, de modo que clientes existentes (SDK de OpenAI, SDK de Anthropic) pueden apuntar al servidor local sin cambiar el código de aplicación.
- Evaluación de cuantizaciones en hardware de consumo: los packs UD-IQ1_M y UD-IQ2_XXS permiten comparar calidad (PPL, KLD, coincidencia top-1) y velocidad en una RTX 5090 con una RTX 5060 Ti como peer, útil para decidir el compromiso calidad/velocidad antes de desplegar.
- Despliegue con reparto VRAM/RAM/SSD: en máquinas con poca VRAM, el motor coloca los expertos que no caben en RAM del sistema o en disco; útil para prototipado en estaciones de trabajo con 121 GiB de RAM o más.
- Investigación sobre decodificación especulativa: el drafter DSpark es configurable (`--spec 0` lo desactiva) y los tokens se verifican, lo que permite medir el impacto de la especulación en throughput sin alterar la distribución de salida.

## Benchmarks y rendimiento

Calidad medida con `basalt-bench --quality` sobre 100 fragmentos de wikitext-2 (512 tokens cada uno), frente a una referencia BF16 en llama.cpp del modelo original (PPL de referencia 2,731 en las filas evaluadas), en RTX 5090 a 400 W + RTX 5060 Ti a 180 W como peer:

| Pack | PPL | KLD media | Mismo top-1 |
|---|---:|---:|---:|
| UD-IQ1_M | 3,033 | 0,278 | 83,88% |
| UD-IQ2_XXS | 3,107 | 0,241 | 85,15% |
| NVFP4 | no evaluado frente a BF16 | no evaluado | no evaluado |

Velocidad en un solo stream, RTX 5090 a 400 W + RTX 5060 Ti a 180 W como peer, en tokens/s, con DSpark activado (por defecto):

| Pack | Prosa | Estructurado | Chat | Prefill, prompt de 64K |
|---|---:|---:|---:|---:|
| UD-IQ1_M | 94 | 179 | 86 | 2.782 |
| UD-IQ2_XXS | 45 | 102 | 40 | 1.363 |

El pack NVFP4 no aparece en la tabla de velocidad: en la máquina de prueba (121 GiB de RAM) la mayoría de sus expertos se leen desde SSD y decodifica a 2,8 tok/s; el autor indica que necesita unos 320 GB de RAM para funcionar bien.

## Requisitos de hardware

- VRAM: el drafter DSpark consume 2,4 GB de VRAM; el resto de expertos se reparte entre una GPU Blackwell principal, opcionalmente una segunda GPU peer (`--gpu 0,1`) y RAM del sistema. No se publica una cifra mínima de VRAM para el modelo completo.
- GPU recomendadas: NVIDIA Blackwell (sm_120). La configuración de referencia del autor es RTX 5090 a 400 W + RTX 5060 Ti a 180 W como peer.
- RAM: el pack NVFP4 requiere aproximadamente 320 GB de RAM para evitar lecturas desde SSD; con 121 GiB de RAM decodifica a 2,8 tok/s.
- Almacenamiento: los packs ocupan 260 GB (UD-IQ1_M), 285 GB (UD-IQ2_XXS) y 428 GB (NVFP4).
- Motor de despliegue: Basalt 0.3.0 o superior para los packs UD-IQ1_M y UD-IQ2_XXS; Basalt 0.3.3 o superior para el pack NVFP4. Expone API compatible con OpenAI y Anthropic.
- Latencia y throughput: hasta 179 tok/s en modo estructurado con UD-IQ1_M y 102 tok/s con UD-IQ2_XXS; prefill de 2.782 tok/s y 1.363 tok/s respectivamente sobre un prompt de 64K.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos base comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Se puede comparar únicamente el empaquetado frente a las fuentes originales:

| Alternativa | Formato | Tamano | Motor | Licencia |
|---|---|---:|---|---|
| DeepSeek-V4.1-Flash-1017 (original, BF16) | safetensors/GGUF | no disponible | llama.cpp u otros | MIT |
| Unsloth DeepSeek-V4.1-Flash-1017-GGUF (UD-IQ1_M, UD-IQ2_XXS) | GGUF | no disponible | llama.cpp y compatibles | MIT |
| nvidia/DeepSeek-V4.1-Flash-1017-NVFP4 | NVFP4 | no disponible | no disponible | MIT |
| Este repositorio (Basalt) | `.basalt` | 260 / 285 / 428 GB | Basalt (Blackwell) | MIT |

## Limitaciones y advertencias

- El motor Basalt solo soporta GPUs NVIDIA Blackwell (sm_120); no es portable a otros motores ni a GPUs de generaciones anteriores.
- El pack NVFP4 necesita ~320 GB de RAM para rendir; con menos, el rendimiento cae drásticamente (2,8 tok/s con 121 GiB).
- Los packs UD-IQ1_M y UD-IQ2_XXS pierden calidad frente a BF16: PPL de 3,033 y 3,107 frente a 2,731 de referencia, con 83,88% y 85,15% de coincidencia top-1 respectivamente.
- El pack NVFP4 no ha sido evaluado frente a BF16 en la información disponible.
- La cuantización UD-IQ1_M prioriza velocidad y presencia en RAM sobre fidelidad; UD-IQ2_XXS es más fiel pero más lento cuando los expertos caen a disco.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación en la información proporcionada.
- La licencia MIT del modelo, de la cuantización Unsloth y del motor Basalt permite uso comercial, pero conviene verificar las condiciones del modelo base y del checkpoint NVFP4 de NVIDIA.
- El repositorio tiene 1.232,1 GB de tamaño total; descargar todos los packs requiere espacio de almacenamiento considerable.
- No se especifica el pipeline ni la tarea en la ficha de Hugging Face, y los idiomas figuran como no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jesdga/DeepSeek-V4.1-Flash-1017-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Cuantización Unsloth GGUF: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
- Documentación de DeepSeek-V4.1 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/deepseek41.md
- Página de precisión: https://github.com/jesdga95/basalt/blob/main/docs/precision/deepseek41.md
- Configuración de modelos y router: https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md
- Web del proyecto: https://basaltllm.com
