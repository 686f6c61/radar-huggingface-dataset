# grsm-lab/poem-optical2sar-nir-lite

## Resumen

POEM Optical-to-SAR/NIR Lite es un paquete de inferencia ligero para traduccion cross-modal de imagenes de teledeteccion, desarrollado por grsm-lab. Incluye dos ramas independientes de generacion de imagen a imagen: una que convierte imagen optica RGB en imagen SAR (radar de apertura sintetica) de un solo canal y otra que convierte imagen optica RGB en imagen NIR (infrarrojo cercano) de un solo canal. El modelo esta orientado a la pipeline `image-to-image` de Hugging Face y se distribuye bajo licencia `research-use`.

El paquete se presenta como una version "lite" con menor consumo de VRAM y de disco (el repositorio ocupa 0,3 GB). Las dos ramas se cargan de forma perezosa segun el parametro `--task`, de modo que un despliegue que solo necesite una direccion puede evitar cargar la otra y reducir el uso de memoria. La rama SAR trabaja a 256x256 y la rama NIR a 512x512, con reescalado automatico (bilineal para SAR, Lanczos para NIR) cuando la entrada no coincide con esas dimensiones.

La relevancia practica del modelo esta en la generacion de datos sinteticos de sensores no opticos a partir de imagenes opticas, util para aumento de datos, simulacion de escenarios de observacion y experimentacion en teledeteccion sin disponer de capturas SAR o NIR reales. No se dispone de informacion sobre el numero de parametros, la arquitectura exacta ni los datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BicycleGAN con generador U-Net (según tags de la model card); dos ramas independientes: SAR y NIR |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch: `.pth` y `.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | research-use (etiqueta `other`, `license_name: research-use`) |
| Formato de pesos | PyTorch: `weights/sar/final_generator.pth` y `weights/nir/best.pt` |
| Resolucion de entrada/salida | SAR: 256x256 RGB a 256x256 un canal; NIR: 512x512 RGB a 512x512 un canal |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La model card etiqueta el modelo con `bicyclegan` y `unet`, lo que indica que la generacion se basa en un esquema BicycleGAN con generador U-Net. BicycleGAN es una familia de modelos de traduccion imagen a imagen que combina una GAN condicional con un codificador de mapeo inverso y una variable latente, lo que permite modelar la ambiguedad de la salida (varias salidas plausibles para una misma entrada). En la rama SAR, la model card indica que el vector latente aleatorio tiene una semilla fijada en el codigo (`SAR_LATENT_SEED`), de modo que la salida es reproducible pixel a pixel para una misma entrada.

Las dos ramas (optica a SAR y optica a NIR) son independientes y se cargan de forma perezosa mediante el parametro `--task`. No se proporcionan datos sobre el numero de tokens, la composicion del dataset de entrenamiento, el uso de RLHF/DPO (no aplica a un modelo de imagen) ni innovaciones tecnicas adicionales mas alla del esquema BicycleGAN/U-Net y del reescalado automatico de entradas.

## Capacidades

- Traduccion optica a SAR: convierte una imagen RGB de 256x256 en una imagen SAR de un solo canal de 256x256.
- Traduccion optica a NIR: convierte una imagen RGB de 512x512 en una imagen NIR de un solo canal de 512x512.
- Carga selectiva de ramas: `load_tasks=("sar",)` o `("nir",)` para minimizar el consumo de VRAM cuando solo se necesita una direccion.
- Reescalado automatico de entrada: bilineal para la rama SAR y Lanczos para la rama NIR cuando la entrada no coincide con la resolucion esperada; se puede desactivar con `--strict-size`.
- Reproducibilidad determinista en la rama SAR gracias a la semilla latente fijada en el codigo.
- Inferencia por linea de comandos (`infer.py`) y por interfaz Python (`OpticalTranslationLiteModel`).
- Procesamiento de archivos individuales y de directorios completos, con resultados consistentes entre ambos modos.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Aumento de datos para entrenamiento de detectores SAR: generar imagenes SAR sinteticas a partir de imagenes opticas etiquetadas permite ampliar datasets de teledeteccion cuando no se dispone de capturas radar reales, usando la rama SAR a 256x256.
- Simulacion de escenarios de observacion NIR: la rama NIR a 512x512 permite generar imagenes en infrarrojo cercano a partir de imagenes opticas para probar algoritmos de indices de vegetacion o clasificacion de cubierta terrestre antes de disponer de datos reales.
- Prototipado de pipelines de fusion optico-SAR: un desarrollador puede generar pares optico/SAR sinteticos para validar arquitecturas de fusion multimodal sin depender de un sensor radar fisico.
- Generacion de datos de validacion para modelos de segmentacion: las salidas SAR y NIR pueden usarse como entradas de prueba para comprobar la robustez de segmentadores entrenados en otras modalidades.
- Experimentacion academica en traduccion cross-modal: el paquete incluye `test_inputs` y `reference_outputs` separados por tarea, lo que facilita la reproduccion de resultados en entornos de investigacion.
- Despliegue en entornos con recursos limitados: al ser una version "lite" con carga perezosa de ramas y un repositorio de 0,3 GB, es adecuado para ejecutar inferencia en una unica GPU de consumo o en un servidor con VRAM reducida.
- Evaluacion de la ambiguedad de la traduccion optica-SAR: la semilla latente fija de la rama SAR permite comparar salidas reproducibles entre ejecuciones y entre modos de inferencia (archivo individual frente a directorio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card solo indica que la version "lite" reduce el consumo de VRAM y que cargar una sola rama mediante `load_tasks` minimiza el uso de memoria.
- GPU recomendadas: no disponibles; la model card muestra ejemplos con `--device cuda:0` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; el tamano del repositorio (0,3 GB) y la carga selectiva de ramas sugieren que puede ejecutarse en GPU de consumo, pero no hay datos verificados.
- Opciones de despliegue: inferencia mediante el script `infer.py` incluido en el repositorio (linea de comandos) y mediante la clase Python `OpticalTranslationLiteModel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen a imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, el modelo se encuadra en la categoria de traduccion imagen a imagen cross-modal de teledeteccion basada en GAN (BicycleGAN/U-Net), pero no se han encontrado datos de parametros, contexto ni rendimiento de alternativas en la informacion disponible.

## Limitaciones y advertencias

- Licencia `research-use`: el uso comercial no esta permitido segun la etiqueta de licencia; cualquier despliegue en produccion requiere revisar los terminos completos de la licencia del autor.
- Resolucion fija: la rama SAR genera a 256x256 y la rama NIR a 512x512; las entradas de otras dimensiones se reescalan automaticamente, lo que puede degradar la calidad si la diferencia de resolucion es grande.
- Reproducibilidad limitada a la rama SAR: la semilla latente fija solo se indica para la rama SAR; no se especifica el comportamiento estocastico de la rama NIR.
- Riesgo de artefactos de generacion: al tratarse de un modelo GAN de traduccion cross-modal, las salidas son sinteticas y pueden contener artefactos o detalles no fieles a la escena real; no deben interpretarse como observaciones reales de SAR o NIR.
- Sin datos de entrenamiento ni de evaluacion publicados: no se conocen la composicion del dataset, el numero de parametros ni metricas de calidad, lo que dificulta evaluar su fidelidad en dominios distintos al de entrenamiento.
- Sin soporte multilingue ni de texto: el modelo no procesa lenguaje natural, por lo que no es adecuado para tareas de texto, razonamiento o agentes.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse presumiblemente con imagenes de teledeteccion de regiones concretas, podria presentar sesgos geograficos o de tipo de escena no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/grsm-lab/poem-optical2sar-nir-lite
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
