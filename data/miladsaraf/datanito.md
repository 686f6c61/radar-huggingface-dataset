# miladsaraf/datanito

## Resumen

Datanito es el repositorio de Hugging Face del proyecto Datanito, una iniciativa de IA aplicada centrada en modelos locales, sistemas de guardrails y agentes con supervisión humana. El repositorio `miladsaraf/datanito` actúa como espacio estático de presentación (Space de tipo `static`) del ecosistema, con un tamaño de 0,0 GB, y no contiene pesos de modelo descargables.

El proyecto declara un modelo abierto asociado, Datanito-OSS-1-1.5B, descrito como un modelo multimodal local con soporte de tool calling, distribuido en formato GGUF con cuantización IQ4_XS y licencia Apache-2.0. Sin embargo, esa información procede únicamente de la model card del repositorio y no está verificada con datos técnicos detallados en la información disponible.

La relevancia actual del proyecto radica en su enfoque en despliegue local de modelos pequeños (1,5B parámetros) con componentes de privacidad y evaluación (llm-pii-shield, rag-eval-gate, agent-approval), orientados a automatización de CRM/ERP en producción. No obstante, el repositorio consultado no aporta especificaciones técnicas propias del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (la model card menciona un modelo asociado de 1,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (mencionado para el modelo asociado Datanito-OSS-1-1.5B) |
| Idiomas soportados | no disponible |
| Licencia | no disponible para este repositorio (la model card menciona Apache-2.0 para el modelo asociado) |
| Formato de pesos | no disponible en este repositorio; GGUF para el modelo asociado |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la información disponible. La model card del repositorio describe el proyecto como un stack de IA aplicada con modelos locales, runtime de estación de trabajo (llm-edge-runtime), y herramientas de guardrails y evaluación, pero no detalla la arquitectura interna (transformer, MoE, SSM u otra), el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

El modelo asociado Datanito-OSS-1-1.5B se describe como multimodal y con capacidad de tool calling, pero no se especifican innovaciones técnicas como decodificación especulativa, atención lineal u otras.

## Capacidades

- Generación de texto: no confirmada explícitamente en la información disponible.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: mencionado para el modelo asociado Datanito-OSS-1-1.5B.
- Soporte de agentes y razonamiento multi-paso: el proyecto declara agentes con supervisión humana (human-in-the-loop), pero no se detallan capacidades concretas del modelo.
- Capacidades multilingües: no disponible.
- Capacidades especiales: multimodalidad mencionada para el modelo asociado; no se detalla si incluye visión, audio u otras modalidades.

## Casos de uso

- Automatización de CRM/ERP: el proyecto declara experiencia en automatización de CRM/ERP en producción desde 2018; un modelo local de 1,5B con tool calling podría integrarse en flujos internos de gestión de clientes y pedidos, aunque no se aportan detalles de implementación.
- Despliegue local con privacidad de datos: el runtime llm-edge-runtime está orientado a estaciones de trabajo privadas, lo que permitiría ejecutar el modelo sin enviar datos a servicios externos.
- Protección de datos personales: la herramienta llm-pii-shield sugiere un caso de uso de detección y enmascaramiento de PII en pipelines de IA, aunque no se especifica si el modelo participa directamente.
- Evaluación de sistemas RAG: rag-eval-gate apunta a la validación de pipelines de recuperación aumentada, un caso de uso plausible para el ecosistema.
- Aprobación de acciones de agentes: agent-approval indica un flujo de supervisión humana para acciones automatizadas, aplicable a agentes que ejecutan tareas con impacto.
- Escaneo de cumplimiento y seguridad: pqc-cbom-scan sugiere casos de auditoría de componentes y criptografía post-cuántica, aunque no se detalla la implicación del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia general, un modelo de 1,5B parámetros en cuantización IQ4_XS ocuparía aproximadamente 1 GB de pesos, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato GGUF mencionado para el modelo asociado sugiere compatibilidad con llama.cpp, pero no se detalla.
- Opciones de despliegue: no disponible; se menciona un runtime propio (llm-edge-runtime) en GitHub, sin especificar si soporta vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones suficientes para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio consultado no contiene pesos de modelo (tamaño 0,0 GB); es un Space estático de presentación, por lo que no es directamente utilizable para inferencia.
- La licencia del repositorio no está especificada; la mención a Apache-2.0 corresponde al modelo asociado Datanito-OSS-1-1.5B según la model card, no a este repositorio.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma.
- Las capacidades declaradas (multimodal, tool calling) proceden de la model card y no están verificadas con documentación técnica detallada.
- Para uso en producción sería necesario consultar el repositorio del modelo asociado y el runtime, no este Space.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/miladsaraf/datanito
- Modelo asociado: https://huggingface.co/datanito/Datanito-OSS-1-1.5B
- Runtime: https://github.com/miladsaraf/llm-edge-runtime
- Guardrail PII: https://github.com/miladsaraf/llm-pii-shield
- Evaluación RAG: https://github.com/miladsaraf/rag-eval-gate
- Aprobación de agentes: https://github.com/miladsaraf/agent-approval
- Escaneo PQC/CBOM: https://github.com/miladsaraf/pqc-cbom-scan
- Sitio web: https://datanito.com
- GitHub del proyecto: https://github.com/datanito
- LinkedIn: https://www.linkedin.com/company/datanito
- Autor: https://miladsaraf.com
