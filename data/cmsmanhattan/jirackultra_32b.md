# CMSManhattan/JiRackUltra_32b

## Resumen
JiRack Ultra 32B es un modelo de generacion de texto de 32.763.876.352 parametros publicado por CMSManhattan en Hugging Face, derivado de un modelo DeepSeek y refactorizado con soporte nativo de cuantizacion ternaria al estilo BitNet (1.58 bits). Su proposito principal es ofrecer inferencia eficiente en CPU con cuantizaciones GGUF listas para usar en llama.cpp y Ollama, reduciendo el coste de infraestructura en despliegues de nube y en entornos con memoria limitada.

El modelo emplea la arquitectura Qwen2 segun los metadatos del Hub, aunque la model card lo describe como construido sobre un modelo DeepSeek y adaptado con un tokenizador propio (JiRackPrecisionTokenizer) que incorpora etiquetas para enrutamiento, medios, vision, sonido, tool calling y robotica. Los pesos completos suman 32,76 mil millones de parametros y el repositorio ocupa 329,8 GB, con formatos safetensors y GGUF disponibles.

Es relevante porque propone una via de compresion agresiva (ternaria, 1.58 bits) con QAT para CPU x86 con AVX2 y AVX-512, y porque el autor ofrece variantes cuantizadas Q4_K_M, Q3_K_M y Q2_K con requisitos de RAM desde aproximadamente 14 GB. La licencia es MIT y soporta 13 idiomas, incluido el castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (metadatos Hub); descrita por el autor como DeepSeek refactorizado con soporte ternario BitNet |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria TQ_2 (1.58 bits, QAT), Q4_K_M, Q3_K_M, Q2_K, TQ2_0 con AVX2/AVX-512, FP16 original, ONNX QAT |
| Idiomas soportados | en, zh, ja, ko, fr, es, pt, de, it, ru, ar, vi, th |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento
La model card indica que JiRack Ultra 32B parte de un modelo DeepSeek rediseñado por CMSManhattan y añade capacitades de cuantizacion ternaria nativa tipo BitNet (1.58 bits). Los metadatos del Hub asignan la arquitectura Qwen2, por lo que existe una discrepancia entre ambas fuentes que conviene verificar antes de desplegar. El autor menciona un tokenizador especifico, JiRackPrecisionTokenizer, con etiquetas dedicadas a Routing, Media, Vision, Sound, Tool call y Robotics, pensado para mejorar el tool calling en modelos pequeños y como experto de dominio.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Si se menciona que las cuantizaciones actuales se generaron desde el modelo FP16 y que la arquitectura ternaria permite mayor compresion mediante QAT; el autor ofrece QAT adaptado a datasets del cliente, QAT doble via ONNX y ajustes para evitar olvido catastrofico y meseta temprana en el entrenamiento. Tambien se cita soporte de instrucciones AVX2 y AVX-512 en CPU para la variante TQ2_0.

## Capacidades
- Generacion de texto conversacional multi-turno en 13 idiomas, incluidos en, zh, es, fr, de, ru, ar, vi y th.
- Tool calling y function calling nativos mediante las etiquetas del tokenizador JiRackPrecisionTokenizer.
- Enrutamiento (routing) y clasificacion de tareas, segun las etiquetas del tokenizador.
- Capacidades de robotica declaradas en la model card y en el tokenizador.
- Soporte de etiquetas de medios, vision y sonido en el tokenizador; el alcance real de estas modalidades no se detalla en la informacion disponible.
- Uso como modelo experto en despliegues RAG, segun el autor.
- Ejecucion en CPU con GGUF y Ollama, orientada a memoria reducida.
- Integracion con agentes de programacion (IDE con Cursor, Windsurf, Devin y plugin de VS Code y Eclipse) mediante Ollama.
- Compatibilidad declarada con endpoints y exportacion a ONNX.

