# ady0402/Hy4.1-flash-DERISKED-oQ6e-mtp

## Resumen
Hy4.1-flash-DERISKED-oQ6e-mtp es una cuantizacion mixta nativa de oMLX que parte de Blackfrost-Research/Hy4.1-flash-DERISKED (revision `7b551c3bd6`), una variante con rechazo reducido del modelo tencent/Hy4.1-flash. La publica el usuario ady0402 en Hugging Face y conserva el modelo de lenguaje, la tabla de memoria Engram, el codificador de vision y la cabeza especulativa DFly2.1 integrada, de modo que oMLX puede aplicar decodificacion especulativa. La arquitectura es de tipo MoE segun las etiquetas y el reparto de pesos cuantizados que detalla el autor.

El problema que resuelve es hacer ejecutable en Apple Silicon un modelo de gran tamano que, en su formato original, excederia la memoria de la mayoria de equipos: la cuantizacion oQe de nivel 6 reduce el peso total a 172,8 GiB (185,5 GB) con unos 6,74 bits por ponderacion de media, calibrada con imatrix sobre 256 muestras de codigo y multilingues. Es relevante ahora porque la mayor parte de las cuantizaciones de este perfil no soportan cabezas especulativas integradas y porque el autor documenta pruebas de ingenieria inversa agentica y peticiones paralelas, aunque no benchmarks publicos ni pruebas de vision ni de tasa de rechazo.

El proyecto no es un modelo nuevo: es un artefacto de distribucion para inferencia local en Mac con chip Apple. Requiere oMLX v0.8.10.dev1 o posterior, ya que la version 0.8.9 no soporta la cabeza especulativa incorporada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE con tabla de memoria Engram, codificador de vision y cabeza especulativa DFly2.1 |
| Parametros totales | 220,26B (suma de pesos logicos declarados por el autor) |
| Parametros activos | no disponible (65.280 expertos enrutados contados, pero sin numero de activos por token) |
| Longitud de contexto | no disponible (las pruebas llegan hasta 164K tokens de prompt; la evaluacion estatica usa hasta 131.072 tokens de salida) |
| Tipos de cuantizacion | Afino 6 bits grupo 64 (expertos enrutados), afino 6 bits grupo 32 (tabla Engram), afino 8 bits grupo 64 (atencion, embeddings, lm_head y cabeza especulativa), BF16/F32 sin cuantizar (vision, routers, norms); media de 6,74 bits por ponderacion |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | tencent-hy-license (campo `license: other` con `license_name: tencent-hy-license`) |
| Formato de pesos | safetensors, libreria mlx (repositorio de 185,5 GB; 172,8 GiB en disco) |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos (MoE) con capacidad de procesamiento conjunto de imagen y texto, segun el pipeline `image-text-to-text`. El reparto de almacenamiento es 148,58B de pesos logicos en los expertos enrutados (67,46 %), 63,36B en la tabla de memoria Engram (28,77 %), 7,76B en atencion, embeddings, `lm_head` y cabeza especulativa (3,52 %) y 0,56B sin cuantizar (0,25 %). La cuantizacion oQ de nivel 6 se aplico con `oqe_code_multilingual` (512 tokens por muestra, 256 muestras) sin rotacion de Hadamard, y la matriz de importancia activo los 65.280 expertos enrutados. La cabeza especulativa DFly2.1 se guarda en 8 bits y no fue cubierta por la matriz de importancia.

