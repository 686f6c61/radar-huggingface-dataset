# jwillberg/DeepSeek-V4.1-Flash-1214-NVFP4-DSpark-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-NVFP4-DSpark-Basalt es una conversión de terceros, mantenida por el usuario jwillberg, del checkpoint Heabsy/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 empaquetada en un único archivo Basalt v2 junto con el drafter DSpark. El paquete está pensado para despliegue en una sola GPU mediante el proyecto Basalt, e incluye pesos cuantizados en NVFP4 para los expertos enrutados y un mecanismo de decodificación especulativa (DSpark) para reducir latencia.

El modelo es de solo texto y no admite entrada de visión. El repositorio ocupa 427,4 GB y se distribuye en 25 partes numeradas de 16 GiB que deben ensamblarse en un único archivo `.basalt` verificando hashes SHA-256. La licencia es la Heabsy Model License, que restringe la inferencia alojada con ánimo comercial, por lo que no es una licencia abierta al uso comercial sin condiciones.

Su relevancia práctica es acotada: no es un modelo nuevo ni un entrenamiento propio, sino un empaquetado reproducible y verificado para un runtime concreto (Basalt 0.8.0 con parches) sobre hardware Blackwell de 96 GB de VRAM. Resulta útil para quien quiera evaluar el checkpoint Heabsy en un entorno de una sola GPU sin pasar por un proceso de conversión multi-fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint DeepSeek V4.1 Flash convertido; expertos enrutados en NVFP4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el paquete menciona 15.360 expertos enrutados, sin detallar cuántos se activan por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en los expertos enrutados; el resto del paquete son slices binarios sin cuantización adicional |
| Idiomas soportados | no disponible |
| Licencia | Heabsy Model License (licencia "other"); el modelo base DeepSeek se distribuye bajo licencia MIT |
| Formato de pesos | Basalt v2 (archivo único `.basalt` ensamblado a partir de 25 partes de 16 GiB) |
| Tamano del repositorio | 427,4 GB (427.427.372.165 bytes en el archivo ensamblado) |
| Modalidad | Solo texto (sin visión) |
| Runtime objetivo | Basalt 0.8.0 con parches referenciados |
| Drafter incluido | DSpark (decodificación especulativa) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del checkpoint original: no se indica si es un transformer denso, un MoE con un número concreto de parámetros totales y activos, ni detalles de atención. Lo único verificable es que el paquete conserva un diseño con expertos enrutados cuantizados en NVFP4 y que el proyecto de despliegue añade, en su versión 1.0.5, una caché compacta reversible en memoria para esos expertos, configurable como opción del motor e independiente del archivo.

Tampoco hay datos sobre el entrenamiento: no se especifica el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste. El nombre del checkpoint base incluye la etiqueta "Uncensored", pero la model card no documenta qué modificación concreta se aplicó respecto al modelo original de DeepSeek. La innovación técnica destacable de este paquete es operativa, no de modelado: la decodificación especulativa con el drafter DSpark y el formato Basalt v2 de archivo único con verificación criptográfica por secciones.

## Capacidades

- Generación de texto en modalidad exclusivamente textual; no hay soporte de imagen, audio ni vídeo.
- Decodificación especulativa mediante el drafter DSpark incluido en el paquete.
- Ejecución de los expertos enrutados desde un formato NVFP4 con caché compacta en memoria opcional (Basalt 1.0.5).
- Verificación de integridad del paquete mediante manifiesto con tamaños, orden, hashes SHA-256 por parte, digest del archivo ensamblado y checksums de secciones Basalt.
- Soporte de tool calling, agentes, modo de razonamiento o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de un checkpoint DeepSeek V4.1 Flash en una sola GPU: el paquete permite levantar el modelo en un RTX PRO 6000 Blackwell de 96 GB sin ejecutar una conversión multi-fuente, útil para pruebas de calidad antes de comprometerse con un despliegue mayor.
- Investigación sobre cuantización NVFP4 en expertos enrutados: al conservar los expertos en NVFP4 y ofrecer una caché en memoria reversible, sirve para medir el impacto de distintas políticas de caché en latencia y consumo de VRAM.
- Benchmarking de decodificación especulativa: la inclusión del drafter DSpark permite comparar throughput con y sin especulación sobre el mismo checkpoint y el mismo hardware.
- Reproducibilidad de artefactos: el manifiesto con SHA-256 por parte y digest final facilita auditorías de integridad en entornos donde los pesos deben verificarse antes de cargarse.
- Despliegue interno de solo texto: para tareas de generación de texto en infraestructura propia, siempre que se cumpla la sección 3 de la licencia Heabsy sobre inferencia alojada de pago.
- Referencia para integración con el runtime Basalt: los comandos `./serve.sh header`, `./serve.sh plan` y `./serve.sh start` documentan un flujo de validación previa (selección de GPU, drafter y expertos en disco) reutilizable como plantilla en otros despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona que las mediciones en GPU se realizaron con los metadatos originales del test pack de una sola GPU y que los 15.360 expertos enrutados pasaron un round-trip byte a byte por el layout compacto de memoria. También advierte de que no se garantiza ninguna aceleración concreta por el uso de la caché y de que las salidas generadas pueden variar según el muestreo y la colocación CPU/GPU.

