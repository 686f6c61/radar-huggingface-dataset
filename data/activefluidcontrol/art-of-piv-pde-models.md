# activefluidcontrol/art-of-piv-pde-models

## Resumen

ART of PIV (Agentic Real-Time Particle Image Velocimetry) es un conjunto de modelos de estimacion de flujo optico desarrollado por el grupo activefluidcontrol (Antonio Terpin, Francesco Banelli, Alan Bonomi y Raffaello D'Andrea) para su uso en control activo de flujo en tiempo real. No se trata de un modelo de lenguaje, sino de una familia de estimadores de desplazamiento entre pares de imagenes de velocimetria por imagen de particulas (PIV), empaquetados con la libreria `flowgym` y construidos sobre JAX. El repositorio contiene 25 agentes neuronales de seleccion de estimadores junto con configuraciones de estimadores DIS (Dense Inverse Search) fijos, generados a lo largo de cinco repeticiones y seis indices de actualizacion (incluida la inicializacion).

El problema que resuelve es la seleccion y el ajuste automatico de estimadores de flujo optico en un lazo de control cerrado: en lugar de fijar a mano una configuracion DIS, el sistema elige de forma codiciosa entre una biblioteca de hasta 10 configuraciones candidatas extraidas de un pool congelado de 50, aceptando una actualizacion solo si mejora la AEPE relativa de validacion. El escenario experimental es un canal de fluido conductor de 2 mm de profundidad con un area de observacion de 20 x 20 cm, 20 actuadores independientes y un controlador PI compartido que sigue consignas de 15 mm/s y 1 mm/s.

Es relevante ahora porque documenta un procedimiento de aprendizaje en linea (cada actualizacion anade una grabacion y conserva todo el historial) aplicado a un dominio cientifico exigente, con imagenes de 2048 x 2048 pixeles, 0,04 particulas por pixel, 60 s de episodio a 20 actualizaciones de control por segundo, y una comparacion directa contra el reajuste iterativo de DIS fijo. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estimadores DIS (Dense Inverse Search) combinados con agentes neuronales de seleccion de estimador; implementacion en JAX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de pares de imagenes de 2048 x 2048 pixeles |
| Tipos de cuantizacion | no disponible (pesos en float32 segun el ejemplo de la model card) |
| Idiomas soportados | en (documentacion y metadatos) |
| Licencia | other |
| Formato de pesos | checkpoints propios de `flowgym` (directorio `checkpoint/`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema no es un transformer generativo. Combina un pool congelado de 50 configuraciones DIS con un mecanismo de seleccion aprendido: cada agente neuronal recibe el par de imagenes y devuelve un indice dentro de una biblioteca ordenada de como maximo 10 configuraciones, que se aplica para producir el campo de flujo de forma `(2048, 2048, 2)` en unidades de desplazamiento en pixeles. La API `make_pair_estimator` con `return_choice=True` expone tanto el flujo como la eleccion; un estimador fijo devuelve siempre el indice 0.

El entrenamiento es iterativo y acumulativo: cada procedimiento anade una grabacion por actualizacion, retiene todos los datos previos y solo acepta la actualizacion si mejora la AEPE relativa de validacion. Se generan 60 propuestas de actualizacion (cinco repeticiones, seis indices incluyendo inicializacion, dos procedimientos: ART y DIS fijo). El objetivo declarado es la AEPE relativa con `error_normalization: target_displacement`, normalizada por par de imagenes segun el desplazamiento central solicitado. Ademas, se reajusta un DIS fijo complementario sobre cinco grabaciones de los agentes finales de ART of PIV y se evalua en cinco episodios adicionales. El fichero `deployments.json` resuelve que modelo se uso realmente en realimentacion tras cada actualizacion, de modo que una actualizacion rechazada apunta a un modelo anterior.

## Capacidades

- Estimacion de flujo optico denso entre pares de imagenes PIV de 2048 x 2048 pixeles en escala de grises float32 (rango 0-255).
- Seleccion automatica de configuracion de estimador entre una biblioteca de hasta 10 candidatas DIS.
- Ajuste iterativo en linea con validacion por AEPE relativa y rechazo de actualizaciones no beneficiosas.
- Integracion con la libreria `flowgym` y el ecosistema `flowgames` para su uso en lazos de control de flujo.
- Soporte de dos procedimientos comparables: ART of PIV (seleccion aprendida) y DIS fijo reajustado.
- Trazabilidad completa: `selection.json`, `estimator.yaml`, `estimators.yaml`, `training.json` y checksums en la raiz del repositorio.
- No soporta generacion de texto, codigo, vision general, tool calling ni razonamiento multi-paso.

## Casos de uso

- Control activo de flujo en canal: el estimador alimenta en tiempo real al controlador PI que regula 20 actuadores contra un gradiente de presion constante, con 20 actualizaciones por segundo durante episodios de 60 s.
- Investigacion en PIV: servir como referencia reproducible para comparar reajuste iterativo de DIS frente a seleccion aprendida de estimadores sobre las mismas grabaciones.
- Benchmarking de estimadores de flujo optico: usar `deployments.json` y `selection.json` para auditar que configuracion se desplego en cada actualizacion y con que ganancia de AEPE relativa.
- Reproduccion de experimentos: cargar un modelo desplegado concreto mediante `configuration(folder, method, repetition, update)` y evaluar el par de imagenes con la API estandar.
- Transferencia a otros dominios de velocimetria: reutilizar el esquema de biblioteca de estimadores y validacion por AEPE en experimentos con condiciones de iluminacion o densidad de particulas distintas.
- Formacion y docencia: estudiar un caso completo de aprendizaje en linea con acumulacion de datos y criterio de aceptacion explicito en un dominio fisico medible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (AEPE relativa con `error_normalization: target_displacement`, cinco repeticiones, cinco episodios adicionales para el DIS fijo) pero no incluye cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es 0,0 GB y los pesos son checkpoints de seleccion, no un modelo generativo de gran tamano.
- GPU recomendadas: no disponible en la informacion proporcionada; el ejemplo de la model card usa arrays JAX float32 de 2048 x 2048, lo que sugiere aceleracion por GPU para el procesamiento de imagenes.
- Compatibilidad con GPU de consumo: no confirmada; depende de la implementacion DIS y del backend JAX empleado.
- Opciones de despliegue: libreria `flowgym` con dependencias fijadas del repositorio `flowgames`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card menciona registros de tiempos (`timing records`) en la raiz del repositorio, pero no se incluyen valores.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ART of PIV (este) | Seleccion aprendida de estimadores DIS + JAX | no disponible | Pares de imagenes 2048 x 2048 | other | Hugging Face, 0 descargas |
| DIS fijo reajustado | Estimador DIS clasico | no aplica | Pares de imagenes 2048 x 2048 | other | Incluido en el mismo repositorio (`fixed-on-art.yaml`) |
| Estimadores de flujo optico genericos (p. ej. RAFT, FlowNet) | Redes neuronales de flujo optico | no disponible | Variable | variable | Publicos, pero no evaluados en este experimento |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial; la model card no detalla condiciones.
- El modelo esta especializado en un montaje experimental concreto (canal de 2 mm, 20 x 20 cm, 0,04 particulas por pixel); su generalizacion a otras configuraciones no esta documentada.
- Solo se declara idioma ingles en los metadatos, aunque esto afecta a la documentacion, no a la salida del modelo.
- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; cualquier uso fuera de estimacion de flujo es inadecuado.
- Riesgo de seleccion erronea de estimador: una actualizacion rechazada apunta a un modelo anterior, por lo que es imprescindible resolver `deployments.json` antes de cargar un modelo para evaluacion.
- Los nombres de campo JSON heredados que contienen `epe` en `selection.json` se refieren a AEPE relativa, no a costes de control; interpretarlos mal puede llevar a conclusiones incorrectas.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de validacion externa por parte de la comunidad.
- Dependencia de versiones fijadas de `flowgames`; cambios en esas dependencias pueden romper la carga de los estimadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/activefluidcontrol/art-of-piv-pde-models
- Dataset asociado: https://huggingface.co/datasets/activefluidcontrol/art-of-piv-pde-data
- Repositorio de codigo FlowGames: https://github.com/antonioterpin/flowgames
- Paper (repositorio): https://github.com/antonioterpin/paper-art-of-piv