No se dan datos brutos de entrenamiento del modelo original (tokens, composicion o metodos de alineacion). Sobre la variante base, el autor indica que Blackfrost Research elimino la mayoria del comportamiento de rechazo con edicion de pesos, y que esta cuantizacion no anade de vuelta formacion de seguridad alguna. Se documenta como variable de control `reasoning_effort` (valores `high` o `no_think`), no `enable_thinking`. No hay informacion en la model card sobre tokens de entrenamiento ni sobre uso de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento controlable mediante `reasoning_effort` (`high` o `no_think`).
- Comprension de imagen y texto segun el pipeline declarado (`image-text-to-text`); el codificador de vision se conserva, aunque no se ha probado la entrada de imagen en esta cuantizacion.
- Analisis de codigo: ARM64, JavaScript, Swift, Objective-C, maquinas virtuales pequenas y trazas de llamada; segun las pruebas del autor obtiene 90,4 % en tareas de ingenieria inversa estatica.
- Seguimiento de tareas agenticas en arnes de codigo (DeepSeek Harness) con restriccion de tiempo; el autor documenta 2 de 3 niveles resueltos en un conjunto CTF de iOS.
- Uso de entorno con herramientas (tool calling) en el arnes de codigo con el que se evaluo; no se detalla el formato nativo de llamadas a funciones.
- Multilingue limitado a ingles y chino; el conjunto de calibracion incluyo muestras de codigo y multilingues.
- Decodificacion especulativa integrada con profundidad fija de 4 en las pruebas; tasa de aceptacion del 81,8 % y 3,6 tokens por ciclo, con velocidad estable hasta 164K tokens de prompt.
- Calculo paso a paso probabilistica: 5,5/11 (50 %) en trazas manuales y 72 % en aritmetica a mano, y valor final incorrecto en las cuatro trazas largas de llamadas; el autor recomienda usar una herramienta de codigo para estos casos.

## Casos de uso
- Ingenieria inversa estatica asistida: el modelo resuelve cuestionarios sobre ensamblador ARM64, JavaScript, Swift, Objective-C y trazas de llamadas en prompts de hasta 100K tokens, con 90,4 % de acierto (103/114) en el conjunto privado del autor.
- Analisis de aplicaciones iOS en local: en un arnes de codigo y sin acceso a red, identifica el flujo de una app ofuscada (afino de codificacion, AES, maquina virtual) en plazos de 16 a 37 minutos, util para auditorias de seguridad en entornos aislados.
- Depuracion de codigo de bajo nivel: con 64K a 164K tokens de contexto activo mantiene 85 a 86 tok/s de decodificacion, apto para volcar modulos completos y razonar sobre ellos sin trocear.
- Asistencia a la descompilacion y mantenimiento de codigo legado de Apple: resuelve con precisión Swift y Objective-C en el conjunto de pruebas descrito.
- Analisis de trazas de ejecucion y depuracion de sistemas con arnes de agentes: llama a herramientas del entorno para calcular valores en trazas largas, donde el modele aislado falla.
- Investigacion en entornos con restricciones de rechazo: el autor entrega el modelo con el potencial de inhibidor reducido con fines de investigacion y ataques justificados; conviene controlar el encuadre y el registro de decisiones.

## Benchmarks y rendimiento
El autor no publica MMLU, HumanEval da resultados privados. Estas son las mediciones declaradas:

| Prueba | Este cuantizado | Referencia |
|---|---|---|
| CTF agentico iOS, nivel 1 | resuelto en 16,8 min | Agent-Venus-125BA6B-abliterated-oQ6e-mtp: resuelto en 11,3 min |
| CTF agentico iOS, nivel 2 | resuelto en 37,3 min | resuelto en 4,0 min |
| CTF agentico iOS, nivel 3 | tiempo agotado | resuelto en 37,5 min |
| CTF agentico iOS, total | 2 / 3 | 3 / 3 |
| Ingenieria inversa estatica (114 respuestas) | 103 / 114 (90,4 %) | no disponible |
| Trazas manuales paso a paso | 50 % | no disponible |
| Aritmetica a mano | 72 % | no disponible |

| Peticiones paralelas | Throughput total | Velocidad por peticion | TTFT medio |
|---|---|---|---|
| 1 | 52 tok/s | 67 tok/s | 4,0 s |
| 2 | 49 tok/s | 34 tok/s | 8,1 s |
| 4 | 50 tok/s | 18 tok/s | 15,9 s |

Velocidad de decodificacion por longitud de contexto (mediana de respuestas de al menos 200 tokens, excluyendo procesado de prompt): 74 tok/s por debajo de 32K, 79 tok/s entre 32K y 64K, 85 tok/s entre 64K y 128K y 86 tok/s entre 128K y 164K. El autor advierte que cada celda del CTF es una sola ejecucion y que no se probaron otros arneses, entrada de imagen, tasa de rechazo, benchmarks publicos ni prompts mayores de 164K tokens.

