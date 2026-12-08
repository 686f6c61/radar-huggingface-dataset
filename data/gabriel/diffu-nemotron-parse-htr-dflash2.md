# Gabriel/diffu-nemotron-parse-htr-dflash2

## Resumen

diffu-nemotron-parse-htr-dflash2 es un modelo borrador (draft model) disenado para acelerar la decodificacion especulativa del modelo lector diffu-nemotron-parse-htr, un sistema de reconocimiento de texto manuscrito (HTR, handwriting text recognition) derivado de NVIDIA Nemotron 3.5 Parse. Lo publica el usuario Gabriel en Hugging Face y no es un lanzamiento oficial de NVIDIA. Su funcion no es responder peticiones por si mismo, sino proponer secuencias de tokens que el modelo lector verifica en una sola pasada mediante la tecnica DFlash2.

El modelo emplea una arquitectura derivada de Qwen3 con 89.325.952 parametros totales (unos 89 millones) y un tamano de repositorio de 0,2 GB en formato safetensors. Propone 16 tokens por paso de especulacion, que el lector valida de forma conjunta. Esta pensado para desplegarse junto al lector en vLLM, no de forma autonoma.

Su relevancia actual es practica: en el escenario medido por el autor, con 128 peticiones en vuelo sobre una NVIDIA RTX PRO 6000 Blackwell, alcanza 8,65 paginas por segundo, un 7 % mas rapido que el borrador de NVIDIA en su mejor configuracion. En decodificacion de una pagina a la vez, reduce la latencia mediana de 1,2 s a 0,5 s. La licencia es OpenMDW 1.1, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3, configurada como modelo borrador de decodificacion especulativa DFlash2 |
| Parametros totales | 89.325.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa construido sobre una arquitectura de tipo Qwen3 y configurado con el metodo DFlash2. En lugar de generar tokens de forma autorregresiva uno a uno, propone 16 tokens por paso que el modelo lector verifica en una unica pasada, aceptando un subconjunto de ellos. Se parte del borrador DFlash2 que acompana a NVIDIA Nemotron 3.5 Parse, con la misma configuracion, y se reentrena con la receta DFlash2 de NVIDIA NeMo AutoModel.

El entrenamiento uso 4.000 paginas de archivo, una por volumen. Cada muestra combina la imagen de la pagina, el prompt y la respuesta del propio lector, junto con los estados del decodificador del lector en las capas 1, 4 y 8. Se realizaron tres epocas con una tasa de aprendizaje de 6e-4. La validacion, sobre 200 paginas de otros 95 volumenes, dio una aceptacion media de 6,98 de 16 tokens, frente a 2,38 del borrador de NVIDIA sobre el mismo lector. Un dato importante es que el borrador se entreno contra el lector antes de su etapa de aprendizaje por refuerzo, por lo que con el lector publicado acepta menos tokens.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: propone hasta 16 tokens por paso que el lector verifica.
- Aceleracion de inferencia del lector diffu-nemotron-parse-htr en vLLM mediante el metodo DFlash2.
- Integracion con el pipeline de reconocimiento de texto manuscrito del lector (procesamiento de imagen y decodificacion de texto).
- No es un modelo autonomo: no responde peticiones ni genera texto por si mismo sin el lector.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento propios.
- Soporte multilingue: no disponible.
- Capacidades de vision o audio: no disponible de forma independiente; consume los estados del decodificador del lector.

## Casos de uso

- Digitalizacion masiva de archivos manuscritos: el borrador acelera el reconocimiento de paginas escaneadas en lotes grandes, con 8,65 paginas por segundo con 128 peticiones en vuelo en una RTX PRO 6000 Blackwell, lo que reduce el tiempo total de procesamiento de fondos documentales.
- Servicio de transcripcion interactivo: en escenarios de una pagina a la vez, reduce la latencia mediana de 1,2 s a 0,5 s, adecuado para interfaces donde el usuario espera el resultado de forma casi inmediata.
- Pipelines de archivo historico y bibliotecas digitales: permite procesar volumenes completos con mayor throughput manteniendo el mismo modelo lector y la misma precision de referencia.
- Despliegue en produccion con vLLM: se sirve como carpeta local junto al lector mediante `--speculative-config` con `num_speculative_tokens` a 16, integrándose en infraestructuras existentes basadas en vLLM.
- Prototipado de sistemas HTR acelerados: sirve como punto de partida para equipos que quieran reentrenar el borrador sobre las respuestas del lector publicado y mejorar la aceptacion.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: util para medir el impacto de DFlash2 frente al borrador original de NVIDIA en cargas reales.

