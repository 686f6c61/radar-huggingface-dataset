# grexai/Celltouch

## Resumen

CellTouch es un modelo de segmentacion de instancias de nucleos en 3D desarrollado por grexai (grupo asociado a la Universidad de Szeged, segun la autoria del paper). Resuelve un problema concreto de la microscopia de celulas 3D: separar nucleos que se tocan en cultivos densos y con muestreo anisotropo, como esferoides capturados por light-sheet. Su innovacion es predecir, ademas de la mascara de primer plano y un campo de flujo, un "canal de contacto" que marca unicamente las superficies de contacto entre dos nucleos; restar esa superficie del primer plano separa los nucleos directamente desde la salida de la red.

Se distribuye como pesos PyTorch (0,7 GB en el repositorio) con dos familias: `general_f0/f1/f2.pt`, entrenados con esferoides propios mas BlastoSPIM 1.0/2.0, NucMM-Z/M y *C. elegans* sobre una rejilla isotropa remuestreada (un nucleo ocupa unos 24 voxeles), y `spheroid_f0/f1/f2.pt`, entrenados solo con esferoides light-sheet sobre su rejilla anisotropa nativa. Los sufijos f0-f2 corresponden a los tres folds de validacion cruzada del paper, siendo f0 el modelo por defecto. Es relevante ahora porque ofrece una alternativa especifica para segmentacion 3D densa con licencia no comercial, un nicho donde la mayoria de modelos de segmentacion son 2D o requieren postprocesado complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional 3D con prediccion multi-cabeza (primer plano, campo de flujo y canal de contacto); detalles exactos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen 3D); tamano de parche de inferencia no disponible |
| Tipos de cuantizacion | No disponible (pesos en precision nativa PyTorch) |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | CC BY-NC 4.0 para los pesos; PolyForm Noncommercial 1.0.0 para el codigo |
| Formato de pesos | PyTorch (`.pt`), con pesos, configuracion de entrenamiento y ajustes de decodificador incluidos en cada fichero |

## Arquitectura y entrenamiento

CellTouch es una red de segmentacion de instancias 3D que predice tres salidas por voxel: mascara de primer plano, campo de flujo (para separar instancias) y un canal de contacto que identifica las superficies donde dos nucleos se tocan. La separacion de nucleos adyacentes se obtiene "recortando" esas superficies de contacto del primer plano, lo que evita depender exclusivamente de postprocesado tipo watershed o de umbrales de distancia. El repositorio y el paper describen la arquitectura completa, pero la informacion disponible no detalla el numero de capas, parametros ni el backbone exacto.

El entrenamiento usa dos regimenes. Los modelos `general` combinan esferoides light-sheet generados internamente con los datasets publicos BlastoSPIM 1.0/2.0, NucMM-Z/M y *C. elegans*, y se ejecutan sobre una rejilla isotropa remuestreada en la que un nucleo ocupa aproximadamente 24 voxeles. Los modelos `spheroid` se entrenan solo con esferoides light-sheet sobre la rejilla anisotropa nativa, pensados para datos con la misma distribucion de voxeles. Cada fichero `f0`-`f2` corresponde a un fold de validacion cruzada e incorpora los ajustes de decodificador seleccionados sobre volumenes de validacion. No se indica en la informacion disponible el numero de tokens/voxeles de entrenamiento ni si hubo etapas de refinamiento tipo RLHF (no aplica a un modelo de segmentacion).

## Capacidades

- Segmentacion de instancias de nucleos en volumenes 3D de microscopia.
- Separacion explicita de nucleos que se tocan mediante el canal de contacto.
- Manejo de muestreo anisotropo: los modelos `spheroid` operan sobre la rejilla nativa y los `general` remuestrean a isotropo.
- Prediccion de campo de flujo para asistir la separacion de instancias.
- Inferencia por linea de comandos (`celltouch predict stack.tif --voxel-size z y x`) y por API Python (`CellTouch.from_pretrained("general")`).
- Soporte de metadatos de tamaño de voxel desde el fichero TIFF (`--model spheroid`).
- Sin capacidades de texto, tool calling, agentes ni multilingues (modelo puramente de vision 3D).

## Casos de uso

