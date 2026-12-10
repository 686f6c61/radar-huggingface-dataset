# kaushikvira/Qwen3.8-27B-nvfp4full-dflash2-NInfer

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un artefacto de inferencia empaquetado en formato `.ninfer` para el motor NInfer. Se trata de la cuantización NVFP4 (4 bits en pesos y activaciones, w4a4) del modelo multimodal Qwen3.8-27B del equipo Qwen (Alibaba Cloud), a la que se le ha injertado el módulo de decodificación especulativa DFlash2 desarrollado por z-lab. El resultado es un único fichero de 19,14 GiB que integra pesos base, cabezal de predicción multi-token (MTP) y el drafter especulativo, pensado para ejecutarse en una única GPU de consumo.

La relevancia de esta ficha reside en que demuestra el estado del arte en compresión agresiva para hardware Blackwell: se pasa de un modelo de 27 000 millones de parámetros en BF16 (aproximadamente 54 GB) a menos de 20 GB, manteniendo la modalidad imagen-texto y añadiendo aceleración por decodificación especulativa. El artefacto es byte a byte idéntico en sus tensores base a la conversión original de cometkim; la aportación de kaushikvira es el injerto del módulo DFlash2 en codificación W8G32_F16S/BF16.

Conviene subrayar que este repositorio es un contenedor de pesos, no una model card de capacidades: no documenta el entrenamiento, los idiomas ni los benchmarks del modelo subyacente. Todo lo relativo a arquitectura y rendimiento del Qwen3.8-27B original queda fuera del alcance de la información disponible y se marca como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) Qwen3.8-27B, cuantizado NVFP4 con módulo DFlash2 de decodificación especulativa |
| Parametros totales | 27 000 millones (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32 768 tokens en el ejemplo de CLI del autor; máximo real no disponible |
| Tipos de cuantizacion | NVFP4 full (w4a4) en pesos base; drafter DFlash2 en W8G32_F16S (matrices) y BF16 (normas, conv bases, codebooks) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario del motor NInfer), 1 fichero de 20 550 864 896 bytes (19,14 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer multimodal de 27 000 millones de parámetros que procesa entradas de imagen y texto. Sobre él se aplica una cuantización NVFP4 completa (pesos y activaciones a 4 bits con escalas de bloque), generada originalmente por unsloth y convertida al formato NInfer por cometkim. El artefacto conserva el módulo MTP (multi-token prediction) del modelo original, aunque en modo `--spec dflash2` queda en estado de validación y no se usa para generar.

La innovación técnica del repositorio es el injerto del drafter DFlash2 de z-lab: 66 objetos (21 matrices en W8G32_F16S y 45 tensores BF16 para normas, bases de convolución y codebooks del selector) añadidos mediante la herramienta `graft_dflash2_w8.py`. Los 1 259 tensores base se copian sin recodificar, de modo que la identidad de pesos `qwen3.8-27b/nvfp4full` se preserva. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), heredado del modelo base multimodal.
- Decodificación especulativa mediante el módulo DFlash2, que acelera la generación al proponer tokens candidatos verificados por el modelo objetivo.
- Predicción multi-token (MTP) presente en el artefacto, aunque inactiva bajo el perfil `--spec dflash2`.
- Ejecución en GPU Blackwell de consumo (RTX 5090, `sm_120a`) gracias a la cuantización NVFP4.
- Soporte de tool calling, agentes, razonamiento matemático o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo multimodal de 27B en una única RTX 5090: el artefacto de 19,14 GiB cabe en los 32 GB de VRAM de la tarjeta, permitiendo asistentes de imagen-texto sin infraestructura de centro de datos.
- Prototipado de pipelines de visión-lenguaje en estaciones de trabajo: investigadores que necesiten describir imágenes, responder preguntas sobre capturas o extraer información de documentos pueden servirse del modelo con el motor NInfer y contexto de 32 768 tokens.
- Evaluación de decodificación especulativa: el repositorio sirve como banco de pruebas para medir la ganancia de throughput del drafter DFlash2 frente a la generación autoregresiva estándar en hardware Blackwell.
- Investigación en cuantización NVFP4: al preservar los tensores base byte a byte respecto a cometkim v1, permite comparar el efecto del injerto DFlash2 aislando la variable de codificación del drafter.
- Generación de código y texto técnico en local: aunque no se documentan benchmarks, el modelo base de 27B es adecuado para tareas de completado y explicación de código en entornos con requisitos de privacidad, sin enviar datos a la nube.
- Reproducibilidad de artefactos: el SHA-256 y el informe de injerto incluidos permiten verificar la cadena de procedencia en auditorías de modelos cuantizados, un caso de uso relevante para equipos de compliance de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 19,14 GiB; se necesita margen adicional para el contexto KV y buffers de ejecución, por lo que se recomienda una GPU con al menos 24 GB, siendo 32 GB el objetivo de diseño.
- GPU recomendada: NVIDIA GeForce RTX 5090 (`sm_120a`) es el único hardware explícitamente soportado por el autor.
- GPU de consumo: sí, en RTX 5090. No se garantiza compatibilidad con generaciones anteriores (Ada, Ampere) porque NVFP4 requiere Blackwell.
- Sistema operativo: Linux de 64 bits.
- Toolkit: CUDA 13.1 o superior.
- Motor de despliegue: NInfer, en la bifurcación de kaushikvira (`main` = upstream `487f8977` + commit `2eb59dbc`) o upstream master posterior a `385b30ce` con el registro del perfil `qwen3.8-27b/nvfp4full`. El upstream `Neroued/ninfer` por sí solo no registra dicho perfil.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo ni de aceptación del drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| kaushikvira/Qwen3.8-27B-nvfp4full-dflash2-NInfer | 27B | 32 768 (ejemplo) | NVFP4 + DFlash2 W8G32/BF16 | Apache-2.0 | RTX 5090 |
| cometkim/Qwen3.8-27B-nvfp4full-NInfer | 27B | no disponible | NVFP4 | Apache-2.0 | RTX 5090 |
| gpillon/Qwen3.8-27B-nvfp4full-dflash2-NInfer | 27B | no disponible | NVFP4 + drafter NVFP4 weight-only | Apache-2.0 | RTX 5090 |
| unsloth/Qwen3.8-27B-NVFP4 | 27B | no disponible | NVFP4 | Apache-2.0 | Blackwell |

