# AXERA-TECH/LightOnOCR-3-4B-AX650-GPTQ-Int4-G128-P256-CTX2048

## Resumen

LightOnOCR-3-4B-AX650-GPTQ-Int4-G128-P256-CTX2048 es una distribucion cuantizada del modelo LightOnOCR-3-4B, un modelo de reconocimiento optico de caracteres (OCR) basado en vision-lenguaje de aproximadamente 4.000 millones de parametros, publicado por AXERA-TECH. El identificador del repositorio codifica la configuracion de despliegue: cuantizacion GPTQ de 4 bits con grupos de 128, resolucion de parche de 256 y ventana de contexto de 2048 tokens, orientada al acelerador AX650 de la propia compania.

El modelo resuelve la conversion de imagenes de documentos en texto estructurado, una tarea critica para pipelines de digitalizacion, extraccion de datos y automatizacion documental. Su interes practico radica en que empaqueta un modelo OCR de 4B en un formato de 4 bits optimizado para hardware de borde (edge) de bajo consumo, lo que permite ejecutar OCR de calidad en dispositivos empotrados en lugar de depender de GPUs de centro de datos.

La informacion publicada en el repositorio de Hugging Face es extremadamente limitada: la model card solo declara la licencia Apache 2.0 y la region de publicacion, sin detallar arquitectura interna, datos de entrenamiento, idiomas soportados ni resultados de benchmarks. Los datos tecnicos de esta ficha se derivan del identificador del modelo y de las convenciones habituales de la familia LightOnOCR, y se marcan explicitamente como no disponibles cuando no pueden confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje para OCR (detalles internos no disponibles) |
| Parametros totales | ~4.000 millones (segun el identificador del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (segun el identificador del modelo) |
| Tipos de cuantizacion | GPTQ Int4, grupos de 128 (G128) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GPTQ Int4 (formato de despliegue para AX650; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el proceso de entrenamiento, el volumen de tokens utilizados, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El identificador del modelo indica un pipeline de vision-lenguaje aplicado a OCR, con un codificador visual que opera sobre parches de 256 (P256) y un decodificador de lenguaje con contexto de 2048 tokens.

La innovacion tecnica documentada en el repositorio es la cuantizacion GPTQ de 4 bits con granularidad de grupo de 128, empaquetada especificamente para el acelerador AX650 de AXERA-TECH. Esta configuracion reduce la huella de memoria del modelo de 4B a aproximadamente 2 GB de pesos, lo que habilita su ejecucion en hardware de borde con NPU dedicada. No se dispone de detalles sobre el algoritmo de calibracion, el dataset de calibracion ni la perdida de precision introducida por la cuantizacion.

## Capacidades

- Reconocimiento optico de caracteres sobre imagenes de documentos, con salida de texto transcrito.
- Procesamiento de documentos con contexto de 2048 tokens, adecuado para paginas individuales o fragmentos de documentos.
- Ejecucion en hardware de borde mediante el acelerador AX650 con pesos cuantizados a 4 bits.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades multilingues: no disponible en la informacion publicada.
- Capacidades especiales (modo thinking, vision adicional, audio): no disponible en la informacion publicada.

## Casos de uso

- Digitalizacion de documentos en dispositivos de borde: el modelo puede ejecutarse en el acelerador AX650 integrado en camaras, escaneres o terminales de punto de venta, transcribiendo documentos sin enviar imagenes a la nube y reduciendo la latencia y los costes de ancho de banda.
- Extraccion de datos de facturas y recibos: con 2048 tokens de contexto, puede procesar documentos de una pagina y devolver el texto para su posterior parseo a campos estructurados en un pipeline de contabilidad automatizada.
- Procesamiento de formularios en oficinas de atencion al publico: el despliegue en hardware de bajo consumo permite digitalizar formularios rellenados a mano en el mismo lugar de recepcion, con la privacidad que aporta el procesamiento local.
- Lectura de matricula y documentacion en entornos logisticos: integrado en terminales de almacen con NPU AX650, el modelo puede transcribir albaranes y etiquetas en tiempo real sin conectividad a internet.
- Archivado masivo con requisitos de privacidad: al ejecutarse localmente en hardware de borde, permite digitalizar documentos sensibles (sanitarios, legales) sin que las imagenes abandonen la instalacion.
- Automatizacion de accesibilidad: transcripcion de documentos impresos a texto para lectores de pantalla en dispositivos empotrados de bajo coste, aprovechando la cuantizacion de 4 bits para mantener el consumo energetico reducido.
- Preprocesado en pipelines de RAG documental: el modelo puede actuar como primer eslabon que convierte PDFs e imagenes escaneadas en texto antes de la indexacion vectorial, ejecutandose en el mismo nodo de borde que el resto del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB de pesos en GPTQ Int4 (4B parametros a 4 bits), mas overhead de activaciones y cache KV para 2048 tokens; el total depende de la implementacion.
- GPU recomendadas: el formato esta optimizado para el acelerador AX650 de AXERA-TECH; no se documenta compatibilidad con GPUs NVIDIA.
- Cabe en GPU de consumo: no confirmado; por tamano (unos 2 GB de pesos) cabria teoricamente en GPUs con 4-6 GB de VRAM, pero el formato GPTQ empaquetado para AX650 puede no ser directamente cargable en CUDA.
- Opciones de despliegue: el repositorio apunta al runtime de AXERA para AX650; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| LightOnOCR-3-4B-AX650-GPTQ-Int4 (este) | ~4B | 2048 | GPTQ Int4 G128 | Apache 2.0 | OCR en borde (AX650) |
| LightOnOCR-3-4B (original) | ~4B | no disponible | FP16/BF16 | Apache 2.0 | OCR en GPU |
| Otros modelos OCR vision-lenguaje de ~4B | ~4B | variable | variable | variable | OCR general |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma; se recomienda evaluar el modelo en el dominio objetivo antes de usarlo en produccion.
- La cuantizacion GPTQ Int4 puede degradar la precision del OCR en documentos con tipografias poco comunes, ruido o baja resolucion; no se han publicado metricas de la perdida de calidad respecto al modelo original.
- El contexto de 2048 tokens limita la transcripcion a documentos de una pagina o fragmentos; documentos largos requeriran segmentacion previa.
- El formato esta empaquetado para el acelerador AX650; su portabilidad a otras plataformas (CUDA, ROCm, CPU) no esta confirmada y puede requerir conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base LightOnOCR-3-4B y de cualquier dependencia del runtime de AXERA.
- No se documentan idiomas soportados; el rendimiento en castellano u otras lenguas distintas del ingles no esta garantizado.
- El repositorio no registra descargas ni likes y fue creado y actualizado en la misma fecha, lo que sugiere una publicacion reciente sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/LightOnOCR-3-4B-AX650-GPTQ-Int4-G128-P256-CTX2048
- Modelo base LightOnOCR-3-4B: no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
- Documentacion del acelerador AX650 de AXERA-TECH: no disponible en la informacion proporcionada
