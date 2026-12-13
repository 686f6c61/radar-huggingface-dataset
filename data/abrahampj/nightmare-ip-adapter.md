# AbrahamPJ/nightmare-ip-adapter

## Resumen

Nightmare IP-Adapter es un conjunto de artefactos ONNX que implementan la mitad "CPU" de un pipeline IP-Adapter para modelos Stable Diffusion 1.5 y SDXL, pensados para ejecutarse en telefonos moviles dentro de la aplicacion Nightmare Mobile. El repositorio no contiene un modelo generativo completo, sino los componentes que convierten una imagen de referencia en las matrices K y V que un UNet modificado (plantilla "Swap v2") consume en cada capa de cross-attention. Lo desarrolla AbrahamPJ y se publica bajo licencia Apache-2.0.

Tecnicamente se compone de tres piezas: un codificador de imagen CLIP ViT-H/14 truncado a 31 de 32 capas (estado oculto penultimo, que es el que lee IP-Adapter Plus), una cabeza IP-Adapter Plus con Resampler de 16 tokens y las proyecciones `to_k_ip`/`to_v_ip` por capa, y una variante Face de la misma cabeza. Ademas incluye cabezas equivalentes para SDXL con 70 capas de cross-attention.

Su relevancia es de nicho pero concreta: demuestra una ruta de cuantizacion (int16 por canal para el encoder, int8 por canal para las cabezas) que mantiene una similitud coseno practicamente identica a fp32 en las salidas K/V, con un pico de RSS de unos 1,4 GB, viable en un telefono con Snapdragon. No es un modelo de lenguaje ni un generador de texto: es infraestructura de inferencia para generacion de imagen condicionada por referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-H/14 (encoder truncado a 31 capas) + IP-Adapter Plus (Resampler de 16 tokens y proyecciones to_k_ip/to_v_ip por capa); exportado a ONNX |
| Parametros totales | no disponible (el repo ocupa 2,2 GB; el encoder int16 pesa 1,17 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224x224; salida de 257 tokens de hidden state) |
| Tipos de cuantizacion | Encoder: int16 por canal (w16qdq), variantes int8 por bloque de 64, int8 por canal e int8 dinamico; cabezas: int8 por canal (w8qdq) con computo fp32 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos IP-Adapter de Tencent AI Lab); encoder OpenCLIP ViT-H-14 laion2B bajo MIT |
| Formato de pesos | ONNX (opset 21 para el encoder) con `DequantizeLinear`; pesos fuente en safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: convierte y cuantiza pesos existentes. El encoder es OpenCLIP ViT-H-14 (laion2B), recortado a 31 capas para exponer el estado oculto penultimo que IP-Adapter Plus espera; la entrada es un tensor `pixels` de forma [1,3,224,224] normalizado segun CLIP y recortado al centro, y la salida es `hidden` de forma [1,257,1280]. La cabeza IP-Adapter Plus contiene el Resampler que produce 16 tokens y, por cada una de las 16 capas de cross-attention del UNet SD 1.5, las proyecciones `to_k_ip` y `to_v_ip`; las salidas son `ipk_i` [1, inner, 16] e `ipv_i` [1, 16, inner] en el orden de entrada del UNet Swap v2 (down_blocks, up_blocks, mid_block). La V sale a escala 1 y la aplicacion multiplica por la fuerza del IP-Adapter; el lado incondicional se obtiene pasando el mismo cabezal sobre un tensor de pixeles todo ceros.

La innovacion tecnica esta en el esquema de cuantizacion. El encoder usa int16 por canal con `DequantizeLinear` y computo fp32, porque los valores atipicos de activacion de ViT-H rompen int8 en la variante Plus (el Resampler amplifica el error). Las cabezas usan int8 por canal con computo fp32. Para SDXL se publican cabezas equivalentes para 70 capas, con el mismo encoder compartido y salidas `ipk_0..69` e `ipv_0..69`. No hay datos de dataset de entrenamiento, tokens ni RLHF/DPO porque no se reentrena.

## Capacidades

- Extraccion de embeddings de imagen con CLIP ViT-H/14 (estado oculto penultimo, 257 tokens de 1280 dimensiones).
- Conversion de una imagen de referencia en matrices K/V para cross-attention de UNet SD 1.5 (16 capas) y SDXL (70 capas).
- Soporte de dos variantes de adaptador: Plus (estilo/contenido general) y Plus Face (enfocado a rostros).
- Inferencia en CPU de telefonos mediante ONNX Runtime, con pesos cuantizados para reducir huella de memoria.
- Compatibilidad con el flujo "Swap v2" de Nightmare Mobile, donde el UNet corre en la NPU del Snapdragon y estas piezas en la CPU.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision descriptiva, tool calling ni capacidades de agente.

## Casos de uso

