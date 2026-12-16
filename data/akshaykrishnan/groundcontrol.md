# AkshayKrishnan/groundcontrol

## Resumen

GroundControl es un modelo de difusion multi-vista condicionado por imagenes de satelite para sintesis de vistas novedosas (novel-view synthesis) en entornos exteriores. Lo desarrolla un equipo de Niantic Spatial (Akshay Krishnan, Matias Turkulainen, Jamie Wynn, entre otros) y se publica como checkpoint de PyTorch acompanado del codigo de entrenamiento y evaluacion. El modelo resuelve el problema de generar vistas coherentes de una escena exterior a partir de una o varias imagenes de entrada, sin necesidad de reconstruccion 3D explicita, usando como condicionamiento adicional una imagen de satelite de la zona.

La relevancia del modelo radica en su enfoque de "reconstruction-free": en lugar de construir una representacion 3D intermedia (como NeRF o Gaussian Splatting) y renderizar desde ella, GroundControl utiliza un backbone de difusion multi-vista (SEVA, derivado de Stable Virtual Camera) con un mecanismo de atencion cruzada guiada por rayos que incorpora la informacion de satelite. Esto permite sintetizar vistas coherentes con la geometria del terreno a partir de imagenes a nivel de calle, algo especialmente util en aplicaciones de cartografia, conduccion autonoma y gemelos digitales.

El checkpoint ocupa 3,5 GB y se distribuye bajo licencia "other" para uso en investigacion. No es un modelo de lenguaje: es un modelo de vision por computador con pipeline `image-to-image`, por lo que las secciones de esta ficha se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion multi-vista (backbone SEVA) con atencion cruzada guiada por rayos y condicionamiento por satelite |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; no dispone de ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen; no procesa texto) |
| Licencia | other (uso en investigacion con el codigo acompanante; el backbone depende de los terminos de Stable Virtual Camera de Stability AI) |
| Formato de pesos | checkpoint de PyTorch / Lightning (`groundcontrol.ckpt`) |

## Arquitectura y entrenamiento

GroundControl se construye sobre el backbone SEVA (Stable Virtual Camera), un modelo de difusion multi-vista, al que se anade un mecanismo de atencion cruzada guiada por rayos (ray-guided satellite cross-attention) que inyecta informacion de una imagen de satelite en el proceso de generacion. La condicion de satelite aporta contexto geometrico y de apariencia a escala macro que las imagenes a nivel de calle no capturan por si solas, lo que ayuda a mantener coherencia entre vistas generadas desde angulos distintos.

En inferencia, el checkpoint no es autosuficiente: requiere cargar ademas el VAE de Stable Diffusion 2.1, el codificador OpenCLIP y el codificador DINOv3, segun se indica en el README del repositorio de codigo. No se han publicado en la informacion disponible datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo de difusion de imagen). Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de vistas novedosas (novel-view synthesis) de escenas exteriores a partir de imagenes de entrada.
- Condicionamiento por imagen de satelite para mejorar la coherencia geometrica y de apariencia entre vistas.
- Generacion multi-vista coherente sin reconstruccion 3D explicita (enfoque reconstruction-free).
- Pipeline `image-to-image`: toma imagenes y produce imagenes.
- Integracion con codificadores preentrenados (SD 2.1 VAE, OpenCLIP, DINOv3) para la representacion de la entrada.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Cartografia y mapas inmersivos: generar vistas de una calle o zona a partir de imagenes existentes y una ortofoto de satelite, permitiendo navegar por el entorno sin capturas adicionales. El condicionamiento por satelite ayuda a mantener la coherencia con la geometria real del terreno.
- Gemelos digitales urbanos: sintetizar vistas de edificios y calles desde angulos no capturados por las camaras originales, usando la imagen de satelite como referencia de layout.
- Simulacion para conduccion autonoma: producir imagenes sinteticas de entornos exteriores con variaciones de punto de vista para aumentar la diversidad de datos de entrenamiento de perceptores.
- Reconstruccion y aumento de datasets de teledeteccion: completar vistas faltantes de una zona a partir de imagenes parciales y su correspondiente imagen de satelite.
- Planificacion de vuelos de dron: previsualizar vistas aereas o intermedias de un recorrido antes de la captura real, usando el satelite como condicion.
- Investigacion en vision por computador: banco de pruebas para estudiar la influencia del condicionamiento satelital en la coherencia multi-vista de modelos de difusion.
- Realidad aumentada y experiencias inmersivas: generar fondos y vistas de entorno para aplicaciones AR que necesitan coherencia con la ubicacion real del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint pesa 3,5 GB, pero la inferencia requiere ademas el VAE de SD 2.1, OpenCLIP y DINOv3, por lo que el consumo total de VRAM es sustancialmente mayor que el del solo checkpoint.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tipo de modelo (difusion multi-vista con multiples codificadores) se espera que requiera GPU con memoria alta, pero no se confirman modelos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el README indica ejecucion mediante el modulo `groundcontrol.training.eval` del repositorio de codigo con un fichero de configuracion (`infer_metropolis.yaml`) y la ruta al checkpoint en `paths.yaml`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| GroundControl | Difusion multi-vista (SEVA) | Imagen de satelite + imagenes de entrada | other (investigacion) | Checkpoint en HF + codigo en GitHub |
| Stable Virtual Camera (Stability AI) | Difusion multi-vista | Imagenes de entrada | Terminos de Stability AI | Pesos en HF |
| Zero-1-to-3 | Difusion de vistas novedosas | Imagen unica + angulo | Investigacion | Pesos publicos |
| NeRF / Gaussian Splatting | Reconstruccion 3D explicita | Multiples imagenes | Variada | Multiples implementaciones |

GroundControl se diferencia de Stable Virtual Camera por anadir el condicionamiento satelital y la atencion cruzada guiada por rayos; frente a enfoques de reconstruccion como NeRF o Gaussian Splatting, evita la etapa de reconstruccion explicita. No se dispone de comparativas cuantitativas de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other" restringida a uso en investigacion con el codigo acompanante; no se autoriza explicitamente uso comercial y el backbone hereda los terminos de Stable Virtual Camera de Stability AI.
- El checkpoint no es autosuficiente: requiere SD 2.1 VAE, OpenCLIP y DINOv3, cada uno con sus propias licencias y requisitos.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo generativo de imagen, existe riesgo de artefactos visuales y de incoherencias geometricas entre vistas.
- No hay informacion sobre el dominio de entrenamiento (ciudades, tipos de terreno, resolucion de satelite) ni sobre su generalizacion fuera de ese dominio.
- No se proporcionan datos de benchmarks ni comparativas cuantitativas, lo que dificulta evaluar su rendimiento frente a alternativas.
- El modelo no procesa texto ni idiomas; cualquier expectativa de uso como modelo de lenguaje es inaplicable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/AkshayKrishnan/groundcontrol
- Project page: https://nianticspatial.github.io/groundcontrol/
- Paper (PDF): https://nianticspatial.github.io/groundcontrol/resources/groundcontrol.pdf
- arXiv: https://arxiv.org/abs/2610.37545
- Codigo: https://github.com/nianticspatial/groundcontrol
- Stable Virtual Camera (backbone): https://huggingface.co/stabilityai/stable-virtual-camera
