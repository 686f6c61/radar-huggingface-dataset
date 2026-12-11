# Gabriel/diffu-nemotron-parse-htr-dflash2

## Resumen

diffu-nemotron-parse-htr-dflash2 es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por el usuario Gabriel, que acelera la inferencia del modelo lector diffu-nemotron-parse-htr en vLLM. No es un modelo autonomo: propone hasta 16 tokens por paso que el lector verifica en una sola pasada mediante el mecanismo DFlash2. Parte del borrador oficial que incluye NVIDIA Nemotron 3.5 Parse y se entrena especificamente contra el lector publicado por el mismo autor.

El modelo resuelve un problema de latencia en reconocimiento de texto manuscrito (HTR): la decodificacion autoregresiva de paginas completas limita el throughput cuando hay pocas peticiones en vuelo. Con el borrador, la lectura de una pagina pasa de 0,84 s a 0,29 s (2,8 veces mas rapida con 32 tokens propuestos) en una RTX PRO 6000 Blackwell. Bajo carga alta la mejora se reduce a aproximadamente 1,15 veces, porque el cuello de botella pasa a ser la etapa de imagen (preprocesado y codificacion).

El checkpoint contiene 89.325.952 parametros en safetensors (aproximadamente 0,4 GB de repositorio) y se distribuye bajo licencia OpenMDW 1.1. Es relevante para quienes desplieguen pipelines de digitalizacion de documentos manuscritos con vLLM y necesiten reducir la latencia por pagina sin alterar la precision del lector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificacion especulativa DFlash2 sobre el lector Nemotron 3.5 Parse (tag qwen3) |
| Parametros totales | 89.325.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El borrador es un modelo transformer auxiliar que implementa decodificacion especulativa DFlash2: propone 16 tokens por paso y el lector los verifica en una unica pasada. Se inicializa desde el borrador DFlash2 que distribuye NVIDIA con Nemotron 3.5 Parse (misma configuracion) y se entrena con la receta DFlash2 de NVIDIA NeMo AutoModel. Cada muestra de entrenamiento combina la imagen de la pagina, el prompt y la respuesta greedy del lector publicado, junto con los estados del decodificador del lector en las capas 1, 4 y 8.

El entrenamiento uso 20.000 paginas de archivo (4.000 paginas, una por volumen, y 16.000 adicionales muestreadas al azar), durante tres epocas con tasa de aprendizaje 3e-4 y pesos de posicion con decaimiento gamma 14 (se eligio entre dos brazos, 7 y 14, el que aceptaba mas tokens en 200 paginas de validacion de otros volumenes). La version del 9 de diciembre de 2026 se entreno adicionalmente sobre las propias respuestas del lector publicado a 20.000 paginas, partiendo del borrador del 8 de diciembre.

## Capacidades

- Propuesta especulativa de tokens para el lector diffu-nemotron-parse-htr: hasta 16 tokens por paso (configurable a 8 o 32), verificados en una sola pasada por el lector.
- Aceleracion de decodificacion en vLLM con el metodo dflash: 2,65 veces mas rapido con 16 tokens y 2,8 veces con 32 a una pagina en vuelo.
- Aceptacion media de 8,6 de 16 tokens propuestos por paso (5,8 de 8 y 10,2 de 32).
- Integracion con el logits processor no_repeat_ngram del lector (sin repetir 10 tokens de salida), que funciona con el borrador y no penaliza velocidad.
- No realiza tareas de generacion, razonamiento, codigo ni vision de forma autonoma: su unica funcion es proponer tokens para el lector.
- Sin soporte de tool calling, agentes ni capacidades multilingues documentadas.

## Casos de uso

- Digitalizacion masiva de documentos manuscritos: desplegar el lector con este borrador en vLLM reduce el tiempo por pagina de 0,84 s a 0,29 s en una RTX PRO 6000 Blackwell, lo que abarata el procesamiento por lotes de archivos historicos.
- Servicio interactivo de transcripcion: con una sola pagina en vuelo la latencia cae aproximadamente 2,65 veces, adecuado para aplicaciones donde el usuario espera el resultado de una pagina concreta.
- Pipelines de archivo con requisitos de throughput moderado: a 8 paginas en vuelo se alcanzan 6,49 paginas por segundo frente a 4,30 sin borrador, util para colas de trabajo de digitalizacion.
- Reduccion de coste en GPU: al proponer 16 tokens por paso se aprovecha mejor el hardware en la fase de decodificacion, lo que permite servir mas paginas por hora en la misma GPU.
- Experimentacion con decodificacion especulativa: sirve como referencia practica de la receta DFlash2 de NeMo AutoModel aplicada a un modelo de vision-lenguaje para HTR.
- Validacion de precision en produccion: el borrador no altera la tasa de error de caracteres (CER de 5,28 a 5,31 % frente a 5,25 a 5,33 % sin borrador con el logits processor), por lo que puede adoptarse sin recalibrar umbrales de calidad.

