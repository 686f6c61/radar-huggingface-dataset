# eloperadorcosmico/Gemma4-E2B-IT-AB-IMX-ARM.gguf

## Resumen

Gemma4-E2B-IT-AB-IMX-ARM es una variante cuantizada y modificada del modelo google/gemma-4-E2B-it, publicada por el usuario eloperadorcosmico en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text (vision y texto) que ha sido sometido a un proceso de "abliteration" (neutralizacion de direcciones de rechazo mediante proyeccion de activaciones) y posteriormente cuantizado de forma hibrida y dinamica (Q8_0 en capas de atencion, Q4 en capas feed-forward y embeddings) guiado por una importance matrix bilingue (espanol/ingles). El resultado se empaqueta como GGUF optimizado para CPU ARM64 (Snapdragon, MediaTek, Apple Silicon).

El modelo base cuenta con 4.647.450.147 parametros totales segun los datos de safetensors, lo que lo situa en la gama de modelos pequenos-medios orientados a inferencia en el borde. El repositorio incluye dos archivos: el modelo principal (`gemma4-e2b-arm.gguf`, 2,73 GB) y un proyector visual ligero (`mmproj-gemma-4-E2B-ocr.gguf`, 139 MB) optimizado para vision y OCR en dispositivos moviles.

Su relevancia actual radica en que permite ejecutar un modelo multimodal con capacidades de vision y OCR en hardware ARM de consumo con restricciones estrictas de memoria, manteniendo el formato de chat instruct original (compatible con `--jinja`) y una licencia Apache 2.0 que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en google/gemma-4-E2B-it; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como especificacion oficial; los ejemplos de uso emplean `-c 4096` |
| Tipos de cuantizacion | Hibrida dinamica Q8_0 (capas de atencion) + Q4_0 / Q4_K_M (capas feed-forward y embeddings), calibrada con imatrix bilingue |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector visual mmproj en GGUF) |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-4-E2B-it, un modelo instruct multimodal de la familia Gemma 4. La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones ocultas ni composicion exacta del dataset de entrenamiento), por lo que esos datos deben considerarse no disponibles en esta ficha. Lo que si se documenta es el proceso de post-procesado aplicado por el autor: una abliteration mediante proyeccion de activaciones para neutralizar las direcciones ortogonales de rechazo excesivo, manteniendo segun el autor el razonamiento logico y la coherencia linguistica.

La innovacion tecnica principal reside en la cuantizacion. Se emplea una importance matrix bilingue (espanol e ingles) para preservar los pesos criticos durante la compresion. Las capas de atencion (`attn_q`, `attn_k`, `attn_v`, `attn_output`) se mantienen en Q8_0 para evitar deriva semantica y perdida de precision en ventanas de contexto largas, mientras que las capas feed-forward (`ffn_*`) y los embeddings se cuantizan dinamicamente en Q4 (Q4_0 / Q4_K_M). Ademas, los bloques de tensores estan alineados y empaquetados para aprovechar las instrucciones SIMD nativas de ARM (NEON, dotprod, i8mm) sin sobrecarga de conversion en tiempo de ejecucion. No se especifica si hubo fases adicionales de RLHF o DPO mas alla de las del modelo base.

## Capacidades

