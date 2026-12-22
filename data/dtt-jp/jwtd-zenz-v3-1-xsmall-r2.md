# dtt-jp/jwtd-zenz-v3.1-xsmall-r2

## Resumen

jwtd-zenz-v3.1-xsmall-r2 es un modelo de lenguaje especializado en conversión kana-kanji para motores de entrada de texto (IME) en japonés, desarrollado por dtt-jp. Se trata de un ajuste fino del modelo base Miwa-Keita/zenz-v3.1-xsmall, entrenado durante una época adicional sobre el conjunto de datos JWTD (Japanese Wikipedia Typo Dataset) v2 + v1, que comprende 1.664.115 líneas de errores de entrada extraídos de Wikipedia en japonés.

El modelo emplea una arquitectura GPT-2 de pequeño tamaño (el archivo de pesos en safetensors ocupa 42,9 MB y el GGUF en F16, 50,1 MB) y está orientado a una tarea muy concreta: transformar lecturas en kana en texto kanji correcto, incluyendo la corrección de errores tipográficos de entrada. Su relevancia radica en que mejora la precisión del modelo base en la evaluación AJIMEE-Bench (del 70,00 % al 74,50 % en Acc@1 con cuantización Q8_0) manteniendo un tamaño de apenas 27,7 MB en Q8_0, lo que lo hace apto para ejecutarse en CPU y en dispositivos con recursos muy limitados.

