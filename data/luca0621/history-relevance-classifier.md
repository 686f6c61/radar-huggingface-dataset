# luca0621/history-relevance-classifier

## Resumen

El history relevance classifier es un clasificador compacto de aproximadamente 3 millones de parametros desarrollado por el usuario luca0621, orientado a politicas de vision-language-action (VLA) con memoria en el ambito de la robotica. Su funcion es decidir que segundos del historial de observaciones de un robot son relevantes para la instruccion actual, descartando el resto. El problema que aborda es concreto: las politicas VLA basadas en memoria condicionan sus acciones sobre historiales largos, y cuando ese historial contiene minutos de actividad no relacionada, el contenido espurio altera el comportamiento del politico.

El modelo emplea una arquitectura de convoluciones temporales dilatadas sobre caracteristicas de video extraidas por V-JEPA 2 ViT-L (una caracteristica de 1024 dimensiones por segundo a 2 FPS) y caracteristicas de instruccion de SigLIP so400m (1152 dimensiones). Sobre esa representacion aplica una busqueda recursiva que clasifica segmentos en tres decisiones (descartar, conservar o dividir), necesitando solo unas 48 llamadas al clasificador para un historial de 30 minutos.

Es relevante porque reduce el coste computacional frente a una busqueda lineal (1.822 llamadas en el mismo escenario) manteniendo una calidad de seleccion comparable, y porque mitiga la degradacion del politico bajo retardos largos. El checkpoint se entreno con historiales de hasta 10 minutos de movimiento no relacionado y se uso junto a SimpleMemVLA en tareas de RoboMME.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador con trunk de convoluciones temporales dilatadas (dilaciones 1, 2, 4, 8; hidden size 256) y cabeza de decision sobre [max(h); mean(h)] |
| Parametros totales | Aproximadamente 3 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Historiales de hasta 30-60 minutos en evaluacion; entrenado con hasta 10 minutos de movimiento no relacionado insertado |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las instrucciones se codifican con SigLIP so400m) |
| Licencia | No disponible |
| Formato de pesos | No disponible (libreria pytorch; el repo incluye relevance.py) |

## Arquitectura y entrenamiento

El modelo procesa el historial leyendo la camara frontal a 2 FPS: cada segundo (2 fotogramas) se convierte en una caracteristica de 1024 dimensiones mediante el codificador de video congelado V-JEPA 2 ViT-L. La instruccion se codifica en una caracteristica de 1152 dimensiones con la torre de texto congelada de SigLIP so400m. El trunk, inicializado aleatoriamente y condicionado por la instruccion, transforma esas caracteristicas por segundo en embeddings por segundo mediante convoluciones temporales dilatadas.

La seleccion se realiza con una busqueda recursiva sobre segmentos [a, b): una cabeza sobre [max(h); mean(h)] predice descartar (ningun segundo relevante), conservar (todos relevantes) o dividir (segmento mixto, se recurre en ambas mitades). Se aplican dos reglas estructurales: un segmento conservado no puede superar los 60 segundos y un segmento de 1 segundo no se puede dividir. No hay umbrales ni calibracion.

El entrenamiento usa etiquetas por nodo del arbol de division binaria sobre el historial, con perdida de entropia cruzada promediada primero dentro de cada clase y luego entre las tres clases (relevante porque cerca del 98% de los nodos son de descarte). Los datos son historiales de entrenamiento de RoboMME con movimiento no relacionado insertado durante 0, 100, 300 o 600 segundos; en el 40% de los historiales la instruccion se sustituye por una de otra tarea y todas las etiquetas pasan a descarte (la mitad de esas instrucciones erroneas provienen de una tarea de la misma categoria). Se optimizo con AdamW (learning rate 1e-3, weight decay 1e-3), schedule coseno, 8 historiales por paso y 3.000 pasos. La semilla 0 se eligio entre las semillas 0-2 sobre datos de desarrollo con hasta 5 minutos de movimiento insertado, sin usar datos de test.

