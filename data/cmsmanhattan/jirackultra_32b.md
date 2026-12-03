# CMSManhattan/JiRackUltra_32b

## Resumen

JiRack Ultra 32B es un modelo de generación de texto de 32.763.876.352 parámetros publicado por CMSManhattan en Hugging Face, presentado por su autor como una adaptación de un modelo DeepSeek reestructurada con soporte nativo de aritmética ternaria (estilo BitNet, "1.58 bit") y orientada a inferencia eficiente en CPU. El modelo incorpora un tokenizador propio (JiRackPrecisionTokenizer) con etiquetas específicas para routing, media, visión, sonido, tool calling y robótica, y se distribuye tanto en safetensors como en cuantizaciones GGUF listas para llama.cpp y Ollama.

La propuesta de valor declarada es reducir el coste de infraestructura en despliegues cloud y RAG, permitiendo ejecutar un modelo de 32B en CPU con cuantizaciones ternarias (TQ_2) mediante QAT, con requisitos de memoria que van desde unos 14-20 GB en Q2_K hasta 64-72 GB en precisión completa. El repositorio ocupa 329,8 GB e incluye variantes Docker, aplicaciones de escritorio offline, apps Android y plugins de IDE.

La información pública disponible es limitada y en gran parte promocional: no se detallan la composición del dataset de entrenamiento, el número de tokens, ni resultados de benchmarks. La model card mezcla especificaciones técnicas con ofertas de servicios comerciales, por lo que varios datos clave deben tratarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2 según tags; el autor declara base DeepSeek con soporte ternario BitNet) |
| Parámetros totales | 32.763.876.352 |
| Parámetros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (referencia), Q4_K_M, Q3_K_M, Q2_K, TQ_2 / TQ2_0 (ternaria, llama.cpp), ONNX QAT |
| Idiomas soportados | en, zh, ja, ko, fr, es, pt, de, it, ru, ar, vi, th |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El autor describe el modelo como una reestructuración de un modelo DeepSeek con soporte nativo de pesos ternarios al estilo BitNet, es decir, pesos restringidos a valores {-1, 0, +1} ("1.58 bit") que permiten multiplicaciones sin producto escalar completo y, por tanto, inferencia eficiente en CPU. Los tags del repositorio incluyen `qwen2`, lo que sugiere una base Qwen2, en contradicción con la mención a DeepSeek en la model card; esta discrepancia no se resuelve en la información disponible. Se menciona además un tokenizador propio (JiRackPrecisionTokenizer) con tokens especiales para tool calling, routing y robótica.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El autor menciona QAT (quantization-aware training) para producir los pesos ternarios y técnicas para evitar olvido catastrófico y mesetas de entrenamiento, pero sin detallar la metodología ni los datos empleados. Las cuantizaciones publicadas se generaron desde el modelo FP16, no desde el modelo ternario entrenado con QAT.

## Capacidades

- Generación de texto conversacional multi-turno en 13 idiomas declarados.
- Tool calling / function calling, con soporte explícito mediante tokens dedicados del tokenizador JiRack.
- Routing: etiquetas específicas para enrutamiento de peticiones dentro de sistemas con múltiples modelos o herramientas.
- Capacidades declaradas de visión, sonido y multimedia a través de etiquetas del tokenizador (no se documenta si existen módulos de encoder visual o de audio).
- Robótica: etiquetas dedicadas para instrucciones y control en entornos robóticos.
- Generación de código y uso como agente de programación (el autor distribuye plugins para VS Code, Eclipse y un IDE propio).
- Integración como modelo experto en pipelines RAG.
- Exportación a ONNX y despliegue en servidor Java (ONNX JiRack Java server).
- Modo chat sin razonamiento explícito disponible en la distribución de Ollama.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en varios idiomas y, mediante sus tokens de tool calling, consultar sistemas de ticketing o CRM; su orientación a CPU abarata el despliegue en volúmenes altos de peticiones concurrentes.
- RAG sobre documentación corporativa: el autor lo posiciona explícitamente como modelo experto en despliegues RAG, con la ventaja de que la inferencia en CPU evita depender de GPU en el nodo de generación.
- Agente de programación en local: los plugins de VS Code y Eclipse y el IDE propio permiten usarlo como asistente de código con revisión de cambios antes de aplicarlos, ejecutándose vía Ollama en un PC doméstico.
- Enrutamiento de peticiones (routing): las etiquetas de routing del tokenizador permiten clasificar consultas entrantes y derivarlas al modelo o herramienta adecuada dentro de una arquitectura multi-modelo.
- Automatización robótica: las etiquetas de robótica del tokenizador permiten estructurar comandos de alto nivel para traducirlos a instrucciones de control, aunque no se documenta la interfaz exacta.
- Despliegue en infraestructura con restricciones de memoria: con cuantización Q2_K (~13,1 GB) o Q3_K_M (~16,2 GB) puede ejecutarse en servidores sin GPU dedicada, reduciendo coste frente a alternativas de 32B en FP16.
- Chat offline en escritorio y móvil: el autor distribuye instaladores para Windows con modelos de 8B, 16B y 36B y aplicaciones Android para 2B y 8B, orientados a uso sin conexión (nota: estas apps no corresponden al modelo de 32B).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada según las variantes declaradas por el autor:
  - FP16 completa: ~65 GB en disco, ~64-72 GB de RAM.
  - Q4_K_M: ~19,5 GB, ~20-28 GB de RAM (recomendada por el autor).
  - Q3_K_M: ~16,2 GB, ~17-24 GB de RAM.
  - Q2_K: ~13,1 GB, ~14-20 GB de RAM.
  - Ternaria TQ2_0: no se especifica tamaño exacto; el autor la presenta como la opción de máxima eficiencia en CPU con instrucciones AVX2 y AVX-512.
