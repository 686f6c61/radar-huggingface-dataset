# Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash es un artefacto listo para servir de Mistral 5 Nano - NemoChonk 95B (Preview), un modelo de mezcla de expertos (MoE) de Mistral, adaptado por Feyd89 para el runtime capy-flash v0.19.1 o superior. Añade a la variante solo-texto la torre de visión Pixtral del release original, con lo que el modelo pasa a aceptar texto e imágenes como entrada y devolver texto (pipeline image-text-to-text). El artefacto pesa 62,0 GB y está diseñado para ejecutarse en una o dos GPU de 16 GB de VRAM (probado en RTX 5070 Ti con arquitectura sm_120).

La relevancia del artefacto reside en la combinación de un modelo MoE de 95B parámetros totales con 7B activos y capacidades de visión, mediante una cuantización mixta MXFP4 (expertos) y MXFP8 (proyecciones densas) que reduce el peso lo suficiente para caber en hardware de consumo de gama alta. La torre de visión se mantiene en BF16 sin cuantizar (3,3 GB) y se transmite por etapas a la GPU solo durante la codificación de imagen, de modo que la VRAM queda reservada a los expertos. El modelo es una versión preview, por lo que no se han publicado métricas de precisión multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con torre de vision Pixtral y capa MTP |
| Parametros totales | 95B (nombre del modelo: 95B) |
| Parametros activos | 7B (nombre del modelo: A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos), MXFP8 (proyecciones densas), BF16/FP32 (resto); torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | ninfer (artefacto en dos ficheros .ninfer; no GGUF ni safetensors en este repo) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano - NemoChonk 95B (Preview), una arquitectura de mezcla de expertos con 95B parametros totales y 7B activos. El artefacto conserva byte a byte los pesos de texto de la variante capy-flash: expertos en MXFP4, proyecciones densas en MXFP8 y el resto en BF16 o FP32, junto con la capa MTP (multi-token prediction) y el tokenizador. Sobre esa base se añade la torre de vision Pixtral del release original con su proyector, en BF16 sin cuantizar (3,3 GB).

