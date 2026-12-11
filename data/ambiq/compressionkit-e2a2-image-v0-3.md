# Ambiq/compressionkit-e2a2-image-v0.3

## Resumen

E2A2 `image` (Encoding Efficient Asymmetric Autoencoders) es un códec neuronal de imagen para imagenes RGB de 8 bits desarrollado originalmente por Dan Jacobellis. Este repositorio, publicado por Ambiq, no entrena el modelo: redistribuye los pesos originales con permiso del autor, reorganizados en dos mitades (encoder y decoder) que se cargan de forma independiente, junto con las tablas del codificador de entropia GGDLPC y los ficheros que consume compressionkit v0.3.

El modelo resuelve compresion de imagen con una curva tasa-distorsion explicitamente documentada: opera en cinco puntos de operacion segun el numero acumulado de canales latentes (`[3, 9, 15, 21, 27]`), midiendo la tasa en bits por pixel (bpp) y la calidad en PSNR sobre la imagen RGB normalizada a [0, 1]. La propiedad de prefijo de bits entre puntos de operacion permite truncar el flujo del punto mas alto para obtener los inferiores, lo que facilita escalabilidad de tasa sin re-codificar.

Es relevante ahora porque forma parte de la pre-release de compressionkit v0.3, la herramienta de Ambiq para evaluacion y desarrollo de codecs neuronales, e incluye decodificadores LiteRT (`.tflite`) que ejecutan en navegador sobre LiteRT.js en CPU. El repositorio ocupa 9,1 GB y esta pensado como referencia de evaluacion, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder asimetrico (encoder y decoder separables) con codificador de entropia GGDLPC |
| Parametros totales | no disponible (pesos encoder 280.812 bytes; decoder 2.129.494.748 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (codec de imagen; entrada `(3, H, W)` recortada a macroregiones de 64 pixeles) |
| Tipos de cuantizacion | fp32 en los pesos safetensors y en los `.tflite`; no se documentan otras |
| Idiomas soportados | no aplica (codec de imagen, no modelo de lenguaje) |
| Licencia | other / `redistributed-with-permission` (redistribucion con permiso del autor) |
| Formato de pesos | safetensors (encoder y decoder por separado), JSON de configuracion y entropia, y `.tflite` (LiteRT) para navegador |

## Arquitectura y entrenamiento

E2A2 es un autoencoder asimetrico: la mitad encoder y la mitad decoder se construyen y cargan por separado, cada una con su `config.json` completo de la fuente original para que cada mitad sea autocontenida. La compresion se completa con un codificador de entropia GGDLPC cuyas tablas se almacenan en `encoder/entropy.json`. Los puntos de operacion se definen por canales latentes acumulados `[3, 9, 15, 21, 27]`; el flujo de un punto inferior es un prefijo literal de bits del flujo del punto mas alto, y las tasas son bits codificados entropicamente.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; se trata de un codec, no de un modelo generativo de lenguaje. La evaluacion publicada es la curva tasa-distorsion (`rd.json`, byte a byte identica a la del release original) medida sobre las 24 imagenes Kodak, en bpp con PSNR sobre RGB mapeado a [0, 1]. El autor indica que ni el codec ni el codificador de entropia se entrenaron ni ajustaron sobre Kodak. Los pesos del repositorio son identicos tensor a tensor a los de la revision `2c4f517c` del release original.

## Capacidades

- Compresion y descompresion de imagenes RGB de 8 bits con entrada float32 `(3, H, W)` normalizada como sRGB / 127.5 − 1.
- Cinco puntos de operacion de tasa seleccionables mediante canales latentes acumulados: 3, 9, 15, 21 y 27.
- Truncado de flujo: el flujo de un punto de operacion inferior es prefijo de bits del superior, lo que permite decodificar a menor tasa sin recodificar.
- Carga separada de encoder (solo codificacion) y decoder (solo decodificacion), util para despliegues donde solo se necesita una mitad.
- Decodificacion en navegador mediante ventanas LiteRT sobre LiteRT.js en CPU, con solapamiento (`chunk` de 256 pixeles y `margin` de 64) y union de salidas.
- Calibracion sobre datos propios mediante `compressionkit.calibrate`, que ajusta un mapa de entrada sobre el split de entrenamiento del usuario.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Evaluacion de codecs neuronales: usar `rd.json` y las 24 imagenes Kodak como referencia para comparar la curva tasa-distorsion de E2A2 con otros codecs en el mismo pipeline de compressionkit.
- Prototipado de compresion en aplicaciones de imagen: codificar con la mitad encoder y decodificar con la mitad decoder en un servicio separado, aprovechando que ambas mitades se cargan de forma independiente.
- Compresion adaptativa por ancho de banda: seleccionar entre los cinco puntos de operacion (3 a 27 canales latentes) segun la tasa disponible, ya que los flujos inferiores son prefijos de bits del superior.
- Demostraciones en navegador: desplegar los `.tflite` de `web/` con LiteRT.js para decodificar imagenes en el cliente sin backend, con diferencias de PSNR frente a la decodificacion PyTorch completa del orden de 1e-05 a 1.9e-03 dB.
- Investigacion sobre codificadores de entropia: estudiar la integracion de GGDLPC con un autoencoder asimetrico y las tablas de entropia asociadas.
- Calibracion en dominios propios: ajustar el mapa de entrada con `compressionkit.calibrate` sobre un split de entrenamiento antes de medir calidad en datos distintos de los del release original.

## Benchmarks y rendimiento

La informacion disponible incluye la curva tasa-distorsion (`rd.json`) sobre las 24 imagenes Kodak, pero no se proporcionan los valores numericos de bpp y PSNR en el texto de la model card. Se documenta unicamente la diferencia de PSNR entre la decodificacion por ventanas en LiteRT.js y la decodificacion PyTorch completa:

| Fichero | Punto de operacion | Chunk | Margin | Bytes | Diferencia PSNR (dB) |
|---|---|---|---|---|---|
| `web/image_op3_chunk256_m64.tflite` | 3 | 256 px | 64 | 228.033.684 | 1.9e-03 |
| `web/image_op9_chunk256_m64.tflite` | 9 | 256 px | 64 | 228.199.572 | 1.2e-04 |
| `web/image_op15_chunk256_m64.tflite` | 15 | 256 px | 64 | 455.569.908 | 1.0e-05 |
| `web/image_op21_chunk256_m64.tflite` | 21 | 256 px | 64 | 607.703.092 | 1.9e-04 |
| `web/image_op27_chunk256_m64.tflite` | 27 | 256 px | 64 | 610.357.300 | 1.3e-04 |

No se han publicado en la informacion disponible resultados comparativos con otros codecs (JPEG, WebP, VVC, otros codecs neuronales) ni valores absolutos de bpp o PSNR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero `decoder/weights.safetensors` ocupa 2.129.494.748 bytes (aproximadamente 2 GB en fp32) y el encoder solo 280.812 bytes.
- GPU recomendadas: no disponibles; la model card no especifica requisitos de GPU para la inferencia PyTorch.
- Cabe en GPU de consumo: probablemente si para el decoder completo en fp32 (unos 2 GB de pesos), aunque no se documenta el pico de memoria de activaciones para imagenes de gran tamano.
- Opciones de despliegue: compressionkit v0.3 (pre-release) mediante `compressionkit.e2a2.hub`; LiteRT/LiteRT.js para los `.tflite` de `web/` en navegador (CPU).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de E2A2 frente a otros codecs, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa de categoria:

| Modelo | Tipo | Puntos de operacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E2A2 `image` (este repo) | Autoencoder asimetrico + GGDLPC | 5 (3 a 27 canales) | safetensors, tflite | redistribucion con permiso | Hugging Face, compressionkit v0.3 |
| Codecs neuronales alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |
| Codecs clasicos (JPEG, WebP) | no neuronal | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de produccion: la model card lo describe como codec de referencia para evaluacion y desarrollo con compressionkit, no cualificado para ningun producto ni uso regulado.
- La calidad sobre datos distintos de los del release original no esta caracterizada; es necesario medirla con datos propios mediante `compressionkit.calibrate`.
- La licencia es `other` con nombre `redistributed-with-permission`; el uso comercial queda sujeto a los terminos del release original y al permiso del autor, Dan Jacobellis, y no se detallan en la informacion disponible.
- La entrada debe ser float32 `(3, H, W)` en el rango sRGB / 127.5 − 1 y recortada a macroregiones completas de 64 pixeles; compressionkit no convierte tipos ni rangos.
- Los decodificadores de navegador (`web/`) no los descargan los loaders de compressionkit; se usan solo en la demo web y con las limitaciones de LiteRT.js en CPU.
- No hay datos publicados sobre sesgos, alucinacion o comportamiento multilingue porque no es un modelo de lenguaje; esas categorias no aplican.
- La pre-release de compressionkit v0.3 implica que las APIs de carga pueden cambiar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ambiq/compressionkit-e2a2-image-v0.3
- Release original de los pesos: https://huggingface.co/danjacobellis/E2A2/tree/2c4f517c51cee1af692f2e6e8ffe0bdffd1d248c/image
- Pagina del codec: https://danjacobellis.net/compressors/E2A2_image
- Codificador de entropia GGDLPC: https://danjacobellis.net/GGDLPC/
- Repositorio compressionkit: https://github.com/AmbiqAI/compressionkit
