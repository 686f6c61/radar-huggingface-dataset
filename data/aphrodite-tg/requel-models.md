# aphrodite-tg/requel-models

## Resumen

Requel Models es un repositorio espejo de pesos en formato ONNX que utiliza la aplicacion Requel, una herramienta gratuita y no comercial de estilizacion de imagen y video. El repositorio no contiene ningun modelo entrenado por sus mantenedores (el usuario aphrodite-tg): agrupa en un unico lugar los once archivos de pesos que la aplicacion descarga bajo demanda, evitando empaquetar unos 400 MB dentro de cada compilacion del programa.

El contenido es heterogeneo: incluye un detector de objetos salientes para eliminacion de fondo (U^2-Net), dos modelos de superresolucion de la familia Real-ESRGAN (x2 y x4), dos variantes de UltraSharpV2 para reescalado con preservacion de detalle, cuatro modelos AnimeGAN de estilizacion (v2 y v3 en estilos Ghibli, Hayao y Shinkai) y un etiquetador de imagenes basado en Vision Transformer (WD ViT Tagger v3) con su lista de etiquetas.

El interes practico del repositorio es de distribucion y trazabilidad, no de investigacion: cada archivo conserva su licencia original, documentada en una tabla con autor y enlace a la fuente, y se publican sumas SHA-256 para verificar las descargas. La licencia global es mixta (`other`), con varios archivos restringidos a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta por archivo: U^2-Net (deteccion de objetos salientes), RRDB/ESRGAN (superresolucion), generadores GAN de estilizacion (AnimeGAN), Vision Transformer (etiquetado) |
| Parametros totales | No disponible (no se publican recuentos por archivo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los archivos se distribuyen ya exportados a ONNX, sin variantes cuantizadas documentadas |
| Idiomas soportados | No disponible (las etiquetas del tagger estan en ingles) |
| Licencia | Mixta (`other`): Apache-2.0, BSD-3-Clause, CC-BY-NC-SA-4.0 y AnimeGAN-NC |
| Formato de pesos | ONNX (mas un CSV de etiquetas y un archivo `checksums.sha256`) |

Tamano total del repositorio: 0,8 GB. Desglose por archivo:

| Archivo | Tamano | Licencia | Autor |
|---|---:|---|---|
| `u2net.onnx` | 168 MB | Apache-2.0 | Xuebin Qin y autores de U^2-Net |
| `RealESRGAN_x2plus.onnx` | 64 MB | BSD-3-Clause | Xintao Wang y autores de Real-ESRGAN |
| `RealESRGAN_x4plus.onnx` | 64 MB | BSD-3-Clause | Xintao Wang y autores de Real-ESRGAN |
| `UltraSharpV2.onnx` | 49 MB | CC-BY-NC-SA-4.0 | Kim2091 |
| `UltraSharpV2_Lite.onnx` | 29 MB | CC-BY-NC-SA-4.0 | Kim2091 |
| `AnimeGANv2.onnx` | 10 MB | AnimeGAN-NC | Asher Chan (TachibanaYoshino) |
| `AnimeGANv3_Ghibli_c1_e299.onnx` | 7 MB | AnimeGAN-NC | Asher Chan (TachibanaYoshino) |
| `AnimeGANv3_Hayao_36.onnx` | 4 MB | AnimeGAN-NC | Asher Chan (TachibanaYoshino) |
| `AnimeGANv3_Shinkai_37.onnx` | 4 MB | AnimeGAN-NC | Asher Chan (TachibanaYoshino) |
| `wd-vit-tagger-v3.onnx` | 361 MB | Apache-2.0 | SmilingWolf |
| `wd-vit-tagger-v3-tags.csv` | 0 MB | Apache-2.0 | SmilingWolf |

## Arquitectura y entrenamiento

El repositorio no documenta arquitecturas ni procesos de entrenamiento propios: los pesos provienen de proyectos externos y se redistribuyen sin modificaciones cuando existe una copia upstream identica, o como conversiones a ONNX cuando el proyecto original solo publica checkpoints de PyTorch (`.pth`), caso de los dos Real-ESRGAN y de UltraSharpV2.

Por familia, las arquitecturas conocidas de los proyectos de origen son: U^2-Net, una red de dos niveles con modulos residuales U-blocks para segmentacion de objetos salientes; Real-ESRGAN, basada en bloques RRDB con entrenamiento sobre degradaciones sinteticas para superresolucion realista; AnimeGANv2 y v3, generadores GAN con perdidas de consistencia de contenido y estilo para transferencia de estilo anime; y WD ViT Tagger v3, un Vision Transformer que produce puntuaciones multi-etiqueta sobre un vocabulario de etiquetas de danbooru. No hay informacion en la model card sobre volumen de datos, regimen de entrenamiento ni tecnicas de ajuste.

## Capacidades

- Eliminacion de fondo y deteccion de objetos salientes mediante `u2net.onnx`.
- Superresolucion x2 y x4 de imagenes con `RealESRGAN_x2plus.onnx` y `RealESRGAN_x4plus.onnx`.
- Reescalado x4 con preservacion de detalle mediante `UltraSharpV2.onnx`, y variante ligera `UltraSharpV2_Lite.onnx` de menor coste.
- Estilizacion anime generica con `AnimeGANv2.onnx`.
- Estilizacion en tres estilos concretos: Ghibli (`AnimeGANv3_Ghibli_c1_e299.onnx`), Hayao (`AnimeGANv3_Hayao_36.onnx`) y Shinkai (`AnimeGANv3_Shinkai_37.onnx`).
- Etiquetado automatico de imagenes de vestuario con `wd-vit-tagger-v3.onnx`, usando el vocabulario de `wd-vit-tagger-v3-tags.csv`.
- Ejecucion en formato ONNX, lo que permite inferencia con ONNX Runtime en CPU o GPU sin dependencias de PyTorch.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue: son modelos de vision puramente.

## Casos de uso

- Eliminacion de fondo en herramientas de edicion: `u2net.onnx` genera una mascara de objeto saliente que se aplica como canal alfa para recortar sujetos en fotos de producto o retratos, sin necesidad de segmentacion manual.
- Restauracion y reescalado de imagenes antiguas o de baja resolucion: `RealESRGAN_x4plus.onnx` multiplica por cuatro la resolucion con un modelo entrenado frente a degradaciones realistas, adecuado para digitalizar material de archivo.
- Flujos de impresion o publicacion: `RealESRGAN_x2plus.onnx` ofrece un aumento moderado con menor coste computacional cuando no se necesita el factor x4.
- Estilizacion artistica de fotos para proyectos personales o academicos: los modelos AnimeGAN convierten fotografias en ilustraciones con estetica anime, Ghibli, Hayao o Shinkai; al ser de uso no comercial, encajan en docencia, investigacion y proyectos sin animo de lucro.
- Etiquetado automatico de catalogos de vestuario: `wd-vit-tagger-v3.onnx` puntua etiquetas sobre cada imagen y alimenta una biblioteca de conjuntos indexada por atributos, tal como describe la model card para la funcion de biblioteca de Requel.
- Preprocesado en pipelines de vision por computador: los ONNX se integran en ONNX Runtime para segmentar, reescalar y etiquetar lotes de imagenes antes de pasarlos a otro modelo, con verificacion de integridad mediante `sha256sum -c checksums.sha256`.
- Distribucion de aplicaciones de escritorio: el propio caso de uso del repositorio, servir como CDN de pesos para que una aplicacion descargue solo los archivos que el usuario necesita en lugar de incluirlos en el binario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de PSNR, SSIM, LPIPS, IoU ni mAP para ninguno de los archivos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano de archivo, los modelos AnimeGAN (4-10 MB) y UltraSharpV2_Lite (29 MB) son los mas ligeros; `wd-vit-tagger-v3.onnx` (361 MB) y `u2net.onnx` (168 MB) son los mas pesados en memoria.
- GPU recomendadas: no disponible. Al ser modelos ONNX pequenos, cualquier GPU con soporte de ONNX Runtime (CUDA o DirectML) deberia poder ejecutarlos; no se documentan modelos concretos como A100, H100 o RTX 4090.
- Caben en GPU de consumo: previsiblemente si, dado que el archivo mas grande ocupa 361 MB, pero la model card no lo confirma ni indica que tarjetas concretas se han probado.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) es el runtime natural; la aplicacion Requel los consume directamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio agrupa modelos de tareas distintas (segmentacion, superresolucion, estilizacion, etiquetado) y la informacion proporcionada no incluye datos de rendimiento que permitan compararlos con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia mixta: `UltraSharpV2.onnx`, `UltraSharpV2_Lite.onnx` y los cuatro modelos AnimeGAN son de uso exclusivamente no comercial. Para uso comercial hay que solicitar autorizacion al autor original; en el caso de AnimeGAN existe una carta de autorizacion comercial bajo peticion por correo.
- CC-BY-NC-SA-4.0 exige atribucion y compartir las adaptaciones bajo los mismos terminos, ademas de prohibir el uso comercial.
- Los archivos Apache-2.0 y BSD-3-Clause permiten uso comercial, pero obligan a conservar el texto de licencia, la atribucion y, en BSD, el aviso de copyright y la exencion de responsabilidad.
- El repositorio es un espejo no oficial: no todos los archivos tienen copia upstream identica; varios son conversiones a ONNX realizadas por el mantenedor del espejo, sin documentacion del procedimiento de conversion ni de posibles diferencias numericas frente a los pesos originales.
- El mantenedor declara que eliminara el espejo si algun autor lo solicita, por lo que la disponibilidad a largo plazo no esta garantizada.
- No hay informacion sobre sesgos, tasas de alucinacion ni limitaciones de dominio de los modelos subyacentes; al tratarse de modelos de vision, el riesgo relevante es de artefactos, halos o perdida de detalle en superresolucion y de estilizaciones que alteren rasgos faciales.
- Las etiquetas del tagger estan en ingles y orientadas a vocabulario de danbooru, lo que limita su utilidad fuera de ese dominio.
- No se documentan requisitos de version de ONNX Runtime ni de operadores ONNX soportados, lo que puede provocar incompatibilidades en runtimes antiguos.
- La fecha de creacion del repositorio (2026-09-02) y la ausencia de descargas registradas implican que no hay evidencia publica de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aphrodite-tg/requel-models
- Aplicacion Requel: https://gitgud.io/xchange-life/xcl-requel-experiments
- U^2-Net: https://github.com/xuebinqin/U-2-Net
- Copia de `u2net.onnx` en releases de rembg: https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net.onnx
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- UltraSharpV2 (OpenModelDB): https://openmodeldb.info/models/4x-UltraSharpV2
- AnimeGANv2: https://github.com/TachibanaYoshino/AnimeGANv2
- AnimeGANv3: https://github.com/TachibanaYoshino/AnimeGANv3
- Release de AnimeGANv3 con los ONNX de Hayao y Shinkai: https://github.com/TachibanaYoshino/AnimeGANv3/releases/download/v1.1.0/AnimeGANv3_Hayao_36.onnx y https://github.com/TachibanaYoshino/AnimeGANv3/releases/download/v1.1.0/AnimeGANv3_Shinkai_37.onnx
- WD ViT Tagger v3: https://huggingface.co/SmilingWolf/wd-vit-tagger-v3
- Licencia CC-BY-NC-SA-4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
