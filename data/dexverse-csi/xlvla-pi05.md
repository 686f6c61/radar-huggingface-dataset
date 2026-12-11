# Dexverse-CSI/xlvla-pi05

## Resumen

xlvla-pi05 es una coleccion de checkpoints de politicas robóticas basadas en pi0.5 (familia openpi, implementacion en JAX) entrenadas sobre demostraciones de teleoperacion del conjunto DexVerse. El autor del repositorio es Dexverse-CSI y el modelo se enmarca en los baselines del proyecto RSS2027 para XL-VLA, explorando espacios de accion latentes y conjuntos (joint space) en tareas de manipulacion con multiples manos robóticas.

El repositorio no contiene un unico modelo, sino un arbol de experimentos: variantes multitarea para seis manos por cuatro tareas de un brazo, variantes bimanuales, experimentos de generalizacion zero-shot con una mano retenida y un conjunto diagonal con celdas retenidas. Cada carpeta incluye el checkpoint (parametros y estadisticas de normalizacion, sin estado de entrenamiento), el dataset de entrenamiento en formato LeRobot y un fichero de configuracion.

La relevancia actual del repositorio es acotada: se trata de material de investigacion reproducible para comparar espacios de accion (latente VAE frente a joint space) en politicas VLA aplicadas a manos roboticas, no de un modelo de proposito general. El tamano del repositorio (186,6 GB) refleja el peso de los checkpoints y datasets empaquetados, no el de un unico modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi, JAX); politica VLA con espacio de accion latente VAE o joint space segun variante |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en formato nativo JAX; no se documentan conversiones) |
| Idiomas soportados | no disponible (modelo orientado a control robótico, no a lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | parametros JAX con assets de normalizacion (`checkpoint/<step>/`), sin `train_state`; dataset en formato LeRobot (tar) |

## Arquitectura y entrenamiento

El modelo parte de pi0.5, la politica vision-language-action de la familia openpi implementada en JAX. Sobre esa base, el repositorio compara dos representaciones de accion: una variante XL-VLA que proyecta las acciones a un espacio latente VAE de 32 dimensiones (82 dimensiones por brazo en el caso bimanual) y una variante en joint space como baseline (62 dimensiones en bimanual). Las politicas se entrenan sobre demostraciones de teleoperacion de DexVerse con seis manos roboticas distintas y un marcador de objetivo visible tanto en el renderizado como en la evaluacion.

El entrenamiento se organiza en experimentos con presupuestos de pasos explicitos: 20.000 pasos para los modelos multitarea (seis manos por cuatro tareas de un brazo, y seis manos por cuatro tareas bimanuales) y 5.000 pasos para los experimentos zero-shot, en los que se entrena con cinco manos y se retiene una (shadow) para evaluar en las seis. La variante diagonal elimina cuatro celdas concretas (shadow-GB, inspire-GP, sharpa-GK, wuji-FH) del conjunto multitarea. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Control robótico de manipulacion: ejecucion de politicas de accion sobre seis manos roboticas en tareas de agarre y manipulacion (GraspBleach, GraspPan, GraspKettle, FunctionalHammerStrike).
- Manipulacion bimanual: variantes especificas para tareas de dos brazos (OpenFlatFolder, SlideUtilityKnife, BimanualLiftTray, BimanualLiftCarton).
- Aprendizaje multitarea: un unico modelo por metodo cubre seis manos y cuatro tareas simultaneamente.
- Evaluacion de generalizacion zero-shot: checkpoints entrenados con una mano retenida y evaluados sobre las seis.
- Representacion de accion configurable: espacio latente VAE (32 dimensiones) o joint space, lo que permite comparar metodos bajo el mismo pipeline.
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion en representaciones de accion: comparar el espacio latente VAE de 32 dimensiones frente al joint space en las mismas tareas y manos, usando los checkpoints multitarea y los baselines empaquetados en el mismo repositorio.
- Reproduccion de baselines para publicacion: los experimentos con 20.000 y 5.000 pasos y las celdas retenidas del conjunto diagonal permiten replicar tablas comparativas de un articulo sobre XL-VLA.
- Evaluacion de generalizacion a manos no vistas: los checkpoints zero-shot de `zeroshot/pi05_XL/{GB,GP,GK,FH}` sirven para medir la transferencia a la mano shadow retenida durante el entrenamiento.
- Estudio de manipulacion bimanual: las variantes `bimanual_pi05_XL` y `bimanual_pi05` permiten analizar el efecto de la representacion latente por brazo (82 dimensiones) frente al joint space (62 dimensiones) en tareas de dos brazos.
- Reentrenamiento sobre nuevos dominios: el dataset LeRobot incluido en cada carpeta y el codigo en `cross_dex/baselines/xlvla/dexverse_xlvla` permiten reajustar las politicas sobre demostraciones adicionales de teleoperacion.
- Despliegue en laboratorio con hardware propio: al estar en JAX y sin estado de entrenamiento, los checkpoints se cargan para inferencia en un entorno openpi, lo que facilita integrarlos en bancos de pruebas roboticos existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 186,6 GB, pero ese tamano incluye multiples checkpoints y datasets empaquetados, por lo que no equivale al peso de un unico modelo en memoria.
- GPU recomendadas: no disponible en la informacion proporcionada. Al tratarse de una politica pi0.5 en JAX, el despliegue tipico requeriria aceleradores compatibles con el stack openpi, pero no se documentan modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el codigo de referencia esta en `github.com/HyeonseokE/cross_dex` (`cross_dex/baselines/xlvla/dexverse_xlvla`), sobre el stack openpi en JAX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Espacio de accion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlvla-pi05 | no disponible | no disponible | Latente VAE (32 dim) o joint space | no disponible | Hugging Face (Dexverse-CSI/xlvla-pi05) |
| pi0.5 (openpi) | no disponible | no disponible | Joint space y variantes | no disponible | Repositorio openpi |
| lad-pi05 | no disponible | no disponible | Latente LAD | no disponible | Hugging Face (Dexverse-CSI/lad-pi05) |

La comparativa se limita a las variantes citadas en la propia model card, ya que no se dispone de datos de parametros, contexto ni rendimiento de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Material de investigacion: son checkpoints de baseline para experimentos RSS2027, no un modelo listo para produccion ni para uso general.
- Sin licencia declarada: la ausencia de licencia impide asumir permisos de uso comercial; es necesario contactar con el autor antes de cualquier despliegue.
- Sin estado de entrenamiento: los checkpoints incluyen solo parametros y assets de normalizacion, por lo que no permiten reanudar el entrenamiento tal cual.
- Dependencia del marcador de objetivo: las politicas se entrenaron y evaluaron con un marcador de objetivo visible en el renderizado, lo que condiciona su comportamiento fuera de ese setup.
- Dominio muy acotado: seis manos y ocho tareas concretas; no hay evidencia de transferencia a otras morfologias, objetos o entornos.
- Idiomas y contexto: no aplica como modelo de lenguaje; no se documentan capacidades multilingues ni ventana de contexto.
- Riesgo de sobreajuste a las demostraciones de teleoperacion de DexVerse, con presupuestos de entrenamiento cortos (5.000 y 20.000 pasos) que pueden limitar la robustez.
- Sin datos publicados de benchmarks, latencia ni requisitos de hardware, lo que dificulta estimar su rendimiento real antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/xlvla-pi05
- Variante LAD-latent: https://huggingface.co/Dexverse-CSI/lad-pi05
- Codigo: https://github.com/HyeonseokE/cross_dex (ruta `cross_dex/baselines/xlvla/dexverse_xlvla`)