## Capacidades

- Clasificacion de relevancia temporal: decide, segundo a segundo, que partes del historial de observaciones de un robot son relevantes para la instruccion actual.
- Filtrado de historiales largos: reduce historiales de 30 minutos a unos 21-22 segundos de contenido relevante.
- Busqueda recursiva eficiente: unas 48 llamadas al clasificador para 30 minutos de historial y unas 19 para 1 minuto.
- Condicionamiento por instruccion: el trunk incorpora la caracteristica de texto de la instruccion, de modo que la seleccion depende de la tarea solicitada.
- Deteccion de instrucciones no relacionadas: entrenado para marcar como descarte todos los segundos cuando la instruccion no corresponde a la tarea.
- Integracion con politicas VLA: pensado para usarse con SimpleMemVLA en tareas de RoboMME bajo retardos largos.
- Cacheo de caracteristicas: las caracteristicas de video pueden calcularse una vez por segundo y reutilizarse, de modo que una decision cuesta solo el trunk y la busqueda.

## Casos de uso

- Filtrado de memoria en politicas VLA con historial largo: antes de que SimpleMemVLA condicione sus acciones, el clasificador reduce un historial de 30 minutos a unos 22 segundos relevantes, evitando que la actividad no relacionada altere la distribucion de acciones (el MMD baja de 0,73 a 0,43 en el escenario de 30 minutos).
- Robots con retardos de comunicacion o espera: en tareas donde el robot permanece inactivo minutos antes de recibir una instruccion, el clasificador descarta los tramos de inactividad y conserva solo la evidencia de la tarea.
- Entornos con actividad humana o de otros robots: cuando la camara frontal capta movimiento ajeno a la tarea, el filtro elimina esos segundos y mantiene la coherencia de la politica.
- Reduccion de coste de inferencia en memoria: al necesitar solo unas 48 llamadas frente a 1.822 de una busqueda lineal en 30 minutos, permite ejecutar el filtrado en el bucle de control con un coste bajo (unos 30 ms en CPU para 30 minutos, incluido el trunk y la busqueda).
- Procesamiento en linea con cache de caracteristicas: las caracteristicas de V-JEPA 2 se calculan a medida que llegan los fotogramas y se cachean; la decision posterior solo ejecuta el trunk y la busqueda (6 ms para 30 minutos en CPU).
- Verificacion de instrucciones en sistemas multi-tarea: si la instruccion recibida no corresponde a la escena, el modelo marca todos los segundos como descarte, lo que puede usarse como senal de rechazo o de espera.
- Analisis offline de episodios largos: para depurar o etiquetar grabaciones de robot, el clasificador identifica los tramos relevantes de cada instruccion en historiales de decenas de minutos.

## Benchmarks y rendimiento

Los resultados provienen de 40 escenas de test de un benchmark de retardo de RoboMME, cinco por tarea en ocho tareas. Cada escena incluye su historial real hasta la primera decision tras un retardo de 30 minutos; el historial H_t conserva los segundos relevantes para la tarea mas t minutos de movimiento no relacionado.

Coste de busqueda y calidad de seleccion (verdad de referencia: 22 s de historial relevante):

| t | Consultas, recursiva / lineal | Historial conservado | Evidencia conservada, recursiva / lineal |
|---|---|---|---|
| 1 min | 19 / 83 | 22 s | 87,2% / 88,5% |
| 5 min | 25 / 323 | 22 s | 85,1% / 88,6% |
| 15 min | 29 / 923 | 22 s | 90,5% / 90,1% |
| 30 min | 48 / 1.822 | 21 s | 91,9% / 93,6% |

Efecto sobre SimpleMemVLA (error entre la politica bajo H_t y bajo el historial limpio):

