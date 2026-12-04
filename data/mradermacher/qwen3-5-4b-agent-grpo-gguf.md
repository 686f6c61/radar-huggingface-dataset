# mradermacher/Qwen3.5-4B-agent-grpo-GGUF

## Resumen

Qwen3.5-4B-agent-grpo-GGUF es la versión cuantizada en formato GGUF del modelo sirCamp/Qwen3.5-4B-agent-grpo, un ajuste fino de Qwen3.5-4B orientado específicamente a tareas de agente, tool calling y function calling. El modelo original parte de la familia Qwen3.5 de Alibaba (4.326.350.848 parámetros totales según safetensors) y ha sido entrenado con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization) para mejorar su comportamiento en entornos agénticos. Esta versión GGUF la publica mradermacher, un conocido cuantizador de la comunidad, y facilita su despliegue en llama.cpp, Ollama y otros runtimes compatibles con GGUF.

La relevancia de esta ficha radica en que combina dos tendencias actuales: por un lado, el interés por modelos pequeños (4B) con capacidades agénticas sólidas, que caben en hardware de consumo; por otro, el uso de RL (GRPO) para especializar modelos base en tareas de razonamiento multi-paso e invocación de herramientas. El resultado es un modelo de licencia Apache 2.0, con pesos en múltiples cuantizaciones (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB), pensado para integraciones en pipelines de agentes y asistentes con tool calling.

El repositorio incluye además suplementos multimodales (mmproj en Q8_0 y f16), lo que sugiere que el modelo base conserva capacidades de visión heredadas de Qwen3.5-4B, aunque la model card no detalla su funcionamiento. La información disponible sobre arquitectura interna, contexto y datos de entrenamiento es limitada, por lo que varios apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo original sirCamp/Qwen3.5-4B-agent-grpo se construye sobre Qwen3.5-4B, un transformer de 4.326.350.848 parámetros. El ajuste se realiza mediante GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo que compara grupos de respuestas generadas para una misma instrucción y optimiza la política sin necesidad de un modelo crítico separado. Este enfoque se ha popularizado para entrenar razonamiento y comportamiento agéntico en modelos pequeños, y aquí se aplica específicamente a tareas de agente, tool calling y function calling, tal como indican las etiquetas del repositorio.

La model card no proporciona detalles sobre el volumen de tokens de entrenamiento, la composición del dataset de RL ni si hubo fases previas de SFT o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La presencia de archivos mmproj sugiere que el modelo base conserva un codificador multimodal (visión), pero no se detalla cómo afecta esto al comportamiento agéntico ni si el ajuste GRPO preserva dichas capacidades. Esta versión GGUF es una cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) generada por mradermacher a partir de los pesos originales; existe además una variante con cuantizaciones ponderadas/imatrix en el repositorio Qwen3.5-4B-agent-grpo-i1-GGUF.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de diálogo multi-turno (tag conversational).
- Tool calling y function calling: el ajuste GRPO está orientado a invocar herramientas externas de forma estructurada.
- Comportamiento agéntico: razonamiento multi-paso y planificación de acciones, según las etiquetas agent y reinforcement-learning.
- Integración con endpoints compatibles (tag endpoints_compatible), lo que facilita su uso en servidores tipo OpenAI API.
- Posible soporte multimodal (visión) heredado del modelo base, evidenciado por los archivos mmproj incluidos, aunque no documentado en la model card.
- Capacidades multilingües limitadas: el repositorio declara únicamente inglés.
- No se documentan capacidades específicas de matemáticas, código o modo thinking más allá de lo que herede de Qwen3.5-4B.

## Casos de uso