- Generacion de texto conversacional e instrucciones en espanol e ingles, conservando la plantilla de chat original (compatible con `--jinja`).
- Entrada multimodal de imagenes (image-text-to-text) mediante el proyector visual incluido.
- Reconocimiento optico de caracteres (OCR) y descripcion detallada de imagenes, orientado a dispositivos moviles.
- Razonamiento logico y seguimiento de instrucciones heredados del modelo instruct base.
- Capacidad de ejecucion en el borde (edge inference) sobre CPU ARM64 con memoria limitada.
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- OCR en dispositivos moviles: el proyector visual ligero (139 MB) permite extraer texto de imagenes capturadas con la camara de un telefono Snapdragon o MediaTek, procesando la imagen localmente sin enviar datos a la nube.
- Asistencia conversacional offline en espanol: con un peso de 2,73 GB y cuantizacion Q4 en las capas FFN, el modelo cabe en dispositivos con RAM limitada y puede gestionar conversaciones multi-turno con contexto de hasta 4096 tokens.
- Descripcion de imagenes para accesibilidad: integrado en aplicaciones moviles que narran el contenido de fotografias o documentos escaneados a personas con discapacidad visual, ejecutandose en el propio dispositivo.
- Digitalizacion de documentos en campo: en entornos sin conectividad (logistica, agricultura, inspeccion industrial), el modelo puede leer etiquetas, formularios o paneles de control desde una imagen y devolver texto estructurado.
- Prototipado rapido con llama.cpp: al ser un GGUF compatible con `llama-cli` y `llama-mtmd-cli`, sirve para validar pipelines multimodales en Apple Silicon o portatiles ARM antes de escalar a infraestructura mayor.
- Investigacion sobre alineacion y abliteration: la variante permite estudiar el efecto de la neutralizacion de direcciones de rechazo sobre el comportamiento del modelo, comparandola con el Gemma 4 E2B-it original en tareas de razonamiento y coherencia.
- Clasificacion y extraccion de informacion de imagenes en el borde: por ejemplo, categorizar tickets de compra o identificar componentes en fotografias tecnicas, con inferencia local que evita costes de API y problemas de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo principal ocupa 2,73 GB en disco; la huella en memoria durante la inferencia sera algo superior (no se especifica el overhead exacto). El proyector visual anade 139 MB.
- GPU recomendadas: la informacion disponible no documenta requisitos de GPU; el modelo esta empaquetado especificamente para CPU ARM64. Los tags incluyen `cuda`, pero no se detallan configuraciones de GPU validadas.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el diseno apunta a CPU ARM (Snapdragon, MediaTek, Apple Silicon), no a GPU dedicadas.
- Opciones de despliegue: llama.cpp (`llama-cli` para texto, `llama-mtmd-cli` para multimodal). Los tags mencionan compatibilidad con endpoints, pero no se detallan otras plataformas como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. Los ejemplos de uso sugieren `-t 4` (4 hilos) y `-c 4096` (contexto de 4096 tokens) como configuracion de referencia para dispositivos de bajo consumo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma4-E2B-IT-AB-IMX-ARM (este) | 4.647.450.147 | no disponible (ejemplos a 4096) | Si (vision/OCR) | Apache 2.0 | GGUF ARM64 |
| google/gemma-4-E2B-it (base) | 4.647.450.147 | no disponible | Si | Apache 2.0 | safetensors (original) |
| Otras variantes GGUF de Gemma 4 E2B | no disponible | no disponible | Si | Apache 2.0 (heredada) | GGUF |

La comparativa con modelos de otros fabricantes no puede completarse con rigor porque la informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base mas alla del numero de parametros y la licencia.

## Limitaciones y advertencias

- La abliteration elimina las direcciones de rechazo del modelo; esto puede provocar respuestas a solicitudes que el modelo original rechazaria, con implicaciones de seguridad y cumplimiento normativo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, no cuantificado en la informacion disponible.
- La cuantizacion Q4 en capas feed-forward y embeddings puede degradar la precision en tareas complejas frente al modelo original en precision completa; el autor afirma mitigarlo con imatrix, pero no se aportan metricas.
- Soporte linguistico limitado a espanol e ingles segun los tags; otros idiomas no estan garantizados.
- La longitud de contexto no se especifica oficialmente; los ejemplos usan 4096 tokens, por lo que no debe asumirse una ventana mayor sin verificacion.
- El modelo esta empaquetado para CPU ARM64; su uso en x86 o GPU requerira verificar compatibilidad, ya que la optimizacion SIMD es especifica de ARM.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo tras la abliteration; conviene auditar el modelo antes de desplegarlo en aplicaciones sensibles.
- No se documentan resultados de benchmarks, por lo que no hay evidencia publica del rendimiento real frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/eloperadorcosmico/Gemma4-E2B-IT-AB-IMX-ARM.gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- llama.cpp (repositorio de referencia para ejecucion): https://github.com/ggerganov/llama.cpp
