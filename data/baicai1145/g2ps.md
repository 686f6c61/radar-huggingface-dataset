# baicai1145/g2pS

## Resumen

g2pS es un conjunto de tres modelos ligeros para la desambiguación de pronunciación (G2P, *grapheme-to-phoneme*) de caracteres polifónicos del mandarín, desarrollado por el usuario baicai1145 y publicado en Hugging Face. El problema que resuelve es concreto: en chino mandarín, un mismo carácter puede tener varias lecturas (por ejemplo, 行 como *hang2* o *xing2*) y la lectura correcta depende del contexto. g2pS predice el pinyin únicamente de los caracteres polifónicos, delegando el resto a un diccionario convencional como pypinyin.

La propuesta técnica es una destilación de conocimiento desde un *teacher* BERT afinado (102M parámetros) hacia tres estudiantes transformer a nivel de carácter de tamaño muy reducido: small (16,0M), tiny (4,9M) y nano (1,1M). El resultado más llamativo es que el estudiante tiny alcanza una precisión a nivel de posición del 98,22 % en el split de test de CPP con solo 9,5 MB de pesos en fp16, es decir, una relación precisión-por-byte muy alta.

La relevancia práctica está en el despliegue: la inferencia se ejecuta con numpy puro, sin torch, sin onnxruntime y sin extensiones compiladas, lo que permite correr el modelo en Raspberry Pi, CPUs móviles o entornos con dependencias mínimas. El repositorio ocupa 0,4 GB e incluye los pesos, el runtime y el pipeline de entrenamiento completo en PyTorch.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de carácter con RoPE, conv stem, embedding factorizado y tabla de sesgo por carácter |
| Parametros totales | small: 16,0M; tiny: 4,9M; nano: 1,1M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada típica de ~30 caracteres por frase en los ejemplos) |
| Tipos de cuantizacion | pesos almacenados en fp16; inferencia numpy con cirugía de pesos en carga (fusión embedding×proyección, escalas RMSNorm plegadas, FFN concatenadas) |
| Idiomas soportados | chino mandarín (pinyin); no disponible el resto |
| Licencia | Apache-2.0 |
| Formato de pesos | npz (fp16) + meta.pkl para inferencia; checkpoints PyTorch para reentrenamiento en `torch_weights/` |

## Arquitectura y entrenamiento

Los estudiantes son transformers a nivel de carácter con atención RoPE, un *conv stem* inicial, embedding factorizado y una tabla de sesgo de etiqueta por carácter. La variante small usa 6 capas y dimensión 384; tiny usa 5 capas y dimensión 256 con sesgo de carácter de bajo rango; nano usa 6 capas y dimensión 96 con compartición de pesos (12 capas efectivas) y una cabeza de lectura factorizada por tono y sílaba. El entrenamiento combina destilación de logits desde el teacher BERT con etiquetas duras, R-Drop, una tarea auxiliar de POS y la lectura factorizada de tono/sílaba en tiny y nano.

Los datos de entrenamiento suman aproximadamente 1M de posiciones etiquetadas manualmente (corpus CPP y CVTE, unas 916k frases) más unos 9,5M de posiciones pseudo-etiquetadas por el teacher sobre un corpus multidisciplinar de 4,3M de frases (Wikipedia-zh, noticias LCSTS, QA médica, diálogo y chino clásico), además de etiquetas verificadas por LLM para caracteres de extensión de diccionario. La tabla de candidatos cubre 852 caracteres polifónicos, fusionada de CVTE/CEDICT y diccionarios Xinhua, con normalización de ü y convención de tono ligero.

## Capacidades

- Desambiguación de pronunciación de caracteres polifónicos del mandarín, devolviendo pinyin solo para las posiciones ambiguas.
- Predicción contextual a nivel de carácter con una tabla de 852 candidatos polifónicos.
- Inferencia en numpy puro, sin dependencias de torch ni onnxruntime.
- Ejecución en CPU de gama baja, incluida Raspberry Pi y CPUs móviles.
- Interfaz de línea de comandos (`python -m g2ps.runtime models/tiny`).
- Integración con pypinyin para completar el pinyin de frase completa.
- Reentrenamiento y ajuste fino disponibles a través del pipeline PyTorch incluido.

## Casos de uso