La diferencia clave frente a gpillon es la codificación del drafter: W8G32_F16S/BF16 en este repositorio frente a NVFP4 weight-only en el suyo, lo que los hace no intercambiables. Frente a cometkim, la única diferencia es la presencia del módulo DFlash2.

## Limitaciones y advertencias

- Artefacto no portable: el formato `.ninfer` solo lo carga el motor NInfer; no es utilizable con vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de una bifurcación: requiere el fork de kaushikvira o un upstream con el registro del perfil `nvfp4full`, lo que añade riesgo de mantenimiento.
- Incompatibilidad entre artefactos: no se puede mezclar con el drafter NVFP4 de gpillon; los bytes del módulo especulativo difieren.
- Hardware restringido: solo RTX 5090 con CUDA 13.1 o superior; no hay soporte documentado para A100, H100 ni GPUs de generaciones anteriores.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre la calidad de la cuantización.
- Sin datos de sesgos, alucinación ni evaluación multilingüe: la model card no documenta ninguna de estas dimensiones.
- Trazabilidad parcial: se conservan SHA-256 e informe de injerto, pero no hay evaluación de la degradación introducida por NVFP4 frente al BF16 original.
- Repositorio de bajas descargas (18) y pocos likes (3): comunidad reducida, menor probabilidad de soporte ante incidencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaushikvira/Qwen3.8-27B-nvfp4full-dflash2-NInfer
- Contenedor v3: https://huggingface.co/kaushikvira/Qwen3.8-27B-nvfp4full-dflash2-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantización de origen: https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4
- Conversión NInfer original: https://huggingface.co/cometkim/Qwen3.8-27B-nvfp4full-NInfer
- Drafter especulativo: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Artefacto alternativo con drafter NVFP4: https://huggingface.co/gpillon/Qwen3.8-27B-nvfp4full-dflash2-NInfer
- Motor NInfer (upstream): https://github.com/Neroued/ninfer
- Bifurcación del motor usada: https://github.com/kaushikvira/ninfer
- Runbook de cuantización de referencia: https://huggingface.co/Barding-Defense/Qwen3.8-27B-huihui-abliterated-NVFP4-NInfer
