# aoleg/colorize

## Resumen

`aoleg/colorize` es un repositorio de pesos de modelos de colorizacion de imagenes en blanco y negro, empaquetados en formato safetensors para su uso por la aplicacion SR Upscale. No es un modelo de lenguaje ni un transformer generativo de texto: contiene tres checkpoints derivados de la arquitectura DDColor-L (Dual Decoders, ICCV 2023) de Xiaoyang Kang et al., orientados a la tarea image-to-image de colorizacion fotorrealista.

Los tres ficheros incluidos son `ddcolor-artistic.safetensors` (pesos artisticos de DDColor-L, colores vivos), `ddcolor-modelscope.safetensors` (pesos ModelScope, colores contenidos) y `old-photos-1.safetensors` (ajuste fino desde Artistic para fotografias en blanco y negro y viradas, especialmente pelicula de los anos 1950 a 1980). El modelo base declarado es `piddnad/ddcolor_artistic`, con licencia Apache-2.0.

Su relevancia es practica: ofrece pesos listos para produccion en bfloat16 y safetensors (eliminando la dependencia de pickle de PyTorch), con nombres de tensor y metadatos adaptados al motor de SR Upscale, y un checkpoint especificamente entrenado para el pase local por mosaicos de esa aplicacion. El repositorio ocupa 1,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDColor-L (dual decoders, ICCV 2023) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; pesos almacenados en bfloat16 |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DDColor, presentada en el articulo "DDColor: Towards Photo-Realistic Image Colorization via Dual Decoders" (ICCV 2023). Se trata de un diseno de doble decodificador para colorizacion de imagenes: un decodificador se encarga de la prediccion de color y otro de la reconstruccion de la imagen, combinando informacion semantica y de apariencia para producir colorizaciones fotorrealistas. El codigo de referencia esta publicado en el repositorio `piddnad/DDColor` bajo Apache-2.0.

Los pesos originales proceden de dos variantes: Natural (ModelScope), entrenada sobre ImageNet, y Artistic, entrenada sobre ImageNet mas datos privados. El checkpoint `old-photos-1` se ajusto adicionalmente desde Artistic con fotografias en color del archivo PastVu y un conjunto de fotografias de transporte de epoca, convertidas a gris mediante una respuesta de pelicula simulada; ademas se entreno para el pase local por mosaicos de la aplicacion SR Upscale. Los cambios respecto a los originales incluyen la conversion de pickle de PyTorch a safetensors, el almacenamiento en bfloat16 y la adaptacion de nombres de tensor y metadatos al motor de SR Upscale.

## Capacidades

- Colorizacion de imagenes en blanco y negro a color, con dos estilos seleccionables: Artistic (colores vivos) y Natural (colores restringidos).
- Ajuste especifico para fotografias antiguas y viradas, especialmente pelicula de los anos 1950 a 1980, mediante el checkpoint Old photos.
- Procesamiento por mosaicos (tiled local pass) para imagenes de gran resolucion, segun el entrenamiento del checkpoint Old photos.
- Integracion directa con la aplicacion SR Upscale, que descarga los pesos bajo demanda.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, soporte de agentes ni capacidades multilingues: es exclusivamente un modelo de vision image-to-image.

## Casos de uso

- Restauracion de archivo fotografico: el checkpoint Old photos permite colorizar fotografias en blanco y negro y viradas de mediados del siglo XX, un escenario para el que fue ajustado con imagenes del archivo PastVu y pelicula de epoca simulada.
- Colorizacion artistica de retratos y escenas: el checkpoint Artistic, con pesos DDColor-L entrenados sobre ImageNet y datos privados, produce colorizaciones de saturacion alta adecuadas para uso editorial o creativo.
- Colorizacion conservadora para documentacion: el checkpoint Natural (pesos ModelScope) ofrece colores mas contenidos, apropiado cuando se busca una interpretacion sobria de la escena.
- Procesado de imagenes de alta resolucion: el pase local por mosaicos permite colorizar imagenes grandes por regiones, evitando limitaciones de memoria del motor de inferencia.
- Integracion en la aplicacion SR Upscale: los pesos estan empaquetados con nombres de tensor y metadatos del motor, de modo que la aplicacion los carga y descarga bajo demanda sin conversion adicional.
- Flujos de reescalado y mejora de imagen: al combinarse con el pipeline de SR Upscale, la colorizacion se aplica como etapa posterior al reescalado en un mismo proceso.
- Prototipado de pipelines de vision: al estar en safetensors y bfloat16, los pesos se cargan sin pickle de PyTorch, lo que simplifica su inspeccion y su uso en entornos con restricciones de seguridad de serializacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de evaluacion (por ejemplo, FID, LPIPS o PSNR) para los tres checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio completo pesa 1,4 GB, por lo que un unico checkpoint en bfloat16 ocupa una fraccion de ese total.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de un modelo de vision de tamano moderado es previsible que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: la aplicacion SR Upscale (carga los safetensors bajo demanda); el codigo de referencia DDColor permite inferencia con PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aoleg/colorize (DDColor-L, 3 checkpoints) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face, safetensors bfloat16 |
| piddnad/ddcolor_artistic | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face, pesos originales |
| piddnad/ddcolor_modelscope | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face, pesos originales |

Los tres modelos comparten arquitectura DDColor-L; la diferencia principal de `aoleg/colorize` es el empaquetado en safetensors bfloat16 con metadatos para SR Upscale y la inclusion del checkpoint Old photos ajustado para fotografias de epoca.

## Limitaciones y advertencias

- Los colores generados son una interpretacion plausible, no una reconstruccion historica fiable; el modelo puede asignar colores incorrectos a objetos, ropa o vehiculos.
- El checkpoint Old photos se ajusto con un conjunto limitado de fuentes (archivo PastVu y fotografias de transporte de epoca), por lo que su comportamiento fuera de ese dominio no esta documentado.
- No hay informacion sobre sesgos demograficos o culturales en la colorizacion de piel, vestimenta o entornos.
- No se han publicado metricas de calidad objetivas para ninguno de los tres checkpoints.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe conservar el aviso de licencia y la atribucion a los autores originales de DDColor y a los pesos de `piddnad`.
- El repositorio no declara idiomas ni contexto porque no es un modelo linguistico; cualquier expectativa de uso como modelo de texto es inaplicable.
- El checkpoint Old photos fue entrenado para el pase por mosaicos de SR Upscale; su uso fuera de ese motor no ha sido validado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aoleg/colorize
- Modelo base (pesos artisticos): https://huggingface.co/piddnad/ddcolor_artistic
- Pesos ModelScope: https://huggingface.co/piddnad/ddcolor_modelscope
- Codigo de referencia DDColor: https://github.com/piddnad/DDColor
- Articulo DDColor (ICCV 2023): "DDColor: Towards Photo-Realistic Image Colorization via Dual Decoders", Xiaoyang Kang et al.
