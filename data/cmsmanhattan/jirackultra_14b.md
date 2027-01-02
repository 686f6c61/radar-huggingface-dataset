# CMSManhattan/JiRackUltra_14b

## Resumen

JiRack Ultra 14B es un modelo de generación de texto de 14.770.033.664 parámetros (aproximadamente 14,8 mil millones) desarrollado por CMSManhattan, construido a partir de un modelo DeepSeek refactorizado con soporte nativo de cuantización ternaria (estilo BitNet, 1,58 bits) y orientado a inferencia eficiente en CPU. La ficha del repositorio lo etiqueta con la arquitectura `qwen2`, lo que indica que los pesos se distribuyen en formato compatible con dicha familia, aunque la model card describe el origen como un modelo DeepSeek rediseñado.

El modelo se presenta como una opción de despliegue en la nube con costes reducidos de infraestructura y como modelo experto dentro de despliegues RAG. Incorpora un tokenizador propio, `CMSManhattan/JiRackPrecisionTokenizer`, con etiquetas específicas para enrutamiento (routing), multimedia, visión, sonido, llamada a herramientas (tool call) y robótica. Se publica con licencia MIT y soporta 13 idiomas, incluyendo español, inglés, chino, japonés, coreano, francés, portugués, alemán, italiano, ruso, árabe, vietnamita y tailandés.

