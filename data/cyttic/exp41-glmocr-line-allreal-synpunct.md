# cyttic/exp41-glmocr-line-allreal-synpunct

## Resumen

exp41-glmocr-line-allreal-synpunct es un ajuste fino (fine-tuning) del modelo zai-org/GLM-OCR, desarrollado por el usuario cyttic, orientado a reconocimiento optico de caracteres (OCR) y reconocimiento de escritura manual (HTR) a nivel de linea sobre hebreo e ingles. El modelo parte del checkpoint base GLM-OCR y se especializa en transcribir imagenes de lineas manuscritas en hebreo, un caso de uso con muy pocas herramientas open source disponibles, incorporando ademas datos sinteticos de digitos, puntuacion y lineas en ingles.

El entrenamiento combina conjuntos hebreos (HHD, SCE, Pinkas) con un 20 % de digitos y puntuacion sinteticos y un 5 % de lineas en ingles del corpus IAM. La entrada es la imagen de la linea a 112 px de altura, con el prompt "Text Recognition:" en el formato de chat de GLM-OCR y etiquetas think vacias; la respuesta termina con el token de usuario. Con un tamano de repositorio de 2,2 GB en bf16, el modelo esta pensado para despliegues ligados a digitalizacion documental, aunque su licencia CC BY-NC-SA 4.0 restringe el uso comercial.

La relevancia actual radica en que demuestra como un modelo OCR multimodal generico puede adaptarse con recursos moderados a una escritura de bajo recurso como el hebreo manuscrito, logrando un CER de 0,0237 en validacion HHD y de 0,0203 en IAM, frente a 0,0390 en cero-shot sobre IAM: una mejora de entorno al 48 % relativo en el conjunto ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base GLM-OCR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | hebreo (he), ingles (en) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (bf16, con processor) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de zai-org/GLM-OCR, un modelo multimodal de vision-lenguaje disenado para transcripcion de documentos. Sobre esa base se ha realizado un ajuste fino supervisado a nivel de linea: cada ejemplo consiste en una imagen de linea (sin espejo) recortada a 112 px de altura, y la secuencia objetivo se construye con el prompt `Text Recognition:` en el formato de chat del modelo, seguido de etiquetas think vacias y de la transcripcion, cerrada con el token `<|user|>`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de cada corpus ni el uso de tecnicas de alineacion como RLHF o DPO.

El conjunto de entrenamiento combina tres fuentes hebreas (HHD, SCE y Pinkas), un 20 % de digitos y puntuacion generados sinteticamente y un 5 % de lineas en ingles del corpus IAM. La inclusion de datos sinteticos de puntuacion y digitos apunta a mejorar la robustez en formularios y documentos numericos, mientras que las lineas IAM actuan como regularizador multilingue. Los pesos se distribuyen en la carpeta `model/` del repositorio en precision bf16 junto al processor necesario para la inferencia.

## Capacidades

- Reconocimiento de texto impreso y manuscrito a nivel de linea en hebreo.
- Reconocimiento de texto manuscrito en ingles (56 % de mejora relativa de CER sobre IAM frente a cero-shot).
- Transcripcion de digitos y signos de puntuacion, reforzada con el 20 % de datos sinteticos.
- Entrada de imagen de linea a 112 px de altura, con prompt en formato de chat de GLM-OCR.
- Salida de texto plano con el token de cierre `<|user|>`.
- No se ha documentado soporte de tool calling, modo agente ni capacidad multimodal mas alla de vision-lenguaje de lectura.

## Casos de uso

- Digitalizacion de archivos hebreos manuscritos historicos (por ejemplo, registros comunitarios o Pinkas): el modelo transcribe lineas a 112 px de altura con CER de 0,0237 en HHD, lo que reduce la correccion manual en proyectos de archivistica.
- Procesamiento de formularios hebreos con digitos y puntuacion: el 20 % de datos sinteticos de digitos y signos hace al modelo adecuado para extraer campos numericos de documentos administrativos.
- OCR de lineas manuscritas en ingles en pipelines mixtos: el 5 % de IAM integrado permite un modelo unico para documentos bilingues hebreo-ingles sin cambiar de sistema.
- Investigacion en HTR de bajo recurso: sirve como linea base reproducible para comparar tecnicas de generacion sintetica y data mixing en escrituras con pocos recursos.
- Preservacion de patrimonio digital: transcripcion asistida de manuscritos hebreos a gran escala, con revision humana posterior, gracias a un repositorio de solo 2,2 GB.
- Prototipado de productos de lectura documental en entornos academicos o no comerciales, donde la licencia CC BY-NC-SA 4.0 no supone un impedimento.
- Extraccion de lineas de numeros en documentos historicos (fechas, cifras contables) aprovechando el refuerzo sintetico de digitos.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los CER de validacion del autor:

| Conjunto | Metrica | Resultado |
|---|---|---|
| HHD validation | CER (greedy) | 0,0237 |
| IAM validation | CER (greedy) | 0,0203 |
| IAM validation (base GLM-OCR, cero-shot) | CER (greedy) | 0,0390 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la informacion disponible. Los detalles completos se remiten al archivo `results.json` del repositorio.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 5-6 GB para pesos de un modelo de tamano tipico de GLM-OCR (repo de 2,2 GB), mas el overhead de activaciones del encoder visual; no disponible la cifra exacta.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM, como RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090; en servidor, A10, L4, A100 o H100.
- Cabe en GPU consumer: si, presumiblemente en RTX 3060 12 GB o superiores, siempre que se use bf16 o cuantizacion; no se proporcionan pruebas de despliegue publicadas.
- Opciones de despliegue: no disponibles de forma especifica en la informacion proporcionada; al ser safetensors con processor, es compatible con transformers y frameworks de inferencia generica, pero no hay guia publicada para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp41-glmocr-line-allreal-synpunct | no disponible | no disponible | CER 0,0237 HHD; CER 0,0203 IAM | CC BY-NC-SA 4.0 | Hugging Face |
| zai-org/GLM-OCR (base) | no disponible | no disponible | CER 0,0390 IAM cero-shot | no disponible | Hugging Face |
| Otros HTR hebreo open source | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico punto de comparacion directo disponible es el modelo base zai-org/GLM-OCR, del que este ajuste mejora el CER en IAM de 0,0390 a 0,0203.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion expresa y obligacion de compartir obras derivadas con la misma licencia.
- Entrenado exclusivamente para lineas a 112 px de altura; no se ha validado para paginas completas ni para otras resoluciones.
- Solo cubre hebreo e ingles; el 5 % de IAM en ingles puede no ser suficiente para un rendimiento robusto en documentos ingleses complejos.
- El CER de validacion puede no trasladarse a documentos reales con dominios distintos (letra, soporte o escaneo diferentes).
- Riesgo de alucinacion en OCR: los modelos de vision-lenguaje pueden generar texto plausible no presente en la imagen; no se han publicado tasas de error en caracteres frente a inserciones.
- La evaluacion se ha realizado con decodificacion greedy; el comportamiento con muestreo o prompts alternativos no esta documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion ni soporte activo.
- No se especifican parametros ni contexto del modelo base, lo que dificulta la planificacion de recursos y la comparacion con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp41-glmocr-line-allreal-synpunct
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Archivo de resultados: `results.json` dentro del repositorio
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
