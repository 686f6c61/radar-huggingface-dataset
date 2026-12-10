# KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-oQ4e-MLX-MTP

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ4e-MLX-MTP es una distribucion cuantizada y optimizada del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por KeyAI-LLM. Se trata de un modelo de lenguaje y vision (VLM) con arquitectura Mixture of Experts (MoE) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones. La distribucion esta disenada especificamente para Apple Silicon mediante el framework MLX y la herramienta oMLX, empleando cuantizacion de 4 bits guiada por una matriz de importancia (imatrix).

El modelo base, desarrollado por BottleCap AI, parte de Qwen4-35B-A3B y aplica un ajuste orientado a la eficiencia de razonamiento: conserva buena parte de la precision del modelo original mientras reduce de forma notable la verbosidad de las trazas de pensamiento. La version que nos ocupa preserva los modulos nativos de Multi-Token Prediction (MTP), lo que habilita decodificacion especulativa dentro de los pipelines de MLX y acelera la generacion en memoria unificada de Apple.

Su relevancia actual radica en dos factores: por un lado, demuestra que es posible recortar el coste de inferencia en tareas agenticas y de codigo sin sacrificar demasiada exactitud; por otro, ofrece una via practica para ejecutar un MoE de 35.000 millones de parametros con vision en equipos Apple Silicon de gama alta, algo que con cuantizaciones menos agresivas o sin MTP resultaria mucho mas lento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (VLM) y modulo Multi-Token Prediction (MTP) |
| Parametros totales | 35.000 millones (aproximado) |
| Parametros activos | ~3.000 millones por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits) guiada por imatrix; pesos cuantizados para MLX |
| Idiomas soportados | no disponible (la model card advierte sobre generacion no inglesa) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (cuantizado oQ4e), compatible con mlx-vlm y oMLX |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts con capacidad multimodal de imagen-a-texto. La capa MoE activa alrededor de 3.000 millones de parametros por token de un total de 35.000 millones, lo que reduce el coste computacional por paso manteniendo una gran capacidad de representacion. Incorpora un cabezal de Multi-Token Prediction (MTP) que actua como mecanismo nativo de decodificacion especulativa: segun la model card, acepta aproximadamente 2,55 tokens borrador por paso, lo que se traduce en mejoras sustanciales de tokens por segundo en Apple Silicon.

El ajuste ThinkingCap del modelo base se centro en reducir la verbosidad de las trazas de razonamiento (etiquetas think) sin degradar tareas complejas. Segun los datos reportados por BottleCap AI, el ajuste recorta un 28,9% de media los tokens de salida manteniendo una precision macro del 76,7% frente al 77,9% del modelo base. La cuantizacion oQ4e de esta distribucion se calibro con una imatrix sobre llamadas a herramientas agenticas, sintaxis de codigo y espacios de tokens multimodales para proteger la precision en esos dominios. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (reasoning_effort en niveles xhigh, high y low).
- Comprension de imagenes y respuesta texto a partir de ellas (pipeline image-text-to-text).
- Generacion y analisis de codigo, con buen rendimiento reportado en SWE-bench Pro y Terminal-Bench.
- Razonamiento matematico y cientifico de nivel avanzado (GPQA-Diamond, ERQA).
- Soporte de tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y ejecucion de tareas agenticas (tau2-bench).
- Capacidades multilingues presentes pero con advertencias criticas sobre corrupcion de tokens fuera del ingles.
- Decodificacion especulativa nativa mediante MTP para acelerar la inferencia.
- Modo sin pensamiento (non-thinking) para respuestas directas con menor coste.

## Casos de uso

- Agentes de codigo en local: el modelo puede resolver tareas de modificacion de repositorios y ejecucion en terminal, con buen rendimiento en SWE-bench Pro y Terminal-Bench, ejecutandose en un Mac de gama alta sin depender de la nube.
- Asistente de desarrollo integrado en el IDE: gracias al tool calling y a la reduccion de tokens de pensamiento, encaja en flujos interactivos donde la latencia importa y el contexto de codigo es amplio.
- Analisis de capturas y diagramas tecnicos: su capacidad de vision permite interpretar imagenes de interfaces, diagramas de arquitectura o errores en pantalla y generar explicaciones o parches.
- Automatizacion de tareas agenticas multi-paso: con tau2-bench como referencia, sirve para orquestar llamadas a herramientas en entornos simulados o reales con seguimiento de instrucciones.
- Procesamiento de documentacion tecnica con imagenes: extraccion de informacion de manuales escaneados, graficos y tablas combinando vision y texto.
- Prototipado e investigacion en eficiencia de razonamiento: util para estudiar el equilibrio entre esfuerzo de pensamiento y precision, ya que expone niveles configurables de reasoning_effort.
- Despliegue de privacidad en estaciones de trabajo Apple: al ejecutarse en memoria unificada local, permite tratar datos sensibles sin salir del equipo.

