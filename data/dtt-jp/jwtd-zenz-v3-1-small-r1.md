# dtt-jp/jwtd-zenz-v3.1-small-r1

## Resumen

jwtd-zenz-v3.1-small-r1 es un modelo especializado en conversion kana-kanji para sistemas de entrada de texto (IME) en japones, desarrollado por el usuario dtt-jp a partir del modelo base Miwa-Keita/zenz-v3.1-small. Se trata de un ajuste fino (fine-tuning) adicional sobre el modelo zenz original, realizado con el dataset JWTD v2 (Japanese Wikipedia Typo Dataset) de la Universidad de Kioto, con el objetivo de mejorar la precision en la conversion de lecturas kana a texto kanji y corregir errores tipicos de entrada.

El modelo emplea una arquitectura GPT-2 con licencia CC BY-SA 4.0 y esta disponible en formatos safetensors y GGUF (F16, Q5_K_M y Q8_0), lo que facilita su despliegue tanto en entornos de servidor como en aplicaciones locales de escritorio. Su relevancia radica en que los modelos zenz estan disenados especificamente para el motor de conversion Zenzai, un componente clave de IMEs japoneses modernos como AzooKey, y este ajuste incorpora datos de errores reales de escritura en Wikipedia japonesa para reducir la tasa de error de caracteres (CER).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q5_K_M, Q8_0 (GGUF); BF16/FP16 en safetensors |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GPT-2, un transformer decoder-only, heredada del modelo Miwa-Keita/zenz-v3.1-small. El ajuste fino se realizo utilizando el dataset JWTD v2 (Japanese Wikipedia Typo Dataset), que contiene pares de entrada erronea y correccion en japones extraidos de Wikipedia. Segun la model card, se emplearon todos los splits de JWTD v2, incluido el split de test que origino el benchmark AJIMEE-Bench, por lo que las puntuaciones en dicho benchmark deben interpretarse como valores de referencia sobre datos vistos durante el entrenamiento.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal del modelo consiste en la especializacion en correccion de errores de entrada kana-kanji, lo que lo hace adecuado para IMEs que necesitan manejar entradas ruidosas o ambiguas.

## Capacidades

- Conversion kana-kanji para sistemas IME (Input Method Editor) en japones.
- Correccion de errores tipicos de entrada en japones, entrenado con datos de errores reales de Wikipedia.
- Generacion de texto en japones con decodificacion greedy.
- Integracion con el motor de conversion Zenzai y el ecosistema AzooKey.
- Soporte de cuantizacion GGUF para inferencia eficiente en CPU y GPU.
- Capacidad de ejecucion local en entornos con recursos limitados gracias a sus versiones cuantizadas (Q5_K_M de 70,4 MB).

## Casos de uso

- IME de escritorio para japones: el modelo puede integrarse en un motor de conversion kana-kanji como Zenzai para transformar lecturas foneticas en texto kanji correcto en tiempo real, aprovechando su entrenamiento especifico en errores de entrada.
- Correccion automatica de texto introducido por usuarios: en aplicaciones de edicion o formularios web, el modelo puede corregir errores tipicos de entrada en japones antes de enviar el texto, reduciendo la tasa de error de caracteres (CER de 1,15% en Q8_0).
- Procesamiento de texto en dispositivos con recursos limitados: la version Q5_K_M (70,4 MB) permite ejecutar el modelo en CPU o en GPUs consumer, adecuado para aplicaciones de escritorio o moviles con requisitos de memoria reducidos.
- Sistemas de busqueda y recuperacion en japones: el modelo puede normalizar y corregir consultas de busqueda escritas con errores de entrada, mejorando la precision de los resultados.
- Herramientas de accesibilidad: para usuarios con dificultades de escritura en japones, el modelo puede asistir en la conversion de lecturas kana a kanji correcto, reduciendo la friccion en la entrada de texto.
- Pipelines de limpieza de datos en japones: el modelo puede utilizarse para corregir errores tipicos en corpus de texto japones, mejorando la calidad de datasets de entrenamiento o analisis.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al benchmark AJIMEE-Bench (200 preguntas, decodificacion greedy, sin restricciones de diccionario, medido en Kaggle CPU con 4 hilos). Nota: el modelo fue entrenado con todos los splits de JWTD v2, incluido el split de test de AJIMEE-Bench, por lo que estos valores son de referencia sobre datos vistos.

