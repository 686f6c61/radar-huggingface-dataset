# Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2

## Resumen

edama-petit-0.1-31b-a3b-DFlash2 es un modelo borrador (drafter) para decodificacion especulativa, desarrollado por el usuario Bizuayeu como contribucion independiente y no oficial sobre el modelo base third-intelligence/edama-petit-0.1-31b-a3b, un modelo de razonamiento japones e ingles de Third Intelligence. Su funcion no es generar respuestas por si mismo, sino proponer hasta 7 tokens por paso que el modelo objetivo verifica despues, de modo que la salida final contiene exactamente los mismos tokens que sin borrador y solo cambia la velocidad de inferencia.

El modelo emplea la arquitectura DFlash2DraftModel, con 5 capas, 32 cabezas de atencion, tamano oculto de 2.688 y ventana deslizante de 2.048. Lee los estados ocultos de las capas 20, 27, 34, 43 y 49 del modelo objetivo y opera en bloques de 8 posiciones (7 borradores). Los pesos completos en BF16 ocupan 494 millones de parametros (989 MB), sin incluir el embedding ni la cabeza de salida, que son propiedad del modelo base.

Su relevancia actual es practica: en un NVIDIA GB10 con 128 GB y el objetivo en cuantizacion NVFP4, el borrador acelera la generacion de 58,9 a 83,5 tok/s de media (1,42x) en 60 prompts de prueba, con ganancias que van de 1,67x en matematicas a 1,19x en chat abierto. Es un caso claro de optimizacion de latencia sin alterar la distribucion de salida, aunque su soporte de motor aun es experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (borrador para decodificacion especulativa); 5 capas, 32 cabezas, hidden size 2.688, sliding window 2.048 |
| Parametros totales | 494.438.144 (494 M en BF16, 989 MB); excluye embedding y cabeza de salida del modelo base |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | ventana deslizante de 2.048 en el borrador; el contexto efectivo depende del modelo objetivo |
| Tipos de cuantizacion | BF16 (pesos publicados); el objetivo medido usa NVFP4 |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El borrador sigue la forma del DFlash2 drafter de leventct para Nemotron Cascade 3, pero los pesos se entrenaron desde cero. Consta de 5 capas transformer con 32 cabezas, dimension oculta de 2.688 y atencion con ventana deslizante de 2.048. En cada paso propone un bloque de 8 posiciones, de las cuales 7 son borradores que el modelo objetivo valida. Para condicionar la propuesta, consume los estados ocultos de las capas 20, 27, 34, 43 y 49 de edama-petit-0.1-31b-a3b, lo que lo ata especificamente a ese objetivo y a su configuracion de pesos.

El entrenamiento se hizo con NVIDIA Model Optimizer en seis ejecuciones consecutivas: cinco en un GB10 y la ultima en cuatro GB10. La ultima ejecucion realizo 5.668 pasos con 32 respuestas por paso y dos pasadas sobre el texto. Los datos son 90.721 respuestas generadas por el propio edama-petit en NVFP4 con decodificacion greedy, que suman 94 millones de tokens: 47.748 de chat, 12.087 en japones, 10.845 de codigo, 10.397 de ciencia y 9.644 de matematicas, con un 68 % en modo thinking activado. Los prompts proceden de Nemotron-Post-Training-Dataset-v2 (solo filas con licencia CC BY 4.0), y las respuestas finales del dataset no se utilizaron. El conjunto de respuestas esta publicado como dataset independiente, con 265 respuestas reservadas para evaluacion.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa: hasta 7 tokens por bloque de 8 posiciones.
- Verificacion garantizada por el modelo objetivo: la salida final tiene los mismos tokens que sin borrador, por lo que no altera la calidad ni la seguridad de las respuestas.
- Aceleracion de inferencia en tareas de matematicas, japones, codigo, ciencia y chat abierto, con ganancias medidas entre 1,19x y 1,67x.
- Soporte de modo thinking activado y desactivado en el objetivo (68 % de los datos de entrenamiento con thinking).
- Compatibilidad con dos idiomas: japones e ingles.
- No incorpora tool calling, function calling, capacidades de agente, vision ni audio por si mismo; esas capacidades dependen exclusivamente del modelo objetivo.
- Aprendizaje de copia de prompts: el borrador se combina con la funcion "prompt copies" de TensorFold, que reutiliza texto ya presente en el contexto.

## Casos de uso