## Benchmarks y rendimiento

| Metrica | Con el lector para el que se entreno | Con el lector publicado |
|---|---|---|
| Longitud media aceptada (de 16 tokens propuestos) | 10,5 | 7,2 |
| Throughput con 128 peticiones en vuelo | 8,65 paginas/s (7 % mas rapido que el borrador de NVIDIA en su mejor ajuste) | no medido |
| Una pagina a la vez, mediana | no medido | 0,5 s (1,2 s sin borrador) |
| Tamano del conjunto de prueba | 2.000 paginas de archivo | 8 paginas de desarrollo |

Validacion adicional del entrenamiento: 6,98 de 16 tokens aceptados en 200 paginas de 95 volumenes distintos, frente a 2,38 del borrador de NVIDIA sobre el mismo lector. Hardware de medida: una NVIDIA RTX PRO 6000 Blackwell (96 GB) en bfloat16.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 0,2 GB en safetensors; en bfloat16 ocupa aproximadamente 0,18 GB, por lo que la VRAM adicional sobre el lector es minima.
- GPU recomendadas: el autor midio sobre una NVIDIA RTX PRO 6000 Blackwell (96 GB); el borrador en si cabe en cualquier GPU consumer, pero el lector que acompana determina los requisitos reales.
- Cabe en GPU consumer: si, el borrador por si solo; el conjunto lector mas borrador depende del lector.
- Opciones de despliegue: vLLM con soporte nativo de Nemotron 3.5 Parse y DFlash2 (probado con `0.33.0rc1.dev234`; NVIDIA valido `0.32.1rc1.dev505`). Se pasa como carpeta local, no como nombre del Hub.
- Latencia y throughput: 0,5 s de mediana por pagina en decodificacion individual y 8,65 paginas/s con 128 peticiones en vuelo, segun las medidas del autor.
- Nota: a alta carga, la velocidad esta limitada principalmente por la etapa de imagen (preprocesado y codificacion), no por la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Aceptacion media (de 16) | Throughput | Licencia |
|---|---|---|---|---|---|
| diffu-nemotron-parse-htr-dflash2 | 89,3 M | Borrador DFlash2 para diffu-nemotron-parse-htr | 7,2 con lector publicado; 10,5 con el lector de entrenamiento | 8,65 paginas/s a 128 en vuelo | OpenMDW 1.1 |
| Borrador DFlash2 de NVIDIA Nemotron 3.5 Parse | no disponible | Borrador DFlash2 original | 2,38 sobre el mismo lector | 7 % inferior al de este modelo en su mejor ajuste | OpenMDW 1.1 |
| diffu-nemotron-parse-htr (lector) | no disponible | Modelo lector HTR | no aplica | 1,2 s por pagina sin borrador | OpenMDW 1.1 |

## Limitaciones y advertencias

- El borrador se entreno contra el lector antes de su etapa de aprendizaje por refuerzo; con el lector publicado acepta menos tokens (7,2 frente a 10,5 de 16). Se espera que reentrenarlo sobre las respuestas del lector publicado mejore la aceptacion.
- El throughput bajo carga no se ha medido con el lector publicado.
- A alta carga, la velocidad esta limitada por la etapa de imagen, por lo que el borrador no aporta una gran aceleracion en ese regimen.
- Un borrador puede alterar ligeramente una respuesta codiciosa porque el lector se ejecuta con formas de lote distintas: en las 8 paginas de desarrollo, 6 respuestas fueron identicas y 2 difirieron en unos pocos caracteres. La precision publicada del lector se midio sin borrador.
- No es un lanzamiento oficial de NVIDIA; el autor es un tercero (Gabriel).
- No es un modelo autonomo: no debe usarse sin el lector correspondiente.
- Licencia OpenMDW 1.1: conviene revisar los terminos para uso comercial; los archivos LICENSE, THIRD_PARTY_NOTICES.md y TOKENIZER_ATTRIBUTION.md son de NVIDIA y se incluyen sin cambios.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr-dflash2
- Modelo lector: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Guia de inicio rapido del lector: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr#quick-start
