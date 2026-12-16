# danew87/sf-health-gathering-supreme

## Resumen

`danew87/sf-health-gathering-supreme` es un agente de aprendizaje por refuerzo entrenado con Sample Factory para el escenario `doom_health_gathering_supreme` de ViZDoom, un entorno de benchmark clasico en el que el agente debe recoger objetos de salud mientras sobrevive a ataques en un mapa de Doom. Lo desarrolla el usuario de Hugging Face danew87 y se distribuye como un checkpoint de politica (`.pth`) junto con un fichero `config.json` de Sample Factory.

El entrenamiento se realizo de forma local durante 40.960 fotogramas, una cifra muy reducida para este tipo de tareas. El resultado publicado no es una politica puramente neuronal: la evaluacion "hybrid" combina un controlador visual basado en brillo para la navegacion con la politica aprendida como respaldo de acciones, y las metricas declaradas aplican solo a ese controlador combinado, no al agente neuronal por si solo.

Su relevancia es limitada y de caracter academico o de reproducibilidad: sirve como ejemplo minimo de pipeline Sample Factory + ViZDoom, pero no es un modelo de lenguaje ni un modelo fundacional, y no dispone de licencia, idiomas ni documentacion tecnica detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (Sample Factory) con controlador visual hibrido basado en brillo para navegacion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entorno de RL, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | `.pth` (checkpoint PyTorch de Sample Factory) mas `config.json` |
| Entorno | ViZDoom, escenario `doom_health_gathering_supreme` |
| Framework de entrenamiento | Sample Factory |
| Frames de entrenamiento | 40.960 |

## Arquitectura y entrenamiento

El modelo es una politica de aprendizaje por refuerzo entrenada con Sample Factory sobre el escenario `doom_health_gathering_supreme` de ViZDoom. La model card indica un entrenamiento local de 40.960 fotogramas, sin detallar la arquitectura concreta de la red (capas, tipo de encoder visual, hiperparametros de PPO u otro algoritmo), el numero de entornos paralelos ni la composicion de los datos.

La innovacion declarada no esta en la red neuronal sino en el sistema de evaluacion: un controlador hibrido que usa un controlador visual basado en brillo (brightness-based) para la navegacion y recurre a la politica aprendida para las acciones de respaldo. La model card advierte explicitamente de que las puntuaciones publicadas corresponden solo a este controlador combinado, por lo que no deben interpretarse como rendimiento de la politica neuronal aislada. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Navegacion y recogida de objetos de salud en el escenario `doom_health_gathering_supreme` de ViZDoom.
- Control de acciones en un entorno 3D de primera persona con observaciones visuales.
- Evaluacion mediante controlador hibrido: navegacion guiada por brillo y acciones de respaldo de la politica aprendida.
- No soporta generacion de texto, razonamiento simbolico, codigo, matematicas ni vision general fuera del entorno ViZDoom.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle episodico de RL.
- No tiene capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint y el `config.json` permiten reproducir la evaluacion declarada ejecutando `g5.sh` con Sample Factory, OpenCV, PyTorch y ViZDoom en un entorno `doomvenv`.
- Docencia y formacion en RL: sirve como ejemplo minimo y funcional de un pipeline Sample Factory + ViZDoom para explicar el bucle de entrenamiento, checkpoints y evaluacion.
- Punto de partida para fine-tuning: al ser un checkpoint de Sample Factory, puede cargarse en `training/health/checkpoint_p0` y continuar el entrenamiento con mas fotogramas para mejorar la politica.
- Comparacion de controladores hibridos: permite estudiar el efecto de combinar un controlador basado en brillo con una politica neuronal de respaldo frente a una politica puramente aprendida.
- Benchmark de infraestructura: util para validar instalaciones de ViZDoom y Sample Factory en entornos locales o contenedores antes de lanzar experimentos mayores.
- Analisis de robustez y varianza: los diez objetivos registrados (de 2,88 a 6,40) permiten estudiar la variabilidad del agente entre episodios consecutivos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Dataset / tarea | Valor |
|---|---|---|
| Hybrid true objective (mean_reward) | `doom_health_gathering_supreme` / reinforcement-learning | 4,35200 +/- 0,96213 |

Los diez objetivos consecutivos registrados fueron: 3,84; 5,12; 4,16; 3,84; 3,84; 2,88; 6,40; 4,16; 5,44; 3,84. La media y la desviacion tipica poblacional son 4,35200 +/- 0,96213. La model card especifica que estas puntuaciones aplican solo al controlador hibrido (controlador visual por brillo mas politica aprendida como respaldo), no a la politica neuronal por si sola. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo es de 0,0 GB y no se detalla la arquitectura de la red, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponible. El entrenamiento se realizo de forma local, pero no se especifica el hardware utilizado.
- Compatibilidad con GPU de consumo: no confirmada; al tratarse de un checkpoint de Sample Factory para ViZDoom, es probable que quepa en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: Sample Factory con ViZDoom, OpenCV y PyTorch en el entorno `doomvenv`, ejecutando `g5.sh`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, existirian otros checkpoints de Sample Factory para escenarios ViZDoom (por ejemplo, variantes de `health_gathering` o `deathmatch`), pero no se han aportado sus metricas, parametros ni licencias, por lo que no es posible establecer una comparativa numerica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `danew87/sf-health-gathering-supreme` | no disponible | no aplica | 4,35200 +/- 0,96213 (hibrido) | no disponible | Hugging Face, 0 descargas |
| Alternativas ViZDoom / Sample Factory | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento declarado corresponde a un controlador hibrido con navegacion basada en brillo, no a la politica neuronal aislada; no debe citarse como capacidad de la red.
- Entrenamiento de solo 40.960 fotogramas: es un presupuesto muy bajo para `doom_health_gathering_supreme`, lo que sugiere una politica poco convergida.
- Varianza elevada entre episodios: desviacion tipica de 0,96213 sobre una media de 4,35200, con valores que oscilan entre 2,88 y 6,40.
- Metrica marcada como `verified: false` en la model card; no ha sido validada de forma independiente.
- Sin licencia declarada: no se especifican condiciones de uso comercial, redistribucion ni modificacion.
- Sin idiomas ni documentacion de arquitectura: no hay informacion sobre la red, hiperparametros ni datos de entrenamiento.
- Modelo especifico de un unico escenario ViZDoom: no generaliza a otras tareas, entornos ni dominios.
- Dependencia de un entorno concreto (`doomvenv` con Sample Factory, OpenCV, PyTorch y ViZDoom) y de rutas fijas (`training/health`, `training/health/checkpoint_p0`) para su ejecucion.
- Riesgo de alucinacion: no aplica, al no ser un modelo generativo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/danew87/sf-health-gathering-supreme
- Sample Factory: no disponible en la informacion proporcionada
- ViZDoom: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
