# iMaxxgx/openarm-rldx1-robot-test

## Resumen

`iMaxxgx/openarm-rldx1-robot-test` es un modelo de política robótica (visión-lenguaje-acción) derivado de `RLWRLD/RLDX-1.1-PT`, desarrollado por el usuario iMaxxgx sobre el modelo base de RLWRLD, Inc. El modelo ha sido ajustado (fine-tuning) durante 4.000 pasos sobre demostraciones reales de manipulación de viales con el robot OpenArm, exportado a OpenVINO y comprimido a INT8. El repositorio ocupa 12,2 GB e incluye un paquete `rldx-studio.tar` con el entorno de ejecución y el plugin del robot.

Su propósito es servir como banco de pruebas ("test Studio") para ejecutar el modelo en el PC del robot OpenArm sin afectar a otras instalaciones existentes en la máquina. Es relevante porque permite validar de forma aislada el pipeline completo (descarga, entorno, inferencia y ejecución sobre el robot) antes de comprometerse con un despliegue en producción.

El autor advierte explícitamente de que el modelo nunca ha movido un robot real y que se desconoce su velocidad en el PC de destino; está destinado únicamente a pruebas y su licencia prohíbe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de política robótica visión-lenguaje-acción; arquitectura interna no detallada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (comprimido tras exportación a OpenVINO) |
| Idiomas soportados | no disponible |
| Licencia | RLWRLD Model License v2.0 (uso no comercial); el código de Studio, runtime y plugin del robot en `rldx-studio.tar` es Apache 2.0 |
| Formato de pesos | OpenVINO (INT8); el repositorio incluye además `rldx-studio.tar` con el entorno de ejecución |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base `RLWRLD/RLDX-1.1-PT` (tipo de transformer, número de parámetros, datos de preentrenamiento o uso de RLHF/DPO). La información disponible indica únicamente que se trata de un modelo de política robótica con pipeline `robotics`, orientado a controlar el robot OpenArm en una tarea de manipulación de viales.

El proceso de adaptación documentado consiste en: (1) fine-tuning durante 4.000 pasos sobre demostraciones reales de viales con OpenArm, (2) exportación a OpenVINO y (3) compresión a INT8. El modelo resultante se distribuye junto con un Studio independiente (carpeta, entorno y almacenamiento propios) para el PC del robot, de modo que no interfiere con otros Studios y modelos ya instalados. Una predicción cubre 1,3 s de movimiento; el script `setup.sh` mide el tiempo de la predicción más lenta y establece umbrales de referencia: por debajo de 0,6 s es correcto, entre 0,6 y 1,1 s se recomienda fijar el umbral de petición en 0,9, y por encima de 1,1 s los brazos hacen pausas entre movimientos.

## Capacidades

- Generación de acciones de control robótico para el robot OpenArm en tareas de manipulación de viales y racks.
- Procesamiento de tres cámaras simultáneas (el procedimiento de arranque exige verificar que las tres imágenes están en directo).
- Control de pinzas (grippers) con apertura hasta 65 grados.
- Ejecución en modo asíncrono; el modo RTC no está soportado (aparece deshabilitado en la interfaz).
- Recepción de texto de tarea (task text) predefinido en la interfaz del Studio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Validación del pipeline de despliegue en el PC del robot: el Studio aislado permite descargar, instalar y ejecutar el modelo sin alterar otros Studios ni modelos existentes en la máquina, lo que facilita probar la cadena completa antes de un despliegue definitivo.
- Medición de latencia de inferencia en hardware real: `setup.sh` imprime el tiempo de la predicción más lenta, dato necesario para decidir si el modelo puede ejecutarse en tiempo real (umbral de 1,3 s de movimiento por predicción) o si hace falta ajustar el umbral de petición.
- Pruebas de manipulación de viales con racks vacíos: el procedimiento recomendado permite observar 10 segundos de movimiento con los racks vacíos antes de manipular viales reales, reduciendo el riesgo de daños durante la puesta a punto.
- Depuración de integración con el bus CAN del robot: el arranque requiere levantar el CAN del robot como de costumbre y comprobar las cámaras y pinzas, lo que convierte al modelo en una herramienta para verificar la comunicación hardware-software.
- Recogida de métricas de éxito/fallo para iteración: el autor solicita el número de viales manipulados correctamente sobre el total de intentos, junto con vídeos de un caso bueno y uno malo, como base para mejorar el modelo.
- Evaluación comparativa de cuantización INT8 en robótica: al ser una versión comprimida a INT8 de un modelo base, sirve para medir el impacto de la cuantización en la precisión y la velocidad de una política robótica en hardware de PC.
- Formación y experimentación en laboratorio: al estar restringido a uso no comercial y no haber sido probado en robot real, es adecuado para entornos académicos o de investigación que quieran estudiar políticas VLA sobre OpenArm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento documentado es operativo: una predicción cubre 1,3 s de movimiento y el tiempo de la predicción más lenta se mide con `setup.sh`, con umbrales de 0,6 s (correcto), 0,6-1,1 s (ajustar umbral de petición a 0,9) y más de 1,1 s (pausas entre movimientos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,2 GB y la instalación requiere 25 GB de disco libre.
- GPU recomendadas: no disponible. El modelo está exportado a OpenVINO y comprimido a INT8, lo que sugiere ejecución en CPU/GPU Intel, pero no se especifica hardware concreto.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: Studio propio incluido en el repositorio (`rldx-studio.tar`) con runtime OpenVINO; instalación mediante `uvx --from huggingface_hub hf download` y `setup.sh`; arranque con `start.sh` y acceso web en `http://localhost:3002`.
- Latencia y throughput estimados: no disponibles; deben medirse en el PC del robot con `setup.sh` (una predicción = 1,3 s de movimiento).
- Requisitos adicionales: conexión a internet durante la instalación, bus CAN del robot operativo y tres cámaras activas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `RLWRLD/RLDX-1.1-PT` es la única referencia directa, pero no se detallan sus especificaciones ni métricas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iMaxxgx/openarm-rldx1-robot-test | no disponible | no disponible | sin benchmarks publicados | RLWRLD Model License v2.0 (no comercial) | Hugging Face, 0 descargas, 0 likes |
| RLWRLD/RLDX-1.1-PT (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de política robótica VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo nunca ha movido un robot real; su comportamiento físico no está validado.
- Se desconoce su velocidad en el PC de destino; si la predicción más lenta supera 1,1 s, los brazos harán pausas entre movimientos.
- Licencia RLWRLD Model License v2.0: prohíbe el uso comercial. Solo el código de Studio, runtime y plugin (`rldx-studio.tar`) es Apache 2.0.
- No soporta RTC (aparece deshabilitado en la interfaz); debe ejecutarse en modo asíncrono.
- Solo puede haber un Studio usando el robot a la vez; hay que detener cualquier otro antes de arrancar.
- Primer arranque con riesgo físico: el autor recomienda mantener la mano en la parada de emergencia, alejar a las personas de los brazos, empezar con racks vacíos y detener si los brazos saltan o vibran.
- No se documentan sesgos, idiomas soportados ni comportamiento de alucinación; al ser un modelo de política robótica, el riesgo relevante es de ejecución física errónea, no de generación de texto.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.
- El texto de tarea debe mantenerse tal como viene rellenado; no se documenta flexibilidad en instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iMaxxgx/openarm-rldx1-robot-test
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-PT
- Licencia: `LICENSE.md` y `NOTICE` dentro del repositorio
- Paquete de ejecución: `rldx-studio.tar` dentro del repositorio
