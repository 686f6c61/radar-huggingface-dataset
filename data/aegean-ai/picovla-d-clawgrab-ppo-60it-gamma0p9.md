# aegean-ai/picovla-d-clawgrab-ppo-60it-gamma0p9

## Resumen

PicoVLA-D-clawgrab-ppo-60it-gamma0p9 es un checkpoint de politica de vision-lenguaje-accion (VLA) publicado por el usuario aegean-ai en Hugging Face. Segun la model card, se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una politica inicial entrenada por clonacion de comportamiento (behavioral cloning), optimizando una recompensa dispersa de entrega ("sparse delivery reward"). La variante corresponde a un factor de descuento gamma de 0,9 y a 60 iteraciones de entrenamiento.

El modelo es extremadamente pequeno: los metadatos del Hub reportan 915.853 parametros totales, lo que lo situa en la categoria de modelos ligeros para control y robotica simulada. El repositorio ocupa 0,0 GB y los pesos se distribuyen en formato safetensors bajo licencia Apache 2.0. No se dispone de informacion sobre arquitectura interna, ventana de contexto, idiomas ni pipeline en los metadatos publicados.

Su relevancia es limitada fuera de su contexto experimental: no hay benchmarks publicados, no hay documentacion de capacidades generales y la model card solo incluye una tabla con una metrica llamada "history" definida como una lista de 7 valores. Esta ficha recoge todos los datos disponibles y marca explicitamente los campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA de politica; arquitectura interna no documentada) |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de una politica entrenada por clonacion de comportamiento y se ajusta posteriormente con PPO frente a una recompensa dispersa de entrega. El nombre del checkpoint sugiere un entrenamiento de 60 iteraciones con gamma igual a 0,9, aunque no se detalla el entorno, el simulador, la tarea concreta ni la composicion del dataset de demostraciones.

No se documenta la arquitectura interna (transformer, hibrida, SSM u otra), el numero de tokens de entrenamiento, ni si se emplearon tecnicas adicionales como RLHF, DPO o decodificacion especulativa. La unica metrica reportada es una entrada "history" consistente en una lista de 7 valores, sin unidades ni descripcion de que representa.

## Capacidades

- Politica de vision-lenguaje-accion orientada a tareas de manipulacion o agarre, segun se deduce del nombre "clawgrab".
- Ajuste por refuerzo (PPO) sobre una politica de clonacion de comportamiento.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision general.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte multilingue.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica: el checkpoint sirve como punto de partida o referencia para reproducir experimentos de PPO con recompensa dispersa sobre una politica de clonacion de comportamiento.
- Evaluacion de politicas VLA en simulacion: puede cargarse en un entorno de simulacion de agarre para medir la tasa de exito de la tarea de entrega.
- Comparacion de variantes de PPO: el sufijo "gamma0p9" y "60it" permite contrastar el efecto del factor de descuento y del numero de iteraciones frente a otros checkpoints de la misma familia.
- Estudio de estabilidad del entrenamiento: al ser un modelo de menos de un millon de parametros, es viable ejecutar barridos de hiperparametros en hardware modesto.
- Docencia y prototipado: su tamano reducido permite ilustrar el flujo completo de clonacion de comportamiento seguido de ajuste por refuerzo en un curso o taller.
- Integracion en pipelines de evaluacion automatizada: puede incorporarse como politica candidata en un banco de pruebas de agentes embodied en entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una metrica denominada "history" con una lista de 7 valores, sin definicion, unidades ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que el modelo tiene 915.853 parametros (aproximadamente 3,7 MB en fp32 y 1,8 MB en fp16).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: no se documentan; al estar en safetensors, seria necesario cargarlo con PyTorch o una libreria compatible con el formato, pero no se especifica el codigo de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma familia o categoria con datos verificables de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- La model card es minima: no describe la arquitectura, el entorno de entrenamiento ni el procedimiento de evaluacion.
- No hay benchmarks publicados, por lo que no es posible verificar el rendimiento de la politica.
- El modelo tiene menos de un millon de parametros, lo que limita su aplicacion a tareas muy acotadas y simuladas.
- No se documentan sesgos conocidos ni riesgos de alucinacion, aunque al ser una politica de control no genera texto libre.
- No se documenta el soporte de idiomas ni de contexto, por lo que no debe asumirse ninguna capacidad conversacional.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento impide evaluar posibles restricciones derivadas de los datos.
- El numero de descargas (36) y de likes (0) sugiere un uso muy limitado y poca validacion por parte de la comunidad.
- Para produccion, se recomienda tratar este checkpoint como material experimental y no como un componente listo para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it-gamma0p9