- Segmentacion de esferoides en light-sheet: usar `spheroid_f0.pt` sobre pilas TIFF con voxel anisotropo (por ejemplo 2 x 0,144 x 0,144 um) para contar y medir nucleos en cultivos 3D densos sin remuestrear.
- Analisis de organoides y esferoides tumorales: extraer instancias de nucleos para estudiar proliferacion, tamano nuclear o densidad celular a lo largo del tiempo en experimentos de imagen 3D.
- Transferencia a otros organismos con los modelos generales: `general_f0.pt` se entrenó con BlastoSPIM, NucMM y *C. elegans*, por lo que sirve como punto de partida en embriones y tejidos con nucleos de tamano comparable (unos 24 voxeles tras remuestreo isotropo).
- Benchmark de pipelines de segmentacion 3D: comparar contra watershed o modelos 2D apilados usando los tres folds f0-f2 para estimar variabilidad de validacion cruzada.
- Integracion en pipelines de alto rendimiento: la CLI permite procesar lotes de pilas TIFF en scripts, y la API Python facilita el encadenado con bibliotecas de analisis (scikit-image, napari, etc.).
- Docencia e investigacion no comercial: la licencia CC BY-NC 4.0 permite usar los pesos en proyectos academicos con atribucion; para uso comercial hay que contactar con los autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper de bioRxiv (DOI 10.64898/2026.11.27.769674) es la referencia para metricas como AP/Dice en BlastoSPIM, NucMM y los esferoides internos, pero no se ha incluido tabla de resultados en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repositorio ocupa 0,7 GB (tres weights `general` y tres `spheroid`), por lo que cada modelo individual previsiblemente cabe en GPU consumer de 8-16 GB, aunque no se confirma.
- GPU recomendadas: no especificadas; para volumentes 3D de microscopia se suele requerir GPU con al menos 8 GB de VRAM.
- Cabe en GPU consumer: probablemente si (en base al tamano del repositorio), pero sin dato confirmado.
- Opciones de despliegue: inferencia via el paquete `celltouch` (pip desde GitHub) con PyTorch; no se mencionan soporte de ONNX, TensorRT ni integraciones con vLLM/Ollama (no aplica a segmentacion de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / rejilla | Licencia | Disponibilidad |
|---|---|---|---|---|
| CellTouch (general_f0) | Segmentacion 3D con canal de contacto | Rejilla isotropa, nucleo ~24 voxeles | CC BY-NC 4.0 | Hugging Face + GitHub |
| CellTouch (spheroid_f0) | Segmentacion 3D anisotropa | Rejilla nativa light-sheet | CC BY-NC 4.0 | Hugging Face + GitHub |
| Stardist 3D | Segmentacion de instancias 3D | Requiere datos etiquetados propios | BSD-3 | GitHub |
| Cellpose 3D | Segmentacion de instancias 3D | 2D/3D con pesos generales | BSD-3 | GitHub / PyPI |

La comparacion detallada de rendimiento con Stardist 3D y Cellpose 3D no esta disponible en la informacion proporcionada; los modelos citados son alternativas habituales de la misma categoria.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial de los pesos sin permisos; el codigo usa PolyForm Noncommercial 1.0.0.
- Modelo especializado en nucleos; no segmenta membranas, citoplasma ni otros organulos.
- Los modelos `general` esperan rejilla isotropa con nucleos de ~24 voxeles; fuera de ese rango la segmentacion puede degradarse.
- Los modelos `spheroid` estan entrenados con esferoides light-sheet internos; su generalizacion a otras modalidades o microscopios no esta documentada.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento no puede verificarse a priori.
- Un nucleo con superficie de contacto muy pequena puede no quedar separado si el canal de contacto no lo detecta; el articulo deberia detallar los modos de fallo.
- Riesgo de sesgo hacia los dominios de entrenamiento (esferoides light-sheet, BlastoSPIM, NucMM, *C. elegans*).
- No hay cuantizacion documentada ni soporte de despliegue fuera de PyTorch.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/grexai/Celltouch
- Codigo y documentacion: https://github.com/grexai/CellTouch
- Licencia del codigo: https://github.com/grexai/CellTouch/blob/main/LICENSE
- Paper: https://doi.org/10.64898/2026.11.27.769674
- Preprint: https://www.biorxiv.org/content/10.64898/2026.11.27.769674v1