Su relevancia actual radica en la combinación de un tamaño de 14B con cuantización ternaria y cuantizaciones GGUF listas para usar en llama.cpp y Ollama, lo que permite ejecutar un modelo de esta escala en equipos sin GPU dedicada de gama alta. El repositorio ocupa 153,1 GB, lo que refleja la inclusión de múltiples variantes de cuantización además de los pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con soporte nativo ternario (BitNet-style, 1.58 bits); etiqueta `qwen2` en el Hub; origen declarado: modelo DeepSeek rediseñado |
| Parametros totales | 14.770.033.664 (aproximadamente 14,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (BitNet / 1.58 bits), TQ_2 / TQ2_0 para llama.cpp y Ollama, GGUF, FP16 como base; soporte de ONNX QAT |
| Idiomas soportados | en, zh, ja, ko, fr, es, pt, de, it, ru, ar, vi, th (13 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF (TQ_2 / TQ2_0) |

## Arquitectura y entrenamiento

La model card describe el modelo como una refactorización con características BitNet y cuantización ternaria nativa, partiendo de un modelo DeepSeek rediseñado por CMSManhattan. La cuantización ternaria (1,58 bits por peso) sustituye los pesos de precisión completa por valores en {-1, 0, +1} con factores de escala, lo que reduce drásticamente el ancho de banda de memoria y permite ejecución en CPU. El repositorio incluye documentación específica para la ternarización a TQ2_0 en llama.cpp, con soporte de instrucciones AVX2 y AVX-512 para acelerar la inferencia en CPU.

El proceso de entrenamiento incluye Quantization-Aware Training (QAT) con dos enfoques documentados: `train_qat_ultra_14b_bf16_fulltext_ada_warmup.py` y `train_qat_ultra_14b_bf16_with_mask_ada_warmup.py`. Los datasets de QAT se basan en datos de NVIDIA Nemotron con el tokenizador de Open Assistant, ubicados en la carpeta `prepared_sft_data_ultra14b/`. El autor menciona además técnicas para evitar el olvido catastrófico y el estancamiento temprano del entrenamiento, aunque no detalla los métodos ni el número total de tokens de entrenamiento. No se indica el uso de RLHF ni DPO.

Una innovación destacable es el tokenizador `JiRackPrecisionTokenizer`, que añade etiquetas dedicadas para routing, media, visión, sonido, tool call y robótica. La model card lo presenta como una forma de mejorar la calidad de llamada a herramientas en modelos pequeños, actuando como experto de dominio específico.

## Capacidades

- Generación de texto conversacional en 13 idiomas, con etiqueta `conversational`.
- Razonamiento multi-paso y modo agente, con etiquetas específicas de routing.
- Llamada a herramientas y function calling mediante etiquetas del tokenizador JiRack Precision.
- Capacidades de robótica declaradas mediante etiquetas de tokenizador.
- Capacidades multimedia, visión y sonido declaradas mediante etiquetas de tokenizador (no se detalla el mecanismo de entrada).
- Generación de código, orientada a su uso en IDE de agente (JiRack Coding Agent IDE).
- Ejecución en CPU mediante cuantización ternaria y GGUF.
- Integración con despliegues RAG como modelo experto.
- Soporte de exportación a ONNX.
- Compatibilidad con endpoints (`endpoints_compatible`).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en 13 idiomas con soporte conversacional nativo; la cuantización ternaria permite desplegarlo en infraestructura CPU con coste reducido.
- Generación de código en pipelines de desarrollo: integrado como agente de codificación mediante los plugins de Eclipse, JetBrains y VS Code del proyecto JiRack, con revisión de cambios antes de aplicar.
- Modelo experto en despliegues RAG: la model card lo posiciona explícitamente como experto dentro de arquitecturas RAG, aprovechando la eficiencia de memoria del formato ternario.
- Automatización con tool calling empresarial: las etiquetas de tool call del tokenizador permiten conectarlo a bibliotecas como Spring AI Alibaba (Java) o Gorilla (Python) para orquestar herramientas externas.
- Inferencia local sin GPU: las cuantizaciones TQ2_0 para llama.cpp y Ollama con AVX2/AVX-512 permiten ejecutar el modelo en equipos de escritorio; el autor ofrece además aplicaciones de escritorio y Android gratuitas.
- Enrutamiento de consultas y agentes: las etiquetas de routing del tokenizador facilitan tareas de clasificación y direccionamiento dentro de sistemas multi-agente.
- Robótica e integración con dispositivos: las etiquetas de robótica del tokenizador están pensadas para control y enrutamiento en entornos robóticos, aunque no se documentan resultados concretos.
- Despliegue mediante servidor Java ONNX: la model card menciona un servidor ONNX JiRack en Java como alternativa de despliegue en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño, un modelo de 14,8B en FP16 requiere aproximadamente 30 GB de memoria; en cuantización ternaria TQ2_0 (aproximadamente 2 bits por peso) el peso se reduce a unos 4 GB, aunque la memoria total depende del contexto y de los buffers de activación.
- GPU recomendadas: no disponible. El modelo está optimizado principalmente para CPU con instrucciones AVX2 y AVX-512.
- Ejecución en GPU de consumo: no se documenta; la orientación declarada es CPU y despliegues de baja memoria (`low-memory`).
- Opciones de despliegue: llama.cpp, Ollama, servidor ONNX JiRack en Java, exportación a ONNX y despliegue en endpoints compatibles.
- Latencia y throughput estimados: no disponible.
- Aplicaciones cliente: escritorio offline para modelos de 8B, 16B y 36B, y aplicaciones Android para modelos de 2B y 8B (no corresponden al 14B, pero indican el ecosistema de ejecución local del proyecto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion ternaria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiRack Ultra 14B | 14,77B | no disponible | Si (BitNet 1.58 bits, TQ2_0) | MIT | Hugging Face, GGUF, aplicaciones cliente |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados sobre modelos comparables de la misma categoría (14B con cuantización ternaria nativa) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; el uso de datos NVIDIA Nemotron y Open Assistant puede introducir los sesgos propios de esas fuentes.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad; como todo modelo generativo, puede producir información incorrecta, especialmente en tareas de tool calling y robótica sin verificación externa.
- Longitud de contexto: no disponible; se desconoce la ventana máxima soportada.
- Idiomas: 13 idiomas declarados; no se documenta la calidad por idioma ni si las capacidades de tool calling y routing funcionan igual en todos ellos.
- Capacidades multimedia, visión y sonido: se anuncian mediante etiquetas del tokenizador, pero no se detalla la arquitectura de entrada multimodal ni hay demos verificables de esas capacidades.
- Licencia MIT: permite uso comercial sin restricciones adicionales declaradas, pero el autor ofrece servicios de QAT personalizados y menciona acuerdos NDA para adaptaciones de entrenamiento.
- Repositorio de 153,1 GB: el tamaño incluye múltiples variantes y artefactos, lo que puede complicar la descarga y el despliegue selectivo.
- No hay benchmarks publicados que respalden las afirmaciones de calidad del tokenizador o de las capacidades de tool calling.
- La model card contiene comentarios de marketing (asociación con NVIDIA, FISERV) sin evidencia técnica adjunta en la información disponible.
- Uso en producción: la integración con Ollama para producción se declara como "en progreso", por lo que el soporte en entornos productivos puede requerir validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMSManhattan/JiRackUltra_14b
- Tokenizador: https://huggingface.co/CMSManhattan/JiRackPrecisionTokenizer
- Guía de ternarización a TQ2_0 en llama.cpp: https://huggingface.co/CMSManhattan/JiRackUltra_14b/blob/main/QAT_to_Llama.cpp_GGUF_TQ2_0_JirackUltra_14b.md
- Guía de exportación a ONNX: https://huggingface.co/CMSManhattan/JiRackUltra_14b/blob/main/jirackultra_14b_onnx_export_guide.md
- Demo ternaria de producción: https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-16B-chat
- Chat en vivo: https://huggingface.co/spaces/CMSManhattan/JiRackUltra_14b
- Chats TQ2_0: https://huggingface.co/spaces/CMSManhattan/JiRack-36B-Chat , https://huggingface.co/spaces/CMSManhattan/JiRack-16B-Chat , https://huggingface.co/spaces/CMSManhattan/JiRack-8B-Chat , https://huggingface.co/spaces/CMSManhattan/JiRack-2B-Chat
- Aplicaciones Android: https://play.google.com/store/apps/developer?id=CMS+Manhattan
- Aplicaciones de escritorio: https://apps.microsoft.com/search/publisher?name=CMS+Manhattan&hl=en-US&gl=US
- Runtime de escritorio: https://huggingface.co/CMSManhattan/JiRack-runtime/resolve/main/JiRackAI-Setup-1.0.0.exe
- Página del proyecto IDE: https://www.jirack.com
- Plugin de Eclipse: https://marketplace.eclipse.org/content/jirack-coding-agent
- Plugin de JetBrains: https://plugins.jetbrains.com/plugin/35073-jirack-agent
- Plugin de VS Code: https://marketplace.visualstudio.com/items?itemName=JiRackautomationCodingAgentIDE.jirack-agent
- Perfil de Ollama: https://ollama.com/cmsmanhattan
- Spring AI Alibaba: https://github.com/alibaba/spring-ai-alibaba
- Gorilla (tool calling en Python): https://github.com/ShishirPatil/gorilla
- ToolBench: https://github.com/OpenBMB/ToolBench
- Dataset de function calling de Glaive: https://huggingface.co/xalss/Qwen2-7B-Instruct-glaive-function-calling
