# cagataydev/microduck-002-drunk-duck

## Resumen

Microduck 002 · Drunk Duck es una política de control entrenada mediante aprendizaje por refuerzo (PPO) para un robot simulado con forma de pato ("Duck the Mini") en el entorno de simulación mjlab. El modelo no es un modelo de lenguaje: es un controlador de locomoción que recibe observaciones del estado del robot y emite comandos motores a 50 Hz, con el objetivo específico de caminar de forma deliberadamente inestable ("dramáticamente tambaleante") mientras el pato intenta recuperar el equilibrio. Lo desarrolla el usuario cagataydev como parte de una colección de 100 políticas experimentales denominada microduck.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental de simulación, sin validación en hardware, sin licencia declarada y con cero descargas. Su interés técnico reside en el pipeline completo que documenta (entrenamiento PPO con 1.000 updates, exportación a ONNX, integración con un dashboard de simulación y evaluación con perturbaciones de retardo y fase de balanceo), más que en una utilidad práctica inmediata.

El modelo se distribuye en formato ONNX con dos variantes: un modelo raíz que integra internamente la generación de comandos y la estimación de deriva de rumbo, y una versión "leader" de entrada única para runtimes más simples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control para RL (PPO) con estado recurrente (entradas `h_in`/`c_in` y salidas `h_out`/`c_out` de forma `[1,1,1]`), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de `obs [1,65]` por tick a 50 Hz |
| Tipos de cuantizacion | no disponible (se especifica float32 para la inferencia) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx` en raíz y `leader/policy.onnx`) |

## Arquitectura y entrenamiento

El controlador es una política entrenada con PPO (Proximal Policy Optimization) sobre el simulador mjlab, con 1.000 updates completados. La interfaz de runtime es explícita: API 3 a 50 Hz, observación float32 de forma `[1,65]`, dos entradas de estado inicializadas a cero (`h_in` y `c_in`, forma `[1,1,1]`) y salida de acciones `[1,15]`, realimentando `h_out` y `c_out` en el tick siguiente. La presencia de estado recurrente indica una política con memoria interna, aunque la model card no detalla el tipo de celda ni el número de capas.

La innovación principal respecto a la versión anterior es que el modelo raíz gestiona internamente las señales que antes debía aportar el host: un comando hacia delante inicia un objetivo de balanceo (roll) a 1 Hz que aparece progresivamente durante medio segundo y alcanza un pico de 6,5°, y el controlador estima la deriva de rumbo a partir del giroscopio y la gravedad proyectada mientras camina. El manifiesto especifica 0,6 segundos en reposo antes de que se reanude el controlador de estar de pie. Los pesos originales no se modificaron; la versión "leader" de entrada única conserva las señales de host originales.

## Capacidades

- Locomoción bípeda simulada con balanceo inducido a 1 Hz y pico de 6,5° de roll.
- Generación interna de comandos de balanceo a partir de una señal hacia delante, sin generador externo.
- Estimación de deriva de rumbo mediante giroscopio y gravedad proyectada.
- Control recurrente con estado explícito (`h_in`/`c_out`) entre ticks a 50 Hz.
- Retorno autónomo a la postura de pie tras 0,6 segundos en reposo.
- Ejecución determinista en CPU (las evaluaciones reportadas se hicieron en HF CPU y macOS).
- No soporta tool calling, agentes, visión, audio ni procesamiento de lenguaje.

## Casos de uso

- Investigación en control de locomoción con RL: sirve como caso de estudio reproducible de una política PPO con memoria recurrente y comandos internos, útil para comparar cómo cambia el comportamiento al pasar de un generador de comandos externo a uno integrado en la política.
- Evaluación de robustez frente a perturbaciones: el conjunto de 64 ensayos con ocho voltajes de motor (6,50 a 8,19 V) y ocho semillas de retardo permite medir sensibilidad a latencia y a variaciones de potencia en un simulador CAD completo.
- Benchmarking de pipelines de simulación: los ficheros `dashboard/results.json` y `dashboard/cad.json` documentan ensayos individuales y sirven para validar que un simulador reproduce las métricas publicadas (desplazamiento mediano, deriva, inclinación máxima).
- Integración en dashboards de robótica: el modelo está pensado para cargarse desde la interfaz mediante "Moves → Hub search" y ejecutarse con el comando por defecto `[0.146, 0, 0]` durante cuatro segundos, lo que lo hace adecuado como política de demostración en herramientas de visualización de robots simulados.
- Docencia y divulgación de RL: el comportamiento deliberadamente tambaleante y los vídeos comparativos (antes y después de PPO, seis ejecuciones sincronizadas) facilitan explicar qué aporta el entrenamiento frente a un controlador calibrado a mano.
- Pruebas de infraestructura de inferencia ONNX: al ser un modelo pequeño con interfaz de tensor fija y estado recurrente, es útil para probar runtimes ONNX con gestión de estado entre ticks y verificar el cumplimiento del contrato de API 3.
- Prototipado de controladores de equilibrio: la métrica de deriva mediana reducida de 77,8 cm a 5,2 cm en el test de ocho segundos ilustra un objetivo de diseño (caminar recto pese al balanceo) que puede trasladarse a otros robots bípedos simulados.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones propias del autor en simulación, no benchmarks estándar de la literatura.

| Evaluación | Inicio calibrado | PPO 999 | Flags de inclinación o contacto |
|---|---:|---:|---:|
| Selección (HF CPU) | 9/18 | 12/18 | 0 |
| Held out (HF CPU) | 7/24 | 21/24 | 0 |
| Condiciones adicionales (macOS) | 23/54 | 33/54 | 0 |

| Prueba de comando constante de 8 s | Aprobados | Viaje mediano | Deriva mediana | Inclinación máxima |
|---|---:|---:|---:|---:|
| Modelo original | 0/64 | 113,1 cm | 77,8 cm | 8,7° |
| Modelo actualizado | 64/64 | 113,9 cm | 5,2 cm | 9,8° |

| Señal "Duck the Mini", 4 s | Desplazamiento | Inclinación pico |
|---|---:|---:|
| Valor por defecto anterior | 0,2 cm total | 1,2° |
| Valor por defecto actualizado | 56,6 cm hacia delante | 7,9° |
| Cero explícito | 0,2 cm total | 1,2° |

Aprobaciones por voltaje de motor simulado con el checkpoint seleccionado: held out, 6,65 V 3/6, 7,15 V 6/6, 7,75 V 6/6, 8,05 V 6/6; condiciones adicionales, 6,5 V 5/18, 7,4 V 11/18, 8,2 V 17/18. En el conjunto held out de 24 ensayos, el viaje mediano pasó de 100,0 a 104,9 cm y los ciclos válidos de 3/8 a 4/8. La amplitud de roll medida a 1 Hz fue de 4,4° durante los cuatro segundos comandados. Todos los resultados son de simulación; el comportamiento en hardware no está verificado.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la inferencia se especifica en float32 con tensores de forma `[1,65]` y `[1,15]`, lo que implica un consumo de memoria del orden de kilobytes.
- GPU recomendadas: ninguna en particular; las evaluaciones publicadas se ejecutaron en CPU (HF CPU y macOS).
- Cabe en cualquier GPU de consumo e incluso en CPU sin aceleración, dado el tamaño mínimo de los tensores.
- Opciones de despliegue: runtime ONNX con soporte de estado recurrente entre ticks (API 3 a 50 Hz); el dashboard de simulación del autor; la versión `leader/policy.onnx` para runtimes de entrada única.
- Latencia y throughput: no disponibles de forma explícita; el contrato exige sostener 50 Hz (20 ms por tick) y el modelo está dimensionado para cumplirlo en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / frecuencia | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-002-drunk-duck | Política RL para locomoción simulada | no disponible | obs 65, 50 Hz | 64/64 en test de 8 s; 21/24 held out | no disponible | Hugging Face, 0 descargas |
| microduck-001-goalkeeper | Política RL de la misma colección | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| microduck-003-party-duck | Política RL de la misma colección | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de las políticas hermanas en la información proporcionada, por lo que la comparación se limita a la pertenencia a la misma colección experimental.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only" y "No hardware validation"; los resultados no garantizan transferencia a un robot físico.
- Licencia no disponible: no se declara licencia, por lo que el uso comercial y la redistribución quedan sin marco legal claro.
- Estado experimental: etiquetado como "experimental", con 0 descargas y 0 likes; no hay evidencia de uso externo ni mantenimiento.
- Dependencia de estado: los clientes deben enviar `command.active` y conservar `h_out`/`c_out` entre ticks; un cliente que envíe siempre cero se quedará quieto.
- Comportamiento deliberadamente inestable: el objetivo es un balanceo de 1 Hz con pico de 6,5°, inadecuado para aplicaciones que requieran marcha estable.
- Evaluación limitada: los conjuntos de prueba son pequeños (18, 24 y 54 ensayos) y con física que puede variar ligeramente entre hosts, según el propio autor.
- Fallos documentados: en el conjunto held out se registraron 3 fallos de "alternating"; los fallos pueden solaparse dentro de un mismo ensayo.
- Idioma: la etiqueta de idioma es "en", pero el modelo no procesa texto; la etiqueta es meramente descriptiva de la documentación.
- Sin datos de parámetros ni de arquitectura interna de la red, lo que impide estimar coste de entrenamiento o reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-002-drunk-duck
- Colección completa (100 políticas): https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Política anterior (001 Goalkeeper): https://huggingface.co/cagataydev/microduck-001-goalkeeper
- Política siguiente (003 Party Duck): https://huggingface.co/cagataydev/microduck-003-party-duck
- Archivo de entrenamiento: https://huggingface.co/cagataydev/duck-rl-drunk-01
- Modelo ONNX del dashboard: https://huggingface.co/cagataydev/microduck-002-drunk-duck/resolve/main/policy.onnx
- Versión de entrada única: https://huggingface.co/cagataydev/microduck-002-drunk-duck/resolve/main/leader/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-002-drunk-duck/resolve/main/manifest.json
- Vídeo antes y después: https://huggingface.co/cagataydev/microduck-002-drunk-duck/resolve/main/policy.mp4
- Vídeo de seis ejecuciones sincronizadas: https://huggingface.co/cagataydev/microduck-002-drunk-duck/resolve/main/comparison.mp4
- Vídeo de selección frente a inicio: https://huggingface.co/cagataydev/microduck-002-drunk-duck/resolve/main/leader/replay.mp4
- Vídeo previo a PPO: https://huggingface.co/cagataydev/microduck-002-drunk-duck/resolve/main/opening.mp4
- Resultados del dashboard: https://huggingface.co/cagataydev/microduck-002-drunk-duck/resolve/main/dashboard/results.json
- Ensayos CAD individuales: https://huggingface.co/cagataydev/microduck-002-drunk-duck/resolve/main/dashboard/cad.json
- Revisión anterior del modelo: https://huggingface.co/cagataydev/microduck-002-drunk-duck/tree/9b930122a3190ae4a6faea9c07712326e8f5be88