| Modelo | Acc@1 | MinCER↓ | Velocidad media | Velocidad p50 |
|---|---:|---:|---:|---:|
| zenz-v3.1-small (BF16 raw) | 87,00% (174/200) | 2,00% | 14508,3 ms | 11810,5 ms |
| zenz-v3.1-small (FP16 raw) | 87,00% (174/200) | 1,91% | 16011,6 ms | 13062,4 ms |
| zenz-v3.1-small (Q8_0 GGUF) | 87,00% (174/200) | 1,92% | 279,9 ms | 207,1 ms |
| jwtd-zenz-v3.1-small-r1 (FP16 raw) | 84,50% (169/200) | 1,28% | 15743,0 ms | 12835,2 ms |
| jwtd-zenz-v3.1-small-r1 (F16 GGUF) | 84,50% (169/200) | 1,28% | 343,7 ms | 260,3 ms |
| jwtd-zenz-v3.1-small-r1 (Q8_0 GGUF) | 86,00% (172/200) | 1,15% | 266,7 ms | 197,6 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 0,7 GB y el archivo safetensors pesa 345,1 MB, lo que sugiere requisitos de memoria reducidos (inferiores a 1 GB en FP16).
- GPU recomendadas: no disponible; el modelo es lo suficientemente pequeno para ejecutarse en CPU y en GPUs consumer.
- Cabe en GPU consumer: si, dado el tamano reducido de los pesos (345,1 MB en safetensors; 70,4 MB en Q5_K_M GGUF).
- Opciones de despliegue: llama.cpp (via llama-server, usado en los benchmarks), compatible con Ollama y otros runners GGUF; el formato safetensors permite despliegue con frameworks de Hugging Face.
- Latencia y throughput estimados: en Kaggle CPU (4 hilos), la version Q8_0 GGUF alcanza 266,7 ms de media y 197,6 ms en p50; la version F16 GGUF alcanza 343,7 ms de media y 260,3 ms en p50. No hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acc@1 (AJIMEE-Bench) | MinCER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jwtd-zenz-v3.1-small-r1 | no disponible | no disponible | 84,50% (FP16) / 86,00% (Q8_0) | 1,28% / 1,15% | CC BY-SA 4.0 | Hugging Face (safetensors, GGUF) |
| zenz-v3.1-small (base) | no disponible | no disponible | 87,00% (BF16/FP16/Q8_0) | 1,91%-2,00% | CC BY-SA 4.0 | Hugging Face |
| zenz-v3.1-small (Q5_K_M GGUF) | no disponible | no disponible | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face (distribucion oficial) |

El modelo ajustado presenta una ligera caida en Acc@1 (84,50% frente a 87,00% del base en FP16) pero una mejora notable en MinCER (1,28% frente a 1,91% en FP16; 1,15% frente a 1,92% en Q8_0), lo que indica una mejor correccion de errores de caracteres a costa de una tasa de acierto exacto ligeramente inferior. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de entrenamiento: el modelo fue entrenado con todos los splits de JWTD v2, incluido el split de test de AJIMEE-Bench, por lo que las metricas de dicho benchmark no son una evaluacion independiente y pueden estar sobreestimadas.
- Riesgo de alucinacion: como modelo generativo, puede producir conversiones incorrectas o inventar kanji no presentes en la entrada; se recomienda validacion en produccion.
- Limitaciones de contexto e idioma: el modelo solo soporta japones (ja) y no se dispone de informacion sobre la longitud de contexto maxima.
- Restricciones de licencia: CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia; para uso comercial es necesario cumplir con estas condiciones y con las del modelo base y del dataset JWTD v2 (CC BY-SA 3.0).
- Caveat para produccion: la model card no proporciona detalles sobre parametros totales, contexto ni datos de entrenamiento, lo que limita la evaluacion completa del modelo; se recomienda validar el rendimiento en el dominio especifico de uso.

## Enlaces

- Hugging Face: https://huggingface.co/dtt-jp/jwtd-zenz-v3.1-small-r1
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.1-small
- Benchmark AJIMEE-Bench: https://github.com/azooKey/AJIMEE-Bench
- Dataset JWTD v2: no disponible (referenciado en la model card como Kyoto University Japanese Wikipedia Typo Dataset v2, CC BY-SA 3.0)
