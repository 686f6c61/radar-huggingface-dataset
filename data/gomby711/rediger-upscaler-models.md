# Gomby711/rediger-upscaler-models

## Resumen

Gomby711/rediger-upscaler-models no es un modelo de lenguaje, sino un repositorio que agrupa tres modelos de superresolucion de imagen convertidos al formato ONNX para su ejecucion en el navegador mediante ONNX Runtime Web. Los pesos originales proceden de Real-ESRGAN (realesr-general-x4v3 y RealESRGAN_x4plus, ambos de Xintao Wang) y de 4xNomosWebPhoto_esrgan (Philip Hofmann). El repositorio los empaqueta en versiones float32 y fp16, con un grafo modificado que incorpora back-projection como paso interno.

El proposito del repositorio es servir de backend de inferencia al upscaler de la web therediger.vercel.app/ai-upscaler, de modo que el navegador del visitante ejecute el modelo localmente sin enviar la imagen a un servidor. Cada grafo acepta una entrada adicional llamada `faithful` (valor entre 0 y 1) que controla la intensidad del mecanismo de back-projection, una tecnica iterativa que refina la imagen de alta resolucion comparandola con una reconstruccion de baja resolucion.

Es relevante para desarrolladores que necesiten integrar superresolucion en aplicaciones web del lado del cliente, ya que elimina la dependencia de GPU en servidor y preserva la privacidad de las imagenes. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de superresolucion basadas en GAN (ESRGAN / Real-ESRGAN), exportadas a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | float32 y fp16 (half precision) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | mixta: BSD-3-Clause (Real-ESRGAN) y CC BY 4.0 (4xNomosWebPhoto_esrgan) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Los tres grafos derivan de arquitecturas ESRGAN/Real-ESRGAN, redes generativas adversarias disenadas para superresolucion de imagen con factor de escala x4. Real-ESRGAN introduce un pipeline de degradacion sintetica mas realista durante el entrenamiento, lo que mejora la robustez frente a ruido, desenfoque y artefactos de compresion tipicos de imagenes reales. El modelo 4xNomosWebPhoto_esrgan de Philip Hofmann es una variante orientada a fotografias web.

La modificacion introducida por Gomby711 consiste en la conversion a ONNX (en float32 y fp16) y la incorporacion de back-projection dentro del propio grafo. El back-projection es una tecnica de refinamiento iterativo que proyecta la salida de alta resolucion de vuelta al espacio de baja resolucion y corrige el error residual; al integrarse en el grafo, el consumidor controla su intensidad mediante la entrada `faithful` (0 a 1). No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni sobre si hubo RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Superresolucion de imagen con factor de escala x4.
- Restauracion de imagenes degradadas: reduce ruido, desenfoque y artefactos de compresion JPEG gracias al entrenamiento con degradaciones sinteticas de Real-ESRGAN.
- Control de fidelidad mediante la entrada `faithful` (0 a 1), que regula la intensidad del back-projection integrado.
- Ejecucion en el navegador del cliente mediante ONNX Runtime Web, sin backend de GPU en servidor.
- Variantes float32 y fp16 para equilibrar precision y consumo de memoria.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Mejora de fotos en aplicaciones web: el navegador carga el ONNX con ONNX Runtime Web y aplica el upscaler x4 localmente, de modo que la imagen del usuario nunca sale de su dispositivo.
- Restauracion de imagenes antiguas o de baja resolucion: la variante realesr-general-x4v3 esta entrenada con degradaciones realistas y recupera detalle en fotos escaneadas o comprimidas.
- Procesamiento por lotes en clientes ligeros: al ejecutarse en el navegador, se evita el coste de infraestructura GPU en servidor para tareas de upscaling masivo.
- Integracion en editores de imagen online: el grafo acepta `faithful` como parametro, lo que permite al usuario ajustar el equilibrio entre nitidez y fidelidad al original en tiempo real.
- Preparacion de imagenes para impresion o visualizacion en pantallas de alta densidad: el factor x4 permite partir de miniaturas y obtener resoluciones aptas para pantalla completa.
- Prototipado de pipelines de vision en el navegador: sirve como referencia para exportar otros modelos ESRGAN a ONNX con back-projection y ejecutarlos con onnxruntime-web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al ejecutarse en navegador depende de la memoria del dispositivo y del backend de ONNX Runtime Web (WebGPU o WebGL/WASM).
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU; las variantes fp16 reducen el uso de memoria frente a float32.
- Cabe en GPU de consumo: si, el objetivo del repositorio es precisamente la ejecucion en hardware de cliente.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime nativo (servidor o escritorio), y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Escala | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| rediger-upscaler-models (este repo) | ESRGAN / Real-ESRGAN en ONNX | x4 | ONNX (fp32/fp16) | Mixta (BSD-3-Clause, CC BY 4.0) | Si, via ONNX Runtime Web |
| Real-ESRGAN original | ESRGAN | x4 | PyTorch (.pth) | BSD-3-Clause | No de forma nativa |
| 4xNomosWebPhoto_esrgan original | ESRGAN | x4 | PyTorch / safetensors | CC BY 4.0 | No de forma nativa |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no tiene contexto conversacional ni capacidades de razonamiento.
- La licencia es mixta: los pesos de Real-ESRGAN son BSD-3-Clause (permite uso comercial con atribucion) y los de 4xNomosWebPhoto_esrgan son CC BY 4.0 (requiere atribucion). Hay que respetar ambas condiciones al redistribuir.
- La ejecucion en navegador depende de la disponibilidad de WebGPU/WebGL; en dispositivos sin aceleracion el rendimiento puede degradarse notablemente con el backend WASM.
- El factor de escala es fijo x4; no se documentan variantes x2 u otras.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de idioma porque el modelo no genera texto.
- El repositorio no registra descargas ni likes, y no hay evidencia de validacion externa de los grafos convertidos.
- El parametro `faithful` debe calibrarse por caso de uso; valores altos pueden introducir artefactos si la imagen de entrada esta muy degradada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gomby711/rediger-upscaler-models
- Demo del upscaler: https://therediger.vercel.app/ai-upscaler
- Real-ESRGAN (repositorio original): https://github.com/xinntao/Real-ESRGAN
- 4xNomosWebPhoto_esrgan: https://huggingface.co/Phips/4xNomosWebPhoto_esrgan
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
