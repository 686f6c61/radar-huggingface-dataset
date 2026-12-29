# I-AM-RICH/kotobasenpai-pitch-accent-v1

## Resumen
KotobaSenpai Neural Pitch-Accent Fallback Model (v1) es un modelo neuronal compacto en formato ONNX que predice el acento tonal (pitch accent) del japones a partir de rasgos morfologicos de UniDic 3.1.0. Lo desarrolla el usuario I-AM-RICH como capa opcional ("Layer 5") de respaldo dentro del proyecto KotobaSenpai, una herramienta de procesamiento linguistico japones. Su objetivo es cubrir los casos en los que las reglas o diccionarios deterministas no resuelven el acento tonal, especialmente en compuestos multi-token.

El modelo emplea una arquitectura de dos capas de BiGRU residual con dimensión oculta H=256 y esquema de versionado `schema_version = 1`. Con un unico fichero de pesos de 7,81 MiB, esta disenado para ejecutarse en CPU con coste muy bajo, lo que lo hace apto para pipelines de texto japones que necesitan prosodia sin depender de GPU.

Su relevancia actual es acotada pero concreta: es un componente de nicho para sintesis de voz japonesa (TTS), analisis de prosodia y anotacion linguistica. El repo no registra descargas ni likes en el momento de la ficha y la model card es breve, por lo que muchos datos de entrenamiento y benchmarks generales no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiGRU residual de 2 capas (H=256), entrada de rasgos morfologicos UniDic 3.1.0 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo a nivel de frase/mora, sin ventana de contexto explicita) |
| Tipos de cuantizacion | no disponible; pesa 7,81 MiB en ONNX (precision no especificada) |
| Idiomas soportados | japones (`ja`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (pitch-accent.onnx); ficheros auxiliares vocab.json y model_config.json |

## Arquitectura y entrenamiento
El modelo es una red BiGRU residual de dos capas con estado oculto H=256 que consume caracteristicas morfologicas generadas por UniDic 3.1.0 (la version del diccionario se cita explicitamente como 3.1.0). El esqueleto residual de dos capas con H=256 lo convierte en un modelo de inferencia en CPU, con un unico fichero ONNX de 7,81 MiB y dos artefactos auxiliares: `vocab.json` (13,2 KiB) y `model_config.json` (2,3 KiB), ambos con hashes SHA-256 publicados en la model card.

Los datos de entrenamiento derivan estrictamente de dos fuentes bajo CC BY-SA 4.0: `sarulab-speech/jsut-label` (commit 1978271ca6212e1ea742da8f149160f5679e8971) y `mifunetoshiro/kanjium` (revision 9ebca4589565c696e7c39e089e2e928ad65f678c). No se documenta numero de tokens, composicion del dataset ni uso de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el diseno es un predictor secuencial a nivel de mora y frontera de frase.

## Capacidades
- Prediccion de acento tonal (pitch accent) en japones a nivel de frase y mora.
- Deteccion de fronteras de frase con F1 de 0,934 en el test de JSUT.
- Deteccion de nucleos de acento (nucleus) con F1 de 0,889 en JSUT.
- Prediccion de acento en compuestos multi-token desconocidos (exactitud 86,76% en el test de Kanjium).
- Salida con umbral calibrado para controlar precision frente a cobertura (umbrales 0,94 en JSUT y 0,90 en Kanjium).
- Ejecucion en CPU en formato ONNX, sin dependencias de GPU.
- No dispone de generacion de texto, razonamiento general, codigo, matemeticas, vision ni tool calling.

## Casos de uso
- Sintesis de voz japonesa (TTS): se usaría como capa de respaldo para asignar patrones de acento tonal a fonemas antes de la generacion prosodica, evitando errores en compuestos no cubiertos por el diccionario principal.
- Anotacion linguistica automatica: prediccion de acento en corpus japoneses de investigacion sin necesidad de GPU, gracias a su fichero ONNX de 7,81 MiB.
- Preprocesamiento de lectura furigana: al analizar texto con UniDic, el modelo aporta la curva de acento para herramientas de lectura asistida en tiempo real.
- Aplicaciones de aprendizaje de japones: generacion de pares kanji-lectura con marca de acento para ejercicios de pronunciacion, aprovechando su precision del 93,97% en mora en JSUT.
- Transcripcion y alineamiento prosodico: verificacion de acentos en transcripciones de audio usando umbral calibrado (0,94) para priorizar precision en la muestra etiquetada.
- Pipelines de procesamiento de texto sin GPU: integracion en servidores de bajo coste o entornos edge donde ejecutar inferencia ONNX en CPU con latencia baja es suficiente.
- Evaluacion de compuestos nuevos: deteccion de acentos en terminos no vistos durante el entrenamiento (1.661 compuestos de Kanjium con 86,76% de exactitud).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| JSUT test (199 utterances / 1.288 frases) | F1 frontera de frase | 0,934 |
| JSUT test | F1 nucleo | 0,889 |
| JSUT test | Precision de acento en mora | 93,97% |
| JSUT test, umbral calibrado 0,94 | Precision / cobertura | 93,85% / 39,28% |
| Kanjium compuestos multi-token (1.661 no vistos) | Exactitud | 86,76% |
| Kanjium, umbral calibrado 0,90 | Precision / cobertura | 95,60% / 53,34% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) porque el modelo no realiza esas tareas.

## Requisitos de hardware
- Inferencia en CPU: es el escenario principal; el fichero ONNX ocupa 7,81 MiB y no requiere VRAM dedicada.
- GPU recomendadas: no aplica; el modelo no esta pensado para GPU.
- Cabida en GPU de consumo: irrelevante por su tamano, puede ejecutarse en cualquier equipo, pero no aprovecha aceleracion GPU.
- Opciones de despliegue: ONNX Runtime (principal soportado), integrando `pitch-accent.onnx`, `vocab.json` y `model_config.json`; no hay artefactos GGUF, vLLM, Ollama ni TGI publicados.
- Latencia y throughput: no disponible; no se publican medidas.

## Comparativa con modelos similares
No disponible. No se identifican modelos publicos comparables de prediccion de acento tonal japones basados en UniDic en la informacion proporcionada.

## Limitaciones y advertencias
- Solo soporta japones; no hay capacidades multilingues.
- Lasmetricas publicadas proceden de un unico conjunto de evaluacion (JSUT y Kanjium) y no hay validacion cruzada independiente.
- El modelo es un respaldo opcional dentro de KotobaSenpai; no sustituye al diccionario principal ni a reglas deterministas.
- No se documentan sesgos ni riesgos de alucinacion en el sentido de generacion de texto, pero la prediccion de acento puede fallar en compuestos fuera de dominio.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribucion y compartir obras derivadas bajo la misma licencia, lo que condiciona productos propietarios.
- No se publican detalles de cuantizacion, precision numerica ni metadatos de entrenamiento (tokens, epocas, hiperparametros).
- La model card no documenta proceso de validacion ni calibracion fuera de los dos conjuntos citados.
- Descargas y likes en Hugging Face son 0 en la fecha de la ficha; el soporte de la comunidad y mantenimiento futuro no estan garantizados.

## Enlaces
- Hugging Face: https://huggingface.co/I-AM-RICH/kotobasenpai-pitch-accent-v1
- Proyecto KotobaSenpai: https://github.com/TreatTrick/KotobaSenpai
- Dataset JSUT label: https://github.com/sarulab-speech/jsut-label (commit 1978271ca6212e1ea742da8f149160f5679e8971)
- Dataset Kanjium: https://github.com/mifunetoshiro/kanjium (revision 9ebca4589565c696e7c39e089e2e928ad65f678c)
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