## Benchmarks y rendimiento

Datos reportados por BottleCap AI comparando el modelo base Qwen4-35B-A3B con ThinkingCap-Qwen4-35B-A3B:

| Benchmark | Precision base | Precision ThinkingCap | Tokens salida base | Tokens salida ThinkingCap | Reduccion |
|---|---|---|---|---|---|
| GPQA-Diamond | 86,99 ±1,10 | 84,22 ±1,59 | 7.617 | 4.009 | 47,4% |
| RealWorldQA | 82,88 ±0,63 | 82,14 ±0,53 | 826 | 625 | 24,3% |
| ERQA | 67,19 ±0,84 | 67,05 ±0,78 | 3.798 | 2.780 | 26,8% |
| tau2-bench | 82,30 ±1,23 | 82,40 ±0,94 | 3.663 | 2.977 | 18,7% |
| Terminal-Bench 2.1 | 84,83 ±3,10 | 84,55 ±1,71 | 125.855 | 77.966 | 38,1% |
| SWE-bench Pro | 82,35 ±9,74 | 84,31 ±14,61 | 66.499 | 50.393 | 24,2% |
| DeepSWE | 59,07 ±5,32 | 52,21 ±3,64 | 138.568 | 107.377 | 22,5% |
| Media macro | 77,9% | 76,7% | 49.547 | 35.161 | 28,9% |

Comparativa de esfuerzo de pensamiento:

| Modelo y esfuerzo | Precision | Delta vs base xhigh | Tokens medios | Reduccion vs base xhigh |
|---|---|---|---|---|
| Base xhigh | 77,94% | — | 49.547 | — |
| Base high | 75,27% | -2,68 pp | 38.945 | 36,9% |
| Base low | 73,75% | -4,20 pp | 30.369 | 51,4% |
| ThinkingCap xhigh | 76,70% | -1,25 pp | 35.161 | 28,9% |
| ThinkingCap high | 74,08% | -3,87 pp | 26.095 | 56,6% |
| ThinkingCap low | 69,99% | -7,96 pp | 19.446 | 69,0% |

No se han publicado en la informacion disponible datos de rendimiento especificos de esta cuantizacion oQ4e-MLX-MTP frente al modelo sin cuantizar.

## Requisitos de hardware

- Memoria unificada minima: 18 GB (contextos estandar y resoluciones moderadas).
- Memoria unificada recomendada: 24-32 GB o mas para contextos largos, multiples imagenes y concurrencia alta.
- Plataforma: exclusivamente Apple Silicon con memoria unificada; no esta pensado para GPU NVIDIA ni AMD.
- GPU recomendadas: chips Apple M-series de gama alta (M3 Max, M4 Max, M2 Ultra o superiores); no aplica A100, H100 ni RTX 4090.
- Despliegue: MLX, mlx-vlm, oMLX (aplicacion de escritorio) y pipelines de decodificacion especulativa de MLX.
- Rendimiento: la model card menciona aproximadamente 2,55 tokens borrador aceptados por paso gracias a MTP, con aceleracion sustancial en tokens por segundo, pero no se publican cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ4e-MLX-MTP | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX para Apple Silicon | Cuantizado oQ4e, MTP, razonamiento eficiente |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | Pesos completos | Modelo base sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | Pesos completos | Modelo original sin ajuste de eficiencia |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Generacion no inglesa: con presence_penalty=1.5 (valor recomendado por Qwen) se produce corrupcion severa de tokens; en aleman y frances las fugas de caracteres extranjeros suben del 25% al 70%, y en japones las fugas de caracteres chinos o hangul se multiplican por 13,8. Es obligatorio usar presence_penalty=0.0 fuera del ingles.
- Precision ligeramente inferior al modelo base: la media macro baja del 77,9% al 76,7%, con caidas mas acusadas en DeepSWE (de 59,07 a 52,21).
- En modo de esfuerzo bajo, la precision cae hasta el 69,99%, por lo que no es adecuado para tareas complejas.
- La cuantizacion de 4 bits puede introducir perdidas adicionales de precision no cuantificadas en la model card.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: la longitud de contexto no se especifica; el rendimiento en contextos muy largos depende de la memoria unificada disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del modelo Qwen original.
- Dependencia de hardware Apple Silicon: no es portable a entornos CUDA sin reconversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-oQ4e-MLX-MTP
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Analisis comunitario sobre el bug de presence_penalty: https://x.com/bebuu_ai/status/2129860661790527731
