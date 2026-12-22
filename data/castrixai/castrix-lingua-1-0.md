# CastrixAI/Castrix-lingua-1.0

## Resumen

Castrix-lingua-1.0 es una familia de seis modelos de lenguaje causal de 42,54 millones de parámetros entrenados desde cero por Castrix para predicción de siguiente palabra en teclados móviles, autocorrección de pulsaciones, decodificación de gestos (*swipe*) y reordenación de candidatos CJK. Cada idioma (inglés, español, alemán, francés, japonés y mandarín) cuenta con su propio modelo y vocabulario de 32.000 tokens.

No se trata de un modelo conversacional generalista, sino de un componente especializado de teclado que se ejecuta íntegramente en CPU móvil mediante un runtime en Rust sin dependencias externas. Su relevancia radica en que demuestra que un transformer decoder de 8 capas y 384 dimensiones, destilado de profesores de 206,9 M de parámetros con entrenamiento consciente de cuantización (QAT) a int8, puede ofrecer latencias de 0,40 ms por paso de palabra en un teléfono real sin llamar a ningún servidor.

El modelo se distribuye en el formato propietario `.slm` v2 (binario int8 mapeado en memoria, 42,91 MB por idioma) en lugar de `safetensors` o `transformers`, y alimenta el teclado de código abierto Castrix Scriba para Android e iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 8 capas, 384 dimensiones, GQA 6:2, QK-Norm, puerta de atención por cabeza, residual de valor en capa 0, SwiGLU, más tabla Engram de 4 hashes con memoria O(1) (`262.144 × 64`) |
| Parametros totales | 42.542.478 por idioma en despliegue (44.414.606 durante entrenamiento, antes de eliminar la cabeza MTP `t+2` de 1,87 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 palabras (recarga deslizante a 32 palabras) |
| Tipos de cuantizacion | int8 con Quantisation-Aware Training (QAT); formato `.slm` v2 mapeado en memoria |
| Idiomas soportados | Inglés (en), español (es), alemán (de), francés (fr), japonés (ja), mandarín (zh) |
| Licencia | CC BY-SA 4.0 para los pesos (el código fuente de Scriba es Apache-2.0) |
| Formato de pesos | `.slm` v2 int8 (binario propietario mapeado en memoria, 42.913.948 bytes por idioma); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

Cada modelo es un transformer decoder causal de 8 capas y 384 dimensiones con atención de consultas agrupadas (GQA 6:2), normalización QK, una puerta de atención por cabeza, una conexión residual de valor en la capa 0 y capas feed-forward SwiGLU. Adicionalmente incorpora una tabla Engram de 4 hashes con memoria O(1) de dimensiones `262.144 × 64`, que actúa como memoria asociativa de acceso constante sin coste cuadrático en la longitud de contexto. El contexto se limita a 64 palabras con recarga deslizante a 32 palabras, coherente con el caso de uso de teclado.

El entrenamiento parte de cero y utiliza destilación desde profesores personalizados de 206,9 M de parámetros, con QAT a int8 para que la exportación a `.slm` v2 mantenga la paridad numérica: la divergencia KL entre el modelo int8 exportado y PyTorch en precisión completa es de 0,0022 o inferior en los seis idiomas. Durante el entrenamiento existió una cabeza MTP `t+2` de 1,87 M de parámetros que se elimina en el artefacto desplegado. El vocabulario es de 32.000 tokens de palabra o subpalabra por idioma, con una lista corta autolormalizada de 8.192 candidatos y puntuación bajo demanda del resto (*tail*).

## Capacidades

- Predicción de siguiente palabra en teclado móvil con lista corta de 8.192 candidatos y puntuación completa del vocabulario de 32.000 tokens.
- Autocorrección de pulsaciones calibrada por idioma, con umbrales congelados y pesos de calibración específicos (`packs/{en,es,de,fr}-conf.txt`).
- Decodificación de gestos (*swipe*) mediante el emparejamiento con paquetes de listas de palabras y decodificadores calibrados (`packs/*.slp`).
- Reordenación de candidatos CJK para japonés y mandarín, con paquetes convertidores de kana y pinyin (`packs/{ja,zh}.slc`).
- Ejecución completamente local en CPU móvil con runtime en Rust sin dependencias externas y sin llamadas de red.
- Soporte multilingüe en seis idiomas mediante modelos independientes por idioma.
- No dispone de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente multi-paso.

## Casos de uso

- Teclado móvil de código abierto: integración directa en Castrix Scriba (Android e iOS) para sugerir la siguiente palabra con latencias P50 de 0,40 ms en un Galaxy Z Fold 7, sin servidor y con 1,28 MB de heap sucio.
- Autocorrección de pulsaciones en producción: el modelo corrige el 74,0 % de los errores tipográficos en 125.777 entradas simuladas en cuatro idiomas dejando intactas el 99,52 % de las palabras correctas, lo que lo hace apto para teclados que no deben molestar al usuario.
- Decodificación de gestos (*swipe*): los paquetes `.slp` emparejados con el modelo permiten resolver trazos continuos en inglés británico, inglés estadounidense, español, alemán, alemán suizo y francés.
- Entrada CJK en dispositivos móviles: los paquetes `.slc` de japonés y mandarín convierten kana y pinyin y reordenan candidatos con el modelo, con un Top-1 del 36,87 % en japonés y del 32,53 % en chino en datos retenidos.
- Aplicaciones de escritura sin permisos ni telemetría: al ejecutarse en un runtime Rust embebido en el APK con mmap del archivo `.slm`, encaja en teclados o apps de notas que exigen privacidad y cero permisos de red.
- Evaluación e investigación de modelos pequeños: el repositorio incluye checksums SHA-256 y un benchmark de inferencia en Rust (`cargo test --locked --release`) con kernels NEON y AVX2 verificados bit a bit contra la referencia, útil para reproducir latencias en ARM64.
- Predicción de siguiente palabra en entornos con recursos muy limitados: 42,91 MB de modelo mapeado en memoria y 1,28 MB de heap permiten desplegarlo en dispositivos con poca RAM o en entornos embebidos con CPU ARM64.

## Benchmarks y rendimiento

Latencia en CPU móvil medida en un Samsung Galaxy Z Fold 7 (`SM-F966B`, `cpu5` a 3,53 GHz, Android 17) con kernels NEON acotados (`vdotq_s32` + `fcvtl`, tiling 4×8 sin derrames):

| Operacion | P50 | P95 | P99 | Peor caso | Pruebas |
|---|---:|---:|---:|---:|---:|
| Paso de siguiente palabra en caliente (lista de 8k) | 0,40 ms | 0,43 ms | 0,46 ms | 2,35 ms | 500 |
| Paso tras pausa (lista de 8k) | 2,79 ms | 2,97 ms | 3,35 ms | 4,74 ms | 200 |
| Cabeza completa de 32k (en caliente) | 0,65 ms | 1,44 ms | 1,89 ms | 2,14 ms | 200 |
| Reordenación de candidatos (64 IDs tail) | — | — | — | 3 µs | 1.000 |
| Recarga de contexto (32 palabras) | 5,17 ms | 5,25 ms | 6,74 ms | 6,87 ms | 100 |
| Recarga de contexto (63 palabras) | 11,85 ms | 12,17 ms | 13,16 ms | 13,19 ms | 100 |

Paridad de exportación int8 frente a PyTorch en precisión completa:

| Idioma | Archivo | Tamano | Delta de entropia cruzada (nats) | Divergencia KL | Top-1 / Top-3 retenido |
|---|---|---:|---:|---:|---:|
| Ingles | `models/en.slm` | 42,91 MB | +0,0023 | 0,00222 | 29,07 % / 44,97 % |
| Espanol | `models/es.slm` | 42,91 MB | +0,0011 | 0,00098 | 22,73 % / 38,39 % |
| Aleman | `models/de.slm` | 42,91 MB | +0,0006 | 0,00140 | 24,77 % / 39,53 % |
| Frances | `models/fr.slm` | 42,91 MB | +0,0015 | 0,00192 | 25,80 % / 42,04 % |
| Japones | `models/ja.slm` | 42,91 MB | -0,0001 | 0,00041 | 36,87 % / 55,56 % |
| Chino | `models/zh.slm` | 42,91 MB | +0,0005 | 0,00071 | 32,53 % / 44,99 % |

Autocorrección calibrada en un split de test separado (104 escritores retenidos por idioma, perfiles de pulsación de 8 usuarios físicos retenidos `user09`–`user16`, intervalos de confianza al 95 % por bootstrap):

| Idioma | Palabras de test | Errores corregidos (IC 95 %) | Palabras correctas estropeadas |
|---|---:|---:|---:|
| Ingles (`en.slm`) | 31.151 | 78,75 % (77,17–80,21 %, n = 11.741) | 0,35 % (n = 19.410; comunes 0,14 %) |
| Espanol (`es.slm`) | 31.951 | 79,74 % (78,63–80,85 %, n = 14.687) | 0,59 % |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o RAM estimada para inferencia: 42,91 MB de modelo mapeado en memoria más 1,28 MB de heap sucio, aproximadamente 44 MB en total por idioma.
- GPU recomendadas: no requiere GPU; está diseñado para CPU móvil ARM64 con NEON y también dispone de kernels AVX2 para x86_64.
- Cabe en cualquier GPU de consumo y en cualquier teléfono moderno, ya que el modelo completo ocupa menos de 45 MB.
- Opciones de despliegue: runtime Rust propio de Castrix Scriba (`core/src/lm/`), con binarios `.slm` v2; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: P50 de 0,40 ms por paso de palabra en caliente y P99 de 0,46 ms en un Galaxy Z Fold 7; la recarga de 32 palabras tarda 5,17 ms de mediana y la de 63 palabras 11,85 ms.

## Comparativa con modelos similares

No hay modelos comparables directos publicados en la informacion disponible: se trata de modelos especializados de teclado de 42,54 M de parámetros en formato propietario `.slm`, sin equivalencia en el ecosistema `transformers`/GGUF. Como referencia cualitativa, los teclados móviles comerciales suelen emplear modelos de decenas de millones de parámetros ejecutados en el dispositivo, pero no publican pesos ni arquitecturas comparables; los modelos generalistas pequeños de código abierto (por ejemplo, familias de 100–500 M de parámetros en GGUF) tienen contextos y vocabularios distintos y no están optimizados para latencias sub-milisegundo en teclado.

| Criterio | Castrix-lingua-1.0 | Modelos generalistas pequeños de código abierto | Teclados comerciales |
|---|---|---|---|
| Parametros | 42,54 M por idioma | 100–500 M típicos | No disponible |
| Contexto | 64 palabras | Miles de tokens | No disponible |
| Formato | `.slm` v2 int8 propietario | GGUF, safetensors | No disponible |
| Licencia | CC BY-SA 4.0 | Variables (Apache-2.0, MIT, etc.) | Propietaria |
| Ejecucion | CPU móvil, runtime Rust | GPU o CPU con llama.cpp | En dispositivo |

## Limitaciones y advertencias

- Son modelos especializados de escritura, no modelos conversacionales: no deben usarse para generación de texto abierto, razonamiento, código ni preguntas y respuestas.
- Contexto muy corto (64 palabras con recarga a 32), insuficiente para tareas que requieran memoria extensa.
- Riesgo de alucinación y de predicciones incorrectas fuera del dominio de teclado; el propio autor advierte de leer la sección de limitaciones antes de usarlos fuera de la predicción de palabras.
- La licencia CC BY-SA 4.0 de los pesos impone atribución y compartir igual: cualquier modelo derivado o ajuste fino debe publicarse bajo la misma licencia, lo que puede restringir su uso comercial cerrado.
- El formato `.slm` v2 es propietario y no es compatible con `safetensors`, `transformers`, GGUF ni las herramientas habituales de inferencia; la integración requiere el runtime Rust de Scriba.
- El repositorio no incluye pesos en formatos estándar ni pipeline de Hugging Face, por lo que la inspección y el reentrenamiento fuera de Scriba son limitados.
- Los benchmarks de autocorrección se basan en datos simulados con perfiles de pulsación de ocho usuarios físicos, no en tráfico real de producción.
- El modelo se publica con 0 descargas y 1 like en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- La licencia del código fuente (Apache-2.0) y la de los pesos (CC BY-SA 4.0) son distintas; hay que respetar ambas por separado.

## Enlaces

- Hugging Face: https://huggingface.co/CastrixAI/Castrix-lingua-1.0
- Repositorio de Scriba: https://github.com/CastrixLTD/scriba
- Releases de Scriba v0.1.1: https://github.com/CastrixLTD/scriba/releases/tag/v0.1.1
