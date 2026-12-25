# matthiasjammot/ImpedanceMimic

## Resumen

ImpedanceMimic es un conjunto de checkpoints de politicas de aprendizaje por refuerzo (RL) para imitacion de movimiento humanoide con fuerzas precisas, desarrollado por matthiasjammot y asociado al articulo "ImpedanceMimic: Learned Impedance as Action Space for Force-Accurate Motion Imitation" (ICLR 2027). El modelo resuelve el problema de imitar movimiento humano en simulacion fisica (MuJoCo) controlando no solo la cinematica sino tambien las fuerzas de reaccion con el suelo (GRF), mediante un espacio de acciones basado en impedancia aprendida en lugar de pares (torque) o PD fijas.

El repositorio no contiene un unico modelo sino 375 checkpoints de Politicas entrenadas para 51 metodos distintos, cinco semillas cada uno, cubriendo tres benchmarks: sujetos vistos (`seen`, 129 sujetos), sujetos no vistos en zero-shot (`unseen`, 22 sujetos retenidos) y transferencia zero-shot al robot Unitree G1 (`g1`). El tamano del repositorio es de 1,7 GB y los pesos estan en formato PyTorch (`.pt`).

Su relevancia radica en que proporciona una infraestructura reproducible y publica de comparacion para metodos de imitacion de movimiento con contacto fisico, incluyendo estimadores congelados de GRF, manifiestos de configuracion y evaluadores, bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de aprendizaje por refuerzo (redes neuronales en PyTorch) integradas en simulacion fisica MuJoCo; no disponible el detalle de capas y tamanos de red |
| Parametros totales | No disponible (los tamanos de red se especifican por checkpoint en `manifest.json`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | No aplica (no es un modelo linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`.pt`), con normalizadores incluidos; tablas auxiliares en `.npz` |

## Arquitectura y entrenamiento

ImpedanceMimic se formula como un problema de aprendizaje por refuerzo en el que el espacio de acciones son ganancias de impedancia aprendidas (rigidez y amortiguacion), en lugar de pares directamente o ganancias PD fijas. El repositorio agrupa 51 metodos en cinco categorias: espacios de accion (`fixed_pd`, `gaitdynamics`, `impedancemimic`, `muscle`, `torque`), controladores existentes e integracion PD (`phc`, `simpoe` y variantes de Precision y Estabilidad de PD explicita e implicita), filas solo de apendice, variantes de espacio de accion (torque a 500 Hz, escala fija, kernel de ImpedanceMimic, limites de par PD, muscle a 4 mil millones de pasos) y ablaciones (sin normalizacion de amplitud, sin critico asimetrico, sin cabeza auxiliar, sin recompensa de extremidad final, sin observacion del estimador, etc.).

El entrenamiento emplea estimadores congelados de fuerzas de reaccion con el suelo (GRF) a partir de cinematica; 295 de las 375 politicas observan la salida de dicho estimador, con un archivo por benchmark (`grf_estimator/seen/grf_res.pt` y `grf_estimator/unseen/grf_res.pt`). Los benchmarks de evaluacion incluyen clips de movimiento remuestreados en el tiempo: 1.697 clips retenidos para `seen`, 1.365 clips de 22 sujetos para `unseen` y esos mismos clips reasignados al Unitree G1 para `g1`. El benchmark de actividades retenidas mencionado en el articulo no forma parte de esta publicacion.

## Capacidades

- Generacion de politicas de imitacion de movimiento humano y humanoide en simulacion MuJoCo.
- Control con fuerzas de reaccion con el suelo precisas mediante impedancia aprendida.
- Transferencia zero-shot de politicas entrenadas en sujetos vistos a sujetos no vistos.
- Transferencia zero-shot a robot humanoide Unitree G1 mediante reasignacion de movimiento.
- Evaluacion comparativa frente a controladores basados en PD, torque, musculos, PHC y SimPoE.
- Reproduccion de experimentos con multiples semillas (0-4) y manifiestos de configuracion.
- No dispone de capacidades linguisticas, de vision ni de tool calling.

## Casos de uso

- Investigacion en imitacion de movimiento humano: punto de partida para comparar espacios de accion (impedancia vs. torque vs. PD) gracias a los 375 checkpoints y los evaluadores incluidos.
- Control de humanoides con contacto preciso: integracion de las politicas `impedancemimic` en pipelines de control de robots simulados que requieren fuerzas de suelo realistas para no resbalar.
- Transferencia sim-to-real a Unitree G1: las politicas `unseen` ya evaluadas sobre los clips reasignados al G1 sirven como referencia cero para experimentos de despliegue en el robot fisico.
- Reproduccion de resultados academicos: `index.csv` mapea cada checkpoint con su fila del articulo, configuracion y SHA-256, lo que permite auditar cada numero publicado.
- Desarrollo de estimadores de fuerzas de reaccion: los archivos congelados de `grf_estimator/` pueden usarse como base para entrenar o validar nuevos estimadores cinematicos de GRF.
- Estudio de estabilidad numerica en control PD: las variantes implicitas y explicitas con ganancias duplicadas permiten analizar el efecto de la integracion de PD implicita en la estabilidad del seguimiento de movimiento.
- Generacion de datos sinteticos de biomecanica: las politicas pueden generar trayectorias de movimiento fisicamente plausibles para aumentar conjuntos de datos de analisis biomecanico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion proporcionada. Los checkpoints corresponden a filas y tablas del articulo (Tabla 1, Tabla 2, apendices de actividades, apendices de ablaciones y tablas del Unitree G1), pero las cifras concretas no aparecen en la model card ni en los metadatos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,7 GB en disco, pero cada checkpoint individual es una politica pequena cuyo tamano exacto figura en `index.csv`.
- GPU recomendadas: no especificadas en la documentacion; las politicas se ejecutan dentro de MuJoCo y pueden correr en CPU o en GPU de consumo, pero no hay datos oficiales.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: PyTorch para carga de `.pt` y evaluadores del repositorio de codigo en GitHub; simulacion con MuJoCo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ImpedanceMimic | Politicas RL de imitacion de movimiento | no disponible (configuracion por checkpoint) | no aplica | CC-BY-4.0 | Hugging Face y GitHub |
| PHC (Perpetual Humanoid Control) | Controlador de imitacion humana | no disponible | no aplica | no disponible | incluido como metodo comparado (`phc`) |
| SimPoE | Controlador de imitacion | no disponible | no aplica | no disponible | incluido como metodo comparado (`simpoe`) |
| GaitDynamics | Espacio de accion para imitacion | no disponible | no aplica | no disponible | incluido como metodo comparado (`gaitdynamics`) |

Los tres comparadores estan presentes en el repositorio como metodos de referencia, pero no se dispone de sus parametros, licencias ni disponibilidad independiente en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de vision: cualquier aplicacion fuera de simulacion de movimiento o control humanoide carece de soporte.
- El benchmark de actividades retenidas del articulo no se publica en este repositorio, por lo que no puede reproducirse desde estos checkpoints.
- El rendimiento exacto por checkpoint no se documenta en la model card; es necesario consultar el articulo o ejecutar los evaluadores.
- Los estimadores de GRF estan congelados y son especificos por benchmark; usar un estimador distinto al referenciado en cada `manifest.json` puede invalidar los resultados.
- Las rutas en `manifest.json` son relativas a la raiz del repositorio; reorganizar los archivos rompe la carga.
- Licencia CC-BY-4.0 permite uso comercial con atribucion, pero no hay informacion sobre datos de entrenamiento ni posibles restricciones adicionales de los conjuntos de movimiento originales.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de distribucion en robots distintos del Unitree G1 o en condiciones fisicas no simuladas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matthiasjammot/ImpedanceMimic
- Articulo (arXiv): https://arxiv.org/abs/2611.19153
- Codigo: https://github.com/ImpedanceMimic/ImpedanceMimic
- Conjunto de evaluacion: https://huggingface.co/datasets/matthiasjammot/ImpedanceMimic-eval
