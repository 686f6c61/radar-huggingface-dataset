# mradermacher/Nostos-0.6B-GGUF

## Resumen

Nostos-0.6B-GGUF es la versión cuantizada en formato GGUF del modelo LaertesAI/Nostos-0.6B, un modelo de lenguaje pequeño (596 millones de parámetros) orientado a tool calling, function calling, generación de JSON estructurado y capacidades de abstención ("abstention"). La cuantización la ha realizado mradermacher, un perfil conocido por publicar versiones GGUF de modelos abiertos para su uso en entornos locales como llama.cpp, Ollama o LM Studio.

El modelo base está etiquetado con los identificadores "agent-harness", "small-language-model", "local-llm" y "edge-ai", lo que indica que su propósito declarado es servir como núcleo de agentes ligeros y ejecutables en hardware modesto. Soporta inglés y alemán, y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Su relevancia actual radica en la combinación de tamaño reducido (menos de 600M de parámetros), licencia permisiva y especialización declarada en llamadas a herramientas y JSON, un perfil poco común entre modelos de menos de 1B. No obstante, la información disponible sobre el modelo base es muy limitada: no se han publicado detalles de arquitectura, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 596.049.920 (aproximadamente 0,6B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, de |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors (modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base LaertesAI/Nostos-0.6B en la documentación proporcionada. Los metadatos de la librería indican "transformers", lo que sugiere una arquitectura transformer estándar, pero no se confirma el tipo exacto (decoder-only, MoE, híbrida, etc.).

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF, DPO o SFT. La model card de la cuantización no incluye información sobre innovaciones técnicas del modelo base. Los únicos indicios sobre su especialización provienen de las etiquetas: tool-calling, function-calling, json, abstention, agent-harness y agent, que apuntan a un entrenamiento orientado a tareas de agente y salida estructurada, pero sin detalles verificables.

## Capacidades

- Generación de texto conversacional en inglés y alemán.
- Tool calling y function calling, según las etiquetas declaradas del modelo.
- Generación de salida en formato JSON estructurado.
- Capacidad de abstención ("abstention"): el modelo está etiquetado para reconocer cuándo no debe responder o cuándo debe declinar, aunque no se detalla el mecanismo.
- Orientado a "agent harness" y flujos de agente, según las etiquetas.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- No consta soporte de visión, audio, modo de razonamiento explícito ni capacidades multimodales.

## Casos de uso

- Agentes ligeros en local: el modelo puede ejecutarse en equipos de consumo y usarse como núcleo de un agente que decide qué herramienta invocar y devuelve la llamada en JSON, gracias a su especialización declarada en tool calling y su tamaño de 0,6B.
- Automatización de flujos con function calling en edge: al caber en cuantizaciones de 0,4-0,7 GB, es adecuado para dispositivos con recursos limitados donde se necesita invocar APIs o funciones locales sin depender de la nube.
- Extracción de datos estructurados: su orientación a JSON permite usarlo para convertir texto libre en objetos JSON validados en pipelines de procesamiento, aunque la falta de benchmarks impide garantizar su fiabilidad.
- Enrutamiento de consultas en sistemas multi-agente: por su tamaño reducido y su capacidad de abstención declarada, puede actuar como clasificador o router que decide si una consulta debe responderse o derivarse a otro modelo.
- Prototipado rápido con Ollama o LM Studio: las cuantizaciones Q4_K_S y Q4_K_M (0,5 GB, marcadas como "fast, recommended") facilitan pruebas locales inmediatas en portátiles sin GPU dedicada.
- Despliegue en servidores con vLLM: la etiqueta "vllm" indica compatibilidad con este servidor de inferencia, útil para servir el modelo en contenedores con requisitos mínimos de memoria.
- Soporte multilingüe básico inglés-alemán: puede emplearse en asistentes o clasificadores para usuarios de habla inglesa y alemana, aunque no hay evaluación publicada de calidad por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K, Q3_K_S) y 1,3 GB (f16), según la cuantización elegida. Las cuantizaciones recomendadas Q4_K_S y Q4_K_M ocupan 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el modelo cabe en iGPU y en CPU con llama.cpp. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi o dispositivos edge con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (etiqueta declarada) y transformers con el modelo base.
- Latencia y throughput estimados: no disponibles. Por el tamaño (0,6B) y las cuantizaciones de 0,4-0,5 GB, se espera una inferencia muy rápida en CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de modelos menores de 1B con licencia Apache 2.0 y soporte GGUF, pero no es posible establecer una comparativa cuantitativa rigurosa sin datos de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| Nostos-0.6B-GGUF | 596M | no disponible | apache-2.0 | GGUF | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay información publicada sobre sesgos del modelo; al ser un modelo pequeño entrenado presumiblemente con datos web, es esperable un riesgo elevado de sesgos, pero no está documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; en modelos de 0,6B el riesgo de alucinación suele ser alto, especialmente en tareas de conocimiento factual.
- Limitaciones de idioma: solo se declaran inglés y alemán; no hay soporte declarado de español ni de otros idiomas.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que impide planificar su uso en conversaciones largas o documentos extensos.
- Capacidad de abstención declarada pero no verificada: la etiqueta "abstention" sugiere que el modelo puede declinar responder, pero no hay documentación sobre su fiabilidad.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base es de LaertesAI y conviene revisar su model card original para condiciones adicionales.
- Ausencia de benchmarks: no existe evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni en tareas de tool calling, por lo que no se recomienda su uso en producción crítica sin evaluación propia.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S, Q3_K_M) pueden degradar notablemente la calidad; la propia model card advierte "lower quality" para Q3_K_M.
- No se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicación, según indica el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nostos-0.6B-GGUF
- Modelo base: https://huggingface.co/LaertesAI/Nostos-0.6B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Nostos-0.6B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
