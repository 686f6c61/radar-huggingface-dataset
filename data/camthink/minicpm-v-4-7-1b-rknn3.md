# CamThink/MiniCPM-V-4.7-1B-RKNN3

## Resumen

MiniCPM-V-4.7-1B-RKNN3 es un paquete multimodal vision-lenguaje pre-cuantizado del modelo OpenBMB MiniCPM-V-4.7-1B, publicado por CamThink para su ejecución nativa sobre la NPU Rockchip RK3572 (dispositivo `/dev/rknpu3`). No se trata de un modelo nuevo, sino de una conversión del modelo base al formato propietario `rknn3`, generada con `rknn3-toolkit 1.1.0` y pensada para el runtime `neomind-rkllm-server` (versión igual o superior a `v0.3.0`) del ecosistema NeoMind.

El paquete separa el modelo en dos torres: un codificador visual cuantizado en `W4A16` y una torre de lenguaje cuantizada en `W4`, ambas empaquetadas como ficheros `.rknn` con sus correspondientes ficheros de pesos. El repositorio ocupa 1,7 GB e incluye además tokenizer en formato GGUF, embeddings en binario y un fichero de RoPE en safetensors.

Su relevancia es acotada pero específica: permite desplegar un VLM de aproximadamente 1B de parámetros en hardware de borde Rockchip sin necesidad de GPU dedicada ni de consumir la memoria del coprocesador RK1828. La longitud de contexto configurada es muy reducida (512 tokens), lo que condiciona fuertemente sus casos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (codificador visual + torre de lenguaje transformer); detalles internos no disponibles |
| Parametros totales | aproximadamente 1B (según nombre del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 tokens (`default_ctx: 512`) |
| Tipos de cuantizacion | W4A16 (vision encoder), W4 (language tower) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | rknn3 (`.rknn` + `.weight`), GGUF (tokenizer), safetensors (RoPE), binario (embeddings) |

## Arquitectura y entrenamiento

El paquete deriva del modelo base `openbmb/MiniCPM-V-4.7-1B`, un VLM de la familia MiniCPM-V de OpenBMB. La model card de esta conversión no describe la arquitectura interna del modelo original (número de capas, dimensión oculta, tipo de atención, composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO). Lo que sí se detalla es la estructura del artefacto desplegable: dos subgrafos independientes, uno para el codificador visual (`vision-native-w4`) y otro para la torre de lenguaje (`llm-matrix8-w4`), con pesos separados de los grafos y metadatos auxiliares (tokenizer, embeddings y RoPE) en formatos estándar.

La innovación técnica relevante no está en el modelo sino en el pipeline de conversión: `rknn3-toolkit 1.1.0` genera artefactos ejecutables directamente sobre la NPU RK3572 en modo nativo, sin depender del coprocesador RK1828. La cuantización mixta (W4A16 para visión, W4 para lenguaje) busca minimizar el consumo de memoria y ancho de banda en un SoC de borde. No se dispone de información sobre el proceso de entrenamiento, los datos utilizados ni técnicas de alineación.

## Capacidades

- Procesamiento multimodal imagen-texto: el paquete incluye codificador visual y torre de lenguaje, por lo que admite entradas de imagen junto con texto.
- Generación de texto conversacional: la etiqueta `conversational` y el pipeline declarado en los tags apuntan a uso de diálogo.
- Inferencia en NPU de borde: ejecución nativa sobre `/dev/rknpu3` en Rockchip RK3572.
- Muestreo recomendado por el autor: `temperature: 0.1`, `top_p: 0.95`, `top_k: 40`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el contexto de 512 tokens lo hace inviable en la práctica.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inspección visual en dispositivos de borde: el modelo puede recibir una imagen de una cámara conectada a un SoC RK3572 y generar una descripción breve o responder a una pregunta corta sobre ella, sin salir del dispositivo.
- Clasificación y etiquetado de imágenes en campo: en escenarios de agricultura, logística o mantenimiento industrial donde no hay conectividad, el paquete permite ejecutar un VLM local sobre la NPU integrada.
- Asistente de accesibilidad embebido: descripción de imágenes para personas con discapacidad visual en dispositivos portátiles basados en Rockchip, con latencia local y sin envío de datos a la nube.
- Verificación visual en líneas de producción: comprobación de presencia, estado o etiquetado de piezas mediante preguntas de formato corto, aprovechando la cuantización W4 para reducir el consumo energético.
- Kioscos interactivos con cámara: diálogos breves de una o dos interacciones con soporte de imagen, adecuados para terminales de autoservicio con hardware de bajo coste.
- Prototipado de producto en hardware Rockchip: validación temprana de la viabilidad de un VLM en un SoC de borde antes de invertir en un modelo mayor o en un pipeline de conversión propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: el paquete está diseñado para ejecutarse en la NPU nativa de Rockchip RK3572 (`/dev/rknpu3`). No se especifican requisitos de memoria del sistema más allá del tamaño del artefacto (1,7 GB en repositorio).
- GPU: no aplica; el formato `rknn3` no es ejecutable en GPU convencionales (A100, H100, RTX 4090) sin reconversión.
- Consumer GPU: no soportado por este paquete. Para ejecutar el modelo base en GPU habría que recurrir al repositorio original `openbmb/MiniCPM-V-4.7-1B` y a sus formatos estándar.
- Opciones de despliegue: `neomind-rkllm-server` versión `v0.3.0` o superior, del repositorio `camthink-ai/NeoMind-Runtimes`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-RKNN3 (este) | aproximadamente 1B | 512 | rknn3 | no disponible | Hugging Face (CamThink) |
| openbmb/MiniCPM-V-4.7-1B (base) | aproximadamente 1B | no disponible | safetensors y otros | no disponible | Hugging Face (OpenBMB) |
| Otros VLM de borde (~1B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría no puede completarse con la información disponible; los datos del modelo base tampoco se detallan en esta model card.

## Limitaciones y advertencias

- Ventana de contexto de solo 512 tokens: insuficiente para conversaciones multi-turno largas, documentos extensos o razonamiento multi-paso.
- Formato propietario `rknn3`: no es portable a GPU ni a otros aceleradores; queda atado al ecosistema Rockchip RK3572 y al runtime NeoMind.
- Licencia no declarada: no puede asumirse uso comercial sin consultar la licencia del modelo base `openbmb/MiniCPM-V-4.7-1B`.
- Idiomas no declarados: se desconoce si el modelo conserva capacidades multilingües tras la cuantización.
- Cuantización agresiva (W4 en la torre de lenguaje, W4A16 en visión): es esperable una degradación de calidad respecto al modelo base, aunque no se publican métricas que la cuantifiquen.
- Riesgo de alucinación: inherente a los VLM de este tamaño; no hay evaluación publicada que lo acote.
- Sesgos: no disponibles; no se documenta ninguna evaluación de sesgos.
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema de validación muy limitado.
- Fecha de creación del repositorio posterior a la fecha actual de referencia: conviene verificar la vigencia y el soporte del runtime NeoMind antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/CamThink/MiniCPM-V-4.7-1B-RKNN3
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Runtime NeoMind: https://github.com/camthink-ai/NeoMind-Runtimes
