# EthanMBoos/graz-park-splat

## Resumen

`EthanMBoos/graz-park-splat` es un repositorio de Hugging Face que contiene una reconstruccion 3D mediante gaussian splatting de un parque de la ciudad de Graz (Austria), capturado con dron. No es un modelo de lenguaje ni una red neuronal generativa de texto: es un artefacto de escena 3D almacenado en un repositorio de 1,0 GB, etiquetado con `gaussian-splatting`, `3d` y `drone`.

El repositorio lo publica el usuario EthanMBoos y esta sujeto a una licencia propia denominada `tu-graz-drone-dataset`, con acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los ficheros. No se declara pipeline, ni idiomas, ni parametros, ni longitud de contexto, porque el contenido no es un modelo entrenado con pesos en el sentido habitual.

Su relevancia es acotada: sirve como recurso para investigacion y desarrollo en reconstruccion 3D a partir de video aereo, renderizado en tiempo real con gaussian splatting y experimentos de fotogrametria con drones. No hay informacion publica sobre el proceso de captura, el numero de imagenes, el metodo de entrenamiento de las gaussianas ni los resultados de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de gaussian splatting 3D, no es un modelo de red neuronal con parametros declarados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `tu-graz-drone-dataset` (licencia personalizada, acceso restringido) |
| Formato de pesos | no disponible (repositorio de 1,0 GB; no se especifica el formato de los ficheros de la escena) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura del pipeline. Por las etiquetas del repositorio (`gaussian-splatting`, `3d`, `drone`) cabe inferir que se trata de una escena reconstruida mediante 3D Gaussian Splatting, una tecnica de representacion explicita de escenas que modela la geometria y la apariencia con millones de gaussianas 3D anisotropicas optimizadas por descenso de gradiente a partir de vistas calibradas. Sin embargo, el repositorio no documenta el numero de gaussianas, la resolucion de las imagenes de entrada, el algoritmo de calibracion de camaras (por ejemplo, COLMAP) ni el numero de iteraciones de optimizacion.

Tampoco se detalla la plataforma de captura (modelo de dron, altura de vuelo, solape de las imagenes), la composicion del conjunto de datos ni si se aplico algun proceso de filtrado o regularizacion de gaussianas. No consta que exista un articulo, una model card descriptiva ni metricas de calidad como PSNR, SSIM o LPIPS.

## Capacidades

- Representacion de una escena 3D de un parque de Graz obtenida con captura aerea mediante dron.
- Renderizado novel-view de la escena si el artefacto sigue el formato estandar de 3D Gaussian Splatting (no confirmado en la informacion disponible).
- No es un modelo de lenguaje: no genera texto, no razona, no escribe codigo ni resuelve problemas matematicos.
- No dispone de tool calling, function calling ni soporte de agentes.
- No tiene capacidades multilingues ni modo de razonamiento (thinking).
- No se declaran capacidades de vision por computador en el sentido de un VLM; la vision aqui es el propio dato de entrada del pipeline de reconstruccion.

## Casos de uso

- Investigacion en reconstruccion 3D a partir de video aereo: el artefacto permite reproducir experimentos de gaussian splatting sobre una escena real de exterior con vegetacion y terreno, un caso tipico donde los metodos basados en mallas tienen dificultades.
- Desarrollo de visores web de escenas 3D: si el formato es compatible con visores de gaussian splatting (por ejemplo, basados en WebGL), el repositorio sirve como escena de prueba para medir rendimiento de renderizado en navegador.
- Benchmarking de pipelines de fotogrametria: puede emplearse como referencia para comparar la calidad de reconstruccion entre distintos algoritmos (NeRF, gaussian splatting, fotogrametria clasica) sobre una misma captura.
- Simulacion y planificacion de vuelos de dron: una representacion 3D de un parque permite generar vistas sinteticas para entrenar o validar algoritmos de navegacion y evasion de obstaculos.
- Docencia y divulgacion: util como ejemplo practico de captura con dron y reconstruccion 3D en cursos de vision por computador o grafics.
- Integracion en motores de renderizado o gemelos digitales: la escena puede servir de base para prototipos de visualizacion urbana o paisajistica, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan metricas de calidad de reconstruccion (PSNR, SSIM, LPIPS), ni tiempos de entrenamiento, ni numero de gaussianas, ni tasas de fotogramas por segundo en renderizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del numero de gaussianas de la escena, dato que no se publica; el repositorio ocupa 1,0 GB en disco, lo que da una cota inferior aproximada del espacio en memoria necesario para cargar los datos, pero no de la VRAM de renderizado.
- GPU recomendadas: no disponible. Para renderizado de gaussian splatting en tiempo real se suelen emplear GPUs con al menos 8 GB de VRAM (RTX 3060 o superiores), pero no hay datos especificos de esta escena.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con visores concretos, ni con herramientas como nerfstudio, gsplat, SuperSplat o visores WebGL.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros repositorios comparables de escenas gaussian splatting de parques capturados con dron, ni se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El acceso es restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar el repositorio.
- La licencia `tu-graz-drone-dataset` es personalizada y no se detalla en la informacion disponible; antes de cualquier uso comercial o de redistribucion es imprescindible revisar los terminos completos en la pagina del repositorio.
- No hay model card descriptiva: se desconocen el metodo de captura, el pipeline de reconstruccion, el formato exacto de los ficheros y las condiciones de calidad de la escena.
- Al tratarse de una captura aerea de un espacio publico, pueden existir consideraciones de privacidad sobre personas o vehiculos presentes en las imagenes originales; no se documenta si se aplico algun proceso de anonimizacion.
- No es un modelo de IA generativa: no debe evaluarse con criterios de LLM ni usarse para tareas de texto, codigo o razonamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su correcto funcionamiento ni de su compatibilidad con herramientas estandar.
- No se especifica la version de 3D Gaussian Splatting ni si el artefacto es compatible con implementaciones actuales del ecosistema.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EthanMBoos/graz-park-splat
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion disponible.
