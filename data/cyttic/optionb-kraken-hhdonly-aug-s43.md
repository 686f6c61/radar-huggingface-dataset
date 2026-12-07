# cyttic/optionb-kraken-hhdonly-aug-s43

## Resumen

optionb-kraken-hhdonly-aug-s43 es un modelo de reconocimiento de líneas de texto manuscrito (line recognizer) entrenado con la herramienta `ketos` de la familia Kraken 7.3, sobre la red VGSL por defecto. Lo desarrolla el usuario cyttic y se enmarca en un trabajo de evaluación comparativa de reconocimiento de escritura manuscrita sobre el conjunto de datos HHD, en su partición Option-B. No es un modelo de lenguaje generativo: es un modelo OCR/HWR especializado en transcribir imágenes de líneas manuscritas a texto.

El modelo se ha entrenado desde cero sobre 3.872 líneas de entrenamiento de la partición `cyttic/hhd-optionb-split`, con parada temprana sobre 949 líneas de desarrollo (20% de los escritores del conjunto de entrenamiento, semilla 42) y una única evaluación sobre 955 líneas de test disjuntas por escritor y por párrafo. Incorpora aumento de datos (`--augment`) y un tamaño de lote de 16. El resultado reportado es un CER de 0,0735 y un WER de 0,3063 medidos con jiwer sobre texto en bruto.

Su relevancia es acotada y experimental: sirve como línea base para el ítem de revisión #12 del proyecto del autor y como referencia reproducible de un pipeline Kraken completo (partición de datos, entrenamiento con aumento, parada temprana y evaluación única). El repositorio no contiene pesos publicados (0,0 GB) ni documentación adicional sobre arquitectura, idiomas o formato de salida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red VGSL por defecto de Kraken 7.3 (reconocedor de líneas, `ketos train`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no contiene pesos: 0,0 GB) |

## Arquitectura y entrenamiento

El modelo emplea la red VGSL por defecto que genera `ketos train` en Kraken 7.3, una arquitectura de reconocimiento de líneas orientada a la transcripción de imágenes de texto manuscrito. No se dispone de detalles sobre el número de capas, canales o parámetros, ya que la model card no los especifica y el repositorio no incluye los pesos.

El entrenamiento se realizó desde cero sobre la partición HHD Option-B (`cyttic/hhd-optionb-split`), con 3.872 líneas de entrenamiento, aumento de datos activado y tamaño de lote 16. La parada temprana se aplicó sobre 949 líneas de desarrollo correspondientes al 20% de los escritores del conjunto de entrenamiento (semilla 42). El mejor modelo se evaluó una sola vez sobre 955 líneas de test disjuntas por escritor y por párrafo, evitando fuga de información entre particiones. La ejecución se identifica como `kraken_aug_s43` con semilla 43. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, propias de modelos de lenguaje y no aplicables a este tipo de reconocedor.

## Capacidades

- Reconocimiento de líneas de texto manuscrito: transcribe imágenes de líneas a texto plano.
- Entrenamiento con aumento de datos, lo que puede aportar cierta robustez ante variaciones de estilo de escritura.
- Evaluación reproducible sobre una partición de test disjunta por escritor y párrafo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingües: no disponibles (no se documenta el idioma del corpus HHD).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del reconocimiento de líneas.

## Casos de uso

- Transcripción de manuscritos históricos: el modelo puede procesar líneas segmentadas de documentos manuscritos y devolver texto, adecuado si el dominio coincide con el corpus HHD; su CER de 0,0735 en test sugiere una calidad razonable para revisión asistida.
- Línea base en investigación HWR: sirve como referencia cuantitativa (CER/WER) para comparar nuevas particiones, aumentos de datos o arquitecturas sobre el mismo split Option-B.
- Reproducción de pipelines Kraken: el modelo documenta una configuración completa (`ketos train`, VGSL por defecto, lote 16, `--augment`, parada temprana) que puede replicarse para entrenar reconocedores en otros corpus.
- Evaluación de robustez por escritor: al usar un test disjunto por escritor y párrafo, es útil para medir generalización a escritores no vistos en tareas de validación interna.
- Prototipado de digitalización documental: en flujos con segmentación de líneas previa, puede integrarse como etapa de reconocimiento para generar borradores de transcripción que después se corrijan manualmente.
- Comparación de estrategias de aumento de datos: el identificador `aug` y la semilla permiten contrastar esta ejecución con variantes sin aumento para cuantificar su efecto en CER y WER.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto | Herramienta |
|---|---|---|---|
| CER | 0,0735 | 955 líneas de test (disjuntas por escritor y párrafo) | jiwer, texto en bruto |
| WER | 0,3063 | 955 líneas de test (disjuntas por escritor y párrafo) | jiwer, texto en bruto |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene pesos ni documentación de tamaño).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Kraken 7.3 (herramienta nativa del modelo); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de reconocedor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros reconocedores de líneas Kraken comparables ni resultados de benchmarks de alternativas sobre el mismo split.

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB y no contiene pesos: no es posible ejecutar el modelo tal cual desde Hugging Face sin los artefactos de entrenamiento del autor.
- El rendimiento reportado (CER 0,0735, WER 0,3063) corresponde a una única evaluación sobre un split concreto; no hay validación cruzada ni intervalos de confianza.
- El WER de 0,3063 indica que aproximadamente una de cada tres palabras presenta algún error, lo que exige revisión humana en usos de producción.
- El dominio está limitado al corpus HHD; no se documenta su comportamiento en otros estilos de escritura, idiomas o tipos de documento.
- No se especifican sesgos conocidos, pero un corpus de escritores acotado puede introducir sesgos hacia estilos, géneros o procedencias presentes en los datos.
- Riesgo de alucinación en sentido generativo no aplica; sí existe riesgo de sustituciones y omisiones sistemáticas en la transcripción.
- La licencia MIT permite uso comercial, pero al no publicarse pesos ni código de entrenamiento, la reutilización práctica queda condicionada a la disponibilidad de los artefactos.
- No se documentan requisitos de preprocesado (resolución, binarización, segmentación de líneas) que son críticos para reproducir el CER reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-kraken-hhdonly-aug-s43
- Partición de datos referenciada: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Kraken (herramienta de reconocimiento): https://github.com/mittagessen/kraken
- jiwer (métrica CER/WER): https://github.com/jitsi/jiwer
