# huiwon/fred_robocasa_kitchen_blockcausal_cur1_b64_100k

## Resumen

FRED (world-action-model) es un modelo de difusion de video y acciones entrenado sobre el entorno de simulacion RoboCasa, concretamente en la tarea de cocina `robocasa_mg_gr00t_300`. Lo desarrolla el usuario de Hugging Face huiwon y se publica bajo la etiqueta `robotics`, combinando un backbone de difusion de video Wan2.2-TI2V-5B (DiT de 5B parametros) con un DiT adicional para acciones.

El modelo sigue un esquema de atencion causal por bloques sobre el video y utiliza el fotograma actual como unica condicion. Se entreno con batch global de 64 durante 100.000 pasos sobre 4 GPU H200 (16 clips por rango, sin acumulacion de gradientes), lo que explica el tamano del repositorio (32,5 GB). Su relevancia radica en que ejemplifica la tendencia de world-action models para robotica: modelos generativos de video condicionados por acciones que sirven como politica o simulador aprendido en tareas de manipulacion.

La publicacion es de caracter experimental: cero descargas y cero likes en el momento de la consulta, con codigo de entrenamiento en un repositorio privado, lo que limita su reproducibilidad externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de difusion de video (Wan2.2-TI2V-5B) + DiT de acciones, atencion causal por bloques |
| Parametros totales | 5B en el backbone de video; parametros del DiT de acciones no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionado por el fotograma actual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina dos componentes: un DiT de difusion de video basado en Wan2.2-TI2V-5B y un DiT de acciones. La atencion del modulo de video es causal por bloques (`block causal video attention`) y la unica condicion de entrada es el fotograma actual. El entrenamiento se realizo en el dataset/entorno RoboCasa (`robocasa_mg_gr00t_300`) con batch global de 64 durante 100.000 pasos en 4 x H200, con 16 clips por rango y sin acumulacion de gradientes. Durante el entrenamiento se registraron metricas de uso del prototipo, entropia del estudiante y del profesor, y divergencia KL, lo que sugiere un esquema de destilacion o regularizacion tipo profesor-estudiante, aunque el detalle exacto no se especifica en la model card.

El checkpoint publicado (`checkpoint-100000/`) se incluye tal como lo escribio el entrenador, sin `optimizer.pt`, junto con `experiment_cfg/` (configuracion resuelta, estadisticas del dataset y configuracion del modelo) y `processor/`. El codigo de entrenamiento reside en un repositorio privado (`huiwon-jang/FRED`, rama `huiwon/robodojo`, commit `cd938dd`), derivado de `suhyeok-jang/FRED`.

## Capacidades

- Generacion de video condicionada por acciones en entornos de simulacion robotica (world-action model).
- Prediccion de transiciones visuales en tareas de manipulacion de cocina dentro de RoboCasa.
- Generacion de acciones roboticas acopladas a la generacion de video (DiT de acciones).
- Condicionamiento por fotograma actual (single-frame conditioning) con atencion causal por bloques.
- Capacidades linguisticas: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento o vision general: no disponible; el modelo es especifico de robotica.

## Casos de uso

- Simulacion aprendida de tareas de cocina en RoboCasa: el modelo genera rollouts visuales condicionados por acciones, util para evaluar politicas antes de desplegarlas en el simulador fisico.
- Investigacion en world-action models: sirve como referencia reproducible (checkpoint y configuracion incluidos) para estudiar atencion causal por bloques en difusion de video aplicada a robotica.
- Generacion de datos sinteticos de entrenamiento: los rollouts generados pueden usarse para aumentar datasets de manipulacion en tareas de cocina.
- Evaluacion de politicas de manipulacion: comparando las transiciones generadas por el modelo con las del simulador real para medir fidelidad del world model.
- Estudio de destilacion profesor-estudiante: las metricas registradas (entropia de estudiante y profesor, KL) permiten analizar el comportamiento del entrenamiento en tareas de robotica.
- Benchmark interno de atencion causal por bloques: el checkpoint permite comparar variantes de atencion (causal por bloques frente a atencion completa) en el mismo entorno y receta de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el backbone de video tiene 5B parametros, lo que en precision completa (fp16/bf16) supone del orden de 10 GB solo para pesos, mas el DiT de acciones y las activaciones de difusion de video.
- GPU recomendadas: el entrenamiento se realizo en 4 x H200; para inferencia se recomienda al menos una H200/H100 o A100 de 80 GB por el coste de las activaciones de video.
- Cabe en GPU consumer: no disponible; con 5B parametros y difusion de video, previsiblemente no cabe en GPU consumer de 24 GB sin cuantizacion, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: no disponible; el repositorio contiene safetensors y `processor/`, sin integracion documentada con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no aplicables directamente a este modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. El modelo pertenece a la categoria de world-action models de robotica basados en difusion de video, pero no se han encontrado en la informacion disponible alternativas concretas con las que comparar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Entrenado exclusivamente en el entorno RoboCasa (`robocasa_mg_gr00t_300`); no hay indicios de generalizacion fuera de ese dominio.
- Codigo de entrenamiento en repositorio privado, lo que dificulta la reproduccion independiente.
- Licencia "other": no se detallan los terminos; es necesario consultar el fichero de licencia del repositorio antes de cualquier uso comercial.
- No se publican benchmarks ni metricas de evaluacion, por lo que no se puede verificar la calidad del world model.
- El checkpoint se publica sin `optimizer.pt`, lo que impide reanudar el entrenamiento desde el estado exacto del entrenador.
- No dispone de capacidades linguisticas, tool calling ni soporte de agentes; no debe evaluarse como un LLM.
- Riesgo de alucinacion visual: al ser un modelo generativo de video, los rollouts pueden divergir de la dinamica real del simulador; no hay datos publicados sobre fidelidad.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/fred_robocasa_kitchen_blockcausal_cur1_b64_100k
- Repositorio de codigo (privado, referenciado en la model card): huiwon-jang/FRED, rama `huiwon/robodojo`, commit `cd938dd`
- Repositorio base referenciado: suhyeok-jang/FRED
