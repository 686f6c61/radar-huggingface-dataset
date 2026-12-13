# litert-community/LFM2.5-VL-450M-Extract

## Resumen

LFM2.5-VL-450M-Extract es un modelo multimodal de vision y lenguaje desarrollado originalmente por Liquid AI y empaquetado por la comunidad LiteRT para su ejecucion en dispositivos de borde. El checkpoint aqui publicado es una conversion cuantizada del modelo base `LiquidAI/LFM2.5-VL-450M-Extract`, distribuida en formato `.litertlm` (TFLite) para el runtime LiteRT-LM, con el objetivo de habilitar inferencia local en moviles, portatiles y aceleradores dedicados sin necesidad de conexion a la nube.

El modelo combina una torre de vision SigLIP2 de 12 capas, que procesa imagenes de 512x512 píxeles y las convierte en 256 tokens visuales, con un decodificador de texto hibrido de 16 capas (convolucion corta y atencion global) de 1.024 dimensiones ocultas y un vocabulario de 65.536 tokens. Su proposito principal es la extraccion estructurada de campos a partir de imagenes de documentos y escenas, devolviendo directamente esquemas JSON definidos por el usuario.

La relevancia de este paquete reside en su compilacion especifica para tres backends: CPU arm64 (Android, macOS, Linux via XNNPACK), NPU Qualcomm Snapdragon SM8850 Hexagon HTP v81 y TPU Google Tensor G6, con un 100 % de offload de operadores en una sola particion para los aceleradores. Con un tamano de pesos de entre 480 MB y 825 MB segun el bundle, se posiciona como una opcion practica para extraccion de informacion en el dispositivo con latencia baja y sin costes de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto hibrido LFM2.5 (convolucion corta + atencion global) con torre de vision SigLIP2 |
| Parametros totales | 450M (segun nombre del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (KV cache `ekv2048`) |
| Tipos de cuantizacion | int8 (decoder `dynamic_wi8_afp32` en CPU, `weight_only_wi8_afp32` en NPU/TPU), fp16 en vision encoder y adaptador, bfloat16 en TPU para vision |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (etiquetada como `other`) |
| Formato de pesos | `.litertlm` (TFLite compilado para LiteRT-LM); el modelo base usa safetensors |
| Capas del decodificador | 16 |
| Dimension oculta | 1.024 |
| Vocabulario | 65.536 tokens |
| Capas del vision encoder | 12 (SigLIP2) |
| Resolucion de imagen | 512x512 RGB, 256 tokens visuales |
| Tamano del repo | 1,9 GB |
| Backends soportados | CPU arm64 (Android, macOS, Linux), Qualcomm SM8850 HTP v81 NPU, Google Tensor G6 TPU |

## Arquitectura y entrenamiento

El decodificador LFM2.5 emplea una arquitectura hibrida que alterna bloques de convolucion corta con bloques de atencion global, una eleccion de diseno orientada a reducir el coste computacional y de memoria frente a un transformer denso clasico, manteniendo capacidad de modelado de contexto. La torre de vision es un encoder SigLIP2 de 12 capas que proyecta imagenes de 512x512 a 256 tokens visuales, acoplado a un adaptador MLP en fp16 que alinea la representacion visual con el espacio de embeddings del decodificador. El vocabulario de 65.536 tokens y la dimension oculta de 1.024 corresponden a un modelo compacto de 450M de parametros.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El paquete LiteRT realiza una conversion cuantizada a int8 del decodificador y mantiene fp16 o bfloat16 en la torre de vision, con embedding directo int8 sin operacion `DEQUANTIZE`. La innovacion tecnica destacable es el offload completo (100 %) de operadores a NPU Qualcomm y TPU Google en una sola particion (`1 DISPATCH_OP` por subgrafo) para los grafos de prefill, decode y vision encoder, lo que elimina las idas y vueltas entre CPU y acelerador durante la inferencia.

## Capacidades

- Generacion de texto y razonamiento basico a partir de entradas de imagen y texto.
- Extraccion estructurada de campos: devuelve esquemas JSON definidos por el usuario directamente desde imagenes de documentos o escenas.
- Comprension de imagenes de documentos (formularios, recibos, tickets, etiquetas) y de escenas visuales.
- Procesamiento multimodal image-text-to-text con hasta 2.048 tokens de contexto.
- Inferencia en dispositivo con aceleracion por NPU (Qualcomm SM8850) y TPU (Google Tensor G6).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Extraccion de datos de recibos y tickets: el modelo recibe la imagen y un esquema JSON con campos como comercio, fecha, importe e impuestos, y devuelve el JSON relleno. Su tamano de 450M y contexto de 2.048 tokens son suficientes para una sola imagen de documento.
- Digitalizacion de formularios en movil: integrado en una app Android arm64, procesa formularios escaneados en el dispositivo y devuelve los campos estructurados sin enviar datos personales a la nube, lo que simplifica el cumplimiento de privacidad.
- Lectura de etiquetas y packaging en logistica: un dispositivo de mano con Snapdragon SM8850 puede extraer numero de lote, fecha de caducidad y codigo de producto de una foto de la etiqueta, usando el bundle NPU para latencia baja en almacen.
- Procesamiento de documentos de identidad en kioscos: con el bundle Tensor G6, un terminal fijo puede extraer nombre, numero de documento y fecha de nacimiento de una foto, manteniendo los datos en el dispositivo.
- Indexacion de imagenes de archivo: un pipeline en Linux o macOS puede ejecutar el bundle CPU int8 sobre lotes de imagenes para generar metadatos JSON normalizados (titulo, resumen, etiquetas) que alimenten un buscador interno.
- Automatizacion de captura en aplicaciones de campo: tecnicos que fotografian paneles, contadores o placas de equipos pueden obtener los valores como JSON estructurado directamente en el portatil o movil, sin conectividad.
- Prototipado de pipelines multimodales en Python: la API `litert-lm` permite validar rapidamente un esquema de extraccion sobre imagenes de prueba antes de compilar la app final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el bundle CPU ocupa 479,8 MB en disco con pesos externalizados en mmap; el bundle Qualcomm SM8850 ocupa 565,5 MB; el bundle Google Tensor G6 ocupa 825,3 MB. El consumo en ejecucion depende del backend y del KV cache de 2.048 tokens.
- GPU recomendadas: no aplica; el modelo esta compilado para CPU, NPU Qualcomm y TPU Google, no para GPU generica.
- Cabe en hardware de consumo: si, en moviles Android arm64, portatiles macOS y equipos Linux con CPU moderna; tambien en dispositivos con Snapdragon SM8850 (por ejemplo, Galaxy S26 Ultra) y con Google Tensor G6.
- Opciones de despliegue: runtime LiteRT-LM (`litert_lm_advanced_main` en CLI, API Python `litert-lm`, integracion en apps Android). No esta disponible para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.litertlm` es especifico de LiteRT-LM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato/despliegue |
|---|---|---|---|---|---|
| LFM2.5-VL-450M-Extract (LiteRT) | 450M | 2.048 | Si (SigLIP2) | LFM Open License v1.0 | `.litertlm`, CPU/NPU/TPU en dispositivo |
| LiquidAI/LFM2.5-VL-450M-Extract (base) | 450M | no disponible | Si | LFM Open License v1.0 | safetensors, framework de Liquid AI |
| Alternativas multimodales de ~500M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo entrenado y evaluado principalmente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos muy largos o conversaciones multi-turno extensas.
- Especializado en extraccion estructurada; no debe esperarse razonamiento complejo, generacion creativa extensa ni codigo de calidad.
- Riesgo de alucinacion en campos del JSON cuando la imagen es de baja calidad, esta rotada o contiene texto poco legible; conviene validar el esquema de salida en produccion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La licencia LFM Open License v1.0 impone condiciones especificas para uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en producto.
- El formato `.litertlm` solo funciona con el runtime LiteRT-LM; no es portable a otros motores de inferencia sin reconversion.
- Los bundles estan compilados para backends concretos (arm64 CPU, SM8850 HTP v81, Tensor G6); no funcionaran en otras NPU o TPU sin recompilacion.
- El modelo base pertenece a Liquid AI; este repositorio es una conversion de la comunidad y no cuenta con soporte oficial del autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-450M-Extract
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M-Extract
- Licencia LFM Open License v1.0: incluida como `LICENSE` en el repositorio
- Runtime LiteRT-LM: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