- Servicio de chat en japones e ingles con baja latencia: el borrador eleva el throughput de 58,8 a 89,1 tok/s en japones y de 59,0 a 70,0 tok/s en chat, manteniendo identicas las respuestas, lo que permite atender mas peticiones por GPU sin cambiar el modelo de calidad.
- Razonamiento matematico interactivo: en prompts de matematicas la aceleracion llega a 1,67x (59,0 a 98,5 tok/s), adecuado para asistentes de resolucion de problemas donde el usuario espera la respuesta en pantalla.
- Generacion de codigo en pipelines de desarrollo: con 1,46x en codigo (58,7 a 85,9 tok/s), reduce el tiempo de espera en autocompletado y generacion de parches dentro de herramientas de IDE o revision.
- Explicaciones cientificas y tecnicas: 1,31x en ciencia (58,9 a 77,3 tok/s) para resumenes y respuestas divulgativas en ingles o japones.
- Evaluacion offline de tecnicas de decodificacion especulativa: el dataset de entrenamiento publicado (90.721 respuestas, 94 M tokens) y las 265 respuestas reservadas permiten reproducir y comparar borradores alternativos.
- Despliegue en hardware de gama alta con un solo stream: el escenario medido es un GB10 con 128 GB y el objetivo en NVFP4, util para prototipos de servidores de inferencia que buscan reducir latencia percibida sin reentrenar el modelo principal.
- Integracion futura en TensorFold: cuando se publique la rama con soporte DFlash2 (issue #11130), el borrador puede activarse en servidores existentes de edama-petit sin cambios en la logica de aplicacion.

## Benchmarks y rendimiento

Rendimiento medido en un NVIDIA GB10 (128 GB), objetivo edama-petit-0.1-31b-a3b-nvfp4, un solo stream, greedy, hasta 512 tokens nuevos, 60 prompts no usados en entrenamiento, thinking activado y desactivado, dos arranques de servidor por brazo y ambos ordenes de brazos. Todas las respuestas tienen los mismos tokens en todos los brazos.

| tok/s (thinking on y off juntos) | sin borradores | prompt copies | este borrador + prompt copies | frente a sin borradores |
|---|---|---|---|---|
| matematicas | 59,0 | 61,6 | 98,5 | 1,67x |
| japones | 58,8 | 60,7 | 89,1 | 1,52x |
| codigo | 58,7 | 59,3 | 85,9 | 1,46x |
| ciencia | 58,9 | 60,1 | 77,3 | 1,31x |
| chat | 59,0 | 60,3 | 70,0 | 1,19x |
| total | 58,9 | 60,4 | 83,5 | 1,42x |

Precision de los borradores: estimacion offline sobre 384 respuestas fuera de entrenamiento, un bloque aterriza 3,72 tokens de media (2,87 en chat); la version anterior aterrizaba 3,52 (2,66 en chat). En las ejecuciones servidas, una ronda aporto 2,78 tokens (2,00 en chat), porque el servidor reduce los borradores cuando aterrizan poco.

Otros datos medidos: con 4 u 8 streams simultaneos no hay ganancia (0,98x y 0,99x). La respuesta de chat mas lenta del test fue un 5 % mas lenta que sin borradores, y una respuesta de pocos tokens tarda hasta unos 60 ms mas.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el borrador no altera las respuestas del modelo objetivo.

## Requisitos de hardware

- VRAM estimada para el borrador: 989 MB en BF16 (494 M de parametros), mas la memoria del modelo objetivo.
- Hardware medido: un NVIDIA GB10 con 128 GB ejecutando el objetivo en NVFP4.
- GPU recomendadas: GB10 (medido); tarjetas NVIDIA en Windows se esperan compatibles cuando TensorFold incluya el cambio, pero no se han probado.
- Cabe en GPU de consumo: no disponible; no hay mediciones en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: TensorFold en una rama de desarrollo (el pull request esta en preparacion, issue #11130). No hay version publicada de vLLM, llama.cpp, Ollama ni TGI que soporte este borrador.
- Latencia y throughput: 83,5 tok/s de media con el borrador frente a 58,9 sin borradores en un GB10; con 4 u 8 streams la ganancia desaparece (0,98x y 0,99x).
- Plataformas: Linux en GB10 (medido); Windows con NVIDIA (previsto, sin probar); Mac no soportado (TensorFold no tiene ruta Metal para DFlash2 con esta familia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-DFlash2 (este) | 494 M (borrador) | ventana 2.048 | 1,42x de media frente a sin borradores en GB10 | apache-2.0 | Hugging Face; soporte solo en rama de desarrollo de TensorFold |
| DFlash2 drafter de leventct para Nemotron Cascade 3 | no disponible | no disponible | no disponible | no disponible | Hugging Face; sirvio de referencia de forma |
| Version anterior de este borrador (revision 507bd3c6a2dd) | 494 M (borrador) | ventana 2.048 | 1,37x en los mismos 60 prompts; 1,04x frente a la actual | apache-2.0 | Hugging Face |
| Primera version (revision 9945961adb5b) | 494 M (borrador) | ventana 2.048 | 1,32x en los mismos 60 prompts | apache-2.0 | Hugging Face |

No hay comparacion directa con otros borradores de decodificacion especulativa para edama-petit en la informacion disponible.

## Limitaciones y advertencias

- Solo funciona con el objetivo edama-petit-0.1-31b-a3b; no es un borrador generico ni transferible a otros modelos.
- No hay motor publicado que ejecute este borrador con edama: solo se ha medido en una rama de desarrollo de TensorFold, con el pull request en preparacion.
- Entrenado y medido con decodificacion greedy; no se ha medido la velocidad con un stream muestreado (sampling).
- En chat abierto la ganancia es la menor (1,19x) y la respuesta mas lenta del test fue un 5 % mas lenta que sin borradores; respuestas muy cortas pueden tardar hasta 60 ms mas.
- Sin ganancia con 4 u 8 streams simultaneos (0,98x y 0,99x), por lo que no es adecuado para servidores de alta concurrencia en su estado actual.
- No mejora ni empeora la calidad o seguridad de las respuestas de edama; hereda las limitaciones del modelo base, incluidos sus sesgos y riesgo de alucinacion.
- Licencia Apache-2.0, pero los prompts de entrenamiento provienen de Nemotron-Post-Training-Dataset-v2 bajo CC BY 4.0; la model card advierte de que un modelo entrenado con ese dataset puede quedar sujeto a las licencias de Qwen y DeepSeek (los archivos enlazados son Apache-2.0 y MIT).
- Mac no soportado actualmente por falta de ruta Metal en TensorFold para DFlash2 con esta familia.
- Es un proyecto de comunidad, no una publicacion oficial de Third Intelligence.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Dataset de entrenamiento: https://huggingface.co/datasets/Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2-train-data
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Motor TensorFold: https://github.com/ashhart/TensorFold
- Issue de seguimiento: https://github.com/ashhart/TensorFold/issues/11130
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Borrador de referencia: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
