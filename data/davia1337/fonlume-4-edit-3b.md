# davia1337/FonLume-4-Edit-3B

## Resumen

FonLume 4 Edit 3B es un modelo experimental de edición de dictado desarrollado por el usuario davia1337 (perfil de GitHub davi-1337), construido como un adaptador sobre el modelo base Nanbeige/Nanbeige4.3-3B. Su función es recibir una transcripción de voz (dictado) junto con las correcciones del hablante y devolver un borrador limpio en el mismo idioma, en lugar de limitarse a transcribir literalmente. Está orientado a portugués de Brasil e inglés, y forma parte de una familia más amplia (FonLume 4) que incluye un adaptador de reconocimiento de voz (FonLume-4-ASR-2B).

El modelo emplea una arquitectura de transformer recurrente: el backbone congelado de Nanbeige4.3-3B (3B parámetros) atraviesa 22 bloques físicos dos veces, con 24 offsets densos de K y V aprendidos en los últimos 12 bloques y una cabeza lineal de tres clases que decide el enrutado. Además del generador, el repositorio incluye un clasificador que puede preservar la entrada exactamente y un verificador léxico que detecta pasajes omitidos antes de aceptar una reescritura.

Es relevante porque aborda un problema práctico poco cubierto: convertir dictados con autocorrecciones del hablante ("mañana a las nueve, digo, a las diez") en texto final, manteniendo el idioma y evitando tanto la sobre-edición como las omisiones. El modelo se distribuye en formato MLX para Apple Silicon, con licencia Apache 2.0, y su autor publica un informe técnico y scripts de verificación de las métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (backbone Nanbeige4.3-3B congelado, dos pasadas por 22 bloques, offsets K/V aprendidos y cabeza de enrutado) |
| Parametros totales | 3B (modelo base); el adaptador añade 24 offsets densos de K y V en los últimos 12 bloques y una cabeza lineal de tres clases |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) en la demo; BF16 en la evaluación con A100 |
| Idiomas soportados | Portugues de Brasil (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria mlx); requiere el loader enlazado, no compatible con cargadores PEFT estándar |

## Arquitectura y entrenamiento

El modelo parte del backbone congelado Nanbeige4.3-3B, que se recorre dos veces atravesando 22 bloques físicos. Sobre ese backbone se aprenden 24 offsets densos de K y V en los últimos 12 bloques, más una cabeza lineal de tres clases que decide el comportamiento de enrutado (preservar, editar o generar). Ambas pasadas reciben gradientes. Con un 15 % de probabilidad, un ejemplo omite los offsets aprendidos durante una pasada, con máscaras independientes entre pasadas; el autor describe esta técnica como una adaptación de la idea de Loop Dropout (arXiv:2609.34218) al caso denso.

El entrenamiento utiliza varios datasets del propio autor: davia1337/FonLume-4-Contrast, davia1337/FonLume-4-Cadence, davia1337/NexoCorpus, davia1337/Fonlume-3-Messages y davia1337/Fonlume-3-Field-Messages. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La innovación destacable es el sistema de enrutado con verificación léxica: un clasificador puede conservar la entrada sin cambios y un verificador posterior comprueba si faltan pasajes del original antes de aceptar una reescritura, lo que reduce drásticamente las omisiones en mensajes largos.

## Capacidades

- Edición de dictado: recibe una transcripción con correcciones del hablante y devuelve un borrador limpio en el mismo idioma.
- Enrutado con preservación: un clasificador puede devolver la entrada exactamente sin modificar cuando no hay correcciones que aplicar.
- Verificación de omisiones: un verificador léxico detecta palabras comunes ausentes entre entrada y referencia antes de aceptar una reescritura.
- Procesamiento bilingüe: portugués de Brasil e inglés, con pruebas internas de transferencia entre idiomas y prompts mixtos.
- Manejo de comandos de dictado: interpreta instrucciones habladas como "nova linha" para insertar saltos de línea.
- Generación de texto en general: hereda las capacidades del backbone Nanbeige4.3-3B, aunque no se documentan en la información disponible.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en este adaptador (el audio corresponde al adaptador separado FonLume-4-ASR-2B).

