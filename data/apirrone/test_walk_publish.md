# apirrone/test_walk_publish

## Resumen

`test_walk_publish` es una politica de control motriz (locomocion) entrenada mediante aprendizaje por refuerzo para el robot cuadrupedo de codigo abierto microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje, sino de una red neuronal que mapea observaciones del robot (61 dimensiones) a acciones de control (14 dimensiones) a una frecuencia de 50 Hz, empaquetada en formato ONNX para su ejecucion en el propio robot. El autor del repositorio es `apirrone`.

La politica se describe como "perpetua": una vez activada, mantiene la marcha de forma indefinida hasta que se le indique lo contrario, y el demonio de control del robot gestiona una transicion de 0,5 segundos en modo `command.idle` antes de devolver el control a la marcha base. El normalizador de observaciones esta integrado dentro del fichero `policy.onnx`, por lo que la politica consume observaciones en bruto sin preprocesado externo.

El modelo es relevante en el ambito de la robotica de bajo coste y la investigacion en aprendizaje por refuerzo aplicado a sistemas embebidos: demuestra un flujo completo de publicacion de politicas entrenadas en simulacion y desplegadas en hardware real mediante la libreria `microduck` y la herramienta `robotctl`. Su alcance, no obstante, es muy limitado: es un artefacto de prueba con 11 descargas, sin licencia declarada ni documentacion tecnica detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control motriz (aprendizaje por refuerzo); topologia interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); observacion de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (pesos publicados en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de politicas de microduck) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Libreria | microduck |
| Tamano del repositorio | 0,0 GB (redondeado) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (numero de capas, tipo de capas, funciones de activacion ni numero de parametros). Se sabe que es una politica de aprendizaje por refuerzo que opera como controlador reactivo: recibe un vector de observacion de 61 dimensiones y emite un vector de accion de 14 dimensiones a 50 Hz, lo que sugiere un bucle de control de 20 ms por paso, adecuado para locomocion de un cuadrupedo pequeno.

El entrenamiento se realizo en el repositorio `pollen-robotics/microduck_rl`, rama `publish_policies`, commit `8dc749c4d`. No se especifican el numero de pasos de entrenamiento, el simulador utilizado, la composicion de recompensas ni si hubo tecnicas de domain randomization para el transfer a hardware real. El normalizador de observaciones esta embebido en el grafo ONNX, lo que simplifica el despliegue pero impide inspeccionarlo sin abrir el fichero.

## Capacidades

- Locomocion cuadrupeda: genera comandos motores para mantener la marcha del microduck de forma continua.
- Politica perpetua: mantiene la accion indefinidamente hasta recibir una orden de parada o cambio.
- Transicion controlada: el demonio del robot ejecuta `command.idle` durante 0,5 s antes de devolver el control a la marcha base, evitando saltos bruscos en las articulaciones.
- Inferencia en el robot: el formato ONNX permite ejecucion local sin dependencia de servidores externos.
- Integracion con `robotctl`: instalacion y activacion mediante `robotctl policy add` y `robotctl robot do`.
- Observaciones en bruto: no requiere pipeline de normalizacion externo.
- No soporta tool calling, agentes, lenguaje natural, vision ni audio.

## Casos de uso

- Investigacion en locomocion con refuerzo: servir como politica de referencia para comparar algoritmos de RL en el microduck, gracias a su formato ONNX estandar y a la integracion con `robotctl`.
- Demostraciones educativas: mostrar en talleres y cursos el ciclo completo de entrenamiento en simulacion, publicacion en Hugging Face y despliegue en un robot real de bajo coste.
- Pruebas de integracion del demonio de control: validar el comportamiento de `command.idle` y las transiciones entre politicas en el firmware del microduck.
- Benchmark de latencia embebida: medir el coste de inferencia ONNX a 50 Hz en la computadora del robot y evaluar si cumple el presupuesto de 20 ms por ciclo.
- Base para fine-tuning: punto de partida para entrenar variantes de marcha (terrenos irregulares, velocidades distintas) reutilizando el esquema de manifiesto y el pipeline de publicacion.
- Validacion de reproducibilidad: al fijar commit y rama del repositorio de entrenamiento, permite reproducir el experimento y verificar la cadena de herramientas de Pollen Robotics.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una politica de control de dimensiones reducidas (61 entradas, 14 salidas) y repositorio de 0,0 GB, es probable que quepa en memoria muy limitada, pero no hay datos confirmados.
- GPU recomendadas: no disponibles; el caso de uso previsto es inferencia en la CPU embebida del microduck.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: ONNX Runtime en el robot mediante la libreria `microduck`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el bucle de control opera a 50 Hz (20 ms por paso), pero no se publican mediciones reales de latencia de inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otras politicas publicadas para el microduck ni modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Artefacto de prueba: el nombre `test_walk_publish` y las 11 descargas indican que es un experimento de publicacion, no una politica lista para produccion.
- Licencia no declarada: no hay permiso explicito de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Documentacion insuficiente: se desconoce la arquitectura interna, el numero de parametros, el simulador de entrenamiento y las condiciones de transfer a hardware.
- Comportamiento perpetuo: la politica mantiene la marcha indefinidamente, lo que exige mecanismos externos de parada segura y supervision.
- Sin garantias de robustez: no se documentan pruebas en terrenos irregulares, pendientes, superficies resbaladizas ni condiciones de iluminacion o carga variables.
- Acoplamiento al hardware: disenada especificamente para el microduck (61 observaciones, 14 acciones); no es reutilizable en otros robots sin reentrenamiento.
- Sin capacidades de lenguaje ni vision: no debe evaluarse con criterios de modelos generativos.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero si existe riesgo de acciones erraticas ante observaciones fuera de distribucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/apirrone/test_walk_publish
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `publish_policies`, commit `8dc749c4d`
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del demonio de microduck
