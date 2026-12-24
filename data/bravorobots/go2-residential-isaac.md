# BravoRobots/go2-residential-isaac

## Resumen

BravoRobots/go2-residential-isaac es un paquete de politicas de refuerzo y recursos de simulacion para el cuadrupedo Unitree Go2, orientado a misiones autonomas de reparto en entornos residenciales. Lo publica el usuario BravoRobots y el identificador del repositorio indica que la politica se entrena y evalua en NVIDIA Isaac Sim, con sensores LiDAR y vision de profundidad. No es un modelo de lenguaje: es un artefacto de machine learning para robotica, con 0,4 GB de peso en el repositorio.

El caso de uso documentado por el autor es una ruta de dos entregas con percepcion simulada (LiDAR y dos camaras). El banco de PhysX registro 21 exitos en 37 ensayos, y la model card advierte de que la recuperacion con una pata sin par sigue siendo experimental y de que el perfil LiDAR es una aproximacion del L2 en simulacion. El autor declara explicitamente que no se ha validado en hardware real.

La relevancia es practica: el repositorio incluye las grabaciones y una copia de inferencia de go2-policy-bench con huellas SHA-256, de modo que las nueve grabaciones se pueden reproducir en CPU con Python 3.12. Para generar misiones nuevas hace falta Isaac Sim y una GPU compatible. La informacion disponible no detalla arquitectura de red, numero de parametros ni datos de entrenamiento, por lo que esas filas quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de aprendizaje por refuerzo para control locomotriz; simulador NVIDIA Isaac Sim / PhysX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (metadatos; el artefacto no es un modelo linguistico) |
| Licencia | no disponible para la politica; activos Go2 bajo licencia de Unitree (unitree_go2/LICENSE), texturas e iluminacion de Poly Haven bajo CC0, USD de NVIDIA descargados por separado |
| Formato de pesos | no disponible en los metadatos; el repositorio incluye copia de inferencia de go2-policy-bench con huellas SHA-256 en POLITICAS.json |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura de la red neuronal de la politica (si es MLP, red de percepcion visual o modelo actor-critico). Lo que si se documenta es el entorno: entrenamiento mediante aprendizaje por refuerzo en NVIDIA Isaac Sim con fisica PhysX, a partir de pesos generados por el banco go2-policy-bench. El repositorio incluye los modulos importados de ese banco necesarios para inferencia, mientras que los entrenadores y escenarios historicos completos permanecen en el repositorio de origen.

En cuanto a percepcion, el paquete incorpora un perfil LiDAR que aproxima el sensor L2 en simulacion y vision de profundidad mediante dos camaras para observar al robot. El banco de PhysX registro 21 exitos en 37 ensayos. La tarea de recuperacion cuando una pata deja de responder es calificada como experimental. No se informa del numero de tokens, episodios de entrenamiento, composicion de datos ni de tecnicas como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Locomocion y navegacion autonoma del cuadrupedo Unitree Go2 en simulacion Isaac Sim.
- Planificacion y ejecucion de una ruta de dos entregas en entorno residencial simulado.
- Percepcion LiDAR simulada (aproximacion del L2) combinada con vision de profundidad desde dos camaras.
- Respuesta a obstaculos durante la ruta, segun las grabaciones publicadas.
- Reproduccion de nueve grabaciones en CPU con Python 3.12 mediante el servidor web incluido (visor en http://127.0.0.1:8751/isaac).
- Generacion de misiones nuevas requiere Isaac Sim y una GPU compatible.
- Recuperacion con una pata sin par: experimental.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes linguisticos ni multilingues.

## Casos de uso

- Evaluacion de politicas de locomotion en simulacion: ejecutar el banco de PhysX y contrastar los 21 exitos en 37 ensayos con los pesos de POLITICAS.json para reproducir los resultados antes de integrar cambios.
- Prototipado de misiones de reparto en interior: definir una ruta de dos entregas en Isaac Sim y comprobar el comportamiento del Go2 ante obstaculos con LiDAR y vision de profundidad.
- Revision de grabaciones sin GPU: el servidor en Python 3.12 y el visor web permiten inspeccionar las nueve grabaciones en CPU, util para depuracion o presentaciones tecnicas.
- Generacion de datos sinteticos de percepcion: usar el perfil LiDAR aproximado al L2 y las dos camaras de profundidad para producir trazas de navegacion con obstaculos en entorno residencial.
- Linea base para comparar controladores: el repositorio aporta un banco con criterio de exito registrado (21/37), reutilizable para medir politicas alternativas en las mismas condiciones de PhysX.
- Educacion y demostracion de RL aplicado a robotica: el paquete es autocontenido para inferencia y separa los entrenadores al repositorio de origen, lo que facilita su uso en practicas con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es el del banco de PhysX: 21 exitos en 37 ensayos, con recuperacion de pata sin par calificada como experimental.

## Requisitos de hardware

- Inferencia sobre grabaciones: CPU con Python 3.12, suficiente para las nueve grabaciones incluidas.
- Generacion de misiones nuevas: Isaac Sim con GPU compatible con RTX; no se especifica VRAM minima en la informacion disponible.
- VRAM estimada: no disponible, ya que se desconoce el tamano de la red de la politica y el repositorio pesa 0,4 GB.
- GPU recomendadas: no disponible en la documentacion; por la dependencia de RTX e Isaac Sim se intuye una GPU NVIDIA con trazado de rayos, pero no se confirma modelo.
- Opciones de despliegue: ejecucion del servidor Python incluido (servidor.py) y ejecucion dentro de Isaac Sim; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni referencias externas de politica para el Go2. El propio repositorio menciona go2-policy-bench como origen de los pesos y se incluye una copia de inferencia con huellas SHA-256, pero no se ofrecen metricas de otros modelos para comparar.

## Limitaciones y advertencias

- No validado en hardware: todas las conclusiones proceden de simulacion; el autor lo advierte explicitamente.
- Perfil LiDAR aproximado al L2 en simulacion, no el sensor real.
- Recuperacion con una pata sin par experimental.
- Tasa de exito del banco PhysX: 21/37, lo que implica fallos en un 43% de los ensayos aproximadamente.
- Licencia de la politica no disponible en los metadatos; los activos Go2 conservan la licencia de Unitree y los USD de NVIDIA se descargan por separado, con sus propias condiciones. Verificar antes de cualquier uso comercial.
- El repositorio no contiene entrenadores ni escenarios historicos completos; residen en el repositorio de origen.
- Requiere Isaac Sim y GPU compatible para generar misiones nuevas, lo que introduce dependencias propietarias y de versiones.
- No hay informacion sobre sesgos, alucinacion ni rendimiento multilingue porque no es un modelo linguistico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BravoRobots/go2-residential-isaac
- Guia, alcance y resultados: ISAAC_SIM.md (enlazada desde el repositorio)
- Video de sensores RTX: resultados/rtx/sensores.mp4
- Banco PhysX: resultados/rtx/politicas.csv
- Imagen de referencia: resultados/rtx/visor15.7.png
- Visor local (tras ejecutar servidor.py): http://127.0.0.1:8751/isaac
- Huellas de politicas: POLITICAS.json
- Licencia de activos Unitree: unitree_go2/LICENSE
- No se han encontrado papers, blogs ni repositorios externos en la informacion disponible.