- Síntesis de voz (TTS) en mandarín: g2pS actúa como desambiguador previo al front-end fonético, resolviendo lecturas como 银行 (*hang2*) frente a 行走 (*xing2*) antes de generar el audio.
- Reconocimiento automático de voz (ASR): normalización de transcripciones y corrección de lecturas ambiguas en el post-procesado de hipótesis.
- Aplicaciones móviles y embebidas: con 2,2 MB de pesos en nano y ~5 ms de latencia en numpy, cabe en dispositivos sin acelerador y sin runtime pesado.
- Procesamiento por lotes en servidores: small ofrece ~10 ms por frase de ~30 caracteres en CPU x86 y mejor cobertura de la cola larga (avg.pp 95,11).
- Enseñanza de chino como lengua extranjera: generación de anotaciones de pronunciación correcta en materiales didácticos y ejercicios.
- Pipelines de NLP en producción: al no requerir torch ni onnxruntime, se integra en contenedores mínimos y entornos con restricciones de dependencias.
- Búsqueda y recuperación de texto: indexación fonética de documentos chinos para motores de búsqueda o sistemas de dictado.

## Benchmarks y rendimiento

Evaluación sobre el split de test de CPP (protocolo estándar). `avg.pp` es la precisión macro-promediada por carácter sobre todos los polifónicos, sensible a la cola larga.

| Modelo | Parametros | Acc | avg.pp |
|---|---|---|---|
| baseline BERT publicado | 102M | 86,09* | 76,58 |
| teacher BERT propio | 102M | 98,70 | 96,13 |
| g2pS-small | 16,0M | 98,49 | 95,11 |
| g2pS-tiny | 4,9M | 98,51 | 94,90 |
| g2pS-nano | 1,1M | 98,41 | 94,30 |

\* checkpoint onnx v2 del baseline evaluado zero-shot sobre este split (con desviación de dominio; no fue entrenado con CPP/CVTE).

La model card indica además una precisión a nivel de posición de 98,31 (small), 98,22 (tiny) y 97,56 (nano) sobre 8.935 posiciones etiquetadas del test de CPP con el protocolo de datos v7. La precisión del runtime numpy es idéntica a la del modelo torch en fp32 (99,2/99,1/99,1 sobre una muestra de 2k del test).

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU con numpy (los pesos más grandes son 27 MB en fp16).
- GPU recomendadas: no necesarias; el modelo está diseñado para CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU (Raspberry Pi, CPUs móviles).
- Despliegue: runtime numpy propio (`g2ps/runtime.py`), CLI incluida y pipeline PyTorch para entrenamiento; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~10 ms para small y ~5 ms para tiny y nano en una frase de ~30 caracteres sobre CPU x86 convencional; el número de hilos BLAS se autoajusta por tier (1 hilo para matrices pequeñas, 8 para las mayores).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión (CPP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| g2pS-tiny | 4,9M | no disponible | 98,51 acc / 94,90 avg.pp | Apache-2.0 | Hugging Face |
| g2pS-small | 16,0M | no disponible | 98,49 acc / 95,11 avg.pp | Apache-2.0 | Hugging Face |
| teacher BERT propio | 102M | no disponible | 98,70 acc / 96,13 avg.pp | no disponible | pesos en el repo |
| baseline BERT publicado | 102M | no disponible | 86,09 acc / 76,58 avg.pp (zero-shot) | no disponible | checkpoint onnx v2 |

No se dispone de datos de otros modelos G2P de terceros en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Aproximadamente el 60 % de los errores restantes requieren conocimiento del mundo (nombres propios transliterados, lecturas clásicas, terminología rara) que no es inferible del contexto, como 斧镐 *hào* o 使持节都 *dū*.
- El modelo solo devuelve pinyin de caracteres polifónicos; para la frase completa hay que rellenar los huecos con un diccionario externo como pypinyin.
- La cobertura se limita a la tabla de 852 caracteres polifónicos; caracteres fuera de esa tabla no se resuelven.
- No se documentan sesgos conocidos ni evaluación multilingüe; el alcance es el mandarín.
- La licencia es Apache-2.0, lo que permite uso comercial, pero los corpus de entrenamiento no se redistribuyen en el repositorio.
- La latencia depende de la CPU y del tamaño de la frase; las cifras de ~5-10 ms corresponden a frases de ~30 caracteres en x86 convencional.
- El modelo está pensado como desambiguador, no como sistema G2P completo; su integración en producción requiere una capa de post-procesado con diccionario (CEDICT + 审音表) para mitigar los errores de conocimiento del mundo.

## Enlaces

- Hugging Face: https://huggingface.co/baicai1145/g2pS
- Corpus CPP: https://github.com/NeRFox/CPP
- Documentación de entrenamiento y análisis de errores: `MODEL_CARD.md` y `TRAINING.md` dentro del repositorio
- Ejemplo de inicio rápido: `examples/quickstart.py` dentro del repositorio
