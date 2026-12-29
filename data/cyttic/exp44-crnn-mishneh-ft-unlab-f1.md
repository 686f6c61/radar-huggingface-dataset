# cyttic/exp44-crnn-mishneh-ft-unlab-f1

## Resumen

exp44-crnn-mishneh-ft-unlab-f1 es un modelo de reconocimiento de texto manuscrito (HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, desarrollado por el usuario cyttic. El modelo esta especializado en la lectura de escritura sefardi del siglo XV aplicada a un manuscrito concreto: el *Mishneh Torah* conservado en la British Library (Or. 10037). Se trata del ajuste fino del modelo `cyttic/exp44-crnn-mishneh-pre-unlab-f1` (semilla 42, fold 1) dentro del experimento exp44, que evalua un metodo de aprendizaje con paginas no etiquetadas.

El modelo resuelve la transcripcion automatica linea a linea de un manuscrito hebreo historico con un dataset de entrenamiento muy reducido (153 lineas transcritas de 2 paginas). Su relevancia es metodologica: demuestra que un ajuste fino con pocas lineas etiquetadas y un enfoque de paginas sin etiquetar puede alcanzar un CER de 0,0374 y un WER de 0,1628 en las paginas de desarrollo (2 paginas, 152 lineas, decodificacion greedy).

Los pesos ocupan 5.329.926 parametros y se distribuyen en formato safetensors bajo licencia MIT. No se publican imagenes de linea ni conjuntos sinteticos, por lo que el modelo solo es reproducible con acceso externo a los datos del proyecto Ktiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; entrenado sobre transcripciones en hebreo |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con salida CTC: una parte convolucional que extrae caracteristicas de la imagen de la linea manuscrita seguida de una parte recurrente que modela la secuencia y una cabeza CTC que permite alinear transcripcion e imagen sin segmentacion previa a nivel de caracter. El checkpoint corresponde a un ajuste fino desde `cyttic/exp44-crnn-mishneh-pre-unlab-f1`, con semilla 42 y fold 1.

El entrenamiento se realizo sobre 153 lineas transcritas procedentes de 2 paginas del *Mishneh Torah* (British Library, Or. 10037, escritura sefardi, siglo XV). Las transcripciones provienen del grupo de hebreo de la HTR Winter School 2025 (liderado por Bianca Plattner, licencia CC BY-SA 4.0) y las imagenes del proyecto Ktiv de la British Library y la National Library of Israel. No consta informacion sobre numero de tokens, composicion del dataset, tecnicas de aumento de datos ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea sobre imagenes de manuscritos hebreos en escritura sefardi.
- Decodificacion CTC greedy para convertir la secuencia de probabilidades en transcripcion.
- Ajuste especifico al manuscrito *Mishneh Torah* Or. 10037; no hay evidencia de generalizacion a otros manuscritos o manos.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No dispone de modo thinking, vision general ni audio: su entrada es una imagen de linea y su salida una transcripcion.

## Casos de uso

- Transcripcion de lineas del *Mishneh Torah* Or. 10037: el modelo genera transcripciones automaticas a partir de recortes de linea, utiles para acelerar la revision humana de un manuscrito ya transcrito parcialmente.
- Investigacion en HTR con datos escasos: sirve como referencia reproducible para estudiar el efecto del ajuste fino con 153 lineas etiquetadas y el metodo de paginas sin etiquetar del experimento exp44.
- Validacion de pipelines HTR: al ofrecer CER 0,0374 y WER 0,1628 sobre paginas de desarrollo, permite calibrar metricas y comparar decodificadores o preprocesados en un caso controlado.
- Generacion de transcripciones preliminares para catalogacion: las salidas pueden servir como borrador para bibliotecarios antes de la revision filologica.
- Estudio de escritura sefardi del siglo XV: el modelo captura patrones graficos de esta mano concreta, por lo que puede apoyar analisis paleograficos cuantitativos sobre el mismo manuscrito.
- Experimentacion academica en la HTR Winter School: encaja en talleres y practicas donde se compara un modelo base con un ajuste fino sobre un fold concreto (semilla 42, fold 1).

## Benchmarks y rendimiento

| Conjunto | Lineas | Decodificacion | CER | WER |
|---|---|---|---|---|
| Paginas de desarrollo | 152 (2 paginas) | greedy | 0,0374 | 0,1628 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que el modelo tiene 5,3 millones de parametros y el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3060, RTX 4090 y GPUs integradas con memoria suficiente.
- Opciones de despliegue: no disponible informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI; al ser un CRNN CTC con pesos safetensors, el despliegue habitual seria mediante PyTorch o un runtime propio del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-ft-unlab-f1 | 5.329.926 | no disponible | CER 0,0374 / WER 0,1628 (dev, 152 lineas) | MIT | Hugging Face |
| exp44-crnn-mishneh-pre-unlab-f1 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base del ajuste fino) |
| Otros modelos HTR para hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta ajustado a un unico manuscrito (Or. 10037) y a una unica mano; no hay evidencia de generalizacion a otros manuscritos, epocas o estilos de escritura.
- Las imagenes de linea y los conjuntos sinteticos no se publican en el repositorio, por lo que la reproducibilidad completa depende de acceder a los datos del proyecto Ktiv y a las transcripciones del repositorio de la HTR Winter School 2025.
- El conjunto de evaluacion es muy pequeno (2 paginas, 152 lineas), de modo que las metricas tienen alta varianza y no deben extrapolarse a corpus mayores.
- No se informa de sesgos, pero al tratarse de un modelo entrenado con 153 lineas, el riesgo de sobreajuste es alto y puede degradarse en condiciones de imagen distintas (resolucion, iluminacion, ruido).
- La licencia MIT del modelo no cubre automaticamente los datos de entrenamiento: las transcripciones estan bajo CC BY-SA 4.0 y las imagenes pertenecen a la British Library y la National Library of Israel, por lo que su uso comercial requiere revisar esas condiciones.
- No hay informacion sobre idiomas soportados en los metadatos; la unica evidencia es el uso de transcripciones en hebreo durante el entrenamiento.
- Riesgo de alucinacion en el sentido de sustituciones, omisiones o inserciones de caracteres en la transcripcion, coherente con el WER de 0,1628; se recomienda revision humana en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-unlab-f1
- Modelo base: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f1
- Transcripciones HTR Winter School 2025 (grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (The National Library of Israel): no disponible en la informacion proporcionada
- British Library, Or. 10037: no disponible en la informacion proporcionada
