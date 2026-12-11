# AI-KSK/MiniMax-H3-Image-Full-BF16-ComfyUI

## Resumen

MiniMax-H3-Image es un modelo de difusion para generacion y edicion de imagenes desarrollado por MiniMax. Este repositorio concreto, publicado por el usuario AI-KSK, no contiene pesos nuevos ni un fine-tuning: es una conversion de formato de los pesos oficiales completos (sin podar) al formato de archivo unico `safetensors` que consume ComfyUI. El autor lo declara explicitamente como "format conversion only" y no se atribuye la autoria del modelo.

La relevancia de esta ficha esta en la advertencia: se trata de un artefacto de 66,29 GB (61,74 GiB) con 531 tensores, verificado unicamente en CPU mediante comparacion tensor a tensor. El propio autor indica que no se ha probado la carga real en ComfyUI, ni la inferencia en GPU, ni la calidad de imagen, ni el pico de VRAM. Es, por tanto, material de validacion pendiente, no un release listo para produccion.

La licencia es la MiniMax-H3-Image Community License Agreement, que excluye expresamente de su ambito territorial a la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos, y exige autorizacion escrita para uso comercial por encima de 1 millon de USD de facturacion anual o para ofrecer un servicio alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (modelo de imagen); estructura `minimax_h3_image` con 50 capas, 24 canales latentes, ruta AdaLN completa y decodificacion PDD de 6 pasos |
| Parametros totales | no disponible (el repo solo publica el tamano en bytes: 66.289.412.544 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | BF16 y F32 preservados; sin cuantizar, sin podar |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3-Image Community License Agreement (`license: other`) |
| Formato de pesos | `safetensors` en archivo unico (`minimax_h3_image_full_bf16_comfyui.safetensors`) |

Datos adicionales del archivo: SHA256 `76df6d438bcd60ecbfec2c9f6df6e116158b5f3ba8210583266f711eaf4c594b`, 531 tensores, 66.211.541.504 bytes en BF16 y 77.814.592 bytes en F32. Metadatos embebidos: `pdd_steps=6` y `pdd_sigmas=[1.0, 0.9675236940383911, 0.8875485062599182, 0.75, 0.5327739119529724, 0.23200887441635132, 0.0]`.

## Arquitectura y entrenamiento

No se dispone de informacion sobre el entrenamiento del modelo original en la informacion proporcionada: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO o etapas de refinamiento. El repositorio es una conversion de pesos, no un entrenamiento ni un fine-tuning, y el autor lo declara como tal.

Lo que si se documenta es la naturaleza de la conversion. De los 531 tensores, 477 son copias byte a byte. En 52 tensores se aplica un des-interleave de QKV descrito como permutacion de filas sin perdida (`out[part, head, :] = src[head, part, :]`), con 56 cabezas de dimension 128, 21.504 filas por tensor y unos 12,02 GB de payload, bit a bit identico. En 2 tensores se aplica una codificacion delta de la cabeza de salida PDD, que implica redondeo en FP32 y por tanto no es byte a byte identica a la fuente; el error absoluto maximo de decodificacion PDD reportado es 1,86264514923e-09. La verificacion completa se ejecuto en CPU el 2026-11-12 entre las 03:30:22 y las 03:41:02 (+08:00), con una duracion total de 10 minutos y 40 segundos, de los cuales 6 minutos y 8 segundos corresponden a la escritura del archivo de salida.

## Capacidades

- Generacion de imagen a partir de texto (pipeline `text-to-image`).
- Edicion de imagen, segun la etiqueta `image-editing` del repositorio.
- Decodificacion PDD de 6 pasos, con sigmas embebidos en los metadatos del archivo.
- Compatibilidad nominal con ComfyUI 0.45.0 y su directorio `models/diffusion_models/`.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Validacion de la conversion en ComfyUI 0.45.0: cargar el archivo en `models/diffusion_models/` y comprobar que el grafo se construye sin errores antes de cualquier otra prueba. Es el primer paso pendiente segun el propio autor.
- Pruebas de generacion texto-a-imagen en local: usar el baseline citado de 6 pasos, CFG 1, sampler Euler y scheduler simple como punto de partida, sabiendo que no es un resultado verificado con este archivo.
- Edicion de imagenes existentes: aprovechar la etiqueta `image-editing` del modelo base una vez validada la carga, con un text encoder y un VAE compatibles que hay que aportar por separado.
- Medicion de pico de VRAM en GPU: el autor no ha medido este dato y el archivo supera los 48 GiB, por lo que este repositorio sirve como banco de pruebas para cuantificar offloading y headroom real.
- Comparacion frente al release podado de Comfy-Org y a la variante P-H3-Image de PrunaAI: al conservar los pesos completos sin podar, permite evaluar la perdida de calidad asociada al podado.
- Auditoria de integridad de pesos: el SHA256 y la comparacion de 531 tensores permiten verificar la cadena de custodia desde el modelo oficial hasta el archivo de ComfyUI en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta imagenes de muestra, no presenta salidas de otros modelos como propias y declara sin medir la calidad de imagen y el pico de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte explicitamente que el tamano del archivo no es una medida del uso de VRAM y que el pico real es desconocido.
- Los pesos ocupan aproximadamente 61,74 GiB, lo que supera una GPU de 48 GiB; se debe prever offloading y margen de trabajo.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU de 48 GiB o menos requerira offloading; no hay datos de ejecucion en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; el tamano del archivo lo hace inviable sin offloading en cualquier GPU de consumo actual.
- Opciones de despliegue: ComfyUI 0.45.0 como destino declarado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK MiniMax-H3-Image Full BF16 ComfyUI | no disponible (66,29 GB en BF16/F32) | no aplica | no medido | MiniMax-H3-Image Community License | Hugging Face, 0 descargas, 5 likes |
| MiniMaxAI/MiniMax-H3-Image (oficial) | no disponible | no aplica | no disponible | MiniMax-H3-Image Community License | Hugging Face (fuente) |
| Release podado de Comfy-Org | no disponible (podado) | no aplica | no disponible | no disponible | Comfy-Org |
| P-H3-Image (PrunaAI) | no disponible (podado) | no aplica | no disponible | no disponible | PrunaAI |

No se dispone de datos de rendimiento ni de recuento de parametros para ninguno de los cuatro, por lo que la comparacion se limita a formato, procedencia y licencia.

## Limitaciones y advertencias

- La licencia excluye de su ambito territorial a la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos. El uso desde Espana queda fuera del territorio aplicable segun el texto citado.
- Uso comercial por encima de 1 millon de USD de facturacion anualizada, o la prestacion de un servicio alojado, requiere autorizacion previa por escrito de MiniMax.
- La redistribucion exige entregar una copia del acuerdo, incluir avisos destacados en los archivos modificados y distribuir el texto de `NOTICE`.
- El archivo no es byte a byte identico a los pesos oficiales por la codificacion de la cabeza PDD, que implica redondeo en FP32.
- No se ha probado la carga en ComfyUI, la inferencia en GPU, la calidad de imagen ni el pico de VRAM. Cualquier uso en produccion es prematuro sin esa validacion.
- El repositorio solo incluye el modelo de difusion: el text encoder, el VAE y los modelos de mejora de prompt quedan fuera de su alcance y hay que obtenerlos por separado.
- El README incluye un enlace de afiliado a una plataforma de API de terceros (88API); no forma parte del modelo ni esta avalado por MiniMax.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El repositorio registra 0 descargas, por lo que no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/MiniMax-H3-Image-Full-BF16-ComfyUI
- Modelo base oficial: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Revision fijada del modelo base: `00dd081ebdd33315adf2c4d84f64aa327ddf3039`
- Sitio del autor de la conversion: https://aiksk.cc
- Plataforma de API enlazada en el README (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