## Requisitos de hardware

- VRAM: el host de referencia es una RTX PRO 6000 Blackwell Server Edition con 96 GB de VRAM; el modelo ensamblado ocupa 427,4 GB, por lo que los expertos se sirven desde disco o memoria del sistema con el layout del runtime.
- Memoria del sistema: 512 GiB de RAM en el host de referencia.
- Almacenamiento: al menos 450 GiB libres para el ensamblado con una parte preparada cada vez, más espacio separado para la imagen del contenedor y cachés; un checkout completo de las partes junto al archivo final ocupa aproximadamente el doble del tamaño del modelo (unos 800 GiB en el ensamblado manual).
- GPU consumer: no cabe en GPUs de consumo; el requisito de VRAM y de memoria del sistema excede lo disponible en tarjetas como la RTX 4090.
- Despliegue: runtime Basalt 0.8.0 con los parches referenciados y el proyecto deepseek-v4.1-flash-1214-rtxpro6000-basalt (versión 1.0.5 recomendada, con descargador que fija la revisión del Hub y verifica automáticamente). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card no publica cifras y advierte de que no se garantiza ninguna aceleración concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| jwillberg/DeepSeek-V4.1-Flash-1214-NVFP4-DSpark-Basalt | no disponible | no disponible | Basalt v2 (archivo único) | Heabsy Model License | Paquete de terceros con drafter DSpark; 427,4 GB; solo texto |
| heabsy/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 | no disponible | no disponible | no disponible | heabsy-model-license | Checkpoint base del que deriva esta conversión |
| Modelo original DeepSeek V4.1 Flash | no disponible | no disponible | no disponible | MIT (según la licencia incluida en el paquete) | Upstream de DeepSeek; el paquete incluye su LICENSE-MIT |

No hay datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Licencia restrictiva: la sección 3 de la Heabsy Model License limita la inferencia alojada a cambio de una tarifa o de otro beneficio comercial; la sección 4 regula la redistribución y obliga a mantener juntos los archivos de licencia y avisos.
- No es un modelo propio: la conversión se mantiene de forma independiente de los autores upstream y no certifica igualdad con el checkpoint Heabsy original antes de la conversión a Basalt.
- Validación parcial: solo diez de las secciones no-metadatos coinciden con el test pack de una sola GPU; la última sección actualiza la licencia y los campos de cabecera correspondientes, y las mediciones en GPU se hicieron con los metadatos originales.
- Solo texto: no admite entrada de visión.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; el checkpoint base lleva la etiqueta "Uncensored", lo que sugiere una reducción de filtros de seguridad sin que se detalle su alcance.
- Idiomas y contexto: no disponibles, por lo que no se puede garantizar cobertura multilingüe ni ventanas largas.
- Complejidad operativa: requiere ensamblar 25 partes con verificación SHA-256, espacio en disco de aproximadamente el doble del modelo durante el proceso y un runtime específico (Basalt 0.8.0 con parches).
- Sin garantía de rendimiento: la caché compacta en memoria para expertos es una opción del motor y no asegura aceleración; las salidas pueden variar según muestreo y colocación CPU/GPU.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jwillberg/DeepSeek-V4.1-Flash-1214-NVFP4-DSpark-Basalt
- Repositorio de despliegue Basalt: https://github.com/jwillberg/deepseek-v4.1-flash-1214-rtxpro6000-basalt
- Guía de configuración de modelos: https://github.com/jwillberg/deepseek-v4.1-flash-1214-rtxpro6000-basalt/blob/main/docs/models.md
- Checkpoint base: https://huggingface.co/heabsy/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4
- Archivos de licencia y avisos incluidos en el repo: LICENSE.md, THIRD_PARTY_NOTICES, LICENSE-MIT-DeepSeek, CHANGES.md
