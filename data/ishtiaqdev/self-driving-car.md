# Ishtiaqdev/Self-Driving-Car

## Resumen

Self-Driving Car es un modelo de conduccion autonoma basado en vision desarrollado por Ishtiaqdev (Ishtiaq Ahmed) para el simulador CARLA 0.9.16. Se compone de dos redes neuronales: un conductor principal (`student.safetensors`) basado en una ResNet-18 que procesa una imagen de camara de 256x128 pixeles junto con la velocidad y dos puntos de ruta, y emite como salida direccion (steering) y aceleracion/frenado; y una red secundaria (`tlnet.safetensors`) de 94.000 parametros que clasifica recortes de 48x48 de semaforos en rojo, amarillo, verde o ninguno.

El modelo se entreno mediante aprendizaje por imitacion en dos fases: primero con un experto simulado mas fuerte entrenado con PPO en MetaDrive, y despues con DAgger en CARLA. Es relevante como ejemplo de pipeline completo de conduccion end-to-end en simulacion, con pesos publicados en formato safetensors y codigo de inferencia incluido, aunque su uso se restringe estrictamente al entorno simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (conductor) + red CNN pequena de 94k parametros (semaforos) |
| Parametros totales | no disponible (red de semaforos: 94.000; conductor no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El conductor principal es una ResNet-18 que recibe una imagen RGB de 256x128 pixeles en formato uint8 junto con un vector de 6 mediciones (que incluye velocidad y dos puntos de ruta). La salida se distribuye como una distribucion sobre dos acciones (steering y accel) en el rango [-1, 1]. La red de semaforos es una CNN ligera de 94.000 parametros que clasifica recortes de 48x48 en cuatro clases: rojo, amarillo, verde y ninguno.

El entrenamiento sigue un esquema de aprendizaje por imitacion en dos etapas: primero se entrena un experto mas fuerte con PPO en el simulador MetaDrive, y despues se aplica DAgger (Dataset Aggregation) en CARLA para que el estudiante aprenda a recuperarse de sus propios errores. El stack completo anade capas adicionales no incluidas en estos dos archivos: una capa de seguridad basada en radar/lidar, cambios de carril basados en reglas, lectura de semaforos guiada por mapa y gestion de friccion.

## Capacidades

- Conduccion autonoma en simulacion CARLA a partir de una unica imagen de camara.
- Prediccion de direccion (steering) y aceleracion/frenado en rango [-1, 1].
- Clasificacion de semaforos en cuatro categorias (rojo, amarillo, verde, ninguno).
- Integracion con mediciones de estado (velocidad y puntos de ruta) como entrada adicional.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking) ni capacidades de vision general fuera del dominio de conduccion.

## Casos de uso

- Investigacion en aprendizaje por imitacion: el par de redes sirve como linea base reproducible para experimentos con DAgger en CARLA, dado que incluye pesos y codigo de inferencia.
- Desarrollo de pipelines de conduccion end-to-end en simulacion: permite evaluar tecnicas de vision para control vehicular sin necesidad de entrenar desde cero.
- Docencia en robotica y vehiculos autonomos: ejemplo compacto (ResNet-18 + CNN de 94k parametros) para ilustrar el flujo camara-a-accion en un simulador estandar.
- Prototipado de capas de seguridad: los dos modelos se pueden combinar con capas de radar/lidar y reglas de cambio de carril para estudiar arquitecturas hibridas.
- Evaluacion de generalizacion a entornos no vistos: el autor reporta resultados en Town06 y Town07, lo que permite reproducir pruebas de transferencia entre mapas.
- Deteccion de semaforos en simulacion: la red `tlnet` de 94k parametros se puede reutilizar de forma independiente para clasificar recortes de semaforos en pipelines de simulacion.

## Benchmarks y rendimiento

Resultados del stack completo en CARLA 0.9.16 reportados por el autor (los dos modelos por si solos rinden peor, segun la model card):

| Prueba | Resultado |
|---|---|
| 270 rutas reservadas | driving score 79.6 [75.5, 83.3], 0.00 semaforos rojos por km |
| Town06 no vista | 89.6 |
| Town07 no vista (carreteras rurales estrechas) | 66.6 (no alcanza el umbral de aprobado del autor) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una ResNet-18 con entrada de 256x128, la huella es reducida y cabe en GPUs consumer basicas.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con soporte PyTorch es suficiente.
- Cabe en GPU consumer: si, por el tamano reducido de ambas redes.
- Opciones de despliegue: PyTorch con `safetensors` (codigo de inferencia incluido en `student.py` y `tl_net.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, la arquitectura (ResNet-18 para conduccion end-to-end en CARLA) es similar a lineas base clasicas de conduccion por imitacion, pero no se dispone de datos comparativos concretos.

## Limitaciones y advertencias

- Solo simulacion: el autor advierte explicitamente que nunca debe usarse en un coche real.
- Sigue colisionando: los peatones que aparecen tarde son su punto mas debil.
- Partes del stack completo dependen de datos de mapa y objetos del simulador, por lo que los resultados no son puramente perceptuales.
- Los dos modelos publicados por si solos conducen peor que el stack completo (que anade radar/lidar, reglas de cambio de carril, lectura de semaforos guiada por mapa y gestion de friccion).
- Rendimiento inferior en Town07 (66.6), por debajo del umbral de aprobado del autor.
- Licencia MIT: permite uso comercial, pero las advertencias de seguridad del autor siguen aplicando.
- No se especifican sesgos, idiomas ni cuantizaciones; el modelo no es linguistico.

## Enlaces

- Hugging Face: https://huggingface.co/Ishtiaqdev/Self-Driving-Car
- GitHub del autor: https://github.com/ishtiaq-ahmed-dev
