# GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX

## Resumen

Cua-S1 4B 0.2 (repositorio GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX) es un modelo multimodal de tipo vision-language orientado a computer use, obtenido al fusionar el LoRA multimodal de Cua-S1 sobre el modelo base Qwen/Qwen3.5-4B. El autor, GCSA-AiLab, publica el resultado en formato Transformers (BF16), GGUF y MLX, de modo que puede ejecutarse tanto en GPUs convencionales como en Apple Silicon.

El modelo resuelve tareas de interaccion con interfaces graficas a partir de capturas de pantalla y texto (pipeline image-text-to-text), un caso de uso creciente para agentes que controlan escritorio, navegador o aplicaciones. Con 4.205.751.296 parametros de pesos completos (aproximadamente 4,2 mil millones) y licencia Apache-2.0, es relevante porque ofrece capacidades de computer use en un tamano que cabe en hardware de consumo, y con cuantizaciones de 4 a 8 bits que reducen el peso a unos pocos gigabytes.

El repositorio agregado ocupa 41,1 GB porque agrupa varias precisiones y formatos; el propio autor recomienda descargar solo la variante necesaria (por ejemplo MLX 4-bit de unos 2,85 GiB, o GGUF Q4_K_M junto con el proyector de vision F16, unos 3,18 GiB en total).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (derivado de Qwen3.5-4B con LoRA multimodal fusionado) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (Transformers), GGUF (BF16, Q4_K_M, Q6_K, Q8_0), MLX (4-bit, 6-bit, 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,2 mil millones de parametros, y le incorpora un LoRA multimodal de Cua-S1 (cua-ai/cua-s1-4b-0.2) que GCSA-AiLab fusiona en los pesos base. El resultado es un modelo image-text-to-text que acepta capturas de pantalla junto con instrucciones de texto y produce respuestas o acciones. La fusion del LoRA evita la necesidad de cargar adaptadores por separado en inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla de la propia fusion del LoRA multimodal y la conversion a GGUF y MLX. El repositorio incluye un registro de conversion (provenance.json) que documenta el proceso de transformacion desde el modelo base y el LoRA.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes (capturas de pantalla) y texto.
- Computer use: interpretacion de interfaces graficas para tareas de agente sobre escritorio o navegador.
- Comprension de imagen y texto combinados (pipeline image-text-to-text).
- Conversacion multi-turno (etiqueta conversational en el Hub).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades de codigo, matematicas, tool calling y agentes multi-paso: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de escritorio: el modelo recibe capturas de pantalla y genera las acciones necesarias para operar aplicaciones, aprovechando su naturaleza computer use y su tamano reducido para ejecutarse localmente.
- Agentes de navegador: interpreta la pagina renderizada y decide clics, entradas de texto o navegacion, integrandose en bucles de agente con contexto visual.
- Asistentes de soporte tecnico guiado por pantalla: analiza la captura del usuario y sugiere pasos concretos, al combinar vision y texto en un unico modelo de 4B.
- Pruebas automatizadas de interfaz (UI testing): genera y valida interacciones sobre capturas para detectar regresiones visuales o de flujo.
- Despliegue en portatiles Apple Silicon: la variante MLX 4-bit (aproximadamente 2,85 GiB) permite ejecutar el modelo en Mac con memoria unificada mediante oMLX u otras herramientas MLX.
- Ejecucion en equipos con GPU de consumo: la variante GGUF Q4_K_M con proyector F16 (aproximadamente 3,18 GiB) cabe en GPUs de 8 GB o menos via llama.cpp u Ollama.
- Prototipado de agentes multimodales en local: sirve como base para experimentar con computer use sin depender de APIs externas, gracias a la licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,85 GiB en MLX 4-bit; aproximadamente 3,18 GiB en GGUF Q4_K_M con proyector de vision F16 (mmproj); el modelo BF16 completo requiere del orden de 8-9 GB.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPUs de consumo como RTX 3060/4060 (8 GB) o superiores, y en Apple Silicon con memoria unificada de 8 GB o mas.
- Cabe en GPU de consumo: si, en configuraciones de 8 GB o mas con cuantizacion de 4 bits.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; oMLX y otras herramientas MLX para Apple Silicon; Transformers para el modelo BF16; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cua-S1 4B 0.2 (este) | aproximadamente 4,2 B | no disponible | vision-language / computer use | Apache-2.0 | GGUF, MLX, Transformers |
| Qwen3.5-4B (base) | aproximadamente 4,2 B | no disponible | texto multimodal general | no disponible en la informacion | Transformers |
| Cua-S1 4B 0.2 (LoRA original) | base mas LoRA | no disponible | computer use | no disponible en la informacion | LoRA multimodal |

No se dispone de datos de rendimiento comparativo ni de otros modelos alternativos documentados en la informacion proporcionada.

## Limitaciones y advertencias

- No hay informacion sobre sesgos conocidos del modelo ni del dataset de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo de 4B orientado a vision, puede interpretar erroneamente elementos de la interfaz.
- Longitud de contexto e idiomas soportados no disponibles, lo que limita planificar despliegues con requisitos concretos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y del LoRA original de Cua-S1.
- El repositorio completo ocupa 41,1 GB; el autor advierte de que no debe descargarse entero y recomienda seleccionar una unica variante y precision.
- El modelo esta especializado en computer use; su rendimiento en tareas generales de texto o codigo no esta documentado.
- No se han publicado benchmarks que permitan validar su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX
- Guia en ingles: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/main/docs/en.md
- Guia en chino simplificado: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/main/docs/zh-CN.md
- Guia en chino tradicional: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/main/docs/zh-TW.md
- Guia en japones: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/main/docs/ja.md
- Guia en coreano: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/main/docs/ko.md
- Guia en frances: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/main/docs/fr.md
- Guia en portugues: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/main/docs/pt.md
- Variante MLX 4-bit: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-8bit
- Variante GGUF: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/tree/main
- Registro de conversion: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/main/provenance.json
- Licencia: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/main/LICENSE
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- LoRA multimodal Cua-S1: https://huggingface.co/cua-ai/cua-s1-4b-0.2/tree/16818868b0cc7813808aae4e87b417657046ab79/multimodal
- Proyecto Cua-S1 en GitHub: https://github.com/trycua/cua/tree/main/libs/cua-s1