- Agentes de automatización de tareas: el modelo puede recibir una instrucción, planificar pasos y emitir llamadas a funciones (APIs, scripts, herramientas internas) gracias a su entrenamiento GRPO en tool calling; encaja en orquestadores tipo LangChain o LlamaIndex.
- Asistentes de soporte técnico con acceso a herramientas: integrado en un backend con function calling, puede consultar bases de conocimiento, abrir tickets o escalar casos, manteniendo conversaciones multi-turno en inglés.
- Pipelines de CI/CD con agentes de código: desplegado vía llama.cpp u Ollama, puede actuar como agente que invoca herramientas de build, tests o linters en flujos automatizados, siempre que se validen sus salidas.
- Prototipado rápido en hardware de consumo: con cuantizaciones Q4_K_M (2,9 GB) o Q5_K_M (3,3 GB) cabe en GPUs de 8 GB o incluso en CPU, lo que permite experimentar con agentes locales sin infraestructura cloud.
- Evaluación de investigación en RL para agentes: útil como punto de partida para estudiar cómo GRPO afecta al comportamiento agéntico en modelos de 4B, comparando con el base Qwen3.5-4B.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales internos o distribuidos, siempre citando la licencia original de Qwen.
- Enrutamiento de herramientas en asistentes de voz o chat: por su tamaño reducido, puede ejecutarse con baja latencia en el borde (edge) para decidir qué herramienta invocar antes de delegar en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,1 GB; Q3_K_M ~2,5 GB; IQ4_XS ~2,7 GB; Q4_K_M ~2,9 GB; Q5_K_M ~3,3 GB; Q6_K ~3,7 GB; Q8_0 ~4,7 GB; f16 ~8,8 GB. Añadir 1-2 GB adicionales para KV cache y contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100/H100 no son necesarias para este tamaño, salvo despliegues con alto throughput.
- Cabe en GPU de consumo: sí, desde GPUs de 6-8 GB con Q4_K_M o inferiores; también en CPU con llama.cpp (Q4_K_S o Q4_K_M recomendados por el autor).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, servidores compatibles con endpoints OpenAI (tag endpoints_compatible); vLLM y TGI requerirían convertir a safetensors o usar el modelo base.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y la cuantización. En una RTX 4090 con Q4_K_M se espera un throughput alto para 4B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-agent-grpo (este, GGUF) | 4,33B | no disponible | Agente/tool calling con GRPO | Apache 2.0 | GGUF en HF |
| Qwen3.5-4B (base) | ~4B | no disponible | Modelo generalista | Apache 2.0 | safetensors en HF |
| sirCamp/Qwen3.5-4B-agent-grpo | 4,33B | no disponible | Agente/tool calling con GRPO | Apache 2.0 | safetensors en HF |
| mradermacher/Qwen3.5-4B-agent-grpo-i1-GGUF | 4,33B | no disponible | Variante imatrix del mismo modelo | Apache 2.0 | GGUF en HF |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas de otros autores; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Idiomas: el repositorio declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no documentados; al heredar de Qwen3.5-4B, puede reproducir sesgos presentes en los datos de entrenamiento del modelo base.
- Alucinación: riesgo inherente a modelos de 4B, especialmente en tool calling, donde puede inventar nombres de funciones o argumentos; requiere validación estricta de esquemas.
- Contexto: no se especifica la longitud de ventana; no asumir contextos largos sin verificación empírica.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-4B (enlazada en la model card) por si impone condiciones adicionales.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general.
- El ajuste GRPO puede sobreespecializar el modelo en tareas agénticas, reduciendo su calidad en generación libre o conversación general.
- Los archivos mmproj indican multimodalidad, pero no hay documentación sobre su uso ni sobre la calidad de la visión tras el ajuste.
- Repositorio con muy pocas descargas y likes (1552 descargas, 1 like en el momento de la consulta): ecosistema limitado y poca validación comunitaria.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Qwen3.5-4B-agent-grpo-GGUF
- Modelo base original: https://huggingface.co/sirCamp/Qwen3.5-4B-agent-grpo
- Variante imatrix: https://huggingface.co/mradermacher/Qwen3.5-4B-agent-grpo-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.5-4B-agent-grpo-GGUF
- Licencia del modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
