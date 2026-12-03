# eotles/SEEK-L

## Resumen

SEEK-L es un checkpoint de la familia SEEK, un modelo fundacional de eventos medicos disenado para modelar secuencias de eventos en registros clinicos longitudinales simulados. Lo desarrolla el autor identificado como eotles y se distribuye bajo licencia Apache 2.0. El modelo no procesa texto libre ni imagenes: opera sobre un vocabulario de eventos de paciente definido por el tokenizer del dataset asociado, de modo que sus IDs de entrada y salida dependen de ese vocabulario concreto.

La arquitectura se basa en Qwen2, segun indica la propia model card, y la familia se organiza en cuatro tamanos denominados T, S, M y L, siendo este ultimo el checkpoint aqui publicado. El repositorio ocupa 3,9 GB y contiene los pesos en `checkpoint/`, ademas del vocabulario, la configuracion de entrenamiento y los manifiestos de release necesarios para el cargador de inferencia de SEEK.

Su relevancia es acotada pero especifica: sirve para investigacion sobre simulacion de trayectorias clinicas y evaluacion de probabilidades de eventos bajo un simulador. El propio autor advierte que la precision clinica en el mundo real y los efectos causales de tratamientos requieren estudios separados y que las salidas del modelo no establecen validez clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2 (familia SEEK) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (opera sobre vocabulario de eventos, no texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bajo `checkpoint/`) |

## Arquitectura y entrenamiento

El checkpoint emplea la arquitectura SEEK basada en Qwen2, un transformer decoder-only adaptado a un vocabulario de eventos de paciente en lugar de tokens de texto. La model card indica que los IDs de entrada y salida quedan definidos por el vocabulario de eventos y el tokenizer ajustado del dataset correspondiente, por lo que el modelo solo es utilizable junto con ese tokenizer y el ejemplo de paciente incluido en el release.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El material se limita a senalar que el modelo se entrena sobre registros longitudinales simulados y que la identidad exacta del checkpoint, el tamano y la procedencia del entrenamiento deben consultarse en el manifiesto de release y la configuracion de ejecucion incluidos en el bundle.

## Capacidades

- Modelado de secuencias de eventos clinicos en registros longitudinales simulados.
- Muestreo de continuaciones plausibles de una trayectoria de paciente.
- Evaluacion de probabilidades de eventos bajo el simulador.
- Integracion con el vocabulario y tokenizer del dataset SEEK correspondiente.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues.

## Casos de uso

- Simulacion de cohortes sinteticas: generar trayectorias de pacientes simulados para aumentar o sustituir datasets en estudios metodologicos, usando el muestreo de continuaciones del modelo sobre el vocabulario de eventos.
- Evaluacion de modelos de riesgo: calcular probabilidades de eventos bajo el simulador para comparar y calibrar modelos predictivos antes de validarlos con datos reales.
- Pruebas de pipelines de datos clinicos: validar el preprocesamiento, la tokenizacion de eventos y el almacenamiento de registros longitudinales con datos sinteticos que reproducen la estructura esperada.
- Investigacion en modelado de eventos: estudiar tecnicas de modelado secuencial (transformers frente a aproximaciones clasicas) sobre registros longitudinales controlados y reproducibles.
- Docencia y formacion: construir ejercicios y demos sobre analisis de trayectorias clinicas sin exponer datos de pacientes reales.
- Benchmarking interno de infraestructura: usar el checkpoint de 3,9 GB para medir latencia y throughput de despliegue en el cargador de inferencia de SEEK antes de escalar a otros tamanos de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina del proyecto SEEK para la evaluacion especifica del release sobre pacientes sinteticos reservados, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,9 GB, lo que da una cota inferior orientativa para cargar los pesos en precision completa, pero se desconoce el numero de parametros y el coste de activaciones.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es plausible que quepa en GPUs de consumo con suficiente VRAM, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: el modelo requiere el cargador de inferencia propio de SEEK junto con su vocabulario y tokenizer; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos fundacionales de eventos medicos sobre registros longitudinales) ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- El modelo se entrena y evalua sobre registros simulados; no se ha validado su utilidad sobre datos clinicos reales.
- Las salidas no establecen validez clinica y no deben usarse para decisiones de atencion al paciente.
- La estimacion de efectos causales de tratamientos requiere estudios separados.
- El modelo depende de un vocabulario y tokenizer concretos; usarlo con otro dataset o esquema de eventos produce resultados invalidos.
- No se documentan sesgos conocidos, pero al derivarse de datos sinteticos puede heredar los sesgos del simulador que los genero.
- Riesgo de alucinacion no caracterizado: no hay evaluacion publicada en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero obliga a conservar la licencia y los avisos aplicables en redistribuciones y a citar el release y checkpoint exactos.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no opera sobre texto natural.

## Enlaces

- Hugging Face: https://huggingface.co/eotles/SEEK-L
- Pagina del proyecto SEEK: mencionada en la model card, sin URL concreta en la informacion disponible.
- Manifiesto de release y configuracion de ejecucion: incluidos en el propio repositorio del modelo.
