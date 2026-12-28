# BashCache/temp-llada-instruct-wikitext-semi-3of10-snr-weighted-adapters

## Resumen

Los adaptadores `temp-llada-instruct-wikitext-semi-3of10-snr-weighted-adapters`, publicados por el usuario BashCache, son un conjunto de adaptadores LoRA enmascarados (r=8, alpha=32, dropout 0.1) destinados a ser fusionados sobre el modelo base `BashCache/temp-llada-instruct-wikitext-semi-3of10-snr-weighted`, que a su vez deriva por fine-tuning de `GSAI-ML/LLaDA-8B-Instruct`. El experimento combina poda semiestructurada (se anulan 3 de cada 10 pesos consecutivos en cada matriz de atencion y MLP, manteniendo una proporcion 7:10) con adaptacion de bajo rango y puntuaciones K-FAC ponderadas por SNR calibradas sobre WikiText-2.

El repositorio pesa 0,2 GB y contiene dos ficheros de pesos: `best_adapter.safetensors` (paso 3900 de 5422, seleccionado por la perdida de validacion con mascara aleatoria) y `final_adapter.safetensors` (final del entrenamiento). No se trata de un modelo autonomo, sino de un artefacto de investigacion que requiere el modelo base y el codigo de poda para su uso. Su interes radica en documentar una metodologia concreta de recuperacion de capacidad tras poda agresiva en un modelo de difusion de lenguaje (LLaDA).

La relevancia es limitada por ahora: cero descargas y cero likes, licencia no especificada y ausencia de resultados de evaluacion publicados en la informacion disponible. Quien lo evalue debe tratar los datos como una propuesta experimental reproducible mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaDA (modelo de difusion de lenguaje, tipo transformer), con poda semiestructurada 7:10 y adaptadores LoRA enmascarados (r=8, alpha=32, dropout 0.1) |
| Parametros totales | 8B en el modelo base (GSAI-ML/LLaDA-8B-Instruct); rango LoRA r=8 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`best_adapter.safetensors`, `final_adapter.safetensors`), no en formato PEFT |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LLaDA, un modelo de difusion para generacion de lenguaje con 8B de parametros en su variante instruct (`GSAI-ML/LLaDA-8B-Instruct`). Sobre ese punto de partida se aplico una poda semiestructurada en la que se anulan 3 de cada 10 pesos consecutivos en todas las matrices de atencion y de las capas MLP, preservando el 70 % de las entradas. Las puntuaciones de importancia para la seleccion se calcularon con K-FAC ponderado por SNR y calibrado sobre WikiText-2.

