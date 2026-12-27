# alexhegit/microduck-dance-pirouette360

## Resumen

MicroDuck DancePirouette360 es una politica de control para robotica entrenada mediante aprendizaje por refuerzo (RL), publicada por el usuario alexhegit y empaquetada en formato ONNX para su despliegue en inferencia. El modelo resuelve la generacion de una trayectoria motora concreta: ejecutar un giro de 360 grados tipo "pirouette" sobre el robot MicroDuck, un actuador cuadrupedo/robotico de 14 grados de libertad segun se deduce de la firma de entrada y salida de la politica (observaciones de 61 dimensiones a acciones de 14 dimensiones).

El repositorio actua como espejo del archivo oficial, que se mantiene en la coleccion `alexhegit/microduck-ft-hd1910-policies`, dentro de la ruta `policies/dance/releases/pirouette360-v1/`. Su relevancia es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un artefacto de control especifico para un hardware concreto (HD1910 BAM), con un contrato de ejecucion estricto a 50 Hz y `delay=1`. Para desarrolladores e investigadores en robotica es un ejemplo de politica RL exportada a ONNX con interfaz fija, lista para integrarse en un bucle de control en tiempo real.

No se dispone de informacion sobre arquitectura de red, numero de parametros, datos de entrenamiento ni regimen de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (politica RL exportada a ONNX; red neuronal de la que no se detalla topologia) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (politica de control, no modelo de secuencia) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se especifica precision de pesos) |
| Idiomas soportados | No aplica (modelo de robotica, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, y `dance-pirouette360-v1.onnx` en el repo de coleccion) |

## Arquitectura y entrenamiento

La model card no describe la topologia de la red (capas, tipo de red, numero de neuronas) ni el numero de parametros. Tampoco detalla el entorno de simulacion, el algoritmo de RL empleado (PPO, SAC, etc.), el numero de pasos de entrenamiento ni si hubo fases de ajuste posterior. El unico dato tecnico explicito es el contrato de inferencia:

- Frecuencia de control: 50 Hz.
- Retardo (`delay`): 1.
- Escala (`scale`): 1.0.
- Filtro paso bajo: ninguno (sin low-pass).
- Comando de entrada: todo ceros (la politica ejecuta la danza sin instruccion adicional).
- Firma de tensores: entrada `obs[1,61]`, salida `actions[1,14]`.
- Hardware objetivo indicado: HD1910 BAM.

El identificador `microduck-policy` y la etiqueta `reinforcement-learning` confirman que se trata de una politica entrenada por RL, no de un modelo supervisado. Cualquier detalle adicional sobre recompensas o curriculum no esta disponible.

## Capacidades

- Generacion de acciones motoras de 14 dimensiones a partir de observaciones de 61 dimensiones, a 50 Hz.
- Ejecucion de una coreografia especifica: giro de 360 grados ("pirouette") segun la etiqueta `pirouette`.
- Operacion en bucle de control en tiempo real con `delay=1` y sin filtrado paso bajo.
- Ejecucion autonoma con comando nulo (no requiere entrada de instruccion del usuario).
- Exportacion ONNX portatil para integracion en runtimes (ONNX Runtime, etc.).
- No soporta: generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Coreografia de exhibicion en robot MicroDuck: la politica se carga en ONNX Runtime y se invoca a 50 Hz realimentando el vector de observacion de 61 componentes; al recibir comandos a cero ejecuta el giro de 360 grados, adecuado para demos de robotica en ferias y laboratorios.
- Evaluacion comparativa de politicas (Arena): el autor indica explicitamente que este espejo existe para referencia "Arena / 单链引用", es decir, para comparar esta politica frente a otras variantes dentro de la misma coleccion `microduck-ft-hd1910-policies`.
- Pruebas de integracion de bajo nivel: el contrato fijo (`obs[1,61]→actions[1,14]`, 50 Hz, `delay=1`, `scale=1.0`) permite validar el pipeline de percepcion-actuacion del HD1910 BAM sin depender del entrenamiento RL.
- Reproduccion de la version v1: al estar archivada la ruta `pirouette360-v1`, el modelo sirve como referencia estable para repetir experimentos sobre una release concreta aunque el repositorio principal se actualice.
- Enseñanza de RL para robotica: como artefacto autocontenido en ONNX con interfaz documentada, es util en practicas para ilustrar el paso de "politica entrenada" a "politica desplegada" en un controlador.
- Generacion de datos sinteticos de trayectoria: ejecutar la politica en simulador para registrar las 14 dimensiones de accion y construir datasets de movimiento de referencia (por ejemplo, para imitacion o para analisis de estabilidad).
- Validacion de tolerancia a latencia: con `delay=1` y 50 Hz se puede medir el margen temporal disponible (20 ms por ciclo) antes de que el control degrade.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no conocerse el numero de parametros ni la precision del ONNX, no puede calcularse una cota fiable. Por la firma de entrada `[1,61]` y salida `[1,14]` es plausible que el modelo sea pequeño, pero esto no se confirma en la informacion.
- GPU recomendadas: no disponible. El autor no indica GPU de entrenamiento ni de despliegue.
- Cabe en GPU de consumo: no confirmado; dado que no se indican parametros, no puede afirmarse.
- Plataforma objetivo indicada: HD1910 BAM, un hardware especifico del fabricante, con control a 50 Hz.
- Opciones de despliegue: ONNX Runtime (formato nativo), integracion en controladores propios que consuman `policy.onnx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de control.
- Latencia y throughput estimados: no disponibles. El unico dato temporal es el periodo de control de 20 ms derivado de los 50 Hz del contrato.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de robotica con la misma tarea. Se apunta como referencia cruzada la propia coleccion `alexhegit/microduck-ft-hd1910-policies`, que contiene la release canonica `pirouette360-v1` y potencialmente otras politicas, aunque no se aportan datos de ellas.

## Limitaciones y advertencias

- Especificidad de hardware: la politica esta entrenada para el HD1910 BAM; no hay garantia de transferencia a otras plataformas robotica.
- Contrato rigido: requiere exactamente 50 Hz, `delay=1`, `scale=1.0`, sin filtro paso bajo y con comando a ceros; desviarse de estas condiciones puede degradar o invalidar el comportamiento.
- Alcance funcional limitado a una tarea de danza (giro de 360 grados); no es un modelo generalista.
- Sin informacion sobre sesgos, robustez ante perturbaciones fisicas ni tasa de exito de la maniobra.
- Espejo, no fuente canonica: el propio autor indica que la version oficial reside en el repositorio de coleccion `microduck-ft-hd1910-policies`, por lo que este repositorio puede quedar desactualizado.
- Licencia Apache 2.0: permite uso comercial y modificacion con las obligaciones habituales de atribucion y conservacion de avisos; no se identifican restricciones adicionales especificas.
- Sin resultados de benchmarks publicados; no puede evaluarse el rendimiento frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad ni mantemiento continuado mas alla de la actualizacion registrada.
- No dispone de capacidades linguisticas, vision ni tool calling; las etiquetas `region:us` y `license:apache-2.0` son los unicos metadatos adicionales relevantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexhegit/microduck-dance-pirouette360
- Coleccion canonica: https://huggingface.co/alexhegit/microduck-ft-hd1910-policies
- Ruta de la release v1: https://huggingface.co/alexhegit/microduck-ft-hd1910-policies/tree/main/policies/dance/releases/pirouette360-v1
- ONNX en la coleccion: https://huggingface.co/alexhegit/microduck-ft-hd1910-policies/resolve/main/policies/dance/releases/pirouette360-v1/dance-pirouette360-v1.onnx
