# cstr/firered-ocr-crispembed-GGUF

## Resumen

FireRed-OCR es un modelo de visión-lenguaje (VLM) especializado en OCR estructurado de documentos, desarrollado por FireRedTeam como un fine-tune de Qwen3-VL 2B. Está orientado a la extracción de tablas, fórmulas matemáticas y documentos con estructura jerárquica, y alcanza un 92,94 % en OmniDocBench v1.5 según la model card del repositorio. Su entrenamiento emplea GRPO con restricciones de formato (Format-Constrained GRPO), con recompensas específicas para la sintaxis de fórmulas, la integridad de tablas y el cierre jerárquico de estructuras.

La ficha corresponde a `cstr/firered-ocr-crispembed-GGUF`, una conversión a formato GGUF del modelo original `FireRedTeam/FireRed-OCR`, publicada para su uso con el runtime CrispEmbed. No se ha entrenado, ajustado ni modificado la arquitectura: solo cambia la representación numérica de los pesos. El repositorio incluye ficheros corregidos que restauran el tokenizador BPE del upstream y aplican correcciones de tokens de parada, con verificación de paridad de logits frente al modelo nativo.

El modelo tiene 2.127.532.032 parámetros (aproximadamente 2,1 mil millones) y se distribuye bajo licencia Apache-2.0. Es relevante porque ofrece OCR de documentos estructurados en un tamaño que cabe en GPU de consumo, con cuantizaciones Q8_0 y F16 verificadas numéricamente contra el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: vision encoder Qwen3-VL ViT (24 capas, 1024d, patch 16, deepstack [5,11,17]) + LLM Qwen3-2B (28 capas, 2048d, GQA 16/8, QK norms, mRoPE interleaved) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y F16 (Q4_K descartado por no alcanzar el umbral de precisión) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo combina un encoder visual Qwen3-VL ViT de 24 capas con dimensión 1024, tamaño de patch 16 y conexiones deepstack en las capas [5, 11, 17], con un decodificador de lenguaje Qwen3-2B de 28 capas, dimensión 2048, atención GQA con ratio 16/8, normalización QK y mRoPE interleaved. El pipeline declarado en el Hub es image-to-text.

El entrenamiento del modelo upstream utiliza Format-Constrained GRPO, una variante de optimización por política con recompensas diseñadas para imponer restricciones de formato: sintaxis correcta de fórmulas, integridad de tablas y cierre jerárquico de estructuras documentales. La model card del repositorio GGUF no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO; indica explícitamente que esa documentación corresponde al proveedor upstream y no se ha rellenado en esta conversión.

La conversión a GGUF no altera arquitectura, vocabulario ni capacidades. Los ficheros corregidos restauran el tokenizador BPE del commit fijado `7bf5e9d91d3bb6bf91a3b6bc66d163096b696e50` del modelo original y requieren las correcciones de tokens de parada de CrispEmbed (commit f0ddbf31c o posterior). En cinco entradas sintéticas, cada fichero reprodujo los 752 IDs de token upstream hasta EOS; la model card advierte que esta prueba pequeña no establece la precisión sobre escaneos reales.

## Capacidades

- OCR de documentos con salida estructurada: tablas, fórmulas matemáticas y documentos con jerarquía.
- Generación de texto a partir de imágenes (pipeline image-to-text).
- Extracción de contenido con formato controlado gracias al entrenamiento con Format-Constrained GRPO.
- Soporte de fórmulas con sintaxis verificada por recompensa durante el entrenamiento.
- Preservación de integridad de tablas en la salida.
- Cierre jerárquico de estructuras documentales.
- Capacidades multilingües: no disponible (los idiomas no están documentados en la información proporcionada).
- Tool calling / function calling: no disponible.
- Modo thinking, visión o audio adicionales: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo extrae tablas de líneas de producto y totales manteniendo la integridad de la estructura, lo que permite volcar los datos directamente a un ERP o base de datos sin post-procesado manual extenso.
- Conversión de artículos científicos a Markdown: al estar entrenado para fórmulas y jerarquía documental, puede transformar PDFs con ecuaciones en documentos estructurados con sintaxis de fórmula válida, reduciendo el trabajo de corrección posterior.
- Extracción de tablas de informes financieros: la recompensa de integridad de tablas durante el entrenamiento lo hace adecuado para balances y estados de resultados donde una fila o columna desplazada invalida el dato.
- Procesamiento de documentación técnica y manuales: con 2,1 mil millones de parámetros cabe en GPU de consumo, por lo que se puede desplegar en estaciones de trabajo locales para digitalizar manuales internos sin enviar documentos a la nube.
- Pipeline de archivado documental por lotes: la cuantización Q8_0 ocupa unos 2,29 GB, lo que permite ejecutar varias instancias en una sola GPU o procesar lotes en paralelo con requisitos de memoria moderados.
- OCR en entornos con requisitos de soberanía de datos: al ser Apache-2.0 y ejecutable con CrispEmbed en local, encaja en organismos que no pueden externalizar documentos a servicios gestionados.
- Integración en aplicaciones de escritorio: el formato GGUF y el runtime CrispEmbed permiten incorporar OCR estructurado en herramientas locales sin dependencia de API externas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| OmniDocBench v1.5 | 92,94 % | Dato de la model card del repositorio GGUF, atribuido al modelo upstream |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales. La model card incluye además una verificación de paridad numérica de la conversión: en cinco entradas sintéticas, el fichero Q8_0 obtuvo un coseno mínimo de 0,995014 frente a los logits nativos y el F16 un coseno mínimo de 0,999852, reproduciendo ambos los 752 IDs de token upstream hasta EOS.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB con Q8_0 (fichero de 2.292.379.232 bytes) y aproximadamente 4,9 GB con F16 (fichero de 4.888.456.736 bytes), más el overhead de activaciones y del encoder visual.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q8_0; para F16 se recomienda partir de 8 GB. Modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes; el modelo es pequeño para A100/H100 y en esas GPU el cuello de botella será el preprocesado de imagen, no la inferencia.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más para Q8_0 y 8 GB o más para F16.
- Opciones de despliegue: CrispEmbed es el runtime previsto por el autor de la conversión. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FireRed-OCR (esta conversión GGUF) | 2,13 B | no disponible | 92,94 % en OmniDocBench v1.5 | Apache-2.0 | GGUF en Hugging Face, runtime CrispEmbed |
| Qwen3-VL 2B (modelo base) | ~2 B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Alternativas OCR VLM de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables de la misma categoría, por lo que la comparativa se limita al modelo base declarado y a la propia conversión.

## Limitaciones y advertencias

- La verificación de paridad numérica se realizó sobre cinco entradas sintéticas; la model card advierte explícitamente de que esta prueba no establece la precisión sobre escaneos reales.
- Los ficheros GGUF sin versionar anteriores carecen del tokenizador BPE y pueden imprimir IDs numéricos en lugar de texto; deben evitarse en producción.
- La cuantización Q4_K se descartó por no alcanzar el umbral de precisión; no hay una opción de 4 bits validada en este repositorio.
- Se requiere CrispEmbed en el commit f0ddbf31c o posterior para aplicar las correcciones de tokens de parada.
- La documentación del dataset de entrenamiento no está disponible en la model card upstream, según indica el propio repositorio; no se puede evaluar la composición de los datos ni posibles sesgos derivados de ellos.
- Los idiomas soportados no están documentados, lo que impide garantizar el rendimiento en castellano u otros idiomas distintos del que se usó en el entrenamiento.
- No se documenta la longitud de contexto, lo que limita la planificación de documentos muy extensos o de muchas páginas.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio no otorga derechos adicionales a los de la licencia upstream.
- Bajo el Reglamento (UE) 2024/1689, el proveedor del modelo sigue siendo el autor upstream; las cuestiones sobre contenido de entrenamiento o política de derechos de autor corresponden a FireRedTeam.
- No hay información disponible sobre tasas de alucinación ni sobre comportamiento en documentos degradados, manuscritos o baja resolución.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/firered-ocr-crispembed-GGUF
- Modelo base: https://huggingface.co/FireRedTeam/FireRed-OCR
- Commit fijado del modelo base: https://huggingface.co/FireRedTeam/FireRed-OCR/tree/7bf5e9d91d3bb6bf91a3b6bc66d163096b696e50
- Runtime CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