- Generacion de imagen por referencia en movil: la app toma una foto del usuario, ejecuta el encoder y las cabezas en CPU y alimenta las K/V al UNet en NPU para producir imagenes con el estilo o la identidad de la referencia.
- Transferencia de estilo fotografico en el dispositivo: usar la variante Plus para inyectar paleta, iluminacion y composicion de una imagen de referencia sin subir datos a la nube.
- Retrato personalizado: la cabeza Plus Face permite conservar rasgos faciales de una foto en las generaciones, util en apps de avatares o pruebas de vestuario.
- Edicion creativa offline: al ejecutarse integramente en el telefono, funciona sin conexion, lo que encaja en escenarios de privacidad estricta o conectividad limitada.
- Prototipado de pipelines IP-Adapter en entornos sin GPU: los ONNX pueden ejecutarse con ONNX Runtime en portatiles o servidores CPU para validar la logica de K/V antes de portar a movil.
- Investigacion de cuantizacion: los datos de similitud coseno por esquema (int16, int8 por bloque, int8 por canal, int8 dinamico) sirven como referencia para estudiar el impacto de la cuantizacion en adaptadores de atencion.
- Integracion en apps Android con Snapdragon: el reparto CPU/NPU reduce la presion sobre la GPU y permite mantener la generacion dentro de presupuestos de memoria de 1,4 GB de pico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de generacion de imagen (FID, CLIP score, etc.) en la informacion disponible. El autor si publica una tabla de fidelidad numerica de las salidas K/V frente a la ruta fp32, medida como peor similitud coseno sobre 12 imagenes de referencia mas la imagen de ceros:

| Pesos del encoder | Plus | Face | Tamano |
|---|---|---|---|
| int16 por canal (publicado) | 0,99999995 | 0,99999991 | 1,17 GB |
| int8 por bloque de 64 | 0,9925 | 0,9999 | 0,63 GB |
| int8 por canal | 0,991 | 0,9987 | 0,59 GB |
| int8 dinamico (tambien activaciones) | 0,838 | 0,976 | 0,59 GB |

Las cabezas en int8 alcanzan una peor similitud coseno de 0,99964 (Plus) y 0,99991 (Face). Para SDXL, con el encoder int16, las cabezas logran 0,99978 (Plus) y 0,99995 (Face). El pico de RSS ejecutando el encoder int16 es de aproximadamente 1,4 GB; la variante fp16 con `Cast` era igual de exacta pero ONNX Runtime expandia cada peso por adelantado, elevando el consumo a 3,3 GB.

## Requisitos de hardware

- VRAM/RAM estimada: unos 1,4 GB de pico de RSS con el encoder int16 y las cabezas int8; las variantes int8 del encoder bajan a ficheros de 0,59-0,63 GB.
- Entorno objetivo: CPU de telefonos con Snapdragon, con el UNet corriendo en paralelo en la NPU.
- GPU de escritorio: no se especifican; al ser ONNX con computo fp32, puede ejecutarse en CPU o en GPU via ONNX Runtime sin requisitos de VRAM dedicada reseñables.
- Cabe en GPU de consumo: si, el conjunto completo es de 2,2 GB en disco, por lo que cualquier GPU con 4 GB o mas puede alojarlo.
- Opciones de despliegue: ONNX Runtime (objetivo principal), con posibilidad de usar los proveedores de ejecucion disponibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el autor solo indica que la conversion de imagen a K/V se hace una vez por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Capas de atencion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nightmare IP-Adapter (este repo) | IP-Adapter Plus y Face para SD 1.5 y SDXL, ONNX cuantizado | 16 (SD 1.5) y 70 (SDXL) | ONNX int16/int8 | Apache-2.0 (+ MIT encoder) | Hugging Face, 0 descargas |
| h94/IP-Adapter (Tencent AI Lab) | Pesos originales IP-Adapter, incluido Plus y Face | 16 (SD 1.5) y 70 (SDXL) | safetensors fp32/fp16 | Apache-2.0 | Hugging Face, ampliamente usado |
| IP-Adapter estandar (no Plus) | Variante sin Resampler, solo proyecciones lineales | 16 | safetensors | Apache-2.0 | Hugging Face |

La diferencia principal frente a los pesos originales de h94 es el formato: este repositorio ofrece versiones ONNX cuantizadas y troceadas por cabezal, optimizadas para CPU movil, mientras que los originales requieren PyTorch y mayor memoria. No se dispone de comparativas de calidad de imagen generada entre ambos.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: sin un UNet compatible (plantilla Swap v2 o SDXL Swap de npuforge) no produce imagenes.
- Dependencia fuerte de la app Nightmare Mobile y de su formato de orden de capas; usar las salidas con otro UNet requiere reordenar las K/V.
- La variante int8 dinamica del encoder degrada notablemente la cabeza Plus (coseno 0,838), por lo que no es recomendable para ese adaptador.
- No hay datos de sesgos, alucinacion ni evaluacion cualitativa de las imagenes resultantes; el unico aval es la fidelidad numerica frente a fp32.
- El encoder CLIP ViT-H-14 laion2B hereda los sesgos del dataset laion2B, no evaluados en este repositorio.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint SD 1.5 o SDXL con el que se combine, que tienen licencias propias (CreativeML OpenRAIL-M y similares).
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad, por lo que la robustez en produccion no esta contrastada.
- La fecha de creacion indicada (2026-09-29) es posterior a la actual; conviene tratar los metadatos con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbrahamPJ/nightmare-ip-adapter
- Proyecto Nightmare Mobile: https://github.com/AbrahamPaulJ/nightmare-mobile
- Herramienta npuforge: https://github.com/AbrahamPaulJ/npuforge
- Pesos originales IP-Adapter: https://huggingface.co/h94/IP-Adapter
