# mradermacher/Zaslon-2B-v3.1-GGUF

## Resumen

Zaslon-2B-v3.1 es un modelo de 1.942.653.248 parámetros (aproximadamente 2B) especializado en seguridad de agentes y detección de prompt injection, publicado por el usuario EvaRnimtb y cuantizado a GGUF por mradermacher. Su propósito principal es actuar como guardrail o filtro de seguridad en pipelines de agentes, identificando ataques de prompt injection directa e indirecta, y protegiendo integraciones con servidores MCP (Model Context Protocol).

El modelo está etiquetado como basado en Qwen3.5 y emplea GRPO (Group Relative Policy Optimization) en su entrenamiento, lo que sugiere un ajuste mediante refuerzo orientado a tareas de clasificación y decisión de seguridad. Soporta cinco idiomas (inglés, francés, ruso, alemán y español) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial e integración en producción.

La relevancia actual radica en la proliferación de agentes autónomos conectados a herramientas externas y servidores MCP, donde los ataques de prompt injection indirecta (contenido malicioso embebido en páginas web, documentos o respuestas de herramientas) representan un riesgo creciente. Un modelo pequeño y desplegable localmente como guardrail cubre una necesidad operativa concreta sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, fr, ru, de, es |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones de mradermacher); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en Qwen3.5 y que fue entrenado con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo que optimiza políticas comparando grupos de respuestas generadas. El uso de GRPO junto con las etiquetas `security`, `guardrail`, `prompt-injection` y `agent-safety` apunta a un ajuste específico para tareas de clasificación y decisión binaria o multiclase sobre seguridad de prompts, más que a un modelo de propósito general.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO adicional, ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. El repo incluye archivos `mmproj` (multi-modal supplement) en Q8_0 y f16, lo que sugiere soporte multimodal (probablemente visión) en el modelo base, aunque no se detalla la naturaleza de las entradas multimodales.

## Capacidades

- Clasificación y detección de prompt injection directa e indirecta.
- Actuación como guardrail en flujos de agentes y servidores MCP.
- Soporte multilingüe en inglés, francés, ruso, alemán y español.
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte multimodal aparente mediante archivos `mmproj` (detalles no disponibles).
- Integración con vLLM, Ollama y llama.cpp vía formato GGUF.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni modo thinking en la información disponible.

## Casos de uso

- Filtrado de entradas en agentes conectados a MCP: el modelo se interpone entre las respuestas de herramientas externas y el agente principal para detectar contenido malicioso embebido (prompt injection indirecta) antes de que el agente lo procese.
- Guardrail en pipelines RAG: analizar los fragmentos recuperados de documentos antes de inyectarlos en el contexto del LLM principal, bloqueando instrucciones ocultas en PDFs, páginas web o correos.
- Protección de asistentes conversacionales multi-usuario: clasificar mensajes entrantes para detectar intentos de jailbreak o manipulación del sistema antes de llegar al modelo principal.
- Moderación de contenido generado por usuarios en plataformas: usar el modelo como clasificador ligero para señalar entradas sospechosas en foros, chats o formularios.
- Auditoría de seguridad en CI/CD de agentes: ejecutar el modelo sobre datasets de prompts de prueba para validar que los guardrails existentes detectan ataques conocidos.
- Despliegue local en entornos con requisitos de privacidad: al ser un modelo de ~2B con cuantizaciones desde 1,1 GB, puede ejecutarse en máquinas sin GPU dedicada o en GPUs de consumo, manteniendo los datos de seguridad dentro de la infraestructura propia.
- Capa de defensa en profundidad: combinarlo con otros guardrails (reglas heurísticas, clasificadores) para reducir falsos negativos en sistemas de agentes expuestos a contenido web no confiable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,5 GB (Q2_K/Q3_K_S) y ~4,5 GB (f16), incluyendo overhead de contexto; los archivos `mmproj` añaden entre 0,5 y 0,8 GB si se usa la parte multimodal.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para un modelo de 2B.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660 6 GB, RTX 3050 8 GB, RTX 4060 8 GB, etc.) usando Q4_K_M (~1,4 GB).
- Opciones de despliegue: llama.cpp, Ollama, vLLM (etiqueta `vllm` presente), servidores compatibles con endpoints de Hugging Face, y transformers con los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (~2B) y las cuantizaciones Q4, se espera inferencia en decenas de milisegundos por petición en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaslon-2B-v3.1 | ~2B | no disponible | Guardrail / prompt injection | Apache 2.0 | GGUF en HF |
| Llama Guard 3 (8B) | 8B | 8K (típico) | Guardrail de contenido | Llama 3 Community | HF / Meta |
| ShieldGemma (2B/9B) | 2B / 9B | 8K (típico) | Guardrail de contenido | Gemma Terms | HF |
| Granite Guardian (2B/8B) | 2B / 8B | 128K (típico) | Guardrail + riesgo | Apache 2.0 | HF / IBM |

Nota: los datos de contexto y benchmarks de los modelos comparados son aproximados y orientativos; no se dispone de comparativas publicadas específicas entre Zaslon-2B-v3.1 y estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados que permitan evaluar la tasa de detección (recall) ni la tasa de falsos positivos del modelo.
- El modelo está especializado en seguridad; no debe usarse como LLM generalista para generación de texto, código o razonamiento abierto.
- No se documenta la longitud de contexto soportada, lo que limita planificar su uso con entradas largas (documentos extensos, conversaciones multi-turno largas).
- La cobertura idiomática se limita a en, fr, ru, de y es; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación en la clasificación: como cualquier clasificador basado en LLM, puede producir etiquetas inconsistentes ante entradas ambiguas o adversariales.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (EvaRnimtb/Zaslon-2B-v3.1) por si impone condiciones adicionales.
- El repo tiene 19,7 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario para evitar consumo innecesario de disco.
- No se han publicado detalles sobre sesgos del modelo ni sobre su comportamiento frente a ataques adversariales específicos.
- Los archivos `mmproj` sugieren capacidades multimodales, pero no hay documentación sobre qué modalidades soporta ni cómo usarlas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Zaslon-2B-v3.1-GGUF
- Modelo base: https://huggingface.co/EvaRnimtb/Zaslon-2B-v3.1
- Página de descargas de mradermacher: https://hf.tst.eu/model#Zaslon-2B-v3.1-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de mradermacher: https://www.nethype.de/
