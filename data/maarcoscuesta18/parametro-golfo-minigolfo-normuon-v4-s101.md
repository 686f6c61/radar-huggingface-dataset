# maarcoscuesta18/parametro-golfo-minigolfo-normuon-v4-s101

## Resumen

Parámetro Golfo Minigolfo NorMuon V4 (semilla 101) es un modelo de lenguaje causal de tipo GPT-NeoX con 97.638.912 parámetros y una ventana de contexto de 1.000 tokens, desarrollado por el usuario maarcoscuesta18 y publicado en Hugging Face. Se trata de un modelo de investigación para predicción del siguiente token, entrenado sobre el dataset `rubenfb23/parametro-golfo-train` y sin ajuste de instrucciones, por lo que no dispone de modo conversacional ni de alineamiento tipo RLHF.

El modelo es relevante dentro del ecosistema open source hispanohablante por su cobertura de las cuatro lenguas romances peninsulares (castellano, catalán, gallego y euskera) con un único checkpoint y por hacer públicos los resultados de evaluación en BPB (bits per byte) por corte de entrenamiento y por idioma, lo que permite analizar la evolución del aprendizaje a lo largo de 499.968.000 tokens. Su tamaño reducido (aproximadamente 97,6 M de parámetros) lo sitúa en el rango de los modelos pequeños de investigación, aptos para experimentación en GPU de consumo.

