# AtomicChat/GLM-5.4-GSQ-RCO-GGUF

## Resumen

GLM-5.4-GSQ-RCO-GGUF es un repositorio de cuantizacion GGUF del modelo GLM-5.4 de Z.AI (zai-org), publicado por AtomicChat. Se trata de una arquitectura MoE (mixture of experts) orientada a generacion de texto, cuyo checkpoint original en BF16 reside en `zai-org/GLM-5.4-BF16`. El repositorio se encuentra en estado de vista previa: la model card indica explicitamente que todavia no hay pesos disponibles para descarga y que el primer build planificado es una cuantizacion GSQ-RCO IQ1_M.

La relevancia de esta ficha es doble. Por un lado, documenta el esquema de cuantizacion propuesto por AtomicChat (RCO para seleccion de tipo por proyeccion enrutada y GSQ para refinamiento del redondeo en la cabeza de salida Q5_K). Por otro lado, recoge un detalle arquitectonico poco habitual: GLM-5.4 ejecuta 28 de sus 78 bloques de pesos dos veces, compartiendo pesos pero con entradas de KV cache separadas, lo que exige soporte especifico en el runtime (parche en llama.cpp).

Al no existir pesos publicados ni resultados de evaluacion, los datos de parametros, contexto y rendimiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); 78 bloques de pesos, de los cuales 28 se ejecutan dos veces compartiendo pesos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO IQ1_M (planificado, en desarrollo); GSQ-RCO IQ2_XXS (en consideracion); build de referencia de 185 GB con IQ1_M en gate/up enrutados, IQ2_XXS en down enrutados y cabeza de salida Q5_K estandar |
| Idiomas soportados | no disponible |
| Licencia | GLM-5.4 License (license_name: glm-5.4, license: other) |
| Formato de pesos | GGUF (cuantizacion de `zai-org/GLM-5.4-BF16`) |

## Arquitectura y entrenamiento

GLM-5.4 es un modelo MoE de Z.AI. La informacion disponible indica que el modelo consta de 78 bloques de pesos y que 28 de ellos se ejecutan dos veces por pasada, compartiendo los mismos pesos pero con entradas de KV cache independientes. Este bucle de reutilizacion de bloques requiere soporte especifico en el runtime: AtomicChat ha publicado un pull request en llama.cpp (PR 35707) para habilitarlo, y sus pruebas se realizaron con el commit 2f8813f.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La cuantizacion parte de los pesos BF16 originales de `zai-org/GLM-5.4-BF16` (revision cc29741e) sin ediciones de rechazo ni adaptadores. El esquema GSQ-RCO combina dos mecanismos: RCO selecciona el tipo de cuantizacion de cada proyeccion enrutada bajo un presupuesto fijo de almacenamiento (gate y up comparten tipo dentro de cada capa), mientras que GSQ refina el redondeo de la cabeza de salida Q5_K. Los expertos de bajo bit utilizan tipos GGUF estandar.

## Capacidades

- Generacion de texto: el primer build cubre unicamente generacion de texto.
- Razonamiento, codigo y matematicas: no disponible (sin datos de evaluacion publicados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la model card indica que el primer build es solo texto.
- Reutilizacion de bloques de pesos con KV cache separada: caracteristica arquitectonica que el runtime debe soportar.

## Casos de uso

- Inferencia local en equipos con poca VRAM: AtomicChat planea probar el GGUF con una GPU de 12 GB, 32 o 64 GB de RAM de sistema y SSD NVMe. El objetivo es ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizacion agresiva (IQ1_M) y offload a RAM/SSD.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como banco de pruebas para comparar GSQ-RCO frente al build de referencia de 185 GB sobre las mismas muestras de texto y codigo.
- Integracion en llama.cpp y Atomic Engine: el modelo requiere el soporte del bucle de reutilizacion de bloques (PR 35707), por lo que es un caso de prueba para validar esa implementacion en produccion.
- Despliegue en entornos con presupuesto de almacenamiento ajustado: la variante IQ1_M busca reducir el tamano en disco respecto al checkpoint BF16 original manteniendo un presupuesto fijo por proyeccion.
- Experimentacion con modelos MoE de Z.AI: util para investigadores que quieran evaluar el comportamiento de GLM-5.4 en formato GGUF antes de comprometerse con el checkpoint completo.
- Pipeline de generacion de texto en local: una vez publicados los pesos, el formato GGUF permite su uso con llama.cpp y runtimes compatibles sin necesidad de GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que se comparara el candidato completo con el build de referencia sobre las mismas muestras de texto y codigo antes de publicar pesos, y que las configuraciones de inferencia local (GPU de 12 GB, 32 o 64 GB de RAM) estan sin verificar. Tampoco hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El build de referencia ocupa 185 GB en disco; el tamano final de la descarga IQ1_M puede variar.
- GPU recomendadas: no disponible. AtomicChat planea probar con una GPU de 12 GB, 32 o 64 GB de RAM de sistema y SSD NVMe, configuracion no verificada.
- Cabe en GPU de consumo: si, segun el plan de pruebas (GPU de 12 GB con offload a RAM/SSD), aunque no hay resultados confirmados.
- Opciones de despliegue: llama.cpp (requiere el PR 35707 o el commit 2f8813f) y Atomic Engine.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Los pesos no estan publicados: el repositorio es una vista previa y no contiene archivos de modelo descargables.
- El primer build solo cubre generacion de texto; no hay soporte declarado de vision, audio ni otras modalidades.
- La cuantizacion IQ1_M es de muy bajo bit, lo que puede degradar la calidad respecto al checkpoint BF16; la propia model card advierte que una prueba de la cabeza de salida por si sola no establece la calidad del modelo completo.
- Requiere un runtime con soporte del bucle de reutilizacion de bloques (28 de 78 bloques ejecutados dos veces); sin el, el modelo no funcionara correctamente.
- Las configuraciones de inferencia local propuestas estan sin verificar.
- Licencia GLM-5.4 License: es necesario revisar sus terminos antes de uso comercial, ya que la licencia se clasifica como "other".
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponible.
- No se han publicado resultados de benchmarks ni evaluaciones de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/GLM-5.4-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia: https://huggingface.co/zai-org/GLM-5.4-BF16/blob/cc29741e07738f2658a64edb0279031cff54cac4/LICENSE
- Revision del checkpoint base: https://huggingface.co/zai-org/GLM-5.4-BF16/tree/cc29741e07738f2658a64edb0279031cff54cac4
- Pull request en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35707
- Commit de pruebas en llama.cpp: https://github.com/AtomicBot-ai/llama.cpp/commit/2f8813fff5d54c2c8fbf736daddb16d0b0650890
- Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Variante Uncensored: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF
- API Uncensored: https://aimlapi.com/uncensored-ai
