# ggufvault/UI-Venus-2-9B-GGUF

## Resumen
UI-Venus-2-9B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal UI-Venus-2-9B desarrollado por inclusionAI, preparada para su ejecución local mediante llama.cpp, Ollama, LM Studio y otras herramientas compatibles con el formato GGUF. El modelo está especializado en interacción con interfaces gráficas: recibe texto e imagen (capturas de pantalla) y genera texto, lo que lo hace apto para tareas de agentes GUI sobre entornos móviles, navegador y escritorio.

La cuantización la firma ggufvault y se distribuye con perfiles estáticos K-Quants (Q6_K, Q5_K_M y Q4_K_M), manteniendo la plantilla de chat ChatML de Qwen con soporte de tool calling. El modelo declara 8.953.803.264 parámetros (unos 8,95 mil millones), pertenece a la arquitectura Qwen3_5ForConditionalGeneration y hereda el linaje de Qwen3.5-9B. Es relevante porque permite desplegar un agente GUI multimodal de tamaño 9B en hardware de consumo, algo que las versiones completas en float/bfloat16 no facilitan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, image-text-to-text) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); iQuants en repo separado ggufvault/UI-Venus-2-9B-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp) con mmproj para la torre visual; plantilla ChatML embebida en tokenizer.chat_template |
| Modelo base | inclusionAI/UI-Venus-2-9B (linaje Qwen/Qwen3.5-9B) |
| Metodo de cuantizacion | conversión estática directa con llama.cpp (sin iMatrix), corpus de calibración bartowski_v6 |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal de generación condicionada por imagen y texto, empaquetado bajo la clase Qwen3_5ForConditionalGeneration, con soporte para entrada de imágenes y vídeo (tokenización con marcadores vision_start, image_pad, video_pad y vision_end en la plantilla ChatML). Hereda la plantilla de chat de Qwen con etiquetas think para el modo de razonamiento. Incluye mmproj para la torre de visión, imprescindible en GGUF para el procesado de imagen.

Esta ficha describe únicamente la cuantización: no se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO. La calibración para los K-Quants se realizó con un corpus híbrido de chat, tool calling, cadena de pensamiento (CoT) y código (bartowski calibration_datav5 + OpenHermes-2.5 + GSM8K + instrucciones de Python). El autor documenta la existencia de un pipeline de generación de tareas y recolección de trayectorias en entornos móviles, de navegador y de escritorio, orientado a entrenar agentes GUI.

## Capacidades
- Generación de texto multimodal: entrada imagen-texto, pipeline image-text-to-text.
- Razonamiento y modo thinking mediante etiquetas think (heredado de Qwen3.5).
- Tool calling / function calling con formato de etiquetas tool_call y bloque de herramientas en el prompt.
- Capacidades de agente GUI para móvil, navegador y escritorio.
- Conversación multi-turno con ChatML.
- Procesado de imágenes y soporte de vídeo (según los marcadores de la plantilla).
- Capacidades multilingües: no disponibles en la documentación.

## Casos de uso
- Automatización de tareas de escritorio: dado un objetivo en lenguaje natural y capturas de pantalla sucesivas, el modelo decide la siguiente acción (clic, escritura, navegación) en un bucle de agente GUI.
- Agentes de navegador: interpretar la página renderizada y emitir acciones concretas (rellenar formularios, seguir enlaces) para pruebas end-to-end o asistencia de usuarios.
- Control de dispositivos móviles en entornos de test: validación automatizada de flujos de aplicación a partir de capturas de Android o iOS.
- Asistentes de atención al cliente que leen pantallas compartidas por el usuario y proponen pasos correctivos concretos.
- Pipelines de CI/CD de interfaces: verificación de regresiones visuales y detección de estados de UI rotos, combinando imagen y texto en la validación.
- Despliegue local en portátil o estación de trabajo con Ollama o LM Studio, evitando subir capturas confidenciales a la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numéricos en la información disponible. La model card enlaza imágenes de rendimiento del modelo base (performance_overview.png y system_overview.png) sin valores textuales.

## Requisitos de hardware
- VRAM estimada: con ~8,95B parámetros, Q4_K_M ronda los 5,4-6 GB de pesos más el mmproj (del orden de 1 GB); Q6_K ronda los 7,5-8 GB; el overhead de contexto debe añadirse aparte.
- GPUs recomendadas: RTX 3090/4090 (24 GB) para Q6_K con contexto amplio; RTX 4070++ o A10G para Q4_K_M; A100/H100 sobreescalados para esta talla.
- Cabe en GPU de consumo: sí, RTX 4070/4080 (16 GB) para Q5/Q6; RTX 4060 (8 GB) solo con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo cita explícitamente estos entornos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| UI-Venus-2-9B (base) | 8,95B | no disponible | Agente GUI multimodal | other | Disponible en inclusionAI |
| UI-Venus-2-9B-GGUF (este repo) | 8,95B | no disponible | Agente GUI multimodal | other | Disponible en ggufvault |
| UI-Venus-2-9B-i1-GGUF | 8,95B | no disponible | Agente GUI multimodal | other | Variante iQuant del mismo autor |
| Qwen3.5-9B (linaje) | no disponible | no disponible | Texto multimodal general | no disponible | Disponible en Qwen |

No se ha localizado información sobre comparativas numéricas con otros modelos de agente GUI (OS-Atlas, UI-TARS, ShowUI, etc.) en los datos disponibles.

## Limitaciones y advertencias
- No se dispone de datos sobre sesgos, idiomas soportados ni comportamiento fuera de tareas GUI.
- Riesgo de alucinación típico de modelos de agente: puede emitir acciones inválidas sobre pantallas ambiguas; conviene validar cada paso.
- Contexto máximo no documentado en esta cuantización; el soporte de imágenes consume tokens y reduce el espacio disponible.
- Licencia "other": hay que revisar la licencia del modelo base inclusionAI/UI-Venus-2-9B antes de uso comercial.
- La cuantización puede degradar ligeramente el rendimiento respecto al modelo base; no se publican cifras de pérdida por perfil Q6_K/Q5_K_M/Q4_K_M.
- La model card declara "Params: 1M" en los badges, valor inconsistente con los 8,95B de los metadatos; usar los metadatos como referencia.
- Las etiquetas think quedan gestionadas por la plantilla ChatML; un cliente que no respete el marcado puede romper el formato.

## Enlaces
- Repo de cuantización: https://huggingface.co/ggufvault/UI-Venus-2-9B-GGUF
- Variante iQuant: https://huggingface.co/ggufvault/UI-Venus-2-9B-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/UI-Venus-2-9B
- Linaje Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Organización ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
