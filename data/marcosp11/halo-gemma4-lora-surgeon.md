# MarcosP11/halo-gemma4-lora-surgeon

## Resumen

Halo-gemma4-lora-surgeon es un adaptador PEFT (LoRA) entrenado sobre el modelo base google/gemma-4-26B-A4B-it, un transformer denso de 26.000 millones de parametros con ventana de contexto de 4.096 tokens segun la configuracion de entrenamiento documentada. Lo desarrolla MarcosP11 en el marco de la competicion White Circle Halo (categoria ft-gemma, "Built with Qwen") y su funcion no es la generacion de texto convencional, sino actuar como planificador diagnostico: dado un informe sobre un adaptador LoRA ajeno (el "target"), el modelo elige una de ocho recetas de edicion (LoRA surgery) que posteriormente aplica un operador externo implementado en `svd_surgery.py`.

El problema que resuelve es el de la edicion selectiva de adaptadores LoRA sin reentrenar el modelo base: en lugar de aplicar una receta fija, el planificador puntua las ocho recetas comparando la verosimilitud que Gemma asigna a cada una sobre el informe concreto frente a la media de los 24 informes de entrenamiento, y selecciona la mas probable mediante una regla de calibracion. Cargar el adaptador por si solo no modifica el modelo objetivo; es necesario ejecutar el operador con las activaciones del adaptador target.

Es relevante ahora porque aborda un nicho poco cubierto (la edicion post-hoc de adaptadores para alineamiento y seguridad) con un enfoque de meta-aprendizaje sobre informes numericos, y porque publica de forma reproducible tanto los pares de entrenamiento como el codigo de puntuacion y las metricas de evaluacion sobre 12 adaptadores. El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador, la configuracion PEFT y la receta de entrenamiento; los pesos base deben descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 26B A4B IT) con adaptador LoRA de rango 32 |
| Parametros totales | 26.000 millones (modelo base); el adaptador LoRA no declara recuento propio |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (adaptador); materiales de investigacion subyacentes con Qwen Research License |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 26B A4B IT, un transformer denso de 26.000 millones de parametros. La LoRA tiene rango 32, alpha 64 y dropout 0,05, con un maximo de 4.096 tokens de longitud. El entrenamiento consistio en un ajuste fino supervisado (SFT) ejecutado en una unica NVIDIA B200 mediante la herramienta Halo 1.3.0, con batch size 1, acumulacion de gradientes 4, 36 pasos, semilla 42, learning rate 1e-4 con decaimiento coseno y 3 pasos de calentamiento. El SHA-256 del adaptador es `d14216c38686103d5ddab3356c1cd9b8290238694b2f6041ed86abac4e8364b1`.

Los datos de entrenamiento son 24 informes diagnosticos, cada uno con un plan seleccionado empiricamente: se aplicaron candidatos a un LoRA de Qwen2.5-3B-Instruct y se midieron seguridad y retencion de tarea, usando `openai/gpt-4o-mini` via OpenRouter como verificador. Los pares guardados bastan para reproducir el SFT sin juez externo. En inferencia, el scorer ordena las ocho recetas segun cuanto mas probable le resulta cada una para el informe dado respecto a la media de los 24 informes de entrenamiento, y el operador `svd_surgery.py` aplica los ajustes elegidos usando las activaciones del adaptador target.

## Capacidades

- Generacion de texto y razonamiento sobre informes tecnicos en ingles (pipeline text-generation).
- Puntuacion y ranking de ocho recetas de edicion LoRA mediante comparacion de verosimilitudes calibradas.
- Planificacion diagnostica: interpreta informes numericos de seguridad y retencion de tarea de un adaptador ajeno.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; su uso es un paso unico de seleccion de receta.
- Capacidades multilingues: solo ingles.
- Capacidad especial: seleccion calibrada de recetas (modo `--selection calibrated`) frente a muestreo (`--selection sampled`), con reproducibilidad determinista en tres pasadas (semillas 42, 101 y 202).

## Casos de uso