La integración de visión en capy-flash v0.19.1, obra de @Mici81 (PR #162), mantiene la torre en RAM paginada y la transmite a la GPU por etapas únicamente durante la codificación de la imagen, dejando la VRAM para los expertos. La capa MTP utiliza un fichero de lista corta (`draft_shortlist.txt`) con los tokens que propone. No se dispone en la información proporcionada de detalles sobre el conjunto de datos de entrenamiento, número de tokens, composición del dataset, ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con control de esfuerzo (`effort` configurable, por ejemplo `low`).
- Comprensión de imágenes: entrada image-text-to-text con soporte de múltiples imágenes en un mismo mensaje.
- Lectura de texto en imágenes (OCR de una línea de texto en imagen, comprobado).
- Interpretación de gráficos (lectura de valores de un gráfico de barras).
- Procesamiento de imágenes de alta resolución y rejillas densas de números (hasta 1.540 píxeles por lado).
- Conversaciones largas con imágenes intercaladas (probado con aproximadamente 9.800 tokens y seis capturas de pantalla).
- Decodificación especulativa mediante capa MTP con lista corta de tokens propuestos.
- Capacidad de servir solo texto si se omite el flag `--vision`.
- Soporte de structured output a partir de capy-flash v0.20.0.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles explícitamente; el control de esfuerzo de razonamiento sugiere modos de pensamiento, pero no se detalla.

## Casos de uso

- Extracción de texto de capturas y documentos escaneados: el modelo lee líneas de texto en imágenes y puede procesar rejillas densas de números de hasta 2.400x1.300 píxeles, adecuado para digitalizar tickets, facturas o paneles de datos.
- Análisis de gráficos en informes: interpreta valores de gráficos de barras en imágenes, útil para pipelines de extracción de métricas de informes visuales sin exportar los datos originales.
- Asistente multimodal en conversaciones largas: con aproximadamente 9.800 tokens de contexto y seis capturas en una misma conversación, puede responder sobre múltiples pantallas de una aplicación o un proceso, lo que encaja en soporte técnico con capturas de usuario.
- Auditoría visual de interfaz o QA de aplicaciones: envío de varias capturas de pantalla en un mismo mensaje para verificar estados de UI, códigos de error o flujos de navegación, gracias al soporte de tres o más imágenes por mensaje.
- Despliegue en hardware de consumo: al caber en una o dos GPU de 16 GB con 62 GB de disco, es viable para prototipos y despliegues locales de visión en estaciones de trabajo con RTX 5070 Ti, sin necesidad de clúster ni GPU de datacenter.
- Extracción estructurada de información de imágenes en pipelines: con structured output desde capy-flash v0.20.0 y la API compatible con OpenAI (`/v1/chat/completions`), se puede integrar en flujos automatizados que devuelven JSON a partir de imágenes enviadas en base64.
- Razonamiento de bajo coste con control de esfuerzo: el parámetro `effort` permite ajustar el presupuesto de razonamiento (el ejemplo medido usa `low`), útil para tareas de clasificación o descripción de imágenes con latencia baja (0,8-1,1 s para una imagen pequeña en dos GPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las mediciones son comprobaciones funcionales, no un benchmark, y que no se ha medido la precisión del modelo sobre imágenes.

Mediciones funcionales del autor (capy-flash v0.19.1, RTX 5070 Ti 16 GB, Ryzen 9 9900X, 96 GB DDR5-5600, temperatura 0, effort `low`; todas las respuestas correctas en 8 pruebas):

| Peticion | Dos GPU | Una GPU |
|---|---|---|
| Una imagen 900x300 con una linea de texto | 0,8-1,1 s | 1,5-1,7 s |
| Un grafico 1000x800 | 1,4 s | 2,2 s |
| Una imagen 2400x1300 | 1,7 s | 2,8 s |
| Tres imagenes en un mensaje | 2,0 s | 3,8 s |
| Seis capturas y 9.800 tokens, desde cero | 3,8 s | 6,1 s |

La decodificación de texto es aproximadamente un 1 % más lenta con `--vision` activado.

## Requisitos de hardware

- VRAM: una o dos GPU de 16 GB (`sm_120`, probado en RTX 5070 Ti); no se requiere peer-to-peer entre GPU.
- GPU recomendadas: RTX 5070 Ti (probada); otras GPU `sm_120` de 16 GB son compatibles según el autor; GPU de datacenter (A100, H100, RTX 4090) no están documentadas para este artefacto.
- Cabe en GPU de consumo de gama alta: sí, en RTX 5070 Ti de 16 GB; no se indica compatibilidad con GPU anteriores a `sm_120`.
- CPU: requiere AVX-512 (F/BW/VL, BF16) o AVX2 + FMA.
- Controlador: NVIDIA con soporte CUDA 13.1 (R580 o superior).
- Disco: 62 GB para el artefacto.
- RAM: 61 GiB medidos con dos GPU y 57 GiB con una, en una máquina de 96 GB; 64 GB es muy ajustado y no se ha probado con imágenes.
- Sistema: Linux x86_64.
- Software: capy-flash v0.19.1 o superior; servidor compatible con OpenAI en `localhost:8080`.
- Opciones de despliegue: capy-flash (instalación con `install.sh`); vLLM, llama.cpp, Ollama y TGI no están soportados por el formato `.ninfer`.
- Latencia: véase la tabla de mediciones (0,8-1,1 s a 6,1 s según el caso); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash | 95B totales / 7B activos | no disponible | si (torre Pixtral) | mistral-5-ecosystem-open-weight-license | 62 GB, formato ninfer |
| Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash | 95B totales / 7B activos | no disponible | no | mistral-5-ecosystem-open-weight-license | 3,3 GB menos que la versión con visión |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (nombre) | no disponible | no disponible | no disponible en la información proporcionada | modelo base original |

La alternativa natural es la variante solo-texto del mismo autor, 3,3 GB más pequeña; el modelo base original de Mistral es la referencia sin cuantizar, de la que este artefacto es derivado y cuantizado.

## Limitaciones y advertencias

- Versión preview: el modelo base está en fase de vista previa y puede contener fallos o cambios.
- Salidas no reproducibles bit a bit entre ejecuciones.
- Las imágenes solo se admiten en mensajes de usuario y se redimensionan a un máximo de 1.540 píxeles por lado.
- No se ha medido la precisión de las respuestas sobre imágenes; las pruebas son solo funcionales.
- Sin resultados de benchmarks publicados para este artefacto.
- Sin datos de sesgos conocidos ni de riesgo de alucinación en la información disponible.
- Idiomas soportados no disponibles.
- Limitaciones de contexto no documentadas.
- Requiere hardware `sm_120` y CUDA 13.1, lo que excluye gran parte del parque de GPU actual.
- RAM muy ajustada en máquinas de 64 GB (61 GiB medidos con dos GPU); no se ha probado con imágenes en ese límite.
- Formato propietario `.ninfer`: no existe soporte en vLLM, llama.cpp, Ollama ni TGI.
- Structured output solo desde capy-flash v0.20.0.
- Licencia: Mistral 5 Ecosystem Open-Weight License (MIT modificada), con aviso de atribución (2026 - Mistral); las condiciones exactas de uso comercial deben revisarse en el fichero LICENSE.md del repositorio, no en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash
- Variante solo texto: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Pull request de vision: https://github.com/ValerioDolci/capy-flash/pull/162
- Script de instalación: https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/install.sh
