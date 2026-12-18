# AlbeRota/UnReflectAnything

## Resumen

UnReflectAnything es un modelo de vision por computador para eliminacion de reflejos especulares (highlights) en imagenes RGB. Desarrollado por Alberto Rota y colaboradores (vinculado a CVPR 2026 y con afiliaciones que incluyen entornos de investigacion en vision quirurgica), toma una imagen RGB con brillos especulares y devuelve una version "solo difusa" limpia, sin reflejos. La propuesta clave es que no necesita imagenes de entrada adicionales ni geometria 3D: opera solo con RGB.

Tecnicamente, el modelo se construye sobre un encoder DINOv3-large preentrenado al que se anaden un predictor de mascara de reflejos, un inpainter de tokens en espacio latente y un decoder DPT que proyecta de vuelta al espacio de pixeles. El entrenamiento utiliza supervision sintetica de especularidades: se infiere la geometria 3D con MoGe-2 y se renderizan highlights con un modelo Blinn-Phong, muestreando la posicion de la fuente de luz en cada iteracion.

Es relevante porque aborda un problema clasico de vision (separacion intrínseca de componentes difusa y especular) con un enfoque de supervision sintetica y espacio de caracteristicas DINOv3, aplicable tanto a escenas interiores naturales como a imagen quirurgica/endoscopica. El repositorio ocupa 31 GB, coherente con pesos de un modelo basado en DINOv3-large.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DINOv3-large (ViT-L/16) + Reflection Predictor + Token Inpainter + Decoder DPT |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; ejemplo de inferencia con 448x448) |
| Tipos de cuantizacion | no disponible (pesos en `.pth`) |
| Idiomas soportados | no aplica (modelo de vision imagen-a-imagen) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch), descargados via `unreflectanything download --weights` |

## Arquitectura y entrenamiento

El pipeline tiene cinco componentes: un encoder E basado en DINOv3-large preentrenado que extrae el mapa de caracteristicas F_l de la imagen de entrada I; un Reflection Predictor H que predice una mascara suave de highlights; una operacion de masking P que aplica `(1 - P) * F_l` para eliminar caracteristicas contaminadas por reflejos; un Token Inpainter T que sintetiza la informacion faltante en espacio de embeddings usando el contexto limpio circundante y un token de mascara aprendido, produciendo F_comp; y un decoder D que proyecta F_comp al espacio de pixeles para generar la imagen difusa I_diff.

El entrenamiento se realiza en dos etapas. Primero se preentrena el decoder DPT en configuracion de autoencoder (minimizando `L(M_θ(I), I)`) para que reconstruya texturas RGB realistas desde el espacio latente de DINOv3. Despues se entrena el pipeline completo de extremo a extremo para predecir las mascaras de reflejo y rellenarlas con el Token Inpainter, afinando tambien el decoder en esta fase. La supervision es sintetica: se infiere la geometria 3D con MoGe-2 y se renderizan highlights con un modelo Blinn-Phong, muestreando aleatoriamente la posicion de la luz en cada iteracion para aumentar la heterogeneidad.

## Capacidades

- Eliminacion de reflejos especulares (highlight removal) sobre imagenes RGB, devolviendo una salida solo difusa.
- Procesamiento imagen-a-imagen (pipeline `image-to-image`).
- Funciona tanto en escenas interiores naturales como en dominio quirurgico/endoscopico.
- Prediccion de mascaras de reflejo (Reflection Predictor) como componente interno.
- Reconstruccion en espacio latente mediante inpainting de tokens.
- API Python (`unreflectanything.model()`, `unreflectanything.inference(...)`) y CLI (`ura`, `unreflect`, `unreflectanything`) con subcomandos de inferencia, evaluacion y verificacion.
- No dispone de capacidades de generacion de texto, codigo, tool calling ni agentes: es un modelo puramente de vision.

## Casos de uso

- Limpieza de imagen endoscopica y quirurgica: el modelo se entreno explicitamente con dominio quirurgico/endoscopico, por lo que puede eliminar brillos especulares de superficies humedas que degradan la visibilidad del tejido en video quirurgico.
- Preprocesamiento para pipelines de vision por computador: eliminar highlights antes de tareas downstream (segmentacion, deteccion, reconstruccion) mejora la consistencia de las caracteristicas extraidas.
- Fotografia de producto e interiores: retirar reflejos en superficies brillantes (cristal, metal, plastico) para obtener una imagen difusa utilizable en catalogos o retoque.
- Reconstruccion 3D y fotogrametria: reducir especularidades antes de la reconstruccion para evitar artefactos en texturizado y correspondencia de puntos.
- Datasets y aumentacion: generar pares imagen-con-reflejo / imagen-difusa para entrenar otros modelos de separacion intrínseca.
- Analisis de imagen medica asistido: preprocesar capturas con iluminacion no controlada para mejorar la deteccion posterior de estructuras.
- Integracion en herramientas de linea de comandos: el CLI `ura inference` permite procesar lotes de imagenes en pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo se basa en DINOv3-large y el repositorio ocupa 31 GB, lo que sugiere pesos de varios GB; la inferencia en GPU es la ruta esperada (el ejemplo de la model card usa `.cuda()`).
- GPU recomendadas: no disponible. Por el tamano del backbone (ViT-L), se espera que requiera GPU con memoria suficiente para un ViT-large mas el decoder DPT; no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible; no se confirma ni descarta.
- Opciones de despliegue: paquete Python `unreflectanything` (pip) con API y CLI; descarga de pesos via `unreflectanything download --weights`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de comparativas con modelos similares en la informacion disponible. El modelo se posiciona frente a metodos de eliminacion de reflejos especulares en vision por computador, pero no se dispone de cifras ni de una tabla comparativa en la documentacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos; al ser un modelo de vision entrenado con supervision sintetica, su comportamiento en dominios muy distintos a los de entrenamiento (interiores y quirurgico) es incierto.
- Riesgo de artefactos o alucinacion visual: el Token Inpainter sintetiza informacion faltante en espacio latente, por lo que puede reconstruir texturas plausibles pero no reales en zonas con reflejos extensos.
- La supervision es sintetica (renderizado Blinn-Phong sobre geometria estimada con MoGe-2), lo que puede introducir una brecha respecto a reflejos reales complejos (superficies no lambertianas, reflexiones multiples).
- No se especifican limitaciones de resolucion; el ejemplo usa 448x448, pero no se documenta el rango soportado.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales sobre los pesos de DINOv3 subyacente (conviene revisar la licencia del backbone facebook/dinov3-vitl16-pretrain-lvd1689m).
- El modelo no procesa texto ni idiomas; no aplica en tareas de NLP.
- Repositorio de 31 GB: requiere espacio en disco considerable y descarga de pesos via CLI.

## Enlaces

- Hugging Face: https://huggingface.co/AlbeRota/UnReflectAnything
- Paper (arXiv): https://arxiv.org/abs/2512.09583
- Webpage del proyecto: https://alberto-rota.github.io/UnReflectAnything/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/AlbeRota/UnReflectAnything-Demo
- PyPI: https://pypi.org/project/unreflectanything/
- Wiki / API: https://github.com/alberto-rota/UnReflectAnything/wiki
- Repositorio GitHub: https://github.com/alberto-rota/UnReflectAnything
- Backbone DINOv3-large: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- MoGe-2 (geometria 3D para supervision sintetica): https://wangrc.site/MoGe2Page/
- Licencia MIT: https://mit-license.org/