La ficha se basa exclusivamente en la información publicada en el repositorio de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (según la etiqueta del repositorio; detalles internos no disponibles) |
| Parametros totales | no disponible (el tamaño del repo es de 0,1 GB y los pesos en F16 ocupan 50,1 MB; la model card no declara el número exacto de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M (GGUF); pesos originales en safetensors |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors, 42,9 MB) y GGUF (F16, Q8_0, Q5_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Miwa-Keita/zenz-v3.1-xsmall, un modelo de la familia zenz orientado a conversión kana-kanji para IME, etiquetado como GPT-2 en el repositorio. Sobre ese modelo base se realizó un ajuste fino de una época con el conjunto JWTD v2 + v1 (1.664.115 líneas), usando un tamaño de lote de 128 y una tasa de aprendizaje de 5e-5, según las notas de entrenamiento de la model card. El preprocesado empleado fue `01-prep-jwtd-v1-v2-cpu` (versión antigua).

La model card advierte explícitamente de que los datos de entrenamiento incluyen todas las particiones de JWTD v2 + v1, que abarcan el rango de datos original de AJIMEE-Bench; por tanto, las puntuaciones publicadas deben interpretarse como valores de referencia sobre datos vistos durante el entrenamiento. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Conversión kana-kanji para motores de entrada de texto (IME) en japonés.
- Corrección de errores de entrada y tipográficos en japonés, gracias al entrenamiento sobre JWTD.
- Generación de texto en japonés en el formato de tarea propio de los modelos zenz (la model card no detalla otras capacidades).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al japonés (idioma declarado: ja).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Motor de entrada de texto (IME) en japonés: el modelo convierte lecturas en kana a kanji y corrige errores de entrada; su tamaño reducido (27,7 MB en Q8_0) y su latencia de unos 77 ms de media en CPU de 4 hilos lo hacen viable para ejecución local en el dispositivo del usuario.
- Corrección tipográfica en aplicaciones de escritura: puede integrarse en editores o formularios para corregir errores de entrada en japonés, aprovechando el ajuste sobre JWTD, que está orientado precisamente a errores de entrada en Wikipedia.
- Autocompletado en barras de búsqueda: para consultas en japonés, el modelo puede transformar la lectura introducida en texto kanji antes de lanzar la búsqueda, con latencia baja en CPU.
- Procesamiento por lotes de texto japonés con errores de entrada: la variante F16 o Q8_0 puede usarse en pipelines de limpieza de corpus en japonés, corrigiendo errores de entrada antes de indexar o analizar el texto.
- Integración en aplicaciones de mensajería o chat en japonés: como componente de conversión de entrada en el cliente, sin necesidad de GPU ni de conexión a servidores externos.
- Evaluación y desarrollo de IME de código abierto: el modelo sirve como referencia reproducible frente a AJIMEE-Bench, con resultados publicados para tres cuantizaciones y comparación con el modelo base y otras variantes de la serie.

## Benchmarks y rendimiento

Resultados en azooKey/AJIMEE-Bench (200 ítems, Kaggle CPU de 4 hilos, llama-server, temperature=0.0, sin restricciones de diccionario). La model card advierte de que estos datos proceden de particiones incluidas en el entrenamiento y son valores de referencia.

| Modelo | Cuantizacion | Acc@1 | MinCER | Velocidad media | Velocidad p50 | Tamano |
|---|---|---|---|---|---|---|
| zenz-v3.1-xsmall (base) | F16 | 70,00 % (140/200) | 4,77 % | 100,0 ms | 77,6 ms | 50,1 MB |
| zenz-v3.1-xsmall (base) | Q8_0 | 70,00 % (140/200) | 4,71 % | 78,9 ms | 61,8 ms | 27,7 MB |
| zenz-v3.1-xsmall (base) | Q5_K_M | 67,50 % (135/200) | 5,24 % | 94,7 ms | 75,5 ms | 20,0 MB |
| jwtd-zenz-v3.1-xsmall-r2 | F16 | 74,00 % (148/200) | 3,46 % | 99,9 ms | 77,0 ms | 50,1 MB |
| jwtd-zenz-v3.1-xsmall-r2 | Q8_0 | 74,50 % (149/200) | 3,44 % | 76,7 ms | 60,9 ms | 27,7 MB |
| jwtd-zenz-v3.1-xsmall-r2 | Q5_K_M | 75,50 % (151/200) | 3,29 % | 92,4 ms | 72,6 ms | 20,0 MB |

Resumen de la serie en Q8_0 GGUF (según la model card):

| Modelo | Tipo | Acc@1 | MinCER | Velocidad media | Velocidad p50 | Tamano |
|---|---|---|---|---|---|---|
| zenz-v3.1-small | Base | 87,00 % (174/200) | 1,92 % | 257,4 ms | 203,6 ms | 99,1 MB |
| jwtd-zenz-v3.1-small-r1 | r1 | 86,00 % (172/200) | 1,15 % | 259,3 ms | 208,9 ms | 99,1 MB |
| jwtd-zenz-v3.1-small-r2 | r2 | 84,00 % (168/200) | 1,16 % | 255,2 ms | 203,2 ms | 99,1 MB |
| zenz-v3.2-small | Base | 84,50 % (169/200) | 13,88 % | 259,8 ms | 201,0 ms | 99,1 MB |
| jwtd-zenz-v3.2-small-r2 | r2 | 80,00 % (160/200) | 3,41 % | 255,7 ms | 200,3 ms | 99,1 MB |
| zenz-v3.1-xsmall | Base | 70,00 % (140/200) | 4,71 % | 78,9 ms | 61,8 ms | 27,7 MB |
| jwtd-zenz-v3.1-xsmall-r2 | r2 | 74,50 % (149/200) | 3,44 % | 76,7 ms | 60,9 ms | 27,7 MB |
| zenz-v3.2-xsmall | Base | 69,50 % (139/200) | 10,21 % | 78,4 ms | 63,1 ms | 27,7 MB |
| jwtd-zenz-v3.2-xsmall-r2 | r2 | 70,00 % (140/200) | 5,18 % | 78,0 ms | 60,8 ms | 27,7 MB |
| zenz-v3.5-xsmall | Base | 74,50 % (149/200) | 3,52 % | 47,0 ms | 37,0 ms | 55,7 MB |
| jwtd-zenz-v3.5-xsmall-r2 | r2 | 73,00 % (146/200) | 16,83 % | 48,4 ms | 38,7 ms | 55,7 MB |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por el tamaño de los pesos, la variante Q5_K_M (20,0 MB), Q8_0 (27,7 MB) y F16 (50,1 MB) caben con holgura en cualquier GPU consumer actual, aunque la model card no publica cifras de VRAM.
- GPU recomendadas: no se especifican; los benchmarks se midieron en CPU de Kaggle con 4 hilos.
- Cabe en GPU consumer: sí, por tamaño de pesos (inferencia en CPU ya validada en los benchmarks).
- Opciones de despliegue: llama.cpp / llama-server (usado en la evaluación), transformers (los pesos se guardan como model.safetensors por compatibilidad), y GGUF para el resto de runtimes compatibles con llama.cpp (Ollama, entre otros, siempre que soporten el formato GGUF).
- Latencia y throughput estimados: en CPU de 4 hilos, Q8_0 rinde 76,7 ms de media y 60,9 ms de p50 por elemento evaluado; Q5_K_M, 92,4 ms de media; F16, 99,9 ms de media. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Acc@1 (Q8_0) | Licencia |
|---|---|---|---|---|---|
| jwtd-zenz-v3.1-xsmall-r2 | r2 (ajuste sobre zenz) | no disponible | no disponible | 74,50 % | CC BY-SA 4.0 |
| zenz-v3.1-xsmall (base) | Base | no disponible | no disponible | 70,00 % | CC BY-SA 4.0 |
| jwtd-zenz-v3.2-xsmall-r2 | r2 | no disponible | no disponible | 70,00 % | no disponible en la información proporcionada |
| zenz-v3.5-xsmall | Base | no disponible | no disponible | 74,50 % | no disponible en la información proporcionada |

El modelo comparado con su base gana 4,5 puntos de Acc@1 en Q8_0 y reduce MinCER de 4,71 % a 3,44 %. Frente a las variantes de la serie v3.2 y v3.5, rinde mejor en Acc@1 que jwtd-zenz-v3.2-xsmall-r2 (70,00 %) y empata con zenz-v3.5-xsmall (74,50 %), aunque con menor MinCER que esta última (3,44 % frente a 3,52 %). No se dispone de datos de parámetros ni de contexto de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Contaminación del benchmark: el entrenamiento incluye todas las particiones de JWTD v2 + v1, que cubren el rango de datos original de AJIMEE-Bench; las puntuaciones publicadas son valores de referencia sobre datos vistos y no una medida limpia de generalización.
- Uso restringido al japonés: el único idioma declarado es ja; no hay evidencia de capacidades en otros idiomas.
- Tarea acotada: el modelo está orientado a conversión kana-kanji y corrección de errores de entrada; no se documentan capacidades generales de generación, razonamiento, código ni tool calling.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribución y compartir las obras derivadas bajo la misma licencia; el modelo base y los datos de entrenamiento (JWTD, CC BY-SA 3.0) también tienen cláusulas de compartición.
- Sin datos de sesgos, alucinación, longitud de contexto ni parámetros exactos en la información disponible.
- La model card no documenta evaluación fuera de AJIMEE-Bench ni pruebas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dtt-jp/jwtd-zenz-v3.1-xsmall-r2
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.1-xsmall
- Hub de la serie jwtd-zenz: https://huggingface.co/dtt-jp/jwtd-zenz
- Colección jwtd-zenz-r2: https://huggingface.co/collections/dtt-jp/jwtd-zenz-r2-6b29e1266ba5b0bd3692a1af
- Benchmark AJIMEE-Bench: https://github.com/azooKey/AJIMEE-Bench