Despues de la poda se entrenaron adaptadores LoRA enmascarados de rango 8 (alpha=32, dropout 0.1), con las posiciones podadas mantenidas a cero durante todo el entrenamiento. El ajuste fino utilizo tres fuentes de datos: WikiText-2, C4 y Alpaca. El entrenamiento alcanzo el paso 5422; el checkpoint evaluado corresponde al paso 3900, elegido por la perdida de validacion medida con mascara aleatoria. No se dispone de informacion sobre el numero total de tokens consumidos, la composicion exacta de los lotes ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva sobre un modelo base de difusion LLaDA de 8B de parametros, hermado unicamente tras la fusion de los adaptadores en el modelo base.
- Base instruct (`LLaDA-8B-Instruct`), con capacidad orientativa de seguimiento de instrucciones, razonamiento y generacion de codigo en el modelo sin podar; no consta verificacion especifica en esta variante podada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en poda de modelos de difusion de lenguaje: este repositorio sirve para reproducir el procedimiento de poda semiestructurada 7:10 con puntuaciones K-FAC ponderadas por SNR sobre LLaDA-8B-Instruct y comparar la perdida de capacidad frente al modelo denso.
- Estudio de adaptadores LoRA enmascarados: permite evaluar si el ajuste fino de bajo rango con posiciones podadas fijas a cero recupera capacidad, comparando `best_adapter.safetensors` (paso 3900) con `final_adapter.safetensors` (paso 5422).
- Linea base para experimentos de compresion: los 0,2 GB de adaptadores permiten iterar sobre tecnicas de recuperacion de modelos podados sin redistribuir pesos completos.
- Benchmark de calibracion sobre WikiText-2: al usarse WikiText-2 tanto para las puntuaciones K-FAC como para el ajuste (junto con C4 y Alpaca), el artefacto es util como fuente para evaluar el efecto de la calibracion dominio-especifica.
- Integracion en pipelines de investigacion con safetensors: el formato de pesos y la carga mediante `load_and_merge_adapters` del codigo de poda facilitan su uso dentro de entornos de experimentacion con modelos tipo transformer.
- Analisis de estabilidad de entrenamiento: la divergencia entre el checkpoint elegido por perdida de validacion enmascarada y el final del entrenamiento sugiere su utilidad para estudiar criterios de seleccion de checkpoint en modelos podados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia del modelo completo: los adaptadores se fusionan sobre un base de 8B de parametros de LLaDA, por lo que el requisito viene determinado por el modelo base; no se dispone de mediciones concretas para esta variante podada.
- VRAM estimada: no disponible en la informacion proporcionada; por el tamano del base (8B) y la comparativa habitual de familias de 8B, requiere aceleracion con varias decenas de GB en precision completa o cuantizacion reducida, sin datos verificados aqui.
- GPUs recomendadas: no disponible; el material no especifica GPU de referencia.
- Cabe en GPU consumer: no disponible (no consta la huella en memoria tras la poda y la fusion).
- Opciones de despliegue: no disponibles. La carga requiere fusionar los adaptadores con `load_and_merge_adapters` del codigo de poda; no es compatible con flujos PEFT estandar ni se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaptadores temp-llada-instruct-wikitext-semi-3of10-snr-weighted | Base 8B (LLaDA); LoRA r=8 | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| GSAI-ML/LLaDA-8B-Instruct | 8B | No disponible en esta informacion | No disponible en esta informacion | Segun su model card | Hugging Face |
| BashCache/temp-llada-instruct-wikitext-semi-3of10-snr-weighted | 8B modificado (base de estos adaptadores) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento, contexto o licencia con alternativas concretas; se incluyen las dos variantes relacionadas del mismo autor o familia como referencia unica.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no consta la licencia de los adaptadores ni la del base en la informacion proporcionada, lo que impide evaluar el uso comercial.
- Modelo experimental sin traccion: cero descargas y cero likes; no hay evidencia de uso en produccion ni de validacion externa.
- Sin datos de contexto, cuantizacion, idiomas ni benchmarks: no es posible evaluar su rendimiento frente al base no podado.
- La poda semiestructurada 7:10 elimina de forma irreversible el 30 % de los pesos de atencion y MLP; el modelo base subyacente no esta disenado originalmente para ese regimen, por lo que puede haber degradacion no cuantificada.
- Formato no PEFT: los safetensors requieren fusion con el codigo de poda (`load_and_merge_adapters`); la carga directa con `PeftModel` o herramientas estandar fallara.
- Validacion filtrada por dominio: WikiText-2 se uso tanto para calibracion K-FAC como para parte del ajuste, lo que puede inflar la perdida de validacion reportada por el autor.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; el base LLaDA-Instruct hereda los sesgos de sus datos de entrenamiento (no detallados aqui).
- Fecha de publicacion reciente (28 de diciembre de 2026) con actualizaciones en el mismo dia, lo que sugiere un artefacto en fase temprana y posible inestabilidad de los ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BashCache/temp-llada-instruct-wikitext-semi-3of10-snr-weighted-adapters
- Modelo base de los adaptadores: https://huggingface.co/BashCache/temp-llada-instruct-wikitext-semi-3of10-snr-weighted
- Modelo original de la familia: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