## Casos de uso

- Limpieza de dictados en portugués de Brasil: el modelo transforma transcripciones con autocorrecciones ("na terça, quer dizer, na quinta") en texto final coherente, manteniendo el idioma de origen. Es adecuado porque está entrenado específicamente sobre pares de dictado y corrección en ese idioma.
- Edición de dictados en inglés: aplica el mismo proceso a transcripciones en inglés, con pruebas internas de transferencia entre idiomas que muestran un rendimiento comparable en ediciones exactas (54 en ambos casos en la prueba de 72 pares).
- Integración en herramientas de escritura por voz en macOS: al distribuirse en formato MLX, puede ejecutarse localmente en Apple Silicon dentro de aplicaciones de dictado, sin enviar datos a la nube.
- Post-procesado de mensajes largos: el verificador léxico evita que las reescrituras omitan pasajes del original, un fallo crítico en mensajes extensos (en la evaluación, siete fallos de mensajes largos concentraban 1.863 de las 2.229 palabras omitidas).
- Preservación de mensajes ya limpios: el clasificador de enrutado conserva intacta la entrada cuando no hay correcciones, útil en pipelines donde la mayoría de dictados ya son correctos (164 de 184 mensajes limpios preservados en la evaluación pública).
- Normalización de comandos de dictado: interpreta instrucciones habladas como "nova linha" y las convierte en saltos de línea en lugar de imprimirlas literalmente, un error que la mezcla de entrenamiento anterior cometía.
- Evaluación y desarrollo de adaptadores sobre backbones congelados: el enfoque de offsets K/V aprendidos con Loop Dropout puede servir de referencia para investigadores que adapten modelos existentes a tareas de edición estructurada.

## Benchmarks y rendimiento

Evaluación sobre los 374 ejemplos públicos del dataset Dictation Cleanup (inferencia BF16 en ocho A100, generación greedy):

| Sistema | Ediciones exactas / 190 | Preservados / 184 | Avisos / 374 | Palabras omitidas |
|---|---:|---:|---:|---:|
| Copiar entrada | 0 | 184 | 0 | 0 |
| Fonlume 3 Context C4 | 47 | 138 | 65 | 1.126 |
| FonLume 4, siempre genera | 76 | 119 | 111 | 3.952 |
| FonLume 4, enrutado | 66 | 163 | 67 | 2.229 |
| FonLume 4, enrutado y verificado | 64 | 164 | 58 | 290 |
| flow-ft (predicciones publicadas) | 90 | 164 | 36 | 292 |

El sistema enrutado original ganó 19 correcciones exactas y preservó 25 mensajes limpios más que C4, con intervalos de confianza al 95 % de [3,70; 17,39] y [7,48; 20,88] puntos porcentuales (10.000 remuestreos bootstrap). El objetivo de publicación original también exigía no aumentar los avisos, y no se cumplió. El verificador bloqueó 11 reescrituras en una repetición, costó dos correcciones exactas y redujo las omisiones de 2.229 a 290. El baseline público flow-ft sigue teniendo 26 ediciones exactas más y 22 avisos menos que el sistema verificado.

Prueba interna de transferencia bilingüe con 72 pares de prompts ficticios (base MLX de 4 bits, denominadores de 24 por fila):

| Idioma | Ediciones C4 | Ediciones FonLume 4 | Limpios C4 | Limpios FonLume 4 |
|---|---:|---:|---:|---:|
| Portugues | 16 | 16 | 22 | 24 |
| Ingles | 21 | 21 | 23 | 24 |
| Mixto | 17 | 17 | 21 | 22 |
| Total | 54 | 54 | 66 | 70 |

