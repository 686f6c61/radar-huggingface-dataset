# minkhoaa/langfens-mdd-koel0-18k-v2

## Resumen

Langfens MDD (Koel0 18K v2) es un sistema de deteccion de errores de pronunciacion (mispronunciation detection and diagnosis, MDD) para ingles hablado, desarrollado por el equipo de investigacion Langfens (`minkhoaa`) como parte de su proyecto de tesis de grado (KLTN0127, RQ1). El modelo toma audio mono de 16 kHz junto con una secuencia de referencia de fonemas ARPAbet y devuelve, para cada fonema de referencia, una decision de alerta (sustitucion u omision) y, para cada hueco entre fonemas, una decision de insercion.

Tecnicamente se apoya en el backbone acustico Koel0 (`KoelLabs/xlsr-english-01`, basado en wav2vec2/XLS-R) congelado, sobre el que se anaden cabezas de clasificacion de secuencia (Conformer de anchura 384 o capas superiores del encoder) y un pipeline de alineamiento CTC-Viterbi con umbrales de decision fijos. El repositorio publica dos checkpoints seleccionables (unos 111 MB y 430 MB, sin incluir el modelo base) y un manifiesto SHA-256 de 16 archivos.

Su relevancia actual radica en que aborda una tarea especifica de evaluacion de pronunciacion para aprendizaje asistido por ordenador (CALL) con hablantes de acento vietnamita, un nicho poco cubierto por los modelos generalistas de reconocimiento de voz. No es un reconocedor de voz autonomo ni un modelo de `transformers.pipeline`: requiere pesos base con acceso restringido, extraccion de caracteristicas, codigo de alineamiento y decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone acustico wav2vec2/XLS-R (Koel0) congelado + cabeza Conformer (anchura 384) o capas superiores del encoder 16-23 con cabeza conjunta |
| Parametros totales | No disponible (el checkpoint Conformer ocupa 111,31 MB; el E2E U16, 430,18 MB, sin contar el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio de 16 kHz con alineamiento CTC-Viterbi sobre la secuencia de referencia) |
| Tipos de cuantizacion | No disponible (checkpoints en fp32) |
| Idiomas soportados | Ingles (hablantes con acento vietnamita); tags del repositorio: en, vi |
| Licencia | other (revisar terminos del modelo base con acceso restringido) |
| Formato de pesos | PyTorch `.pt` (checkpoints de cabezas); modelo base en `safetensors` |

## Arquitectura y entrenamiento

El sistema combina un backbone acustico Koel0 derivado de wav2vec2/XLS-R (`KoelLabs/xlsr-english-01`, revision `67d248e15989203d3538ae04e8d2cf44f5b3edad`, con acceso restringido) que permanece congelado en la variante por defecto. Sobre sus caracteristicas se aplica alineamiento CTC-Viterbi contra una secuencia ordenada de fonemas del inventario ARPAbet de 39 telefonos, seguido de clasificacion de secuencia con una cabeza Conformer de anchura 384 entrenada con tres semillas (42, 137 y 2026).

El checkpoint alternativo `p2b_e2e_u16` entrena las capas superiores del encoder (16-23), la normalizacion final y una cabeza conjunta. Los tags del repositorio indican uso de destilacion de conocimiento y de la tecnica noisy student. La model card menciona un inventario de checkpoints adicionales (U12, BiGRU, Interleaved y cinco checkpoints de investigacion multi-backbone) que no son motores seleccionables en el worker integrado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Deteccion de sustituciones, omisiones e inserciones en ingles hablado respecto a una pronunciacion de referencia.
- Clasificacion por fonema: para N fonemas de referencia, N decisiones objetivo (`C`, `S`, `O`) y N+1 decisiones de hueco (`N`, `I`).
- Evaluacion de pronunciacion para lectura guiada (prompted reading) y investigacion fonetica.
- Procesamiento de audio mono a 16 kHz con normalizacion de onda y extraccion de caracteristicas Koel0.
- Alineamiento CTC-Viterbi integrado en el pipeline de inferencia.
- Politica de decision fija (Watchdog430) con umbrales y calibracion de temperatura y sesgo para los huecos.
- Capacidad de abstenerse de dar feedback cuando el alineamiento o la cobertura son insuficientes.
- No es un reconocedor de voz autonomo: requiere una fuente externa de lexico o grapheme-to-phoneme para convertir texto en fonemas.

## Casos de uso

