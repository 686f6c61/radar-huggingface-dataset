# Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-3.8bit-Mac es una cuantizacion del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma Micrinf (autor guswns531) y esta orientada especificamente a Apple Silicon: reduce los pesos de los expertos a una media de aproximadamente 3,8 bits mediante codificacion trellis, mientras que el resto de capas se mantienen en INT8. El resultado ocupa unos 41,8 GB en disco y se ejecuta en unos 24 GB de memoria en un Mac con chip M5 y 32 GB de RAM.

El modelo resuelve un problema concreto: permitir ejecutar localmente un MoE de 35B parametros totales en hardware de consumo Apple sin depender de la nube ni de GPUs dedicadas. La cuantizacion se ha calibrado por importancia segun el rendimiento en coreano, ingles y codigo, y el autor publica una comparacion detallada frente al modelo original en BF16 que muestra diferencias dentro del margen de error en la mayoria de tareas.

Es relevante ahora porque demuestra que la cuantizacion agresiva por debajo de 4 bits puede preservar la calidad de un MoE grande en tareas de razonamiento y codigo, y porque viene empaquetada con una aplicacion de escritorio (Micrinf) que gestiona la descarga y la inferencia en Metal. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer; cuantizacion trellis en expertos e INT8 en el resto de capas |
| Parametros totales | 35B (derivados del nombre del modelo base) |
| Parametros activos | 3B (derivados del sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis ~3,8 bits de media en expertos; INT8 en capas no expertas |
| Idiomas soportados | Coreano (ko) e ingles (en); tokens de chino y japones bloqueados en la salida |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de la libreria trellis (no compatible con GGUF, safetensors estandar ni otros runners) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35B parametros totales con aproximadamente 3B activos por token, lo que permite un coste de inferencia mucho menor que un modelo denso del mismo tamano. Sobre esta base, Micrinf aplica una cuantizacion post-entrenamiento en dos niveles: los pesos de los expertos se codifican con trellis a una media de 3,8 bits, con asignacion de bits escalonada por importancia medida sobre coreano, ingles y codigo; las capas restantes (atencion, embeddings, normalizaciones) se reducen a INT8.

No se dispone de informacion sobre el dataset de calibracion mas alla de que se compone de documentos en coreano, ingles y codigo (12 documentos para la medida de divergencia KL). El autor reporta que la divergencia KL de la distribucion del siguiente token frente al original es de 0,048 en coreano, 0,028 en ingles y 0,012 en codigo, y que la perplejidad en WikiText-2 pasa de 7,176 a 7,218 (+0,6 %) con una coincidencia del 91,5 % en el token mas probable. No se mencionan fases de RLHF o DPO especificas de esta cuantizacion; el modelo base ya las incorporaria.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles, con modo de pensamiento (thinking mode) opcional y modo rapido sin pensamiento activado por defecto.
- Razonamiento matematico: resultados de GSM8K del 97,3 % y MATH-500 del 91,3 % en modo pensamiento.
- Generacion y comprension de codigo: prediccion de salida de codigo (CRUXEval-O) del 96,7 % en modo pensamiento y 63,3 % sin pensamiento.
- Seguimiento de instrucciones (IFEval strict 78,8 % / loose 83,3 %).
- Conocimiento experto en coreano (KMMLU-Pro 66,0 %) e ingles (MMLU-Pro 82,0 % sin pensamiento, 84,3 % con pensamiento).
- Integracion con herramientas de desarrollo mediante la app Micrinf: conexion con Claude Code y Zed.
- Soporte de etiquetas think para activar el razonamiento extendido.
- Texto unicamente: no admite entrada de imagenes ni audio.
- Bloqueo de tokens de chino y japones en la salida, verificado en 45 preguntas que inducen caracteres chinos o kana (0 apariciones).

## Casos de uso

- Asistencia de programacion local en Mac: el modelo puede integrarse con Claude Code y Zed a traves de la app Micrinf, ofreciendo autocompletado, explicacion de codigo y prediccion de resultados de ejecucion (CRUXEval-O 96,7 %) sin enviar codigo a la nube.
- Razonamiento matematico y resolucion de problemas: con el modo pensamiento activado, sus resultados en GSM8K (97,3 %) y MATH-500 (91,3 %) lo hacen adecuado para tutoria o verificacion de calculos en entornos educativos o de ingenieria.
- Atencion al cliente en coreano e ingles: el modelo mantiene buena calidad en conocimiento experto coreano (KMMLU-Pro 66,0 %) y seguimiento de instrucciones, lo que permite construir asistentes conversacionales bilingues que corren en local.
- Procesamiento de documentacion tecnica: la baja divergencia KL en codigo (0,012) y la perplejidad contenida en WikiText-2 sugieren un comportamiento fiable en tareas de resumen y extraccion sobre textos tecnicos y repositorios.
- Desarrollo de agentes multi-paso: aunque la model card no detalla soporte explicito de function calling, el modelo base Qwen4 lo incorpora y la integracion con Claude Code sugiere uso en flujos agenticos; conviene validarlo en el entorno concreto.
- Prototipado e investigacion en privacidad: al ejecutarse completamente en local en un M5 con 32 GB, es apto para experimentos con datos sensibles que no pueden salir del dispositivo.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden usar esta ficha como referencia para comparar trellis a 3,8 bits frente a otras tecnicas (GGUF, llama.cpp, Strata) en un MoE de 35B.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando el original en BF16 (via vLLM) con la cuantizacion 3,8 bits.

Modo sin pensamiento:

| Benchmark | Original BF16 | 3.8bit |
|---|---|---|
| KMMLU-Pro (coreano, 500 preguntas) | 67,8 % | 66,0 % |
| MMLU-Pro (ingles, 500 preguntas) | 81,2 % | 82,0 % |
| IFEval (strict / loose) | 79,0 / 81,7 % | 78,8 / 83,3 % |
| CRUXEval-O (temperatura 0) | 61,8 % | 63,3 % |

Modo con pensamiento (75 preguntas x 4 muestras por benchmark):

| Benchmark | Original BF16 | 3.8bit |
|---|---|---|
| GSM8K | 96,7 % | 97,3 % |
| MATH-500 | 90,7 % | 91,3 % |
| CRUXEval-O | 96,7 % | 96,7 % |
| MMLU-Pro | 83,0 % | 84,3 % |
| Media | 91,8 % | 92,4 % (+0,7 ± 1,1) |
| CRUXEval-O (hasta 32K tokens de pensamiento) | 93,0 % | 92,1 % (−0,9 ± 2,2) |

Metricas de fidelidad: KL de la distribucion del siguiente token de 0,048 (coreano), 0,028 (ingles) y 0,012 (codigo); perplejidad WikiText-2 de 7,176 a 7,218 (+0,6 %); coincidencia top-1 del 91,5 %.

## Requisitos de hardware

- Memoria en ejecucion: aproximadamente 24 GB en un Apple M5 con 32 GB de RAM.
- Espacio en disco: unos 41,8 GB (el repo ocupa 41,8 GB; la app indica ~42 GB de descarga).
- Hardware minimo declarado: Apple M5 o posterior, 32 GB de memoria, macOS 26.
- No cabe en GPUs de consumo con menos de 24 GB de VRAM en su forma actual; la variante para Linux/CUDA existe como modelo separado (3.8bit-Cuda) y sus requisitos no se detallan en esta ficha.
- Opciones de despliegue: exclusivamente la app Micrinf v0.1.0 o superior (backend Metal). No es compatible con LM Studio, Ollama, llama.cpp ni vLLM en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-3.8bit-Mac (este) | 35B totales, ~3B activos | no disponible | Apache 2.0 | trellis, solo app Micrinf (Metal) | Cuantizacion ~3,8 bits calibrada para coreano/ingles/codigo |
| Qwen/Qwen4-35B-A3B (original BF16) | 35B totales, ~3B activos | no disponible | Apache 2.0 (segun modelo base) | safetensors, vLLM y otros | Referencia de calidad; requiere mucha mas memoria |
| Qwen4-35B-A3B-Trellis-3.8bit-Cuda | 35B totales, ~3B activos | no disponible | Apache 2.0 | trellis, Linux/CUDA | Misma cuantizacion para GPUs NVIDIA |

No se dispone de datos de benchmarks de las variantes CUDA ni del original mas alla de los publicados por el autor en esta model card.

## Limitaciones y advertencias

- Modelo solo de texto: no acepta imagenes ni audio.
- Idiomas limitados a coreano e ingles; los tokens de chino y japones se bloquean en la salida, lo que puede degradar tareas que requieran esos idiomas.
- El modo por defecto es sin pensamiento; para preguntas dificiles conviene activar el modo pensamiento, con mayor coste de latencia y tokens.
- Formato propietario: no se puede cargar en LM Studio, Ollama, llama.cpp ni otros runners estandar, lo que limita la portabilidad y crea dependencia de la app Micrinf.
- Requiere hardware Apple muy reciente (M5 o posterior) y macOS 26; no funciona en Macs con M1-M4 ni en Windows.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la model card.
- No se detallan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de la app Micrinf para despliegues en produccion.
- El autor advierte que todas las puntuaciones estan dentro del margen de error, pero las muestras son relativamente pequenas (500 preguntas o 75 x 4), por lo que diferencias inferiores a 1-2 puntos no deben interpretarse como mejoras reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante CUDA: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda
- Repositorio GitHub de Micrinf: https://github.com/Micrinf/micrinf
- Releases de la app: https://github.com/Micrinf/micrinf/releases
- Perfil del autor: https://github.com/guswns531
