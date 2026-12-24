# big-boy-mazid/translategemma-4b-bn2ipa-8lang-lora

## Resumen

Adaptador LoRA (r = 16) publicado por el usuario big-boy-mazid sobre el modelo base google/translategemma-4b-it, orientado a traducir bengalí a ocho lenguas de Bangladés (asamés, urdu dhakaiya, garo en sus variantes A'beng, Atong y Megam, kokborok/tripura, marma y santalí) y a emitir la salida transcrita en Alfabeto Fonético Internacional (IPA). El adaptador solo cubre la parte de modelo de lenguaje del base; no incluye los pesos del modelo base, que deben descargarse por separado aceptando su licencia.

Se trata de un artefacto de investigación, no de un traductor utilizable en producción: el propio autor lo advierte. Entrenado con 14.609 pares (frases y entradas de diccionario) procedentes de ocho lenguas del Multilingual Cloud Corpus, el modelo alcanza 28,51 chrF++ y un 10,49 % de coincidencia exacta en un conjunto de test de 1.649 ítems. Su interés es metodológico: mide cuánto puede aprender un modelo de 4B con menos de 2.000 pares por lengua en un escenario de recursos muy limitados.

El repositorio ocupa 0,1 GB, no registra descargas ni likes en el momento de la consulta y se publicó el 24 de diciembre de 2026. El pipeline declarado es text-generation con librería peft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r = 16) sobre el modelo de lenguaje de google/translategemma-4b-it (transformer multimodal; el adaptador solo modifica la torre de texto) |
| Parametros totales | No disponible en la model card (el adaptador r = 16 es de baja dimensión; el base es de 4B) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Entrada: bengalí (bn). Salida: asamés (as), urdu dhakaiya (grt), garo Atong (trp), garo Megam (rmz), santalí (sat), urdu (ur) y variantes de garo y marma cubiertas bajo las etiquetas anteriores del corpus |
| Licencia | gemma (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base no se distribuye en este repositorio |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/translategemma-4b-it, un modelo multimodal de 4B (cargado en el ejemplo oficial con AutoModelForImageTextToText). La adaptación es un LoRA de rango 16; no se especifican el alpha, el dropout, los módulos objetivo ni la tasa de aprendizaje en la información disponible (el autor remite a train_config.json del repositorio). No se indica que haya habido RLHF, DPO ni ajuste por preferencias: el entrenamiento parece ser de ajuste supervisado sobre pares de texto.

Los datos provienen de ocho lenguas del Multilingual Cloud Corpus (Rashid, 2026, arXiv:2603.05272), con 14.609 pares de entrenamiento en total que mezclan oraciones y entradas de diccionario (palabras sueltas y frases cortas). Todos los idiomas comparten una única partición train/dev/test derivada de la frase en bengalí, lo que hace que las particiones por lengua estén alineadas pero también increase el sesgo de plantilla. El corpus se elicitó con una plantilla repetitiva: el modelo aprende bien las formas verbales emitidas en esa plantilla y mal el vocabulario nuevo.

El conjunto de test consta de 1.649 ítems de las ocho lenguas. El prompt de inferencia incluye un nombre de lengua en texto natural (por ejemplo, Garo (A'beng dialect)) y la instrucción de escribir la salida en IPA; la generación del ejemplo usa num_beams=4 y max_new_tokens=256.

## Capacidades

- Traducción dirigida de bengalí a una de las ocho lenguas de Bangladés seleccionadas mediante prompt en lenguaje natural.
- Transcripción de la salida al Alfabeto Fonético Internacional (IPA).
- Sigue instrucciones breves en formato de turno de conversación (etiquetas start_of_turn y end_of_turn heredadas del base).
- Generación de texto autoregresiva estándar con decodificación por búsqueda de haz.
- Capacidad multilingüe limitada al conjunto de lenguas bajas en recursos indicado; no hay evidencia de rendimiento fiable fuera de ese conjunto.
- No se documentan tool calling, function calling, comportamiento agéntico, modo de pensamiento ni capacidades de visión activadas en el adaptador (aunque el base sea multimodal).

## Casos de uso

- Estudio académico de traducción de muy bajos recursos: usar el adaptador como punto de comparación en experimentos sobre cuánto rendimiento se obtiene de corpus elicitados de menos de 2.000 pares por lengua.
- Análisis fonético comparado: obtener transcripciones IPA aproximadas de palabras bengalíes hacia el inventario de una lengua vecina para investigar correspondencias fonológicas, siempre que se valide manualmente la salida.
- Generación de léxico dialectal piloto: producir candidatos de transcripción para entradas de vocabulario nuevo, que después un hablante nativo revisa, aprovechando el formato de pares palabra a palabra del corpus.
- Evaluación de técnicas de adaptación eficiente: el LoRA r = 16 es un caso de referencia reproducible (con train_config.json y metrics_test.json) para probar configuraciones LoRA sobre modelos base de 4B en tareas de traducción.
- Investigación sobre sesgo de plantilla: usarlo para medir cuánto del rendimiento en traducción se explica por memorización de formas repetidas en la plantilla frente a generalización a vocabulario nuevo.
- Clasificación selectiva por confianza: combinar la salida con puntuaciones de la decodificación por haz para marcar cuándo el sistema debe abstenerse, dado el elevado CER (61,62) y la baja coincidencia exacta antes señalados.

## Benchmarks y rendimiento

Resultados en el conjunto de test de 1.649 ítems, para las ocho lenguas en conjunto, según la model card:

| Métrica | Resultado |
|---|---|
| chrF++ | 28,51 |
| CER | 61,62 |
| Exact match | 10,49 % |

Referencias citadas por el autor (sistemas comparados, no valores del adaptador):

| Sistema de referencia | chrF++ |
|---|---|
| Respuestas de entrenamiento aleatorias | 8,5 |
| Recuperación del ejemplo de entrenamiento más similar | 22,2 |
| Qwen2.5-14B con ejemplos similares en el prompt | 26,5 |
| Adapter evaluado (este modelo) | 28,51 |
| Mejor sistema del paper (ByT5-large) | 36,4 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible: el modelo solo está evaluado en la tarea de traducción bengalí a IPA.

## Requisitos de hardware

- VRAM estimada en inferencia: no publicada. Como referencia, un modelo base de 4B en bfloat16 ocupa aproximadamente 8 GB de pesos, más la caché KV; en cuantización de 4 bits de pesos de tipo Q4 bajaría a unos 3-4 GB, cifra estimada, no medida para este adaptador.
- GPU recomendadas: no disponibles en la documentación; el ejemplo oficial usa device_map="auto" con dtype bfloat16, lo que apunta a GPUs con al menos 12-16 GB de VRAM para el base completo en bfloat16.
- Cabida en GPU de consumo: probablemente en RTX 4090 (24 GB) en bfloat16 con margen para el adaptador LoRA; no hay mediciones publicadas.
- Opciones de despliegue: PEFT + transformers con AutoModelForImageTextToText son la ruta documentada. El uso con vLLM, llama.cpp, Ollama o TGI no está documentado en la información disponible y requeriría fusionar el adaptador con el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (TranslateGemma 4B + LoRA) | Base 4B; LoRA r = 16 | No disponible | 28,51 chrF++, 10,49 % exact match | gemma | Hugging Face, uso de investigación |
| ByT5-large (mejor sistema del paper) | Large, encoder-decoder basado en bytes | No disponible | 36,4 chrF++ | Véase términos del repositorio del proyecto | GitHub del proyecto |
| Qwen2.5-14B con prompt few-shot | 14B | No disponible en esta ficha | 26,5 chrF++ | Qwen | Hugging Face general |
| Recuperación de ejemplo más similar (baseline) | Sin modelo | No aplica | 22,2 chrF++ | No aplica | Implementación propia |

No hay información suficiente para comparar con otros adaptadores de TranslateGemma de comunidades similares.

## Limitaciones y advertencias

- El autor declara explícitamente que es un modelo de investigación y no un traductor utilizable; no se debe usar su salida como traducción.
- Aproximadamente el 71 % de las respuestas de una sola palabra del test no aparecen en los datos de entrenamiento, y el modelo rara vez acierta en esos casos.
- El corpus se elicitó con una única plantilla, de modo que el modelo funciona mejor en las formas verbales repetidas en esa plantilla y peor en vocabulario nuevo.
- CER muy alto (61,62) y coincidencia exacta de solo el 10,49 %: la salida IPA no debe darse por correcta sin revisión humana.
- Marma cubre dos variedades bajo una misma etiqueta de lengua, lo que mezcla datos y confunde la evaluación de esa lengua concreta.
- Licencia gemma heredada del base: es obligatorio aceptar la licencia del modelo base google/translategemma-4b-it en su página de Hugging Face y cumplir sus términos de uso comercial antes de utilizarlo, incluido el adaptador.
- No se distribuye el corpus de entrenamiento ni los pesos del modelo base en este repositorio; solo los pesos del adaptador.
- No hay información sobre sesgos demográficos ni sobre degradación fuera del dominio de la plantilla de elicitación.
- Riesgo de alucinación en transcripciones fonéticas: el modelo puede generar formas IPA plausibles pero incorrectas, y no se documenta ninguna métrica de calibración ni de abstención.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/big-boy-mazid/translategemma-4b-bn2ipa-8lang-lora
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- Paper: https://drive.google.com/file/d/1beVxoY3p-lgoqh4tjOgeaolV_S4cKIXU/view?usp=drive_link
- Corpus citado: https://arxiv.org/abs/2603.05272
- Código del proyecto: https://github.com/matnos-lab-git/bangla-ipa-indigenous-mt
- Archivos de métricas y configuración: metrics_test.json y train_config.json en el repositorio del adaptador