El repositorio ocupa 2,0 GB e incluye varios checkpoints (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`), cada uno con su tokenizador oficial; el checkpoint final se carga con `subfolder="ck_100"`. El entrenamiento se realizó con una sola semilla y los resultados debe interpretarse como una evaluación preliminar más que como un benchmark maduro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-NeoX causal (transformer decoder-only) |
| Parámetros totales | 97.638.912 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantización | No disponible (el repo distribuye safetensors en precisión de entrenamiento; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Castellano (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-NeoX, un transformer causal de solo decodificador con atención estándar y ventana de contexto de 1.000 tokens. El nombre del modelo ("NorMuon V4") sugiere el uso de un optimizador o variante de entrenamiento denominada NorMuon, aunque la model card no detalla la configuración de capas, cabezas de atención, dimensión oculta ni función de activación; esa información no está disponible en la documentación publicada.

El entrenamiento se realizó sobre 499.968.000 tokens del dataset `rubenfb23/parametro-golfo-train`, siguiendo lo que la model card denomina "el orden oficial" de los datos, y con una única semilla (semilla 101). No se documenta el uso de RLHF, DPO ni ajuste de instrucciones. La evaluación se realizó con la métrica BPB v1.2, con prefijo EOS 1 y pesos 0,4 / 0,2 / 0,2 / 0,2 para es, ca, gl y eu respectivamente, lo que permite seguir la evolución del modelo en distintos cortes del entrenamiento. El código de entrenamiento está disponible en el repositorio GitHub `maarcoscuesta18/parametro-golfo` en el commit `eb6935be2211b529afbb9890bc0ff057faf68a2d`.

## Capacidades

- Generación de texto causal y predicción del siguiente token en castellano, catalán, gallego y euskera.
- Continuación de secuencias con hasta 1.000 tokens de contexto.
- Capacidad multilingüe limitada a las cuatro lenguas peninsulares mencionadas.
- No dispone de ajuste de instrucciones: no está diseñado para responder a prompts conversacionales ni para seguir órdenes en formato chat.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta razonamiento multietapa, modo de pensamiento (etiquetas think) ni capacidades de visión o audio.
- Uso previsto por el autor: investigación sobre predicción del siguiente token y evaluación de la evolución del entrenamiento a lo largo del tiempo.

## Casos de uso

- Investigación sobre entrenamiento de modelos pequeños: el modelo permite reproducir y comparar la curva de BPB por corte (de `ck_010` a `ck_100`) y validar el efecto de distintas configuraciones de optimizador o semilla en un presupuesto de ~500 M de tokens.
- Análisis de comportamiento multilingüe peninsular: al publicar BPB separado por idioma (es, ca, gl, eu), sirve para estudiar cuánto transfiere el modelo entre lenguas romances y el euskera, una lengua no romance con escasos recursos digitales.
- Generación y completado de texto no supervisado: puede usarse como base para tareas de continuación de frases o documentos en las cuatro lenguas, por ejemplo para generar corpus sintéticos de investigación a partir de semillas.
- Desarrollo de prototipos de modelos de lenguaje en GPU de consumo: con ~97,6 M de parámetros, es viable ejecutar inferencia y fine-tuning en una única GPU de gama media, lo que lo hace adecuado para laboratorios educativos y proyectos de aprendizaje.
- Punto de partida para fine-tuning supervisado en tareas concretas, como clasificación o ajuste a dominios específicos, partiendo del checkpoint `ck_100` y añadiendo un cabezal o un dataset pequeño.
- Evaluación de pipelines de transformadores en español: permite probar integraciones con la librería `transformers`, tokenizadores específicos y flujos de inferencia local sin costes de licencia de modelos comerciales (cuando la licencia del modelo se determine).
- Estudios de escalado y réplicas: al ser un modelo publicado con código de entrenamiento, puede servir como referencia para comparar el impacto de la longitud de contexto (1.000 tokens) y del número de tokens de entrenamiento en tareas de perplejidad.

## Benchmarks y rendimiento

El autor publica resultados de evaluación BPB v1.2 (prefijo EOS 1, pesos 0,4 / 0,2 / 0,2 / 0,2 para es, ca, gl y eu):

| Corte | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|
| ck_010 | 1,2786 | 1,4491 | 1,5094 | 1,6804 | 1,4392 |
| ck_025 | 1,1444 | 1,2939 | 1,3569 | 1,5074 | 1,2894 |
| ck_050 | 1,0847 | 1,2151 | 1,2773 | 1,4124 | 1,2148 |
| ck_075 | 1,0248 | 1,1473 | 1,2090 | 1,3340 | 1,1480 |
| ck_100 | 0,9710 | 1,0818 | 1,1409 | 1,2505 | 1,0830 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los valores BPB indican que el modelo mejora de forma monotónica a lo largo del entrenamiento y que el castellano obtiene el mejor valor final (0,9710), seguido de catalán (1,0818), gallego (1,1409) y euskera (1,2505), coherente con la probable mayor presencia de castellano en el dataset. No se dispone de resultados de modelos comparables en la misma información.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~390 MB solo por pesos (4 bytes × 97,6 M), más overhead de activaciones y contexto de 1.000 tokens; en fp16/bf16 bajaría a ~195 MB.
- En consumer GPU cabe con holgura: una RTX 3060 (12 GB), RTX 4070, RTX 4090 o incluso GPUs integradas de 8 GB son suficientes para inferencia en precisión reducida.
- Para entrenamiento y fine-tuning de un modelo de este tamaño se recomienda una GPU con al menos 16–24 GB (p. ej. RTX 4090, A10G, L4) para permitir batch y gradientes; el entrenamiento completo de 500 M de tokens es viable en una sola GPU de gama alta con tiempo razonable.
- Opciones de despliegue: `transformers` es la librería oficial declarada; no se documentan integraciones con `vLLM`, `llama.cpp`, `Ollama` ni `TGI`, y al no haber versiones GGUF publicadas la ruta natural es PyTorch/Transformers. El tag `endpoints_compatible` indica compatibilidad declarada con endpoints de inferencia.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables identificados en la información proporcionada. Como referencia cualitativa, por tamaño (~97,6 M de parámetros) y arquitectura GPT-NeoX, este modelo se sitúa en la categoría de los GPT-NeoX pequeños y de modelos de investigación tipo "MiniGPT" para las lenguas peninsulares; no obstante, no se dispone de datos de parámetros, contexto, rendimiento o licencia de alternativas concretas en esta búsqueda, por lo que no se puede elaborar una tabla comparativa fiable.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parámetro Golfo Minigolfo NorMuon V4 | 97.638.912 | 1.000 tokens | BPB ponderado 1,0830 en ck_100 | No disponible | Hugging Face (0 descargas, 0 likes) |
| Modelos alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinación alto: es un modelo base sin ajuste de instrucciones, entrenado con 499.968.000 tokens, por lo que sus continuaciones pueden ser incoherentes y no están alineadas con hechos verificables.
- La ventana de contexto de 1.000 tokens limita el uso a documentos muy cortos y a conversaciones de uno o pocos turnos; no es adecuado para tareas que requieran contexto largo.
- Sesgos no cuantificados: no se documentan análisis de sesgo, toxicidad o seguridad; el dataset de entrenamiento podría introducir sesgos de los corpus fuente.
- Desequilibrio multilingüe: el BPB es notablemente peor en euskera (1,2505) que en castellano (0,9710) en el corte final, lo que sugiere menor calidad o menor presencia de euskera en el dataset.
- Licencia no disponible: al no publicarse una licencia explícita, el uso comercial y la redistribución quedan en un estado legalmente indeterminado; conviene consultar con el autor antes de cualquier uso productivo.
- Modelo de investigación: el autor lo describe como "modelo de investigación de predicción del siguiente token" y con una sola semilla, por lo que los resultados no deben extrapolarse sin validación adicional.
- No dispone de soporte de tool calling, agentes, visión, audio ni modo de pensamiento; no debe presentarse como alternativa a modelos instructivos.
- Los checkpoints intermedios (`ck_010` a `ck_075`) están pensados para análisis de curvas de entrenamiento, no para producción; el autor indica usar `subfolder="ck_100"` como checkpoint final.
- Cero descargas y cero "likes" en el momento de la ficha: el modelo no ha sido validado por la comunidad, lo que añade riesgo adicional a su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maarcoscuesta18/parametro-golfo-minigolfo-normuon-v4-s101
- Código de entrenamiento (commit): https://github.com/maarcoscuesta18/parametro-golfo/commit/eb6935be2211b529afbb9890bc0ff057faf68a2d
- Repositorio GitHub del proyecto: https://github.com/maarcoscuesta18/parametro-golfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