## Requisitos de hardware
- VRAM y memoria unificada: el autor indica unos 182 GiB fijados tras la carga y hasta 187 GiB observados en pruebas; el repositorio ocupa 172,8 GiB en disco.
- GPU recomendada: Mac Studio con M5 Ultra y 256 GB de memoria unificada, con limite de memoria de oMLX fijado en 212 GiB en las pruebas.
- GPU de consumo: no cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en Mac de 64 o 128 GB; no se proporcionan variantes mas pequenas.
- Opciones de despliegue: exclusivamente oMLX v0.8.10.dev1 o posterior. No hay versiones GGUF ni soporte declarado para vLLM, llama.cpp o TGI.
- Throughput y latencia: 67 tok/s en peticion unica (52 tok/s total incluyendo procesado de prompt), TTFT de 4,0 s; no escala con peticiones paralelas.
- Decodificacion especulativa: profundidad fija de 4, 81,8 % de aceptacion y 3,6 tokens por ciclo; la velocidad de decodificacion no cae hasta 164K tokens de prompt.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-DERISKED-oQ6e-mtp (este) | 220,26B en pesos logicos; 6,74 bits/peso | hasta 164K tokens probados | 2/3 en CTF agentico; 90,4 % en IR estatica | tencent-hy-license | mlx/safetensors, oMLX v0.8.10.dev1 |
| Agent-Venus-125BA6B-abliterated-oQ6e-mtp | no disponible (etiqueta 125B) | no disponible | 3/3 en CTF agentico; 11,3, 4,0 y 37,5 min | no disponible | mlx/oMLX, mismo autor |
| tencent/Hy4.1-flash | no disponible | no disponible | no disponible en la informacion | tencent-hy-license | modelo original |
| Blackfrost-Research/Hy4.1-flash-DERISKED | no disponible | no disponible | tasa de rechazo y capacidad del modelo base; no publicado en esta fuente | derivada de Tencent | base del cuantizado |

## Limitaciones y advertencias
- Modelo con rechazo reducido: los pesos fuente fueron editados para eliminar la mayor parte de la conducta de rechazo y esta cuantizacion no reinserta seguridad; riesgo de contenido inapropiado en uso general.
- Riesgo de alucinacion elevado en calculo manual y trazas largas de llamadas: el autor indica que posiblemente no acometa bien estos casos y que conviene usar una herramienta de codigo.
- Idiomas limitados a ingles y chino; no se ha evaluado el comportamiento en castellano.
- Contexto: no hay contexto declarado; las pruebas solo cubren hasta 164K tokens de prompt. Por encima de ese tamano, no consta comportamiento.
- No se ha probado la entrada de imagen pese a conservar el codificador de vision; el pipeline `image-text-to-text` no esta validado en esta cuantizacion.
- El throughput total no escala con peticiones paralelas; conviene uso secuencial y no concurrente.
- Requiere oMLX v0.8.10.dev1 o posterior; la version 0.8.9 no soporta la cabeza especulativa y no se ha probado en otros motores.
- Los datos de evaluacion provienen del autor y de conjuntos privados, con una sola ejecucion por celda; no hay verificacion independiente ni benchmarks publicos.
- Licencia tencent-hy-license: consultar el archivo LICENSE del repositorio y el del modelo base antes de uso comercial.
- Consumo de memoria unificado de 182-187 GiB: requiere hardware de al menos 256 GB, inviable en equipos de consumo.
- El recuento de parametros es el de pesos logicos declarados por el autor, no una estimacion de inferencia; los datos de activos por token no se han facilitado.

## Enlaces
- Repositorio HF: https://huggingface.co/ady0402/Hy4.1-flash-DERISKED-oQ6e-mtp
- Modelo base: https://huggingface.co/Blackfrost-Research/Hy4.1-flash-DERISKED
- Modelo upstream: https://huggingface.co/tencent/Hy4.1-flash
- Motor oMLX: https://github.com/jundot/omlx
- Comparativa citada en la model card: https://huggingface.co/ady0402/Agent-Venus-125BA6B-abliterated-oQ6e-mtp
