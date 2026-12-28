# DenRakEiw/microduck-quacktum-leap-rollers-v2-own-policy-0881

## Resumen

`DenRakEiw/microduck-quacktum-leap-rollers-v2-own-policy-0881` es una politica de control por refuerzo publicada en Hugging Face para el robot microduck de Pollen Robotics, orientada a desplazarse sobre ruedas (rollers). El autor, DenRakEiw, la presenta como una entrada del entorno Arena: simulacion unicamente, no apta para un robot real. El objetivo es ejecutar una marcha perpetua a 50 Hz a partir de observaciones de 61 dimensiones y 14 acciones.

El archivo no contiene la red neuronal entrenada: incluye una politica ONNX (`policy.onnx`) que reproduce cinco trayectorias grabadas, reconocidas a partir de la pose inicial, y un `manifest.json` conforme al esquema 2 del manifiesto de politicas de microduck. La red entrenada (capas ocultas de 384 y 256 neuronas) no se distribuye porque la Arena no expone las senales de velocidad, altura y distancia que la red necesita. Desde cualquier pose inicial distinta, toma el control una red de marcha anterior del autor, no entrenada sobre rollers.

El modelo es relevante como ejemplo de politica de robotica de bajo nivel empaquetada para ejecucion directa, no como modelo de lenguaje: no hay pesos de transformer, ni ventana de contexto, ni capacidades textuales. El repositorio ocupa 0,0 GB y no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica entrenada con PPO; en el repositorio se distribuye una politica ONNX de reproduccion de cinco trayectorias grabadas |
| Parametros totales | No disponible (la red entrenada, con capas ocultas de 384 y 256, no se incluye en el archivo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; bucle de control a 50 Hz con observacion de 61 dimensiones y 14 acciones |
| Tipos de cuantizacion | No disponible; exportacion a ONNX |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de politicas de microduck) |

## Arquitectura y entrenamiento

La red de politica es una red multicapa con capas ocultas de 384 y 256 neuronas que recibe 61 dimensiones de observacion y emite 14 acciones. Ademas de la informacion base del microduck, consume velocidad, altura, distancia y giro de rueda. Primero aprendio a rodar imitando la red de marcha de `a1rb4Ck/microduck-roller-2m`, usada exclusivamente como profesora (sin aprovechar las tablas grabadas de ese modelo). Despues se optimizo para velocidad mediante PPO en una copia GPU de la fisica de la Arena. Durante parte del entrenamiento se empleo como referencia el ritmo (distancia sobre tiempo) de la entrada anterior `quacktum-leap-rollers-v1-0883`, un remix de ejecuciones publicas de jrubiosainz, rumezhak, GinDuck y alinalabaz, sin reutilizar sus acciones grabadas.

El entrenamiento procede del repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. Las cinco ejecuciones oficiales se grabaron y luego se aceleraron con una busqueda propia. La normalizacion de observaciones esta integrada en `policy.onnx`, de modo que el daemon debe alimentar observaciones en bruto. La politica es perpetua: se ejecuta hasta que se le indique lo contrario y ocupa una ranura de politica del daemon `robotctl`.

## Capacidades

- Control de locomocion sobre ruedas (rollers) para el robot microduck en simulacion, a 50 Hz.
- Reproduccion de cinco trayectorias grabadas, seleccionadas por la pose inicial.
- Marcha continua sin condicion de parada (politica perpetua cargada en una ranura).
- Entrada de 61 dimensiones y salida de 14 acciones mediante `policy.onnx` con normalizador integrado.
- Carga directa en el daemon mediante `robotctl policy load <slot> <modelo>`.
- No tiene generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues.

## Casos de uso

- Evaluacion de entradas en la Arena de microduck: la politica replica las cinco salidas oficiales y permite comparar tiempos de recorrido con otras entradas del mismo entorno simulado.
- Pruebas de integracion del daemon `robotctl`: sirve para validar la carga de politicas ONNX en ranuras y la conformidad con el esquema 2 de `manifest.json`.
- Punto de partida para destilacion: el autor permite usarla como profesora sin condiciones para entrenar politicas propias.
- Edicion o empalme de ejecuciones grabadas: es posible modificar las cinco trayectorias y reempaquetarlas, respetando la regla de denominacion indicada por el autor.
- Validacion de tuberias de exportacion ONNX a 50 Hz con normalizacion embebida en un robot simulado de baja dimension.
- Pruebas comparativas de ritmo (distancia sobre tiempo) frente a `quacktum-leap-rollers-v1-0883` y `a1rb4Ck/microduck-roller-2m` en las mismas condiciones de simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el tiempo de la entrada en la Arena: 0,881 s.

## Requisitos de hardware

- Inferencia sobre ONNX de una red de politica de baja dimension; el consumo de VRAM es minimo y lo determina sobre todo el entorno de simulacion y el daemon.
- GPU recomendada: no disponible. No se especifican modelos de GPU para el entrenamiento (realizado en una copia GPU de la fisica de la Arena) ni para la inferencia.
- Cabe en cualquier GPU de consumo y en CPU, aunque no hay cifras publicadas de latencia ni de memoria.
- Opciones de despliegue: daemon de microduck con `robotctl policy load`, ejecucion ONNX; no se documentan vLLM, llama.cpp ni TGI, que no aplican a una politica de control.
- Latencia y throughput: no disponibles; el bucle de control esta fijado a 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Observacion / accion | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `DenRakEiw/microduck-quacktum-leap-rollers-v2-own-policy-0881` | Politica RL + reproduccion ONNX | Red entrenada no incluida (capas 384/256) | 61 dim. / 14 acciones, 50 Hz | Simulacion (Arena), rollers | No disponible | Repositorio HF de 0,0 GB |
| `a1rb4Ck/microduck-roller-2m` | Modelo base de rollers | No disponible | No disponible | No disponible | No disponible | HF; usado como profesora |
| `quacktum-leap-rollers-v1-0883` | Entrada anterior remixada | No disponible | No disponible | Simulacion (Arena) | No disponible | HF; referencia de ritmo |
| `pollen-robotics/microduck_rl` | Repositorio de entrenamiento | No aplica | No aplica | No aplica | No disponible | Repositorio de codigo (rama `denrakeiw-070`) |

## Limitaciones y advertencias

- Simulacion unicamente: el autor advierte explicitamente de que no debe usarse en un robot real.
- El archivo no contiene la red entrenada; solo reproduce cinco trayectorias reconocidas por la pose inicial. No generaliza a poses de inicio no vistas.
- Desde cualquier otra pose inicial actua una red de marcha anterior del autor que no fue entrenada sobre rollers, por lo que el comportamiento queda fuera del dominio previsto.
- Riesgo de alucinacion: no aplica; el riesgo equivalente es el de seleccion erronea de la trayectoria o de la red de respaldo.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no aplica (no es un modelo de lenguaje).
- Restricciones de licencia: la licencia figura como no disponible; el autor relaja el uso como profesora y la edicion de las ejecuciones, pero impone una regla de denominacion por honor si solo se pulen o empalman sus ejecuciones grabadas.
- El codigo se escribio con agentes de IA y el modelo se exporto desde un checkout con cambios sin confirmar, lo que dificulta la reproducibilidad exacta del entrenamiento.
- El autor agradece a a1rb4Ck por compartir la red de rollers y a jrubiosainz, rumezhak, GinDuck y alinalabaz por sus ejecuciones publicas.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v2-own-policy-0881
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon
