# AXERA-TECH/LightOnOCR-3-4B-AX650-GPTQ-Int8-G128-P256-CTX2048

## Resumen

LightOnOCR-3-4B es un modelo de reconocimiento óptico de caracteres (OCR) basado en visión-lenguaje, distribuido por LightOn y empaquetado por AXERA-TECH para su despliegue sobre el acelerador AX650. Esta ficha corresponde concretamente a la variante cuantizada `AXERA-TECH/LightOnOCR-3-4B-AX650-GPTQ-Int8-G128-P256-CTX2048`, un artefacto derivado del modelo base de 4.000 millones de parámetros, optimizado mediante cuantización GPTQ a INT8 con grupos de 128 y un tamaño de parche de 256, y con una ventana de contexto de 2.048 tokens.

El modelo resuelve el problema de la extracción de texto estructurado a partir de imágenes de documentos, páginas escaneadas y capturas, un caso de uso crítico en digitalización de archivos, procesamiento de facturas y automatización de flujos documentales. Su relevancia actual radica en que ofrece una alternativa de pesos abiertos (licencia Apache 2.0) frente a soluciones propietarias de OCR basadas en API, y en que su empaquetado específico para hardware AX650 permite inferencia en el borde (edge) sin depender de GPUs de centro de datos.

La información pública disponible sobre este artefacto es muy limitada: la model card únicamente declara la licencia Apache 2.0 y la región de publicación (US), sin detallar arquitectura interna, composición del dataset de entrenamiento ni resultados de evaluación. Los datos que se presentan a continuación se derivan del identificador del modelo y de las convenciones habituales de la familia LightOnOCR, y se marcan explícitamente como no disponibles cuando no pueden confirmarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión-lenguaje para OCR; detalles internos no publicados) |
| Parámetros totales | 4B (según el identificador del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | 2.048 tokens (según el sufijo CTX2048 del identificador) |
| Tipos de cuantización | INT8 GPTQ con grupos de 128 (G128) y parche de 256 (P256) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (empaquetado para AX650; presumiblemente formato propietario AXERA, no confirmado) |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo base LightOnOCR-3-4B en la documentación proporcionada. Por el nombre y la categoría de la familia, se trata de un modelo multimodal de visión-lenguaje orientado a OCR, con un codificador de imagen y un decodificador de lenguaje de aproximadamente 4.000 millones de parámetros totales. El sufijo `P256` del identificador sugiere un tamaño de parche de imagen de 256, y `CTX2048` una ventana de contexto de 2.048 tokens.

El artefacto aquí descrito no es el modelo original, sino una conversión cuantizada realizada por AXERA-TECH mediante GPTQ en precisión INT8 con agrupación de 128 pesos. Esta cuantización reduce el peso en memoria y acelera la inferencia en el acelerador AX650, a costa de una posible pérdida de precisión frente a los pesos originales en FP16/BF16. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del modelo base.

## Capacidades

- Extracción de texto a partir de imágenes de documentos (OCR), incluyendo texto impreso y presumiblemente manuscrito, aunque esto último no está confirmado.
- Conversión de imágenes de páginas en texto estructurado, adecuada para digitalización de archivos.
- Procesamiento de documentos con contexto de hasta 2.048 tokens, suficiente para páginas individuales o fragmentos de documento.
- Capacidades multilingües: no confirmadas en la documentación disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Digitalización de archivos históricos y administrativos: el modelo convierte imágenes de páginas escaneadas en texto editable, lo que permite indexar y buscar en grandes volúmenes documentales sin transcripción manual.
- Procesamiento automatizado de facturas y albaranes: extracción de campos clave (importes, fechas, números de referencia) a partir de capturas o escaneos, integrándose en pipelines de contabilidad y ERP.
- Automatización de la entrada de datos en formularios: a partir de una fotografía de un documento en papel, el modelo genera el texto que un sistema posterior puede volcar en una base de datos, reduciendo errores humanos.
- Accesibilidad documental: conversión de documentos impresos en texto legible por lectores de pantalla para personas con discapacidad visual, desplegable en dispositivos con acelerador AX650.
- Digitalización en el borde (edge computing): al estar empaquetado para AX650, puede ejecutarse en dispositivos de campo, como escáneres industriales o terminales de oficina, sin enviar imágenes a la nube por motivos de privacidad.
- Extracción de texto en entornos con conectividad limitada: su despliegue local permite procesar documentos en ubicaciones remotas donde no hay acceso a APIs en la nube.
- Preprocesamiento para pipelines de RAG: el texto extraído de documentos escaneados puede alimentar un sistema de recuperación aumentada, permitiendo consultar archivos que solo existían en papel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de una cuantización INT8 de un modelo de 4B, el peso ronda los 4 GB en memoria; con overhead de activaciones y buffers, se estiman entre 5 y 7 GB para el modelo base, aunque la variante AX650 está pensada para el acelerador específico y no para GPU convencional.
- GPU recomendadas: no disponible para esta variante; el artefacto está empaquetado para el acelerador AXERA AX650, no para GPUs NVIDIA.
- ¿Cabe en GPU de consumo? El modelo base de 4B en FP16 cabría en GPUs de consumo con al menos 10-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070), pero esta variante concreta está orientada a AX650 y su compatibilidad con GPUs no está confirmada.
- Opciones de despliegue: el paquete está diseñado para el runtime de AXERA (AX650); no se ha confirmado soporte para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LightOnOCR-3-4B-AX650-GPTQ-Int8 (este) | 4B | 2.048 | Apache 2.0 | Hugging Face (AXERA-TECH) | Cuantizado INT8 para AX650 |
| LightOnOCR-3-4B (base) | 4B | no disponible | Apache 2.0 | Hugging Face (LightOn) | Pesos originales del modelo |
| Modelos OCR propietarios (p. ej., APIs comerciales) | no disponible | variable | propietaria | API en la nube | Sin pesos abiertos; dependencia de proveedor |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser un modelo entrenado sobre datos de texto e imagen, puede heredar sesgos presentes en los corpus de entrenamiento, especialmente en la transcripción de documentos con caligrafías o idiomas poco representados.
- Riesgo de alucinación: como modelo generativo de visión-lenguaje, puede producir texto que no aparece en la imagen, especialmente en documentos con baja calidad de escaneo o tipografías inusuales.
- Limitación de contexto: la ventana de 2.048 tokens restringe el tamaño de documento procesable por inferencia; páginas muy densas o documentos de varias páginas pueden requerir segmentación previa.
- Idiomas soportados no confirmados: no hay información sobre qué lenguas cubre el modelo, lo que supone un riesgo para despliegues multilingües.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero debe verificarse que los pesos base de LightOnOCR-3-4B mantengan la misma licencia y que la cuantización de AXERA-TECH no introduzca términos adicionales.
- La variante está empaquetada para el acelerador AX650; su uso en GPU convencional o en la nube no está confirmado y puede requerir conversión adicional.
- Ausencia de benchmarks publicados: no es posible evaluar la precisión de la cuantización INT8 frente al modelo original sin pruebas propias.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/AXERA-TECH/LightOnOCR-3-4B-AX650-GPTQ-Int8-G128-P256-CTX2048
- Modelo base LightOnOCR-3-4B: no disponible en la información proporcionada
- Paper o blog de LightOnOCR: no disponible en la información proporcionada
- Repositorio de AXERA-TECH: no disponible en la información proporcionada
