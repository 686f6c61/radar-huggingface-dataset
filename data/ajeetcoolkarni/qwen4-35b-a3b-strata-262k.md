# ajeetcoolkarni/Qwen4-35B-A3B-Strata-262K

## Resumen

Qwen4-35B-A3B-Strata-262K es un empaquetado de inferencia publicado por el usuario ajeetcoolkarni sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con 32.212.254.720 parámetros totales. No se trata de un checkpoint reentrenado, sino de una distribución derivada que incluye motores de inferencia propios (strata-lo14 y strata-hi20b), pesos GGUF con empaquetado personalizado y bancos de expertos residuales, todo orientado a ejecutar el modelo con 262.144 tokens de contexto.

La relevancia del paquete radica en su enfoque de despliegue: ofrece dos perfiles (LOW y HIGH) con presupuestos de memoria simulados de 15 GiB y 18 GiB de banda de memoria del sistema, y binarios multi-arquitectura que cubren Ampere/A100 (sm_80), RTX 30 (sm_86), RTX 40 (sm_89) y RTX 50 (sm_120). El repositorio ocupa 53,3 GB e incluye un instalador `ep03.py` que descarga y verifica todos los artefactos.

La licencia es "other", sin idiomas declarados en los metadatos del Hub, y el pipeline no está disponible. El modelo está pensado para razonamiento con una reserva de 92.000 posiciones de finalización dentro de la ventana de contexto (80.000 para razonamiento y 12.000 para respuesta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B; empaquetado GGUF personalizado con bancos de expertos residuales |
| Parametros totales | 32.212.254.720 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (con reserva de 92.000 posiciones de finalizacion: 80.000 de razonamiento + 12.000 de respuesta) |
| Tipos de cuantizacion | IQ2_XXS (banco residual LOW), Q2_K (banco residual HIGH), Q8_0 (tronco HIGH), q4_0 (KV LOW), q8_0 (KV HIGH) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (con empaquetado Strata/Polystrata propio) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura Mixture-of-Experts de Qwen con algo más de 32.000 millones de parámetros totales. Este repositorio no entrena un checkpoint nuevo: redistribuye los pesos del modelo base en un formato GGUF propietario denominado Strata/Polystrata, acompañado de bancos de expertos residuales y de dos motores de inferencia compilados específicamente para esta release.

Cada perfil combina un tronco y un banco residual en cuantizaciones distintas. El perfil LOW usa un tronco contiguo V3 con banco residual IQ2_XXS y KV en q4_0, con una banda de memoria simulada de 15 GiB. El perfil HIGH usa expertos GSQ, tronco Q8_0, banco residual Q2_K y KV en q8_0, con 18 GiB de banda simulada. Los binarios `strata-lo14` y `strata-hi20b` se recompilaron como fatbins multi-arquitectura (97 cubins y 24 módulos PTX embebidos cada uno) para cubrir sm_80, sm_86, sm_89 y sm_120. El runtime EP03 sirve una única petición a la vez (n=1) como endpoint de chat completion no streaming, autenticado con bearer y ligado a loopback. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto con modo de razonamiento de alto esfuerzo, con reserva explícita de 80.000 posiciones para razonamiento y 12.000 para la respuesta final.
- Ventana de contexto de 262.144 tokens, adecuada para documentos extensos y conversaciones de muchos turnos.
- Empaquetado GGUF con cuantizaciones agresivas (IQ2_XXS, Q2_K) para reducir el consumo de memoria.
- Ejecución en GPU NVIDIA de compute capability 8.0 o superior mediante motores propios multi-arquitectura.
- Endpoint local de chat completion con autenticación bearer, pensado para uso en loopback.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento sobre documentos largos: con 262.144 tokens de contexto, el modelo puede ingerir informes técnicos, contratos o bases de código completas y razonar sobre ellas en una sola pasada, reservando hasta 80.000 posiciones para la cadena de razonamiento.
- Asistente local de desarrollo en estación de trabajo: el perfil LOW (15 GiB de banda simulada) permite ejecutar el modelo en una GPU de 16 GiB como la RTX 5070 Ti, sirviendo un endpoint de chat en loopback para consultas de código y explicaciones técnicas sin salida a la nube.
- Análisis de registros y trazas extensas: la ventana de 262K tokens permite cargar ficheros de log o trazas de sistema completos y pedir resúmenes o detección de anomalías con contexto íntegro.
- Evaluación de razonamiento en entornos aislados: el instalador `ep03.py` verifica hashes SHA-256 y descarga artefactos desde una revisión inmutable, lo que facilita reproducir experimentos de razonamiento en máquinas sin acceso a Hugging Face tras la descarga inicial.
- Prototipado de agentes de un solo hilo: el runtime EP03 sirve una petición cada vez (n=1) con razonamiento retenido de alto esfuerzo, adecuado para pipelines secuenciales donde la latencia importa menos que la profundidad del razonamiento.
- Despliegue en clústeres con A100 o RTX 30/40/50: los fatbins multi-arquitectura permiten usar el mismo binario en sm_80, sm_86, sm_89 y sm_120, simplificando la gestión de imágenes en flotas heterogéneas.
- Investigación sobre cuantización extrema: los perfiles LOW y HIGH con bancos residuales IQ2_XXS y Q2_K sirven para estudiar el impacto de cuantizaciones de 2 bits en modelos MoE de 32B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el perfil LOW declara una banda de memoria simulada de 15 GiB y el HIGH de 18 GiB; el autor reporta pruebas en una GPU de 16 GiB (RTX 5070 Ti) para ambos perfiles.
- GPU recomendadas: NVIDIA con compute capability 8.0 o superior. Los binarios incluyen imágenes para Ampere/A100 (sm_80), RTX 30 (sm_86), RTX 40 (sm_89) y RTX 50 (sm_120, más PTX compute_120).
- Cabe en GPU de consumo: sí, en RTX 5070 Ti de 16 GiB según las pruebas del autor; el perfil HIGH con 18 GiB de banda simulada requiere gestión de memoria del sistema.
- Espacio en disco: al menos 36 GiB libres para LOW y 38 GiB para HIGH en el sistema de ficheros del directorio home; el repositorio completo ocupa 53,3 GB.
- Requisitos de software: Linux x86_64 con glibc >= 2.38 y GLIBCXX_3.4.32 (probado en Ubuntu 24.04), CPython 3.10–3.13 con venv, driver NVIDIA con libcuda.so.1 (probado en 595.112.07) y CUDA 13 runtime (libcudart.so.13, libcublas.so.13).
- Opciones de despliegue: motores propios `strata-lo14` y `strata-hi20b` distribuidos en el repositorio, lanzados mediante `ep03.py`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el runtime sirve una petición a la vez (n=1) y no es streaming.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Strata-262K | 32.212.254.720 | 262.144 | other | GGUF con motores propios |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base Qwen/Qwen4-35B-A3B, del que este repositorio deriva. No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas de uso comercial no están detalladas en la información disponible; es necesario consultar el fichero de licencia del repositorio antes de un despliegue en producción.
- No es un GGUF estándar: el autor advierte explícitamente de que no es un "stock drop-in GGUF set" y de que deben usarse conjuntamente el motor, el modelo y el banco residual correspondientes.
- Runtime limitado: sirve una sola petición a la vez (n=1), sin streaming, lo que restringe su uso a cargas secuenciales.
- Compatibilidad restringida: solo Linux x86_64 con glibc >= 2.38, CUDA 13 y GPU NVIDIA sm_80 o superior; no hay soporte para macOS, Windows ni GPU AMD.
- Alcance de la validación: el autor indica que la cualificación se limitó a un contenedor Ubuntu 24.04 limpio y a sesiones interactivas en una RTX 5070 Ti; no es una prueba completa de descarga en frío de todos los GGUF ni de generación a ventana completa.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no declarados en los metadatos del Hub.
- El instalador `ep03.py` descarga y ejecuta binarios y wheels desde terceros; conviene verificar el SHA-256 publicado antes de ejecutarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ajeetcoolkarni/Qwen4-35B-A3B-Strata-262K
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión inmutable de la release: https://huggingface.co/ajeetcoolkarni/Qwen4-35B-A3B-Strata-262K/tree/3fa9737352522f3268ef4ecf3c17e90b7ce1f2a6
- Instalador: https://huggingface.co/ajeetcoolkarni/Qwen4-35B-A3B-Strata-262K/resolve/main/ep03.py
- Instrucciones del runtime: runtime/README.md (dentro del repositorio)
- Vídeo explicativo (YouTube, 10 min): https://youtu.be/1cXJxAHDPFc
- Vista previa corta: https://youtube.com/shorts/8eUleY2D5Kw
