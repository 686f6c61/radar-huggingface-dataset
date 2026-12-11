# mradermacher/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-GGUF

## Resumen

MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored, un ajuste fino (LoRA) del Qwen3-1.7B de Alibaba orientado a tareas de ciberseguridad: modelado de amenazas, trazado de rutas de ataque y mapeo a la matriz MITRE ATT&CK. El modelo ha sido sometido a un proceso de "abliteration" (eliminacion de rechazos) y se presenta como "uncensored", lo que implica que no aplica las capas de rechazo habituales del modelo base. Esta version GGUF la publica mradermacher, un conocido cuantizador de la comunidad, el 8 de diciembre de 2026.

El modelo esta pensado para despliegue en el borde (edge) y entornos con recursos limitados: con 1.720.574.976 parametros totales (aproximadamente 1,7 mil millones), las cuantizaciones van desde 0,9 GB (Q2_K) hasta 3,5 GB (f16). Incorpora etiquetas que indican soporte para agentes, tool calling y function calling, y declara idiomas frances e ingles. La licencia es Apache 2.0.

Su relevancia radica en ofrecer un modelo pequeno, ligero y especializado en dominios de seguridad ofensiva/defensiva, ejecutable en hardware de consumo, lo que facilita su integracion en herramientas de analisis automatizado. No obstante, la ausencia de benchmarks publicados y su naturaleza "uncensored" exigen cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B), ajuste LoRA con abliteration |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | fr, en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer decoder-only de Alibaba. Sobre el se aplico un ajuste fino mediante LoRA (adaptadores de bajo rango) utilizando el dataset sallani/mrcompliance-cyberagent-dataset, centrado en ciberseguridad, modelado de amenazas, rutas de ataque y MITRE ATT&CK. Posteriormente se aplico una tecnica de "abliteration" para eliminar los comportamientos de rechazo, dando lugar a la variante "Uncensored". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

La innovacion principal es la especializacion en un dominio concreto (ciberseguridad) sobre un modelo muy pequeno, junto con la orientacion a uso agentico (tool calling y function calling) y el despliegue en el borde. Las etiquetas incluyen "mlx" y "edge", lo que sugiere compatibilidad con Apple Silicon y dispositivos de bajos recursos. No se detallan innovaciones arquitectonicas adicionales como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento especializado en ciberseguridad (modelado de amenazas, rutas de ataque, mapeo MITRE ATT&CK).
- Soporte de tool calling y function calling (etiquetas "tool-calling" y "function-calling").
- Capacidades agenticas y razonamiento multi-paso (etiqueta "agentic").
- Multilinguee limitado a frances e ingles segun la model card.
- Variante "uncensored" sin capas de rechazo, lo que permite respuestas sobre temas de seguridad ofensiva.
- No se declaran capacidades de vision, audio ni modo "thinking" explicito.
- Compatible con endpoints y despliegue ligero (etiqueta "endpoints_compatible").

## Casos de uso

- Modelado de amenazas automatizado: el modelo puede generar descripciones de amenazas y mapearlas a tacticas y tecnicas de MITRE ATT&CK, aprovechando su ajuste especifico en el dominio.
- Trazado de rutas de ataque: dado un escenario de red, el modelo puede proponer cadenas de ataque plausibles para ejercicios de red team o evaluacion de riesgos.
- Asistente de analisis de seguridad en el borde: al caber en cuantizaciones de 1-2 GB, puede ejecutarse localmente en portatiles o dispositivos edge para consultas de seguridad sin conexion.
- Integracion en pipelines de agentes: gracias al soporte de tool calling, puede invocarse desde orquestadores agenticos para consultar bases de datos de vulnerabilidades o ejecutar herramientas de escaneo.
- Generacion de informes de cumplimiento: el modelo puede redactar borradores de informes de seguridad y recomendaciones de mitigacion en frances o ingles.
- Educacion y formacion en ciberseguridad: su naturaleza "uncensored" permite discutir tecnicas ofensivas en entornos controlados de formacion, aunque requiere supervision.
- Prototipado rapido en local: ideal para desarrolladores que quieren probar flujos agenticos de seguridad en hardware de consumo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1 GB (Q2_K) hasta 4 GB (f16), segun la cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs integradas y Apple Silicon (etiqueta "mlx").
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer con al menos 2-4 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; el modelo base soporta transformers.
- Latencia y throughput estimados: no disponibles; por el tamano (1,7B) se espera alta velocidad en hardware consumer, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored | 1,7B | no disponible | apache-2.0 | Ciberseguridad, uncensored, agentico |
| Qwen3-1.7B (base) | 1,7B | no disponible | apache-2.0 | Proposito general |
| Modelos de seguridad especializados de mayor tamano | variable | variable | variable | Ciberseguridad |

No se dispone de datos de rendimiento comparativo ni de modelos directamente equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser "uncensored" y "abliterated", el modelo puede generar contenido danino o inseguro sin filtros; requiere supervision humana y salvaguardas externas en produccion.
- Riesgo elevado de alucinacion en datos tecnicos de seguridad (CVE, tecnicas ATT&CK, vectores de ataque), dado su tamano reducido y la ausencia de benchmarks.
- Cobertura idiomatica limitada a frances e ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar tareas con entradas largas.
- Aunque la licencia es Apache 2.0, el uso en contextos ofensivos puede contravenir normativas locales; evaluar implicaciones legales y eticas.
- No hay garantias de calidad ni evaluaciones publicadas; validar exhaustivamente antes de cualquier despliegue real.
- El ajuste LoRA y la abliteration pueden degradar capacidades generales del modelo base.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored
- Dataset: https://huggingface.co/datasets/sallani/mrcompliance-cyberagent-dataset
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