- Evaluacion de pronunciacion en aplicaciones CALL: el modelo compara la lectura del alumno con la secuencia de fonemas esperada y emite alertas por fonema, lo que permite generar feedback localizado en lugar de una nota global.
- Deteccion de errores tipicos de hablantes vietnamitas de ingles: el entrenamiento orientado a acento vietnamita lo hace adecuado para tutoria focalizada en confusiones foneticas frecuentes de ese colectivo.
- Investigacion fonetica y analisis de corpus: permite anotar automaticamente sustituciones, omisiones e inserciones sobre grabaciones de lectura para estudios de adquisicion de segunda lengua.
- Revision asistida por profesores: las alertas actuan como senal para revisar manualmente el audio, no como veredicto automatico, lo que encaja en flujos de correccion semiautomatica.
- Integracion en servicios de evaluacion con worker dedicado: el proyecto integrado (Langfens AI-service, Aspire y Compose) selecciona el motor mediante `PRONUNCIATION_ENGINE=p2b_prod_conformer` o `p2b_e2e_u16` y detiene la inicializacion si falta o no coincide el artefacto.
- Sistemas de practica de lectura con feedback selectivo: la capacidad de omitir feedback cuando la cobertura es insuficiente evita falsos positivos en audio ruidoso o lecturas incompletas.
- Control de calidad de datasets de habla: deteccion de inserciones y omisiones para filtrar grabaciones que no siguen el guion de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint `p2b_e2e_u16` produce menos alertas en habla nativa pero menor F1 de insercion en "Held-6", sin cifras concretas. Los umbrales de la politica Watchdog430 son puntos de operacion, no estimaciones de precision diagnostica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los checkpoints de cabeza ocupan 111,31 MB (Conformer) y 430,18 MB (E2E U16) en fp32, a los que hay que sumar el backbone Koel0 completo, no incluido en el repositorio.
- GPU recomendadas: no disponible. Al tratarse de un backbone tipo wav2vec2/XLS-R con cabeza Conformer de anchura 384, es previsible que quepa en GPU consumer, aunque no se confirma en la informacion proporcionada.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no es compatible con `transformers.pipeline` ni con llama.cpp/Ollama (no es un modelo de lenguaje). Requiere el codigo de extraccion de caracteristicas, alineamiento CTC-Viterbi, clasificador y decodificacion del proyecto Langfens, mas los pesos base de KoelLabs con acceso restringido.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, la tarea MDD se aborda habitualmente con modelos acusticos tipo wav2vec2/GOP (goodness of pronunciation) o sistemas CTC sobre corpus como L2-ARCTIC, pero no se dispone de cifras de este modelo ni de alternativas concretas para establecer una comparativa numerica.

## Limitaciones y advertencias

- Un flag es un motivo para revisar el audio, no prueba de que el hablante haya cometido un error; los umbrales son puntos de operacion, no medidas de precision diagnostica.
- Una alerta de sustitucion no identifica el sonido realmente producido.
- Las posiciones no evaluadas no deben considerarse correctas por defecto.
- No es un reconocedor de voz autonomo ni un modelo de `transformers.pipeline` desplegable directamente; el tag de tarea del Hub es aproximado.
- Requiere el modelo base `KoelLabs/xlsr-english-01` con acceso restringido y revision fijada; el backbone completo no esta incluido en el repositorio.
- Requiere un lexico o componente grapheme-to-phoneme externo para convertir texto en la secuencia de referencia.
- La licencia es "other": hay que revisar los terminos del modelo base y del proyecto antes de cualquier uso comercial.
- El proyecto esta orientado a lectura guiada y investigacion de pronunciacion; no debe usarse para asignar bandas IELTS.
- Los resultados de ensembles mayores no deben atribuirse a la cabeza por defecto.
- El estado de integracion descrito corresponde a la configuracion del proyecto, no a un despliegue en produccion verificado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura fuera del ingles con acento vietnamita.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/minkhoaa/langfens-mdd-koel0-18k-v2
- Revision fijada del release original: https://huggingface.co/minkhoaa/langfens-mdd-koel0-18k-v2/tree/3763ecfae34e38ec8b84ac23f91f14f919882f8d
- Manifiesto de sumas SHA-256: https://huggingface.co/minkhoaa/langfens-mdd-koel0-18k-v2/blob/3763ecfae34e38ec8b84ac23f91f14f919882f8d/SHA256SUMS.txt
- Inventario de checkpoints y presets: https://huggingface.co/minkhoaa/langfens-mdd-koel0-18k-v2/blob/3763ecfae34e38ec8b84ac23f91f14f919882f8d/config.json
- Modelo base: https://huggingface.co/KoelLabs/xlsr-english-01