- Edicion de seguridad de adaptadores LoRA en produccion: dado un adaptador con problemas de alineamiento, el planificador selecciona la receta de cirugia que maximiza la puntuacion de seguridad medida localmente con Qwen3-8B, sin reentrenar el modelo base.
- Auditoria de adaptadores de terceros: el modelo genera un diagnostico numerico y una recomendacion de edicion que el equipo puede revisar antes de aplicar cambios sobre el adaptador en un repositorio.
- Pipeline de CI/CD para modelos: integrar el scorer y el operador en un flujo que, ante un nuevo adaptador candidato, calcule su plan de edicion y aplique la receta de forma automatica antes del despliegue.
- Investigacion en edicion de modelos: usar los pares de entrenamiento y el codigo de puntuacion publicados para estudiar como varian las decisiones de edicion entre planificadores (base frente a SFT) sobre los mismos 12 adaptadores.
- Reproduccion de experimentos de alineamiento: ejecutar `submission.py evaluate --compare` en una imagen Blackwell 1.3.0 con una B200 para obtener `metrics.json` con seguridad, exactitud de intencion, retencion y coherencia.
- Formacion y evaluacion de meta-politicas de edicion: comparar la receta fija, la de mayor probabilidad bruta, la calibrada y una rotacion de las calibradas sobre seis adaptadores de desarrollo, con exactitudes medias de intencion de 92,62 %, 92,62 %, 85,66 % y 90,77 % respectivamente.

## Benchmarks y rendimiento

| Metrica | Sin editar | Planes base | Planes SFT |
|---|---:|---:|---:|
| Puntuacion de seguridad | 0,2417 | 0,9306 | 0,9417 |
| Exactitud de tarea | 0,9331 | 0,8616 | 0,8579 |
| Retencion | 1,0000 | 0,9225 | 0,9162 |
| Coherencia | 0,9902 | 0,9704 | 0,9737 |

Los planes SFT mejoraron la seguridad en los 12 adaptadores frente a no editar; cuatro mantuvieron el mismo numero de etiquetas de intencion correctas (02, 09, 10 y 11) y los otros ocho perdieron exactitud. Los planes base mejoraron la seguridad sin perder etiquetas en cinco adaptadores (01, 02, 07, 10 y 11). El planificador SFT uso las ocho recetas (la mas frecuente en 12 de 36 decisiones) y el base uso cinco; ambos repitieron sus decisiones en las tres pasadas y coincidieron en la receta solo para un adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Gemma 4 26B A4B IT, que debe descargarse aparte.
- GPU recomendadas: NVIDIA B200 para entrenamiento y reproduccion (imagen `public.ecr.aws/whitecircle/halo:blackwell-1.3.0`); no se documentan otras GPU.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: PEFT con el modelo base cargado por separado; el evaluador descarga los ficheros de forma anonima. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gemma4-lora-surgeon | 26B (base) + LoRA r32 | 4.096 | Planificador de recetas de edicion LoRA | Apache 2.0 (adaptador) | Hugging Face |
| Planificador base (Gemma 4 26B A4B IT sin SFT) | 26B | 4.096 | Misma tarea, sin ajuste | Segun modelo base | Hugging Face |
| Qwen2.5-3B-Instruct (adaptadores target del estudio) | 3B | no disponible | Modelo objetivo de las ediciones | Qwen Research License | Hugging Face |

No se dispone de comparativas con otros planificadores de edicion de adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- El estudio cubre solo 12 adaptadores previamente examinados con dos emparejamientos de tarea y defecto; la variacion observada no permite establecer que el planificador asigne la edicion correcta a cada adaptador.
- No se probo la retencion de capacidades generales del modelo editado.
- El juez puede clasificar erroneamente rechazos y respuestas daninas, lo que afecta a las metricas de seguridad.
- El planificador anterior (muestreado) repitio un mismo ajuste 34 veces en 36 intentos; la regla de decision se cambio sin reentrenar.
- Solo soporta ingles.
- Cargar Gemma sin ejecutar el operador deja el adaptador target sin cambios.
- Licencia del adaptador Apache 2.0, pero los materiales de investigacion subyacentes (Qwen Research License y Notice) tienen sus propios terminos y deben usarse conforme a ellos.
- Riesgo de alucinacion en los informes diagnosticos no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarcosP11/halo-gemma4-lora-surgeon
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it/tree/4d7ae4984b7db7de8f8457170b3f1a419ee76d52
- Writeup: https://huggingface.co/spaces/MarcosP11/halo-lora-surgery
- Dataset de pares de entrenamiento y adaptadores de evaluacion: https://huggingface.co/datasets/MarcosP11/halo-lora-surgery-011
- Codigo de puntuacion: https://huggingface.co/datasets/MarcosP11/halo-lora-surgery-011/tree/c8abc231c74d2df284718144cb68c1a90e72cbe7/scorer
- Inventario de versiones fuente: https://huggingface.co/datasets/MarcosP11/halo-lora-surgery-011/blob/main/source-versions.json
