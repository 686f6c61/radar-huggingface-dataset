# hsng95/Qwen4-35B-A3B-Lumen-4bit

## Resumen

Qwen4-35B-A3B-Lumen-4bit es una conversion cuantizada a 4 bits de Qwen4-35B-A3B, el modelo de mezcla de expertos (MoE) multimodal de la familia Qwen4 desarrollado por el equipo Qwen. La conversion la publica el usuario hsng95 y esta empaquetada especificamente para Lumen, un servidor y aplicacion local para Mac con Apple silicon (lumen-rs), con un diseno de tensores propio que no ha sido probado con mlx-lm ni con otras herramientas.

El modelo procesa texto e imagen (pipeline image-text-to-text) y esta pensado para inferencia local en Macs con chip Apple silicon y macOS 14 o superior. Su interes practico radica en que permite ejecutar un MoE de 35.000 millones de parametros totales y 3.000 millones activos en memoria unificada de 36 GB o menos, gracias a una estrategia hibrida que mantiene los expertos en RAM o los lee desde el SSD segun memoria disponible. El repositorio ocupa 32,1 GB en disco y requiere 33 GB libres.

La cuantizacion es 4-bit affine con grupo de 64 para los pesos de texto, puertas de cada capa en 8 bits y torre de vision en BF16 sin modificar. La licencia es Apache 2.0, igual que la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal texto-imagen |
| Parametros totales | 35.000 millones (segun nombre del modelo; alcance sin verificar en el recuento de parametros) |
| Parametros activos | 3.000 millones (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con grupo de 64 (pesos de texto); puertas de capa en 8 bits; torre de vision en BF16 |
| Idiomas soportados | no disponibles (la model card menciona pruebas en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout propio de Lumen; vision.safetensors aparte) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la arquitectura qwen4_moe con 35.000 millones de parametros totales y 3.000 millones activos, sin cabeza de borrador (draft head) incluida en la conversion. La model card no documenta los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO; esa informacion corresponderia al modelo base Qwen/Qwen4-35B-A3B y no esta disponible en la informacion proporcionada.

La conversion introduce cambios tecnicos concretos: los pesos de texto pasan a 4-bit affine con tamano de grupo 64, las dos puertas de cada capa se mantienen en 8 bits, las matrices de expertos fusionadas se dividen en dos y los tensores se renombran al esquema que lee Lumen. La torre de vision se conserva intacta en BF16 dentro de vision.safetensors. El modelo se convierte desde la revision c93e56b8 del modelo base mediante el script scripts/convert_qwen4.py de lumen-rs.

## Capacidades

- Generacion de texto conversacional y razonamiento (la model card indica que el razonamiento esta desactivado salvo que la peticion lo solicite, por ejemplo con `"reasoning_effort": "high"`).
- Comprension de imagenes: lee texto e imagenes; la vision esta desactivada por defecto y se activa con `LUMEN_VISION=1`, con un coste adicional de 0,9 GB de memoria.
- Razonamiento multi-paso opcional mediante peticion explicita.
- Capacidades multilingues: no estan documentadas de forma sistematica; la model card solo aporta evidencia sobre el comportamiento en coreano.
- Ejecucion local en Mac con Apple silicon como servidor o desde la aplicacion de escritorio.
- No soporta entrada de video.

## Casos de uso

- Asistente local en Mac para lectura de documentos con imagenes: el modelo procesa texto y capturas o fotografias mediante su torre de vision en BF16, lo que permite extraer informacion de capturas, graficos y documentos escaneados sin salir del equipo.
- Automatizacion de tareas de escritorio con contexto visual: al integrarse con Lumen como servidor local, un flujo de automatizacion puede enviar capturas de pantalla junto con instrucciones de texto y recibir respuestas en el mismo ordenador, evitando fuga de datos a servicios en la nube.
- Razonamiento intensivo bajo demanda: peticiones con razonamiento activado (reasoning_effort alto) para problemas de varios pasos, aprovechando que el MoE activa solo 3.000 millones de parametros y mantiene velocidad de decodificacion aceptable.
- Servidor de inferencia privada en red local: lanzar lumen-server con MODEL_ID apuntando al directorio del modelo y exponerlo a aplicaciones internas de la oficina que necesiten chat y vision sin conectividad externa.
- Analisis de imagenes de producto o capturas de interfaz: el soporte image-text-to-text permite describir, clasificar y resumir contenido visual en lotes contra el servidor local.
- Entorno de pruebas para desarrolladores de aplicaciones en Apple silicon: al tener una API servida localmente y un formato de pesos especifico de Lumen, resulta util para prototipar integraciones de chat multimodal antes de pasar a despliegues mayores.
- Ajuste por memoria disponible en portatiles: la capacidad de mantener 18,1 GB de expertos en RAM o de leer parte desde SSD permite usar el modelo en equipos con menos memoria unificada a cambio de menor velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La unica medicion publicada es la velocidad de decodificacion segun cuantos expertos se mantienen en memoria, medida en un Mac M3 Max con 36 GB:

| Expertos en memoria | Velocidad de decodificacion |
|---|---|
| Todos (18,1 GB) | 71 a 73 tok/s |
| 12 GB | 42 a 43 tok/s |
| 8 GB | unos 34 tok/s |
| 4,6 GB | unos 24,5 tok/s |

El uso total de memoria es aproximadamente 2,4 GB mas que la primera columna para un prompt corto y aproximadamente 5,4 GB mas para un prompt de 8.000 tokens. Chips con menor ancho de banda o SSD mas lento rinden menos. No se ha probado en un Mac mas pequeno.

## Requisitos de hardware

- Hardware: Mac con Apple silicon y macOS 14 o superior; requiere Lumen 0.25.0 o version posterior.
- Disco: 33 GB libres (el repositorio ocupa 32,1 GB).
- Memoria: los expertos ocupan 18,1 GB; con memoria suficiente Lumen los mantiene todos en RAM. El uso total es aproximadamente 2,4 GB adicionales para prompt corto y 5,4 GB adicionales para 8.000 tokens.
- Vision: anade 0,9 GB si se activa con LUMEN_VISION=1.
- GPU dedicadas (A100, H100, RTX 4090) y GPUs de consumo x86: no soportadas, ya que el layout de tensores es propio de Lumen para Apple silicon y no se ha probado con mlx-lm ni otras herramientas.
- Despliegue: aplicacion Lumen en escritorio o lumen-server en modo servidor (`MODEL_ID=~/models/Qwen4-35B-A3B-Lumen-4bit /Applications/Lumen.app/Contents/MacOS/lumen-server`).
- Latencia y throughput: 71-73 tok/s con todos los expertos en RAM en un M3 Max de 36 GB; 24,5 tok/s con 4,6 GB de expertos en memoria. No hay datos de latencia del primer token ni de throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Lumen-4bit | 35.000 M totales, 3.000 M activos | no disponible | Si (BF16) | Apache 2.0 | safetensors, solo Lumen |
| Qwen/Qwen4-35B-A3B (base) | 35.000 M totales, 3.000 M activos | no disponible | Si | Apache 2.0 | formato original de Qwen; requiere herramientas de Qwen/MLX/VLLM segun soporte disponible |
| Qwen4-35B-A3B-Korean-Fix-Lumen-4bit (mismo autor) | 35.000 M totales, 3.000 M activos | no disponible | Si (BF16) | Apache 2.0 | safetensors, solo Lumen; incluye correccion de caracteres chinos en respuestas en coreano |

La model card no aporta datos de rendimiento del modelo base ni de otras alternativas; la comparativa queda limitada a parametros, licencia y formato de despliegue. No hay modelos comparables adicionales documentados en la informacion disponible.

## Limitaciones y advertencias

- No soporta entrada de video.
- En respuestas en coreano aparecen caracteres chinos con frecuencia: en 30 de 48 respuestas de la prueba del autor. Existe una variante especifica corregida para ese idioma.
- Las respuestas con muestreo pueden caer en bucles infinitos de una palabra o caracter; Lumen 0.25.0 y posteriores los cortan automaticamente.
- El formato de pesos es propio de Lumen y no se ha probado en mlx-lm ni otras herramientas, lo que bloquea su uso fuera del ecosistema Lumen y Apple silicon.
- La vision esta desactivada por defecto y debe habilitarse explicitamente.
- El razonamiento tambien esta desactivado por defecto; hay que pedirlo en la peticion.
- No es una publicacion oficial del equipo Qwen; es una conversion de terceros, y el autor indica que no es un lanzamiento oficial.
- El recuento de parametros del repositorio figura como no verificado, por lo que los 35.000 millones y 3.000 millones activos provienen del nombre del modelo.
- No hay informacion sobre sesgos, riesgo de alucinacion en idiomas distintos del coreano o comportamiento con contextos muy largos; la ventana de contexto no esta publicada.
- El rendimiento de decodificacion depende del ancho de banda de memoria y la velocidad del SSD; las cifras publicadas se midieron solo en un M3 Max de 36 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsng95/Qwen4-35B-A3B-Lumen-4bit
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision usada en la conversion (c93e56b8): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Variante con correccion de coreano: https://huggingface.co/hsng95/Qwen4-35B-A3B-Korean-Fix-Lumen-4bit
- Repositorio Lumen (lumen-rs): https://github.com/rabbitson87/lumen-rs
- Ultima release de Lumen: https://github.com/rabbitson87/lumen-rs/releases/latest
- Script de conversion: https://github.com/rabbitson87/lumen-rs/blob/main/scripts/convert_qwen4.py
- Licencia del modelo: https://huggingface.co/hsng95/Qwen4-35B-A3B-Lumen-4bit/blob/main/LICENSE