- GPU: no se documentan requisitos de GPU; el modelo está optimizado para CPU. No hay datos sobre comportamiento en A100, H100 o RTX 4090.
- Consumer GPU: no confirmado. Por tamaño de pesos, Q4_K_M podría caber en GPUs de 24 GB (RTX 3090/4090) si el runtime lo soporta, pero no está verificado en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama (imágenes `cmsmanhattan/jirack-ultra-32b-cpu*`), Docker, ONNX Runtime (incluido servidor Java), aplicaciones de escritorio y Android del autor.
- Latencia y throughput: no disponibles. El autor afirma ventajas de velocidad en CPU gracias a la aritmética ternaria, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| JiRack Ultra 32B | 32,76B | no disponible | MIT | safetensors, GGUF | Optimizado para CPU, ternario declarado, tool calling con tokenizador propio |
| Qwen2.5 32B Instruct | 32,5B | 128K (según versión) | Apache 2.0 | safetensors, GGUF | Referencia establecida en 32B densos; benchmarks públicos amplios |
| DeepSeek-R1-Distill-Qwen-32B | 32,8B | 128K (según versión) | MIT | safetensors, GGUF | Razonamiento destilado con benchmarks publicados |
| BitNet b1.58 2B4T (Microsoft) | 2,4B | 4K | MIT | safetensors, GGUF | Referencia académica de modelos ternarios; mucho menor tamaño |

La comparación cuantitativa de rendimiento no es posible: JiRack Ultra 32B no publica benchmarks, mientras que las alternativas sí. La ventaja diferencial declarada de JiRack es la combinación de licencia MIT, soporte ternario y despliegue en CPU; su desventaja es la ausencia de validación independiente.

## Limitaciones y advertencias

- No hay benchmarks publicados ni evaluaciones independientes que respalden las capacidades declaradas.
- Ambigüedad sobre la arquitectura base: los tags indican `qwen2` mientras la model card menciona DeepSeek; conviene verificar antes de adoptarlo.
- Las capacidades de visión, sonido y robótica se anuncian mediante etiquetas del tokenizador, pero no se documentan módulos de encoder ni interfaces de entrada multimodales; podrían ser únicamente convenciones de formato.
- Las cuantizaciones publicadas se generaron desde el modelo FP16, no desde pesos ternarios entrenados con QAT; el rendimiento real de la ruta ternaria no está verificado.
- La model card incluye ofertas comerciales de servicios (QAT a medida, soporte, conversión ONNX) y menciones a "partners" (NVIDIA, FISERV) sin verificación; tratar como material promocional.
- Riesgo de alucinación no evaluado; sin datos de entrenamiento ni de fases de alineación (RLHF/DPO) documentadas.
- Longitud de contexto desconocida: limita la planificación de casos de uso con documentos largos.
- Sesgos lingüísticos y culturales desconocidos; 13 idiomas declarados sin métricas por idioma.
- Licencia MIT permite uso comercial, pero al derivar presuntamente de un modelo Qwen2 o DeepSeek conviene revisar las obligaciones de atribución de la licencia base.
- El repositorio de 329,8 GB y la dispersión de artefactos (apps, plugins, Docker) dificultan la auditoría del contenido real del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMSManhattan/JiRackUltra_32b
- Tokenizador: https://huggingface.co/CMSManhattan/JiRackPrecisionTokenizer
- Guía QAT a llama.cpp GGUF TQ2_0: https://huggingface.co/CMSManhattan/JiRackUltra_32b/blob/main/QAT_to_Llama.cpp_GGUF_TQ2_0_JirackUltra_32b.md
- Guía de exportación a ONNX: https://huggingface.co/CMSManhattan/JiRackUltra_32b/blob/main/jirackultra_32b_onnx_export_guide.md
- Demo ternaria de producción: https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-36B-chat
- Demo chat en vivo: https://huggingface.co/spaces/CMSManhattan/JiRackUltra_32b
- Demos adicionales: https://huggingface.co/spaces/CMSManhattan/JiRack-36B-Chat, https://huggingface.co/spaces/CMSManhattan/JiRack-16B-Chat, https://huggingface.co/spaces/CMSManhattan/JiRack-8B-Chat, https://huggingface.co/spaces/CMSManhattan/JiRack-2B-Chat
- Runtime de escritorio: https://huggingface.co/CMSManhattan/JiRack-runtime
- Sitio del IDE de programación: https://www.jirack.com
- Plugin Eclipse: https://marketplace.eclipse.org/content/jirack-coding-agent
- Perfil de Ollama: https://ollama.com/cmsmanhattan
- ToolBench (referencia para tool calling): https://github.com/OpenBMB/ToolBench
- Gorilla (tool calling en Python): https://github.com/ShishirPatil/gorilla
- Spring AI Alibaba (tool calling en Java): https://github.com/alibaba/spring-ai-alibaba
- Dataset de referencia para function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
