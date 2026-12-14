# KumaPower/PD-GAN

## Resumen

PD-GAN (Probabilistic Diverse GAN for Image Inpainting) es un modelo generativo de relleno de imagenes (image inpainting) presentado en CVPR 2021 por Hongyu Liu, Ziyu Wan, Wei Huang, Yibing Song, Xintong Han y Jing Liao. Resuelve el problema de completar regiones ocultas de una imagen de forma probabilistica: a partir de una imagen y una mascara binaria que indica el hueco, genera multiples completaciones diversas y plausibles en lugar de una unica salida determinista. El repositorio de Hugging Face, publicado por KumaPower, distribuye dos checkpoints (General y Face) en formato safetensors FP32 de 1,01 GB cada uno, junto con una red previa CSA congelada.

El modelo es relevante porque combina una arquitectura GAN condicional con modulacion espacial (SPDNorm) y una perdida de diversidad basada en distancia LPIPS, lo que permite obtener variacion controlada en la reconstruccion sin sacrificar coherencia visual. La salida es una imagen RGB de 256 x 256 pixeles, y el pipeline declarado es image-to-image. El uso esta restringido a investigacion no comercial segun la licencia pd-gan-research-use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN condicional con red previa CSA congelada, siete bloques residuales SPDNorm y decodificador condicionado por latente de 128 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en FP32 |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | pd-gan-research-use (uso de investigacion, no comercial) |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

PD-GAN emplea una red generadora condicional que recibe la imagen con el hueco y la mascara de visibilidad. Una red CSA congelada predice una imagen gruesa una sola vez por entrada; esa prediccion y la mascara alimentan siete bloques residuales SPDNorm que guian cada muestra. Un vector latente de 128 dimensiones se inyecta en el decodificador a resoluciones de 16, 32 y 64 pixeles. La confianza dura decae hacia el interior del hueco y una compuerta suave aprendida controla el atajo. El discriminador es un PatchGAN condicional combinado con un discriminador global con regularizacion R1 y una perdida hinge de diversidad sobre la distancia LPIPS entre dos completaciones generadas.

Los datos de entrenamiento del bundle General incluyen Unsplash, Places365-Standard y HDTF, con un paso EMA de 29.000. El bundle Face se entrena con fotogramas alineados de HDTF y un paso EMA de 21.500. La red CSA se fija en el paso 156.181. No se especifica el numero total de tokens ni de imagenes en la informacion disponible.

## Capacidades

- Relleno de imagenes (inpainting) a partir de una imagen y una mascara binaria donde el blanco marca el hueco y el negro conserva la entrada.
- Generacion de multiples completaciones diversas para una misma entrada mediante semillas distintas.
- Condicionamiento multi-escala por latente de 128 dimensiones en resoluciones de 16, 32 y 64 pixeles.
- Salida RGB de 256 x 256 pixeles en la que los pixeles visibles coinciden exactamente con la imagen redimensionada.
- Dos variantes especializadas: General para escenas, objetos y fotografias mixtas; Face para retratos centrados y alineados.
- Inferencia en CPU o GPU (device="cuda") mediante la libreria pdgan.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Restauracion de fotografias danadas: el modelo rellena rasguños, manchas o zonas perdidas de una imagen fija usando la mascara correspondiente, y permite generar varias alternativas para elegir la mas plausible.
- Eliminacion de objetos no deseados: se enmascara el objeto a retirar y PD-GAN sintetiza el fondo coherente con el contexto circundante en escenas naturales del bundle General.
- Completado de retratos con huecos faciales: el bundle Face reconstruye zonas ocultas de rostros alineados, util para experimentos de restauracion controlada en investigacion.
- Aumento de datos para vision por computador: generar variantes diversas de imagenes con oclusiones sinteticas para entrenar modelos robustos a huecos o mascaras.
- Prototipado en investigacion de inpainting: comparar metodologias probabilisticas frente a enfoques deterministas gracias a la diversidad controlada por semilla.
- Evaluacion de pipelines de image-to-image: integrar el modelo como referencia en estudios comparativos de reconstruccion de imagenes con mascaras de distinta cobertura (desde huecos pequenos como una boca hasta huecos grandes como una cara completa).
- Generacion de fondos sinteticos para composicion: completar regiones de una escena para producir fondos alternativos antes de un montaje posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona ejemplos cualitativos seleccionados y no incluye metricas cuantitativas (FID, LPIPS, PSNR u otras) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada checkpoint pesa 1,01 GB en FP32, por lo que la huella en memoria es moderada y cabe en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos unos pocos GB de VRAM; el modelo tambien funciona en CPU segun la documentacion (device="cpu").
- Cabe en GPU de consumo: si, al tratarse de un GAN de 256 x 256 con pesos de ~1 GB; no se especifica un modelo concreto de GPU.
- Opciones de despliegue: libreria Python pdgan (CLI `pdgan infer` y API `load_model`) sobre PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia cualitativa, PD-GAN se enmarca en la familia de modelos GAN de inpainting presentados en CVPR 2021, pero no se incluyen metricas ni especificaciones de alternativas como LaMa, MAT o AOT-GAN en la model card.

## Limitaciones y advertencias

- Los huecos grandes pueden producir geometria o anatomia facial incoherente.
- Los huecos pequenos pueden mostrar poca variacion entre muestras.
- Los retratos generados pueden cambiar la identidad de la persona y no deben usarse para inferir rasgos faciales ocultos.
- La licencia pd-gan-research-use restringe el uso comercial; incluye atribucion de CSA y terminos no comerciales en NOTICES.md.
- Los ejemplos publicados son salidas cualitativas seleccionadas, no una evaluacion sistematica.
- La salida esta fijada a 256 x 256 RGB; no se documenta soporte para resoluciones mayores.
- El modelo no procesa texto ni tiene capacidades linguisticas, de razonamiento o de agentes.
- No se especifican sesgos conocidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/KumaPower/PD-GAN
- Demo (Space): https://huggingface.co/spaces/KumaPower/PD-GAN-Studio
- Codigo fuente: https://github.com/KumapowerLIU/PD-GAN
- Paper (CVPR 2021): https://openaccess.thecvf.com/content/CVPR2021/papers/Liu_PD-GAN_Probabilistic_Diverse_GAN_for_Image_Inpainting_CVPR_2021_paper.pdf
- Documentacion de entrenamiento: https://github.com/KumapowerLIU/PD-GAN/blob/main/docs/training.md
- Documentacion de datos y mascaras: https://github.com/KumapowerLIU/PD-GAN/blob/main/docs/data.md
- Ejemplos y semillas: https://github.com/KumapowerLIU/PD-GAN/tree/main/examples
- Aviso de uso de investigacion: https://huggingface.co/KumaPower/PD-GAN/blob/main/NOTICES.md
- Red CSA: https://huggingface.co/KumaPower/CSA