## Casos de uso
- Atencion al cliente automatizada en varios idiomas: el modelo cubre 13 idiomas con licencia MIT y puede gestionar conversaciones multi-turno, aunque la longitud de contexto no esta documentada y debe validarse en el despliegue.
- Tool calling en entornos empresariales Java: la model card apunta a Spring AI Alibaba y a Gorilla para function calling en Python, con etiquetas dedicadas del tokenizador JiRack, utiles en flujos de negocio que invocan APIs internas.
- RAG en nube con coste contenido: el autor lo posiciona como modelo experto para RAG; con cuantizacion Q4_K_M y 20-28 GB de RAM puede ejecutarse en servidores CPU sin GPU.
- Agentes de programacion en local: el IDE JiRack y los plugins para VS Code y Eclipse permiten ejecutar el modelo con Ollama en un PC domestico, con revision manual de cambios antes de aplicarlos.
- Asistencia en robotica y automatizacion: las etiquetas de robotica y routing del tokenizador habilitan clasificacion de comandos y seleccion de acciones, siempre que se valide el comportamiento real.
- Inferencia offline en escritorio y Android: el autor distribuye instaladores de escritorio (8B, 16B, 36B) y APKs para moviles de 4 GB y 8 GB de RAM, utiles en entornos sin conectividad.
- Despliegue en contenedor Docker en servidores CPU: las variantes Q4, Q3 y Q2 permiten ajustar el compromiso calidad/tamano segun la memoria disponible del host.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Q4_K_M: aproximadamente 19,5 GB en disco y 20-28 GB de RAM.
- Q3_K_M: aproximadamente 16,2 GB en disco y 17-24 GB de RAM.
- Q2_K: aproximadamente 13,1 GB en disco y 14-20 GB de RAM.
- Precision completa (FP16): aproximadamente 65 GB en disco y 64-72 GB de RAM.
- Inferencia en CPU con soporte AVX2 y AVX-512 en la variante TQ2_0.
- Opciones de despliegue: llama.cpp, Ollama, Docker y ONNX Runtime; el autor menciona un servidor Java ONNX como alternativa.
- GPU recomendadas: no disponible. Por el tamano y la orientacion a CPU de la model card, se asume despliegue en CPU, pero no se publican requisitos de VRAM ni GPU especificas.
- Latencia y throughput: no disponible.
- Android: el autor distribuye APKs para telefonos de 4 GB y 8 GB de RAM, aunque corresponden a variantes de 2B y 8B, no al modelo de 32B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiRack Ultra 32B | 32,76 B | no disponible | sin benchmarks publicados | MIT | safetensors, GGUF, ONNX |
| JiRackTernaryPrecision-36B-chat | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| JiRack-16B-Chat | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| JiRack-8B-Chat | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las variantes JiRack para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias
- No hay benchmarks publicados que avalen el rendimiento frente a modelos de tamano comparable.
- Discrepancia entre los metadatos del Hub (arquitectura Qwen2) y la model card (modelo DeepSeek refactorizado): conviene verificar la arquitectura efectiva antes de integrarlo.
- Los datos de entrenamiento, dataset y proceso de alineacion no estan documentados, lo que dificulta evaluar sesgos y riesgo de alucinacion.
- Las capacidades de vision, sonido y robotica se anuncian solo a nivel de tokenizador; su cobertura real no esta detallada.
- La longitud de contexto no esta publicada, un dato critico para RAG y conversaciones largas.
- El repositorio ocupa 329,8 GB y el modelo FP16 requiere 64-72 GB de RAM; el despliegue sin cuantizar excede la mayoria de entornos domesticos.
- El autor menciona asociaciones con NVIDIA y FISERV, pero no se aportan detalles verificables.
- La licencia MIT permite uso comercial, pero al ser una adaptacion de un modelo de terceros conviene revisar las obligaciones heredadas del modelo base.
- El repositorio se ha actualizado recientemente (2027-01-01) y presenta un unico like, lo que sugiere escasa validacion externa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/CMSManhattan/JiRackUltra_32b
- Tokenizador JiRackPrecisionTokenizer: https://huggingface.co/CMSManhattan/JiRackPrecisionTokenizer
- Guia QAT a GGUF TQ2_0: https://huggingface.co/CMSManhattan/JiRackUltra_32b/blob/main/QAT_to_Llama.cpp_GGUF_TQ2_0_JirackUltra_32b.md
- Guia de exportacion a ONNX: https://huggingface.co/CMSManhattan/JiRackUltra_32b/blob/main/jirackultra_32b_onnx_export_guide.md
- Demo de produccion ternaria: https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-36B-chat
- Space de chat en vivo: https://huggingface.co/spaces/CMSManhattan/JiRackUltra_32b
- Space de chat TQ2_0 36B: https://huggingface.co/spaces/CMSManhattan/JiRack-36B-Chat
- Space de chat TQ2_0 16B: https://huggingface.co/spaces/CMSManhattan/JiRack-16B-Chat
- Space de chat TQ2_0 8B: https://huggingface.co/spaces/CMSManhattan/JiRack-8B-Chat
- Space de chat TQ2_0 2B: https://huggingface.co/spaces/CMSManhattan/JiRack-2B-Chat
- Aplicaciones Android: https://play.google.com/store/apps/developer?id=CMS+Manhattan
- Aplicaciones de escritorio: https://apps.microsoft.com/search/publisher?name=CMS+Manhattan&hl=en-US&gl=US
- Sitio web de JiRack: https://www.jirack.com
- Plugin de Eclipse: https://marketplace.eclipse.org/content/jirack-coding-agent
- Plugin de VS Code: https://huggingface.co/spaces/CMSManhattan/README/blob/main/jirack-agent-0.9.0.vsix
- Perfil de Ollama: https://ollama.com/cmsmanhattan
- Spring AI Alibaba (tool calling Java): https://github.com/alibaba/spring-ai-alibaba
- Gorilla (tool calling Python): https://github.com/ShishirPatil/gorilla
- ToolBench: https://github.com/OpenBMB/ToolBench
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Modelo de ejemplo de function calling: https://huggingface.co/xalss/Qwen2-7B-Instruct-glaive-function-calling
