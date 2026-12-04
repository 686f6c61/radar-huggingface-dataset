# Cecilia1212/GazeWorldModel

## Resumen

Gaze World Model (GWM) es un modelo de vision por computador orientado a la estimacion y prediccion de la mirada en video, desarrollado por Jiawen Zhang y colaboradores (Georgia Tech y otros centros, segun la autoria del paper). A diferencia de los modelos de lenguaje, GWM resuelve un problema especifico de percepcion social: dado un clip de video y la caja de la cabeza de una persona, estima hacia donde mira, detecta cambios de mirada (gaze shifts) y pronostica su mirada en el siguiente segundo a partir de caracteristicas de escena predichas.

El modelo se construye sobre un encoder V-JEPA 2.1 congelado (ViT-L) y anade un cabezal propio que actua como "world model" del comportamiento visual humano. Trabaja con clips de 16 fotogramas muestreados a 8 fps (2 segundos de observacion) y produce mapas de calor de mirada, probabilidades por fotograma y predicciones de cambios de atencion. Es relevante para investigacion en interaccion social, conduccion autonoma, robotica social y analisis de comportamiento, donde anticipar la direccion de la mirada aporta senal predictiva sobre la accion futura de las personas.

El checkpoint publicado en Hugging Face es la variante GWM-L (ViT-L); el autor indica que GWM-B y GWM-g se anadiran mas adelante. El repositorio pesa 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model sobre encoder V-JEPA 2.1 (ViT-L) congelado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16 fotogramas a 8 fps (2 s de observacion) + 1 s de prediccion |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante, formato .pth) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth) + configuracion JSON; el encoder V-JEPA 2.1 se descarga por separado |

## Arquitectura y entrenamiento

GWM se apoya en un encoder V-JEPA 2.1 (ViT-L, variante `vjepa2_1_vitl_dist_vitG_384.pt`) que permanece congelado durante el entrenamiento. Sobre esas representaciones, el modelo anade un cabezal entrenado especificamente para tres tareas: estimacion de la mirada (mapa de calor y probabilidad dentro del fotograma), deteccion de cambios de mirada en el clip observado (con tres tipos: persona-a-persona, persona-a-otro, otro-a-persona) y prediccion de la mirada y de los cambios en el siguiente segundo. La componente de "world model" consiste en predecir caracteristicas de escena futuras y usarlas para anticipar la atencion, en lugar de limitarse a la estimacion por fotograma.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o ajuste por preferencias (no aplicable en este dominio). Tampoco se especifican innovaciones como decodificacion especulativa, atencion lineal o tecnicas de compresion. La informacion disponible se limita a la arquitectura de alto nivel, el formato de entrada y las salidas.

## Capacidades

- Estimacion de mirada (gaze estimation): mapa de calor y probabilidad de objetivo dentro del fotograma a partir de un clip y la caja de cabeza.
- Deteccion de cambios de mirada (gaze shift detection) con tipologia: persona-a-persona, persona-a-otro y otro-a-persona.
- Prediccion de mirada futura: pronostico de la mirada y de los cambios en el siguiente segundo.
- Prediccion de inicio de cambio de mirada: probabilidad de que un cambio comience en el segundo siguiente.
- Procesamiento de video: entrada de 16 fotogramas a 8 fps con caja de cabeza por fotograma.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- Investigacion en cognicion social: analizar hacia donde mira una persona en clips experimentales y predecir cambios de atencion para estudiar joint attention y seguimiento de mirada en entornos controlados.
- Robotica social y agentes conversacionales: integrar GWM para que un robot detecte si un interlocutor le mira y anticipe cambios de atencion, ajustando su comportamiento en tiempo real.
- Conduccion autonoma y asistencia al conductor: estimar la direccion de la mirada del conductor y predecir cambios de atencion (por ejemplo, hacia un peaton u otro vehiculo) como senal de alerta.
- Analisis de comportamiento en retail o espacios publicos: medir patrones de atencion visual agregados a partir de clips, respetando la normativa de privacidad aplicable.
- Produccion audiovisual y videojuegos: generar senal de mirada realista para personajes no jugadores o para doblaje y montaje asistido por ordenador.
- Evaluacion de interfaces y estudios de usabilidad: procesar grabaciones de usuarios para estimar donde miran y anticipar cambios de foco durante tareas.
- Investigacion en vision por computador: usar GWM como baseline o componente de world models para tareas de prediccion de comportamiento humano en video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del encoder V-JEPA 2.1 (ViT-L) y del cabezal, con entrada de 16 fotogramas a 384 px, lo que situa el consumo tipico en el rango de varias GPU consumer de gama alta, aunque no se confirma en la documentacion.
- GPU recomendadas: no especificadas; por el tamano del encoder ViT-L, se espera que una GPU con al menos 16-24 GB de VRAM sea suficiente para inferencia en precision completa, aunque no hay dato oficial.
- Cabe en GPU consumer: probablemente en RTX 4090 o similares, sin confirmacion del autor.
- Opciones de despliegue: script `tools/demo.py` del repositorio oficial y API Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GWM-L | World model de mirada sobre V-JEPA 2.1 | no disponible | 16 fotogramas a 8 fps + 1 s de prediccion | MIT | Hugging Face + GitHub |
| V-JEPA 2.1 | Encoder de video auto-supervisado | no disponible | clips de video | no disponible en la informacion | facebookresearch/vjepa2 |
| Modelos clasicos de gaze estimation (p. ej. Gaze360, ETH-XGaze) | Estimacion de mirada por fotograma | no disponible | imagen unica | varian | repositorios academicos |

La comparativa con alternativas de la misma tarea no esta disponible en la informacion proporcionada; GWM se distingue por anadir prediccion futura sobre un encoder de video congelado, frente a los estimadores de mirada por fotograma habituales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datos de video humanos, puede heredar sesgos demograficos y de escena del dataset de entrenamiento (no especificado).
- Riesgo de alucinacion: las predicciones de mirada futura son probabilisticas y pueden ser incorrectas en escenas con oclusiones, multiples personas o iluminacion adversa.
- Limitaciones de contexto: la ventana de observacion es de solo 2 segundos (16 fotogramas a 8 fps) y la prediccion cubre 1 segundo; no admite clips mas largos de forma nativa.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion, pero conviene revisar la licencia del encoder V-JEPA 2.1 descargado por separado, que puede tener condiciones distintas.
- Caveats para produccion: el checkpoint no incluye el encoder, que debe descargarse aparte; GWM-B y GWM-g aun no estan publicados; el repositorio es muy reciente (0 descargas, 0 likes) y no hay validacion externa ni benchmarks publicos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Cecilia1212/GazeWorldModel
- Paper: https://arxiv.org/abs/2611.31836
- Codigo: https://github.com/roseandworld/GazeWorldModel
- Pagina del proyecto: https://roseandworld.github.io/GazeWorldModel/
- Encoder V-JEPA 2.1: https://github.com/facebookresearch/vjepa2
