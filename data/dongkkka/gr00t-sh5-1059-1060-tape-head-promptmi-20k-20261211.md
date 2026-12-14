# Dongkkka/GR00T-SH5-1059-1060-Tape-Head-PromptMI-20k-20261211

## Resumen

El modelo identificado como Dongkkka/GR00T-SH5-1059-1060-Tape-Head-PromptMI-20k-20261211 es un ajuste fino (fine-tune) del modelo base nvidia/GR00T-N1.7-3B, un modelo fundacional de robotica desarrollado por NVIDIA. Lo publica el usuario Dongkkka en Hugging Face y esta orientado a la generacion de acciones motoras (action expert) para un robot concreto, probablemente un manipulador tipo SH5 con cabeza y camara de cinta (tape head-camera). El modelo resuelve el problema de adaptar un modelo fundacional de robotica general a una tarea especifica de control de articulaciones, en este caso con 54 objetivos de articulacion absolutos y un horizonte de prediccion de 40 fotogramas.

La relevancia de este modelo es limitada y muy especializada: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin idiomas especificados. Su interes radica en que demuestra el flujo de trabajo de ajuste fino sobre GR00T-N1.7-3B con cabezas auxiliares (TTG, reconocimiento de instrucciones) y caracteristicas tactiles, lo que puede servir de referencia a investigadores que trabajen con el ecosistema Isaac-GR00T.

El modelo tiene un tamano de repositorio de 20,2 GB, coherente con pesos en formato safetensors de un modelo de aproximadamente 3.000 millones de parametros (heredados del base). No se dispone de informacion sobre arquitectura detallada, contexto, cuantizaciones ni licencia mas alla de lo que indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de nvidia/GR00T-N1.7-3B; action expert con VLM congelado MaskKL) |
| Parametros totales | aproximadamente 3B (heredados del modelo base; no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del action expert de GR00T-N1.7-3B. Segun la model card, se congela el VLM (denominado MaskKL) y se entrena la cabeza de acciones junto con caracteristicas tactiles bilaterales basadas en MLP de dedos. La salida son 54 objetivos de articulacion absolutos con un horizonte de 40 fotogramas, e incorpora una cabeza auxiliar TTG (probablemente "time-to-goal" o similar). Ademas, una red de reconocimiento de endpoint de accion predice un latente de instruccion de solo texto congelado, con un peso de perdida auxiliar de 0,01.

El entrenamiento se realizo con batch de 128 durante 20.000 actualizaciones y una tasa de aprendizaje de 2e-5. El mejor checkpoint corresponde al paso 10.000 y el ultimo al paso 20.000; el archivo checkpoint_index.json identifica el de menor perdida compuesta en validacion retenida. Cada checkpoint incluye su procesador y las estadisticas del split de entrenamiento. Se indica que debe usarse la implementacion de prompt-target de Isaac-GR00T-robotis correspondiente. No se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones motoras: produce 54 objetivos de articulacion absolutos con horizonte de 40 fotogramas, adecuado para control de manipuladores.
- Integracion de percepcion visual y tactil: combina el VLM congelado con caracteristicas tactiles de dedos (MLP bilateral).
- Reconocimiento de instrucciones: red de endpoint que predice un latente de instruccion de solo texto.
- Cabeza auxiliar TTG para estimacion de tiempo hasta el objetivo.
- No se documentan capacidades de generacion de texto, codigo, matematicas ni vision generalista mas alla del uso como modelo de robotica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: modo thinking, vision o audio no documentados.

## Casos de uso

- Control de manipulador en laboratorio: el modelo genera 54 objetivos de articulacion con horizonte de 40 fotogramas, lo que permite planificar trayectorias cortas en un robot SH5 con cabeza y camara de cinta.
- Investigacion en aprendizaje por imitacion: sirve como checkpoint de referencia para reproducir el ajuste fino de GR00T-N1.7-3B con cabezas auxiliares y caracteristicas tactiles.
- Tareas de ensamblaje con retroalimentacion tactil: las caracteristicas tactiles de dedos permiten ajustar la fuerza de agarre en tareas de insercion o manipulacion fina.
- Evaluacion de politicas de robotica: el checkpoint_index.json y las estadisticas de split facilitan comparar perdidas en validacion retenida entre pasos 10.000 y 20.000.
- Integracion en pipelines Isaac-GR00T: se puede desplegar con la implementacion prompt-target de Isaac-GR00T-robotis para experimentos de control en simulacion o en hardware.
- Estudio de reconocimiento de instrucciones: la red de endpoint con latente de texto congelado permite analizar como el modelo interpreta ordenes en lenguaje natural antes de ejecutar acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 20,2 GB en safetensors, lo que sugiere que la inferencia en precision completa requiere al menos esa cantidad de memoria, aunque no se confirma.
- GPU recomendadas: no disponible; por el tamano del base (aproximadamente 3B), cabria esperar GPUs de 24 GB o superiores (RTX 4090, A100, H100), pero no esta confirmado.
- Cabe en consumer GPU: no confirmado; probablemente en RTX 4090 o superiores si se aplica cuantizacion, pero no hay datos.
- Opciones de despliegue: no disponible; se menciona la implementacion Isaac-GR00T-robotis, pero no se detallan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dongkkka/GR00T-SH5-1059-1060-Tape-Head-PromptMI-20k-20261211 | aproximadamente 3B (base) | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | aproximadamente 3B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros fine-tunes de GR00T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de licencia para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un fine-tune sobre un modelo fundacional de robotica, puede heredar sesgos del base y del dataset de entrenamiento especifico.
- Riesgo de alucinacion: no aplica en el sentido de texto generativo, pero las predicciones de acciones pueden ser incorrectas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no se especifican idiomas ni longitud de contexto; la instruccion se procesa como latente de solo texto, lo que limita la generalizacion a ordenes no vistas.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Caveat para produccion: es un checkpoint de investigacion con cero descargas, sin validacion externa; requiere la implementacion Isaac-GR00T-robotis y no se garantiza su reproducibilidad.
- Dependencia del modelo base: cualquier restriccion de nvidia/GR00T-N1.7-3B se aplica a este fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/GR00T-SH5-1059-1060-Tape-Head-PromptMI-20k-20261211
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
