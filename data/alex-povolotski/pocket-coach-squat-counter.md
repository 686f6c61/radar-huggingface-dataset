# alex-povolotski/pocket-coach-squat-counter

## Resumen

Pocket Coach squat repetition-count baseline es un artefacto deterministico y de tamano minimo publicado por el usuario alex-povolotski en Hugging Face. No es un modelo de aprendizaje automatico entrenado, sino una pieza de logica basada en reglas que cuenta repeticiones de sentadillas a partir de una secuencia de angulos de rodilla ya estimados por un sistema externo de pose estimation. El repositorio incluye un clasificador de fase en formato ONNX (956 bytes) y un envoltorio en Python que implementa la maquina de estados de conteo.

El problema que resuelve es acotado: dada una serie ordenada de angulos internos de rodilla en grados (0-180, con pierna recta cerca de 180), determina cuando se completa una repeticion valida aplicando umbrales de fase y debounce por muestras consecutivas. Esta pensado como ejemplo publico independiente, no como pesos de produccion de Pocket Coach, y no incorpora datos personales, grabaciones ni pesos externos.

Su relevancia es la de un componente de referencia reproducible: sirve para ilustrar como separar la estimacion de pose (upstream) del conteo de repeticiones (logica determinista), y para validar pipelines de vision deportiva sin depender de un modelo pesado. No obstante, su alcance es muy limitado y no debe confundirse con un modelo fundacional ni con un sistema de analisis de forma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de fase sin estado en ONNX (reglas de umbral) mas envoltorio Python con maquina de estados |
| Parametros totales | no disponible (artefacto ONNX de 956 bytes, sin pesos entrenados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesa secuencias de muestras de angulo, sin ventana fija) |
| Tipos de cuantizacion | no disponible (el artefacto ONNX opera en float32 de entrada e int64 de salida) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`squat_phase.onnx`) mas `config.json` y script Python `squat_counter.py` |

## Arquitectura y entrenamiento

No hay entrenamiento. El artefacto `squat_phase.onnx` es un clasificador de fase a nivel de frame que recibe un tensor rank-1 float32 llamado `angle_deg` con cualquier numero de muestras y devuelve un tensor int64 de la misma forma llamado `phase_id`. Las fases se asignan por reglas de umbral: ID 0 (Bottom) para 0-105 grados inclusive, ID 1 (Middle) para valores entre umbrales o angulos invalidos, e ID 2 (Standing) para 150-180 grados inclusive. El clasificador es sin estado y no cuenta repeticiones por si mismo.

El conteo lo implementa el envoltorio Python `squat_counter.py`, que anade gestion de confianza e historial de fases. La logica exige dos muestras consecutivas en standing, dos consecutivas en bottom y dos consecutivas en standing de nuevo; al retornar, el estado standing arma la siguiente repeticion. Las muestras con confianza inferior a 0.60 se omiten y reinician cualquier repeticion en curso, aunque no borran el conteo acumulado. La innovacion tecnica es la separacion limpia entre estimacion de angulos y conteo determinista, con pruebas de paridad ONNX-Python sobre 190 valores de muestra y 12 secuencias sinteticas escritas a mano.

## Capacidades

- Conteo de repeticiones de sentadilla a partir de secuencias de angulos de rodilla en grados.
- Clasificacion de fase por frame (Bottom, Middle, Standing) mediante umbrales fijos.
- Procesamiento en streaming: una instancia de `SquatCounter` por persona o sesion, llamando a `advance(angle_deg, confidence)` una vez por muestra ordenada.
- Gestion de confianza: descarte de muestras por debajo de 0.60 y reinicio de la repeticion en curso.
- Manejo de angulos faltantes mediante `null` y de interrupciones de seguimiento (nueva instancia de contador).
- Entrada flexible: array JSON de angulos en grados u objetos con `angle_deg` y `confidence`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Prototipado de logica de conteo en apps de fitness: el script `squat_counter.py` permite validar rapidamente la maquina de estados antes de integrarla en una app movil o web, sin depender de un modelo pesado.
- Pruebas de regresion en pipelines de vision deportiva: sirve como referencia determinista para comprobar que un estimador de pose upstream produce angulos coherentes con el conteo esperado en secuencias sinteticas.
- Educacion y demos tecnicas: el ejemplo ilustra como separar estimacion de pose y conteo por reglas, util en cursos de vision por computador o de ingenieria de software.
- Integracion en wearables o dispositivos de bajo consumo: al ser un artefacto ONNX de 956 bytes y un script sin dependencias obligatorias, puede ejecutarse en entornos con recursos muy limitados junto a un estimador de pose ligero.
- Validacion de umbrales y debounce: los valores de demostracion pueden ajustarse para estudiar el comportamiento del conteo a distintas tasas de muestreo o profundidades de sentadilla.
- Base para sistemas multi-ejercicio: la estructura de fases y debounce es extensible a otros movimientos (flexiones, zancadas) redefiniendo umbrales y estados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta verificaciones de determinismo: el release de referencia coincidio en conteos e indices de finalizacion en las 12 secuencias sinteticas escritas a mano, y el clasificador de fase ONNX coincidio con Python en los 190 valores de muestra probados (grados enteros 0-180, cuatro comprobaciones de frontera fraccionarias y cinco muestras invalidas o no finitas). Estas comprobaciones demuestran comportamiento determinista sobre los fixtures incluidos, no precision en el mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el artefacto ONNX ocupa 956 bytes y el script Python no requiere GPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en dispositivos embebidos; tambien en CPU y en entornos sin aceleracion.
- Opciones de despliegue: Python 3.10+ con el script incluido; ONNX Runtime para el clasificador de fase; el test suite funciona sin los paquetes ONNX opcionales (la prueba de paridad ONNX se omite en ese caso).
- Latencia y throughput: no disponibles de forma medida; al ser reglas de umbral y una maquina de estados, la latencia por muestra es despreciable frente al coste del estimador de pose upstream.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (conteo de repeticiones basado en reglas con artefacto ONNX). Las alternativas habituales serian modelos de pose estimation (por ejemplo, familias BlazePose o MediaPipe Pose) que resuelven la parte upstream, pero no son equivalentes funcionalmente ni se dispone de datos comparativos en esta ficha.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay pesos, datos de entrenamiento ni aprendizaje; es logica de reglas con umbrales de demostracion.
- Los umbrales y valores de debounce son valores por defecto de demostracion, no recomendaciones sobre la profundidad de sentadilla.
- Puede perder repeticiones poco profundas u ocluidas, y contar movimiento no relacionado que produzca los mismos angulos.
- El comportamiento varia con la tasa de muestreo; no se ha validado en condiciones reales.
- Requiere entrada fiable de un estimador de pose upstream; no evalua la forma del ejercicio, no diagnostica lesiones ni ofrece consejo medico.
- La licencia no esta disponible, por lo que el uso comercial queda sin clarificar.
- No procesa texto ni imagenes directamente; su alcance se limita a secuencias de angulos.
- Al portar la logica de secuencia, conviene validar la validez del angulo por separado en lugar de apoyarse en la fase Middle del ONNX para distinguir una transicion ordinaria de una muestra invalida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alex-povolotski/pocket-coach-squat-counter
- Demo interactiva de Pocket Coach: https://huggingface.co/spaces/alex-povolotski/pocket-coach-demo
- Artefacto ONNX: https://huggingface.co/alex-povolotski/pocket-coach-squat-counter/blob/main/squat_phase.onnx