## Benchmarks y rendimiento

Medido el 9 de diciembre de 2026 sobre 200 paginas de test, en una NVIDIA RTX PRO 6000 Blackwell (96 GB), vLLM 0.33.0rc1.dev234, bfloat16, greedy. Paginas por segundo (mediana de segundos por pagina entre parentesis):

| Paginas en vuelo | Sin borrador | Borrador, 8 tokens | Borrador, 16 tokens | Borrador, 32 tokens |
|---|---|---|---|---|
| 1 | 1,13 (0,84 s) | 2,71 (0,34 s) | 2,99 (0,30 s) | 3,15 (0,29 s) |
| 8 | 4,18 | 6,17 | 6,37 | 6,43 |
| 64 | 5,82 | 6,63 | 6,71 | 6,65 |

Con el logits processor del lector (quick start actual, 11 de diciembre de 2026, 16 tokens): 3,22 (0,29 s), 6,49 y 6,91 paginas por segundo con 1, 8 y 64 paginas en vuelo, frente a 1,15, 4,30 y 6,05 sin borrador. Precision: CER de 6,96 a 7,09 % con o sin borrador en las 198 paginas puntuadas con el detector de repeticion integrado; con el logits processor, 5,25 a 5,33 % sin borrador y 5,28 a 5,31 % con borrador (195 paginas).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint pesa aproximadamente 0,4 GB en bfloat16, por lo que el requisito dominante es el del lector, no el del borrador.
- GPU de referencia en las mediciones: NVIDIA RTX PRO 6000 Blackwell con 96 GB.
- Compatibilidad con GPU de consumo: no confirmada; el lector y el soporte DFlash2 en vLLM determinan el requisito real.
- Despliegue: vLLM con soporte nativo de Nemotron 3.5 Parse y DFlash2 (probado con 0.33.0rc1.dev234; NVIDIA valido 0.32.1rc1.dev505), pasando el borrador como carpeta local mediante --speculative-config.
- Throughput: hasta 6,91 paginas por segundo con 64 paginas en vuelo y logits processor; 3,22 paginas por segundo con una sola pagina en vuelo.
- Latencia: 0,29 s por pagina con una pagina en vuelo usando 16 o 32 tokens propuestos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffu-nemotron-parse-htr-dflash2 (este) | 89,3 M | no disponible | Borrador especulativo DFlash2 para HTR | OpenMDW 1.1 | Hugging Face (Gabriel) |
| Borrador DFlash2 de nvidia/Nemotron-3.5-Parse | no disponible | no disponible | Borrador especulativo oficial | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| diffu-nemotron-parse-htr (lector) | no disponible | no disponible | Lector HTR con decodificacion difusiva | OpenMDW 1.1 | Hugging Face (Gabriel) |

No se dispone de datos de benchmarks comparativos entre el borrador de NVIDIA y este borrador en la informacion proporcionada; la model card solo compara versiones internas (8 y 9 de diciembre de 2026).

## Limitaciones y advertencias

- Bajo carga alta (64 paginas en vuelo) la mejora es de aproximadamente 1,15 veces, porque el cuello de botella es la etapa de imagen (preprocesado y codificacion), no la decodificacion.
- El borrador puede alterar ligeramente una respuesta greedy, ya que el lector opera con formas de lote distintas; la precision publicada del lector se midio sin borrador.
- Sin borrador, leer 8 paginas a la vez ya cambia 70 de 200 respuestas greedy; el borrador no cambia mas que ese efecto de batching (132 de 200 identicas a la lectura de una en una).
- No es un modelo autonomo: no genera texto, no razona y no procesa imagenes por si mismo; requiere el lector y una build de vLLM con soporte DFlash2.
- No es una release oficial de NVIDIA; el autor es un tercero.
- Restricciones de uso comercial: sujetas a la licencia OpenMDW 1.1, la misma del modelo base; los archivos LICENSE, THIRD_PARTY_NOTICES.md y TOKENIZER_ATTRIBUTION.md son de NVIDIA y se incluyen sin cambios.
- Idiomas soportados no documentados; el rendimiento fuera del dominio de paginas de archivo manuscritas no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr-dflash2
- Lector diffu-nemotron-parse-htr: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Modelo base NVIDIA Nemotron 3.5 Parse: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Quick start del lector: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr#quick-start
- Licencia OpenMDW 1.1: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr-dflash2/blob/main/LICENSE
