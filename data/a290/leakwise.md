# a290/leakwise

## Resumen

Leakwise es un clasificador de texto basado en ModernBERT-base, desarrollado por el usuario a290, disenado para detectar credenciales reales (claves API, tokens, contrasenas) en lineas de codigo y ficheros de texto. Forma parte del proyecto open source leakwise, una herramienta CLI de escaneo de secretos que preselecciona lineas candidatas y las pasa a este modelo para su clasificacion final.

El repositorio incluye dos variantes: una version "accurate" basada en un fine-tune completo de ModernBERT-base (149,6 millones de parametros, formato PyTorch) y una version "fast" basada en las primeras 6 capas de Ettin-32M (27 millones de parametros, ONNX int8 para CPU), complementada con un prefiltro lineal de regresion logistica sobre n-gramas de caracteres. La version fast es la opcion por defecto desde la release 0.4.0.

El modelo es relevante porque aborda un problema practico de seguridad: los escaneres clasicos basados en expresiones regulares (gitleaks, detect-secrets) tienen tasas de falsos positivos muy altas en informes de issues, mientras que leakwise combina un detector neuronal ligero con un prefiltro eficiente, logrando F1 de 0,778 en CredData y 0,871 en informes de issues con tiempos de escaneo de 8 a 105 segundos en 8 nucleos de CPU. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para la version accurate; primeras 6 capas de Ettin-32M (encoder) para la version fast |
| Parametros totales | 149.606.402 (version accurate, ModernBERT-base); 27 millones (version fast, Ettin-32M truncado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (accurate); 64 tokens (fast) |
| Tipos de cuantizacion | int8 (ONNX, version fast); pesos PyTorch sin cuantizar (version accurate) |
| Idiomas soportados | no disponible (el modelo clasifica codigo y texto; no se especifican idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (int8) |

## Arquitectura y entrenamiento

La version accurate es un fine-tune de answerdotai/ModernBERT-base (transformer encoder con atencion bidireccional) entrenado durante 1 epoca con batch 16, learning rate 3e-5 y secuencias de 128 tokens. La version fast utiliza las primeras 6 de las 10 capas de jhu-clsp/ettin-encoder-32m, entrenada 3 epocas sobre 500.000 lineas con secuencias de 64 tokens, con un objetivo de entrenamiento mixto: 30% etiquetas duras y 70% las puntuaciones del modelo accurate (destilacion). El prefiltro `quick.npz` es una regresion logistica sobre n-gramas de caracteres y palabras hasheadas.

Los datos de entrenamiento provienen de CredData (Apache 2.0, dividido por repositorio 70/10/20) y del split de entrenamiento del dataset de informes de issues alojado en Zenodo (CC BY 4.0). Los splits de validacion y test nunca se usaron en entrenamiento. El fichero `leakwise.json` contiene umbrales separados para codigo y para ficheros de prosa (Markdown, texto), elegidos exclusivamente sobre los conjuntos de validacion.

## Capacidades

- Clasificacion binaria de lineas de codigo o texto para determinar si contienen una credencial real.
- Deteccion de secretos en codigo fuente y en ficheros de prosa (Markdown, texto plano).
- Prefiltrado rapido de lineas candidatas mediante regresion logistica sobre n-gramas (version fast).
- Inferencia en CPU con ONNX int8 (version fast) o en GPU/CPU con PyTorch (version accurate).
- Umbrales diferenciados por tipo de fichero (codigo frente a prosa).
- Integracion con la herramienta leakwise CLI, que gestiona la seleccion de candidatos y la descarga versionada de pesos.
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Integracion en pipelines de CI/CD para evitar la fuga de credenciales: el modelo clasifica lineas candidatas detectadas por el prefiltro y permite bloquear commits o pull requests que contengan secretos reales antes de que lleguen a produccion.
- Escaneo de historicos de repositorios Git: la version fast procesa repositorios completos en 8 a 105 segundos en 8 nucleos de CPU, lo que permite auditar historicos extensos sin GPU.
- Analisis de informes de issues y tickets: el modelo obtiene F1 de 0,871 en el split de informes de issues, muy por encima de gitleaks (0,741) y detect-secrets (0,368), lo que lo hace adecuado para triaje automatizado de reportes de seguridad.
- Revision de documentacion tecnica y ficheros Markdown: los umbrales separados para prosa permiten detectar secretos pegados en READMEs, guias o notas sin disparar falsos positivos excesivos.
- Auditoria de codigo de terceros antes de su adopcion: el modelo clasifica lineas candidatas en repositorios externos para identificar credenciales hardcodeadas en dependencias o ejemplos.
- Complemento a escaneres de proveedor (GitHub Secret Scanning, GitLab): el modelo se usa como segunda capa de verificacion para reducir falsos positivos en alertas generadas por escaneres basados en reglas.
- Formacion y concienciacion en seguridad: la herramienta leakwise con este modelo permite a equipos de desarrollo ejecutar escaneos locales rapidos (8 segundos en el conjunto wild) sin enviar codigo a servicios externos.

## Benchmarks y rendimiento

Resultados de F1 en tres conjuntos de test held-out (intervalos bootstrap al 95%), con todo lo visto en entrenamiento o validacion eliminado; escaneos completos en 8 nucleos de CPU:

| Escaner | CredData | Informes de issues | Informes de issues, wild |
|---|---|---|---|
| leakwise 0.4.0 fast | 0,778 (0,73-0,83), 105 s | 0,871 (0,85-0,89), 38 s | 0,657 (0,51-0,77), 8 s |
| CredSweeper 1.20.2 (ML reentrenado en CredData) | 0,965, 169 s | 0,503, 86 s | 0,077, 16 s |
| Betterleaks 1.10.1 | 0,615, 3 s | 0,692, 7 s | 0,630, 2 s |
| gitleaks 8.30.1 | 0,409, 7 s | 0,741, 8 s | 0,604, 3 s |
| detect-secrets 1.5.0 | 0,435, 77 s | 0,368, 27 s | 0,167, 6 s |

Conjuntos de test: 108 repositorios de CredData (3.035 secretos, metrica por secreto); split de test de informes de issues (4.791 issues, 656 secretos) y split wild (1.334 issues, 25 secretos) de https://zenodo.org/records/17430336, metrica por candidato. El conjunto wild solo tiene 25 secretos reales, por lo que leakwise, Betterleaks y gitleaks estan empatados en esa metrica.

## Requisitos de hardware

- Version fast (ONNX int8, 27M parametros): disenada para ejecucion en CPU; no requiere GPU. El escaneo completo de CredData (108 repositorios) tarda 105 segundos en 8 nucleos de CPU.
- Version accurate (ModernBERT-base, 149,6M parametros, PyTorch): cabe en cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, etc.) en fp16; en CPU es viable pero mas lenta que la version fast.
- Despliegue: transformers (version accurate), ONNX Runtime (version fast), text-embeddings-inference (segun tags del Hub), endpoints compatibles.
- Latencia estimada: no disponible de forma aislada; los tiempos de escaneo completos del benchmark (8 s a 105 s en 8 nucleos) dan una idea del throughput agregado.
- No se recomienda GPU de datacenter (A100, H100) para este modelo: el cuello de botella es el volumen de lineas a clasificar, no el calculo por linea.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1 CredData | F1 issues | Licencia |
|---|---|---|---|---|---|---|
| leakwise 0.4.0 fast | Clasificador de secretos (encoder) | 27M | 64 tokens | 0,778 | 0,871 | Apache 2.0 |
| CredSweeper 1.20.2 (ML) | Clasificador de secretos | no disponible | no disponible | 0,965 | 0,503 | MIT (herramienta) |
| Betterleaks 1.10.1 | Escaner basado en reglas/ML | no disponible | no disponible | 0,615 | 0,692 | no disponible |
| gitleaks 8.30.1 | Escaner basado en reglas | no disponible | no disponible | 0,409 | 0,741 | MIT |
| detect-secrets 1.5.0 | Escaner basado en reglas/entropia | no disponible | no disponible | 0,435 | 0,368 | Apache 2.0 |

Nota: los competidores no son modelos de lenguaje comparables en arquitectura, sino escaneres de secretos; la comparativa se hace en terminos de tarea (deteccion de credenciales) y no de parametros. CredSweeper con ML reentrenado en CredData supera a leakwise en CredData (0,965 frente a 0,778) pero cae a 0,503 en informes de issues y 0,077 en wild, mientras que leakwise mantiene un rendimiento mas equilibrado entre dominios.

## Limitaciones y advertencias

- El modelo pierde entre un 15% y un 25% de los secretos reales, segun la propia model card.
- En textos con muy pocos secretos reales, mas de la mitad de los hallazgos pueden ser falsos positivos, a menudo UUIDs y hashes.
- Debe usarse junto a escaneo de secretos del lado del proveedor (GitHub, GitLab), no como unica capa de defensa.
- La version fast esta limitada a 64 tokens de contexto y la accurate a 128 tokens; lineas o fragmentos mas largos pueden truncarse.
- El conjunto wild de evaluacion solo contiene 25 secretos reales, por lo que las metricas en ese dominio tienen intervalos de confianza amplios (0,51-0,77) y no permiten diferenciar claramente leakwise de Betterleaks o gitleaks.
- No se especifican los idiomas soportados; el modelo esta entrenado sobre codigo y texto en ingles principalmente (CredData y el dataset de issues), por lo que su rendimiento en documentacion en otros idiomas no esta caracterizado.
- El modelo es un clasificador binario, no genera texto ni explica sus decisiones; la interpretabilidad de los falsos positivos y negativos queda limitada a la salida de probabilidad.
- Los umbrales de decision (`leakwise.json`) estan calibrados sobre los conjuntos de validacion del autor; en dominios muy distintos pueden requerir recalibracion.

## Enlaces

- Hugging Face: https://huggingface.co/a290/leakwise
- Repositorio leakwise: https://github.com/Eh290/leakwise
- Dataset de informes de issues (Zenodo): https://zenodo.org/records/17430336
- Modelo base accurate: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo base fast: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset CredData: https://huggingface.co/datasets/Samsung/CredData