| Metrica | 1 min | 5 min | 15 min | 30 min |
|---|---|---|---|---|
| MMD de distribucion de acciones, sin filtro | 0,51 | 0,61 | 0,68 | 0,73 |
| MMD de distribucion de acciones, con filtro | 0,32 | 0,36 | 0,34 | 0,43 |
| L2 relativo de accion latente, sin filtro | 0,26 | 0,34 | 0,42 | 0,50 |
| L2 relativo de accion latente, con filtro | 0,17 | 0,17 | 0,18 | 0,26 |

El MMD se calcula sobre 64 fragmentos de accion muestreados. El L2 relativo compara la accion latente que condiciona la cabeza de accion.

Velocidad: en CPU, el trunk y la busqueda tardan unos 30 ms para 30 minutos de historial y unos 57 ms para 60 minutos (la busqueda sola, 6 ms y 9 ms respectivamente). De extremo a extremo en una H200, incluyendo las caracteristicas de V-JEPA 2 para todo el historial sin cache, unos 7 s para 30 minutos y unos 14 s para 60 minutos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con unos 3 millones de parametros el checkpoint es muy pequeno, pero requiere cargar los codificadores congelados V-JEPA 2 ViT-L y SigLIP so400m, que dominan el consumo de memoria.
- GPU recomendadas: el ejemplo de uso emplea CUDA; la evaluacion de velocidad de extremo a extremo se hizo en una NVIDIA H200. Para el trunk y la busqueda basta CPU.
- GPU de consumo: el trunk y la busqueda caben holgadamente en cualquier GPU de consumo; los codificadores congelados son los que condicionan los requisitos.
- Opciones de despliegue: carga via huggingface_hub y el modulo relevance.py incluido en el repo, con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: trunk y busqueda en CPU, 30 ms para 30 minutos y 57 ms para 60 minutos; busqueda sola, 6 ms y 9 ms. De extremo a extremo en H200 sin cache, 7 s para 30 minutos y 14 s para 60 minutos. Con cache de caracteristicas, una decision cuesta solo el trunk y la busqueda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| History relevance classifier (luca0621) | ~3 M | Historiales de hasta 30-60 min en evaluacion | Clasificador de relevancia con busqueda recursiva para VLA | No disponible | Hugging Face |
| Busqueda lineal con el mismo clasificador | ~3 M | Igual | Evaluacion por segundo, sin busqueda recursiva | No disponible | Referencia interna del propio trabajo |
| SimpleMemVLA | No disponible | No disponible | Politica VLA con memoria, consumidor del filtro | No disponible | GitHub (OpenBMB) |

No se dispone de datos publicados de otros clasificadores de relevancia de historial comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Tareas de conteo (BinFill, PickXtimes): punto debil, con aproximadamente el 71% de la evidencia conservada. La evidencia en esas tareas es la propia ejecucion de la politica, mientras que el entrenamiento uso demostraciones de expertos.
- El checkpoint se entreno solo con hasta 10 minutos de movimiento no relacionado insertado; el comportamiento mas alla de ese rango no esta garantizado.
- La seleccion no usa umbrales ni calibracion; las decisiones dependen de la cabeza entrenada y de las reglas estructurales (60 s maximo por segmento conservado, segmentos de 1 s no divisibles).
- La evidencia conservada en busqueda recursiva es ligeramente inferior a la lineal en varios escenarios (por ejemplo, 91,9% frente a 93,6% a 30 minutos), aunque con mucho menos coste.
- Riesgo de sesgo y de alucinacion: no documentado en la informacion disponible.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; la instruccion pasa por la torre de texto de SigLIP so400m, cuyas capacidades multilingues no se detallan.
- Depende de dos codificadores congelados externos (V-JEPA 2 ViT-L y SigLIP so400m), lo que anade dependencias y coste de inferencia de extremo a extremo.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/luca0621/history-relevance-classifier
- V-JEPA 2 ViT-L (codificador de video): https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
- SigLIP so400m (codificador de texto): https://huggingface.co/google/siglip-so400m-patch14-384
- SimpleMemVLA: https://github.com/OpenBMB/SimpleMemVLA
