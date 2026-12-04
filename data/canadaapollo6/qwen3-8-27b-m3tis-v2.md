# CanadaApollo6/Qwen3.8-27B-M3TiS-v2

## Resumen

Qwen3.8-27B-M3TiS-v2 es un paquete de pesos publicado por CanadaApollo6 que empaqueta el checkpoint EXL3 de 4,00 bpw de turboderp para el modelo Qwen3.8-27B, un modelo denso de visión-lenguaje de 27 mil millones de parámetros desarrollado originalmente por Qwen. El repositorio no contiene un modelo entrenado desde cero, sino una distribución preparada para el motor de inferencia M3TiS, orientada a ejecutarse en una única GPU de consumo NVIDIA RTX 3090 con 24 GiB de VRAM.

La relevancia de esta ficha radica en que demuestra el patrón actual de cuantización agresiva (4 bits por peso) combinada con motores especializados para hacer viable un modelo de 27B en hardware de gama alta de consumo. El paquete incluye los dos shards de safetensors con los pesos del codificador de visión y del modelo de lenguaje, además de la configuración de generación, preprocesador de imágenes, tokenizador y plantilla de chat.

Cabe destacar que el dato real de parámetros de los safetensors publicados es de 8.430.253.296, muy inferior a los 27B que sugiere el nombre del modelo base; esta discrepancia debe tenerse en cuenta al evaluar el repositorio. La licencia es Apache 2.0, heredada del modelo base y del checkpoint cuantizado de turboderp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con codificador de visión (vision-language), segun el modelo base Qwen3.8-27B; pesos cuantizados en formato EXL3 |
| Parametros totales | 8.430.253.296 (segun safetensors del repo); el modelo base se denomina 27B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 4,00 bits por peso (4.00 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards: model-00001-of-00002, model-00002-of-00002) con index.json |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer denso de visión-lenguaje que combina un codificador de imágenes con un modelo de lenguaje. El paquete M3TiS-v2 no reentrena el modelo: redistribuye el checkpoint EXL3 de 4,00 bpw publicado por turboderp en la rama `4.00bpw`, que a su vez deriva del checkpoint original de Qwen. La cuantización EXL3 reduce el tamaño de los pesos a aproximadamente 4 bits por parámetro, lo que permite cargar el modelo en 24 GiB de VRAM.

El motor M3TiS carga directamente los dos shards de safetensors y, en el primer uso, puede construir una caché de pesos empaquetados vinculada a los shards locales y a la configuración de carga. El catálogo de M3TiS empareja este modelo con `incoai/Qwen3.8-27B-DFlash2` (probablemente un drafter para decodificación especulativa) y con el adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias al codificador de visión incluido en los pesos.
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen3.8-27B.
- Integración con el motor M3TiS mediante API local en `http://127.0.0.1:8080`.
- Soporte de adaptadores LoRA externos (el catálogo referencia el adaptador Pi).
- Posible uso de decodificación especulativa con el drafter DFlash2 referenciado en el catálogo.
- Capacidades de tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local con imágenes: el modelo puede recibir una imagen y una pregunta en texto y generar una respuesta descriptiva, adecuado para prototipos de análisis visual en una estación de trabajo con RTX 3090.
- Automatización de soporte técnico con capturas de pantalla: un operador envía una captura de error y el modelo interpreta la imagen junto con el contexto textual para proponer una solución.
- Procesamiento de documentos escaneados en local: extracción de información de facturas o formularios mediante el codificador de visión, sin enviar datos a servicios en la nube.
- Desarrollo de asistentes de accesibilidad: descripción de imágenes para usuarios con discapacidad visual, ejecutado en hardware propio.
- Investigación en cuantización: evaluación del impacto de EXL3 a 4,00 bpw frente al checkpoint original, útil para estudiar degradación de calidad en tareas de visión-lenguaje.
- Despliegue de un endpoint local para pruebas de integración: el servidor M3TiS en `127.0.0.1:8080` permite conectar aplicaciones cliente durante el desarrollo.
- Experimentación con adaptadores LoRA: combinación del modelo cuantizado con el adaptador Pi para tareas específicas, sin necesidad de reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GiB (RTX 3090) según la model card; el repo ocupa 16,9 GB, por lo que el modelo cuantizado cabe en 24 GiB con margen para cachés.
- GPU recomendada: NVIDIA RTX 3090 (24 GiB) en Linux; no se documentan otras GPU.
- RAM del sistema: 64 GiB en la estación de referencia, necesaria para la tabla de embeddings y buffers del cargador.
- Almacenamiento: 16 GiB en NVMe para el paquete, más espacio para drafter, adaptador y cachés locales.
- Cabe en GPU de consumo: sí, en RTX 3090 según la model card; no se confirma compatibilidad con otras GPU de consumo.
- Opciones de despliegue: motor M3TiS (`metis pull`, `metis run`), con API local en el puerto 8080. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.8-27B-M3TiS-v2 | 8,43B (safetensors); base 27B | No disponible | EXL3 4,00 bpw | Apache 2.0 | M3TiS, RTX 3090 |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | FP original | Apache 2.0 | Requiere hardware de mayor VRAM |
| turboderp/Qwen3.8-27B-exl3 (4.00bpw) | 27B | No disponible | EXL3 4,00 bpw | Apache 2.0 | Motores compatibles EXL3 |

La comparativa con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de parámetros: el nombre indica 27B pero los safetensors suman 8.430.253.296 parámetros; conviene verificar la integridad del paquete antes de usarlo en producción.
- Repositorio sin descargas ni likes y creado recientemente (2026-12-04), lo que reduce la validación comunitaria.
- La cuantización EXL3 a 4,00 bpw puede degradar la calidad respecto al checkpoint original, especialmente en tareas de razonamiento y visión.
- No se documentan idiomas soportados; el rendimiento multilingüe es incierto.
- No se especifica la longitud de contexto, lo que impide planificar cargas de contexto largo.
- Dependencia del motor M3TiS: no se confirma compatibilidad con ecosistemas estándar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de copyright de Qwen y turboderp incluido en el fichero LICENSE.
- Hardware restringido a RTX 3090 en Linux según la model card; otras GPU no están validadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CanadaApollo6/Qwen3.8-27B-M3TiS-v2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint EXL3 de turboderp (rama 4.00bpw): https://huggingface.co/turboderp/Qwen3.8-27B-exl3/tree/4.00bpw
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Adaptador LoRA Pi: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