Ocho mejoras y ocho regresiones se cancelan; el intervalo pareado para el cambio en tasa de edición va de −11,11 a +11,11 puntos porcentuales, por lo que la muestra no permite afirmar una mejora general en edición bilingüe.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 3B parámetros; en BF16 requiere aproximadamente 6-7 GB de memoria, y en cuantización de 4 bits (MLX) alrededor de 2 GB. El repositorio ocupa 0,2 GB, lo que sugiere que contiene principalmente offsets y cabezas del adaptador, no los pesos completos del backbone.
- GPU recomendadas: la evaluación del autor se realizó en ocho A100 en BF16; para inferencia local, el formato MLX está pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- GPU de consumo: en cuantización de 4 bits cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM, aunque el flujo oficial es MLX en Mac.
- Opciones de despliegue: MLX (librería oficial del repositorio) con el loader enlazado; la demo local se ejecuta con `uv run --locked demo.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y los cargadores PEFT estándar no pueden aplicar esta disposición.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ediciones exactas / 190 | Preservados / 184 | Avisos / 374 | Licencia |
|---|---|---|---|---|---|---|
| FonLume 4 Edit 3B (enrutado y verificado) | 3B | no disponible | 64 | 164 | 58 | Apache 2.0 |
| Fonlume 3 Context C4 | no disponible | no disponible | 47 | 138 | 65 | no disponible |
| flow-ft | no disponible | no disponible | 90 | 164 | 36 | no disponible |
| Nanbeige4.3-3B (base) | 3B | no disponible | no aplica (no es editor de dictado) | no aplica | no aplica | no disponible |

La comparativa se limita a los sistemas evaluados por el propio autor en el dataset Dictation Cleanup. No se dispone de datos de benchmarks de modelos de edición de dictado de terceros en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe explícitamente como experimental y recomienda revisar el borrador antes de copiarlo.
- Omisiones en mensajes largos: el verificador léxico mitiga pero no elimina las omisiones; en la evaluación quedaron 290 palabras omitidas frente a 292 del baseline flow-ft.
- El verificador se diseñó tras observar los fallos del conjunto de test, por lo que la comparación con verificación es exploratoria y no una validación independiente.
- El verificador léxico puede penalizar paráfrasis válidas, ya que marca como aviso cualquier palabra común entre entrada y referencia que falte.
- El baseline público flow-ft supera al sistema verificado en ediciones exactas (90 frente a 64) y en avisos (36 frente a 58).
- No hay evidencia suficiente de mejora en edición bilingüe: la prueba interna de transferencia tiene intervalos que cruzan el cero.
- Dependencia de Apple Silicon y MLX: el flujo oficial no funciona con cargadores PEFT estándar ni se documentan alternativas para GPU NVIDIA en producción.
- Idiomas limitados a portugués de Brasil e inglés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero al ser un adaptador sobre Nanbeige4.3-3B conviene verificar la licencia del modelo base antes de desplegar en producción.
- Diferencias numéricas entre BF16 y 4 bits pueden cambiar decisiones de enrutado o verificación, según advierte el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/FonLume-4-Edit-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Colección FonLume 4: https://huggingface.co/collections/davia1337/fonlume-4-6b2096cc96a09ce3b5ced3a5
- Adaptador de voz: https://huggingface.co/davia1337/FonLume-4-ASR-2B
- Demo local: https://github.com/davi-1337/fonlume-3-demo
- Entrenamiento y evaluación: https://github.com/davi-1337/nexo-model/tree/main/lab/fonlume4
- Informe técnico: https://github.com/davi-1337/nexo-model/blob/main/research/fonlume4/paper.md
- Informe técnico en PDF: https://github.com/davi-1337/nexo-model/blob/main/research/fonlume4/paper.pdf
- Verificación de tablas: https://github.com/davi-1337/nexo-model/blob/main/research/fonlume4/verify.py
- Protocolo de evaluación: https://github.com/davi-1337/nexo-model/blob/main/lab/fonlume4/protocol.md
- Diagnósticos de errores: https://github.com/davi-1337/nexo-model/tree/main/lab/fonlume4/diagnostics
- Dataset Dictation Cleanup: https://github.com/AbhishekBarali/dictation-cleanup-dataset/tree/a587a62960bc40b24c717c2524d03062c9208ffa
- Paper Loop Dropout: https://arxiv.org/abs/2609.34218
