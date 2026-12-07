# bodurand/hybrid-demo

## Resumen

`bodurand/hybrid-demo` es un repositorio de investigacion publicado en Hugging Face por el usuario bodurand que contiene un prototipo de arquitectura hibrida orientada a tareas de *matching* (emparejamiento o correspondencia entre elementos). No se trata de un modelo entrenado ni de un checkpoint con rendimiento validado: la propia model card indica explicitamente que el archivo `model.safetensors` es una inicializacion valida para pruebas de humo (*smoke tests*) y no un checkpoint con benchmarks. El repositorio esta pensado como punto de partida experimental y como documentacion de formatos y configuraciones por defecto.

El modelo se presenta en escala "nano" y el recuento real de parametros en safetensors es de 24.832, es decir, unas 25.000 parametros, un orden de magnitud muy inferior al de cualquier modelo de lenguaje utilizable en produccion. La arquitectura declarada combina atencion con *grouped query attention* (GQA), fusion con compuertas (*gated fusion*), activacion GELU y normalizacion propietaria denominada "scalenorm". La licencia es MIT y el repositorio ocupa 0.0 GB, lo que confirma que no hay pesos de gran tamano.

Su relevancia actual es limitada y de caracter didactico: sirve como esqueleto reproducible para experimentar con arquitecturas hibridas y con recetas de entrenamiento, no como modelo desplegable. Cualquier evaluacion seria requeriria entrenamiento previo, un conjunto de validacion emparejado y comparacion con una linea base de capacidad equivalente, tal y como recomienda el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (transformer con atencion GQA y fusion con compuertas) |
| Parametros totales | 24.832 (dato real del safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de inicializacion) |

## Arquitectura y entrenamiento

La arquitectura se describe como hibrida, con atencion de tipo *grouped query attention*, un mecanismo de fusion con compuertas (*gated fusion*), activacion GELU y una normalizacion denominada "scalenorm". La model card no detalla que componentes se combinan en la parte hibrida (por ejemplo, si mezcla atencion con capas recurrentes o SSM), ni especifica el numero de capas, dimensiones ocultas o cabezas de atencion. El archivo `config.json` registra los ajustes generados de la arquitectura, pero esos valores no se reproducen en la informacion disponible.

En cuanto al entrenamiento, el repositorio incluye `training_args.json` con una receta por defecto que usa el optimizador Adam y un schedule exponencial. El autor advierte de forma explicita que estos son valores de partida del script y no evidencia de una ejecucion completa. No se declara numero de tokens de entrenamiento, composicion del dataset, ni fases de RLHF o DPO. No hay innovaciones tecnicas verificadas mas alla de la propia estructura hibrida experimental.

## Capacidades

- No se declara ninguna capacidad funcional verificada: el checkpoint no ha sido entrenado.
- Generacion de texto: no disponible.
- Razonamiento, codigo o matematicas: no disponible.
- Soporte de *tool calling* o *function calling*: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo *thinking*, vision, audio): no disponible.
- El unico uso previsto es la ejecucion del script `train.py` como ejemplo de entrenamiento y prueba de humo.

## Casos de uso

- Prototipado de arquitecturas hibridas: el repositorio sirve para inspeccionar como se combinan GQA, fusion con compuertas y normalizacion en un codigo Python ejecutable, y para modificarlo en experimentos propios.
- Pruebas de humo de pipelines de entrenamiento: `python train.py --help` y el bloque `__main__` permiten validar que el entorno, los formatos de configuracion y el guardado en safetensors funcionan antes de escalar a modelos mayores.
- Docencia e investigacion reproducible: util como plantilla minima para ensenar el flujo completo (config.json, training_args.json, checkpoint) sin el coste computacional de un modelo grande.
- Base para experimentos de *matching*: dado que el prototipo esta orientado a tareas de emparejamiento, puede adaptarse como esqueleto para tareas de similitud o correspondencia, siempre que se entrene con datos propios.
- Validacion de recetas de optimizacion: permite probar combinaciones de Adam con schedules exponenciales y comparar contra lineas base de capacidad equivalente, tal y como sugiere el autor.
- Integracion en entornos de investigacion con requisitos de licencia permisiva: la licencia MIT facilita su incorporacion en proyectos academicos o internos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ninguna puntuacion de benchmark y que el checkpoint es una inicializacion sin entrenar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 24.832 parametros el modelo cabe holgadamente en cualquier GPU, e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (por ejemplo, GTX 1060, RTX 3060 o superiores) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, incluidos portatiles con graficas integradas.
- Opciones de despliegue: al ser una implementacion propia, las APIs genericas de carga automatica requieren un adaptador explicito. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoria con los datos proporcionados, y el prototipo no comparte escala ni proposito con modelos de lenguaje desplegables.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: no produce salidas utiles para ninguna tarea real.
- No ha sido auditado en robustez, equidad ni transferencia de dominio, segun reconoce el autor.
- No se declaran sesgos conocidos porque no hay datos de entrenamiento ni evaluacion.
- Riesgo de alucinacion: no aplicable en la practica al no ser un modelo generativo entrenado, pero cualquier uso tras un entrenamiento futuro debe documentarse por separado.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: MIT permite uso comercial, pero el autor advierte de revisar por separado los terminos de los datos externos que se usen con el repositorio.
- Para produccion: no es apto; debe tratarse como punto de partida experimental y cualquier resultado de un checkpoint futuro debe documentarse de forma independiente a los valores por defecto aqui incluidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bodurand/hybrid-demo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
