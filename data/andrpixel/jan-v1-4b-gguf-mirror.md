# AndrPixel/Jan-v1-4B-GGUF-mirror

## Resumen

Jan-v1-4B-GGUF-mirror es un espejo no oficial (mirror) del archivo cuantizado `Jan-v1-4B-Q4_K_M.gguf` publicado originalmente por janhq en el repositorio `janhq/Jan-v1-4B-GGUF`. No se trata de un modelo nuevo ni de una versión modificada: es una copia byte a byte del archivo original en la revisión `a567ac3bab9d26fc0ddce96c2c21439b1ea7d115`, con el mismo hash SHA-256 (`5c083ee3b4b4b099e26299a34b6b9c4a90839aaade6ef35554197ce35dcfd83a`). El autor del espejo es el usuario AndrPixel y lo publica con fines de prueba de su aplicación "Мой сервер с ИИ" (Mi servidor con IA).

El modelo subyacente, Jan-v1-4B, es un modelo conversacional de aproximadamente 4.022 millones de parámetros (4B) desarrollado por Jan (janhq), la empresa detrás de la aplicación de escritorio Jan. Está pensado para ejecución local en hardware de consumo y se distribuye en formato GGUF cuantizado Q4_K_M, lo que reduce su huella a unos 2,5 GB en disco.

Dado que este repositorio es únicamente un espejo, toda la información técnica sustantiva (arquitectura, datos de entrenamiento, benchmarks) corresponde al modelo original de janhq, y buena parte de esos detalles no están disponibles en la información proporcionada. Esta ficha documenta lo que se puede verificar y marca explícitamente como "no disponible" todo lo demás.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base conversacional de janhq; detalles no incluidos en la informacion) |
| Parametros totales | 4.022.468.096 (aprox. 4B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este espejo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 2,5 GB |
| SHA-256 del archivo | 5c083ee3b4b4b099e26299a34b6b9c4a90839aaade6ef35554197ce35dcfd83a |
| Revision de origen | a567ac3bab9d26fc0ddce96c2c21439b1ea7d115 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Jan-v1-4B en los datos proporcionados: no se especifica si es un transformer denso, si emplea atencion lineal, decodificacion especulativa u otras innovaciones. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones.

Lo unico verificable es que el artefacto distribuido en este repositorio es una cuantizacion Q4_K_M del modelo original, generada por janhq y replicada sin modificaciones. La cuantizacion Q4_K_M es una tecnica de cuantizacion de pesos a 4 bits con mezcla de precision (algunas capas en 5 o 6 bits) propia del ecosistema llama.cpp, que reduce el peso del modelo aproximadamente a una cuarta parte del original en FP16 manteniendo una calidad cercana a la del modelo sin cuantizar.

## Capacidades

- Generacion de texto conversacional multi-turno (el repositorio esta etiquetado como `conversational`).
- Ejecucion local en hardware de consumo gracias al formato GGUF y la cuantizacion Q4_K_M.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere integracion con APIs de inferencia tipo OpenAI.
- Capacidades de razonamiento, codigo, matematicas, vision o audio: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).

## Casos de uso

- Pruebas de integracion de servidores de IA locales: el espejo se publico especificamente para testear la aplicacion "Мой сервер с ИИ", por lo que sirve como artefacto de validacion de pipelines de despliegue con llama.cpp u Ollama.
- Asistente conversacional de escritorio: al ser un modelo de 4B en Q4_K_M (2,5 GB), puede ejecutarse en un portatil moderno con 8-16 GB de RAM y ofrecer respuestas conversacionales sin conexion.
- Prototipado rapido de chatbots: su tamano permite iterar sobre prompts y flujos conversacionales en minutos, sin costes de API.
- Educacion y experimentacion: util para estudiar el comportamiento de modelos cuantizados de 4 bits frente a sus versiones completas.
- Despliegue en entornos con recursos limitados: servidores sin GPU o con GPUs de gama baja pueden servirlo por CPU con latencia aceptable para uso interactivo.
- Verificacion de integridad de artefactos: el hash SHA-256 documentado permite validar la cadena de procedencia en pipelines de MLOps que exigen trazabilidad de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,5-3,5 GB con Q4_K_M (el archivo pesa 2,5 GB; se necesita margen para el contexto KV).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); tambien funciona integramente en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan (aplicacion nativa del desarrollador), servidores compatibles con endpoints OpenAI; vLLM y TGI requeririan conversion a safetensors y no estan confirmados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jan-v1-4B (este espejo) | ~4B | no disponible | apache-2.0 | GGUF Q4_K_M | Espejo no oficial; modelo conversacional de janhq |
| Qwen2.5-3B-Instruct | ~3B | 32K (segun model card oficial) | apache-2.0 (variante 3B) | safetensors, GGUF | Alternativa de tamano similar con contexto documentado |
| Llama-3.2-3B-Instruct | ~3B | 128K (segun model card oficial) | Llama 3.2 Community License | safetensors, GGUF | Requiere aceptar licencia de Meta; no apache-2.0 |
| Phi-3.5-mini-instruct | ~3,8B | 128K (segun model card oficial) | MIT | safetensors, GGUF | Tamano casi identico; licencia permisiva |

Nota: los datos de los modelos comparativos provienen de sus model cards publicas y pueden variar; no se dispone de benchmarks del modelo Jan-v1-4B para una comparacion cuantitativa.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no debe citarse como publicacion del desarrollador original (janhq). Para atribucion y soporte, remitirse al repositorio original.
- Solo se distribuye una cuantizacion (Q4_K_M); no hay versiones FP16, Q8_0 ni Q5_K_M en este espejo.
- La cuantizacion a 4 bits puede degradar ligeramente la calidad frente al modelo original sin cuantizar, especialmente en tareas de razonamiento complejo o codigo.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- No se documentan los idiomas soportados; no se debe asumir un rendimiento multilingue sin verificar.
- Aunque la licencia declarada es apache-2.0, conviene confirmar los terminos en el repositorio original antes de un uso comercial en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El autor del espejo no ofrece garantias sobre el mantenimiento o la actualizacion del artefacto.

## Enlaces

- Repositorio espejo: https://huggingface.co/AndrPixel/Jan-v1-4B-GGUF-mirror
- Repositorio original: https://huggingface.co/janhq/Jan-v1-4B-GGUF
- Revision de origen: a567ac3bab9d26fc0ddce96c2c21439b1ea7d115
- Aplicacion Jan: https://jan.ai
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
