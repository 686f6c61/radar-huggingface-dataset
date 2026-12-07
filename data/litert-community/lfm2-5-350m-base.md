# litert-community/LFM2.5-350M-Base

## Resumen

LFM2.5-350M-Base es un modelo de lenguaje de tipo decoder, preentrenado y sin ajuste de instrucciones, desarrollado originalmente por Liquid AI. Esta ficha concreta corresponde a la republicación que el colectivo `litert-community` hace del modelo base, empaquetado en el formato `.litertlm` de LiteRT-LM para su ejecución en dispositivos de borde (moviles Android, Linux y macOS). El modelo resuelve el problema de desplegar generacion de texto en hardware sin GPU dedicada, aprovechando aceleradores integrados como la NPU Hexagon de Qualcomm o la TPU Tensor de Google.

La arquitectura es un transformer hibrido de 16 capas que combina 10 capas de convolucion corta con 6 capas de atencion GQA completa, con un tamano oculto de 1.024 y un vocabulario de 65.536 tokens. Cuenta con 0,354 mil millones de parametros (354M) y una ventana de contexto de 2.048 tokens. Es relevante ahora porque demuestra que modelos de menos de 400M pueden ejecutarse con descarga total de operadores (100%) sobre NPU y TPU de moviles de ultima generacion, abriendo la puerta a inferencia local de bajo consumo.

Al tratarse de un modelo `-Base` preentrenado, no es un asistente ajustado por instrucciones: genera continuaciones de texto a partir de un prompt crudo y requiere modo sesion (sin plantilla de chat) para funcionar correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido LFM2.5: 16 capas (10 short-conv + 6 full GQA), hidden 1.024 |
| Parametros totales | 0,354B (354M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | int8 (pesos `dynamic_wi8_afp32`, activaciones fp32) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt |
| Licencia | LFM Open License v1.0 (`lfm1.0`, categoria `other`) |
| Formato de pesos | `.litertlm` (LiteRT-LM), con TFLite + pesos externalizados mmap |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LFM2.5, un diseno hibrido que intercala capas de convolucion corta (short-conv) con capas de atencion de grupo de consultas (GQA) completa. De las 16 capas, 10 son convolucionales y 6 son de atencion, lo que reduce el coste computacional frente a un transformer denso clasico manteniendo capacidad de modelado de secuencias. El tamano oculto es de 1.024 y el vocabulario de 65.536 tokens.

Los bundles incluidos en este repositorio son conversiones del modelo base `LiquidAI/LFM2.5-350M-Base` a LiteRT-LM. El bundle CPU usa cuantizacion int8 con pesos dinamicos y activaciones fp32, con buckets de prefill de 1024 a 1 y KV cache de 2.048. Los bundles para NPU (Qualcomm SM8850 Hexagon HTP v81) y TPU (Google Tensor G6) estan compilados AOT con un unico subgrafo de tipo `DISPATCH_OP` y un embedder sin `DEQUANTIZE`, logrando un 100% de offload de operadores en una sola particion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva y continuacion de prompts crudos (modelo base, no instruct).
- Razonamiento y generacion de codigo a nivel de modelo base (sin ajuste especifico verificado).
- Capacidades multilingues en 9 idiomas: ingles, arabe, chino, frances, aleman, japones, coreano, espanol y portugues.
- Ejecucion en CPU via XNNPACK en Android arm64, Linux y macOS.
- Ejecucion acelerada en NPU Qualcomm Hexagon HTP v81 (Snapdragon SM8850) con 100% de offload.
- Ejecucion acelerada en TPU Google Tensor G6 (familia Pixel 11) con 100% de offload.
- Modo sesion (`create_session`) para prompts crudos, evitando el envoltorio de plantilla de chat.
- No dispone de tool calling, function calling ni modo thinking documentados en la informacion disponible.

## Casos de uso

- Autocompletado de texto en aplicaciones moviles: el bundle CPU int8 de 383,6 MB permite generar continuaciones de texto en Android arm64 sin conexion, usando 4 hilos XNNPACK y contexto de 2.048 tokens.
- Asistentes de escritura offline en el dispositivo: al ejecutarse en NPU Hexagon o TPU Tensor G6 con offload total, se puede integrar en apps de teclado o edicion de texto con bajo consumo energetico.
- Prototipado de pipelines de generacion en Linux y macOS: la version Python `litert-lm` permite probar continuaciones de texto localmente antes de desplegar en movil.
- Investigacion en modelos hibridos de borde: el repositorio incluye `recipe/` con el `ModelExtension` de `litert-torch`, el script de build y el verificador de paridad, util para reproducir y estudiar el proceso de exportacion.
- Filtrado y clasificacion de texto ligera en el dispositivo: con 354M parametros y contexto de 2.048 tokens se puede usar como base para tareas de puntuacion o continuacion controlada en entornos sin servidor.
- Educacion y demos de inferencia on-device: el tamano reducido de los bundles (383,6 MB a 711,5 MB) facilita su distribucion en talleres y pruebas de concepto sobre moviles de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de offload de operadores: 100% de offload en NPU Qualcomm SM8850 (prefill_128 2039/2039, decode 1029/1029) y 100% en TPU Google Tensor G6 (prefill_128 2128/2128, decode 1123/1123), ambas en una sola particion.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle CPU int8 ocupa 383,6 MB; el de NPU Qualcomm 445,6 MB; el de TPU Tensor G6 711,5 MB. Al ser modelos de borde, se ejecutan en memoria unificada del dispositivo, no en VRAM dedicada.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU, NPU y TPU integradas.
- Cabe en consumer GPU: no es el objetivo del empaquetado; el formato `.litertlm` esta orientado a dispositivos de borde.
- Opciones de despliegue: LiteRT-LM (CLI `litert_lm_advanced_main` y libreria Python `litert-lm`), con backends CPU/XNNPACK, Qualcomm Hexagon HTP v81 y Google Tensor G6 TPU.
- Dispositivos verificados: Google Pixel 11 Pro (CPU y TPU Tensor G6), Samsung Galaxy S26 Ultra (CPU y NPU SM8850), Samsung Galaxy S26 Exynos 2600 (CPU), ademas de Linux y macOS en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-350M-Base (LiteRT-LM) | 354M | 2.048 | `.litertlm` (CPU, NPU, TPU) | LFM Open License v1.0 | Hugging Face (litert-community) |
| LiquidAI/LFM2.5-350M-Base | 354M | 2.048 | safetensors (original) | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Alternativas de borde sub-500M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo `-Base` preentrenado, no ajustado por instrucciones: no sigue ordenes ni mantiene formato de asistente; debe usarse en modo sesion con prompts crudos.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion y de generar contenido sesgado o incorrecto, inherente a un modelo base sin alineamiento.
- La licencia LFM Open License v1.0 (`other`) puede imponer restricciones al uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en produccion.
- Los bundles estan compilados para SoC concretos (Qualcomm SM8850, Google Tensor G6); no son portables a otros aceleradores sin recompilacion.
- El rendimiento en idiomas distintos del ingles no esta cuantificado en la informacion disponible.
- No se documentan capacidades de tool calling, agentes ni modo thinking.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-350M-Base
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
