# HyperionGrayAI/cybermodels-privacy-opsec-hardening

## Resumen

HyperionGrayAI/cybermodels-privacy-opsec-hardening (v0.4) es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, desarrollado por Hyperion Gray. Su objetivo es especializar al modelo base en conocimiento de seguridad defensiva, privacidad y endurecimiento de sistemas (OPSEC), cubriendo cifrado de disco completo, privacidad DNS, llaves de seguridad hardware, MFA, seguridad de routers y arquitectura de la red Tor.

El adaptador se ha entrenado con una técnica denominada GPUless native averaged MeZO + pTPU VNNI, con adaptación dispersa de rango 8 sobre `lm_head`, y sin fuga de pasajes entre las particiones de entrenamiento y evaluación. El repositorio incluye, además del adaptador, un índice de referencia offline en SQLite FTS5 y los resultados exactos de evaluación.

Su relevancia radica en que demuestra un flujo de especialización de bajo coste (sin GPU) sobre un modelo base de código, con evaluación reproducible y trazabilidad de procedencia, orientado a un dominio sensible donde la precisión y la ausencia de alucinaciones son críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next |
| Parametros totales | no disponible (adaptador LoRA de rango 8; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 con adaptación dispersa sobre la cabeza `lm_head`, aplicado sobre el modelo base Qwen/Qwen3-Coder-Next. Según la model card, el entrenamiento se realizó con una técnica propietaria denominada GPUless native averaged MeZO + pTPU VNNI, que permite ajustar el adaptador sin GPU mediante optimización zeroth-order (MeZO) y aceleración VNNI sobre pTPU.

El dominio de entrenamiento es estrictamente seguridad defensiva e ingeniería de sistemas: OPSEC operativa, endurecimiento de endpoints, sistemas operativos y navegadores, cifrado de disco, privacidad DNS, llaves hardware, MFA, seguridad de routers y arquitectura de Tor. La evaluación se realizó sobre un conjunto held-out sin fuga de pasajes entre entrenamiento y test, y el repositorio incluye un índice FTS5 offline (`references.sqlite`) para recuperación aumentada.

## Capacidades

- Generación de texto especializada en seguridad defensiva y privacidad.
- Conocimiento técnico de endurecimiento de endpoints, sistemas operativos y navegadores.
- Cobertura de cifrado de disco completo, privacidad DNS, llaves de seguridad hardware, MFA, seguridad de routers y arquitectura Tor.
- Integración con recuperación aumentada (RAG) mediante el índice SQLite FTS5 incluido.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Asistente de documentación de OPSEC: el adaptador puede responder consultas sobre configuración segura de cifrado de disco, DNS privado y MFA, apoyándose en el índice FTS5 incluido para citar referencias verificables.
- Endurecimiento de endpoints en entornos corporativos: generar guías paso a paso para configurar llaves hardware, políticas de MFA y ajustes de navegador, dado su enfoque estrictamente defensivo.
- Auditoría de configuración de routers: el modelo puede explicar buenas prácticas y comprobaciones de seguridad de red doméstica o de pequeña oficina.
- Formación en privacidad y arquitectura Tor: servir como base para materiales formativos sobre cómo funciona Tor y qué prácticas de privacidad aplicar.
- Integración en pipelines de asistencia técnica: desplegado como adaptador PEFT sobre Qwen3-Coder-Next con un servidor de inferencia compatible con PEFT, para responder consultas de seguridad en herramientas internas.
- Evaluación reproducible de especialización: el repositorio incluye `eval/scores.json` y `release.json`, lo que permite reproducir y verificar el rendimiento del adaptador en tareas de seguridad defensiva.
- Sistemas de recuperación aumentada en dominios sensibles: combinando el adaptador con `references.sqlite` se obtiene un asistente que reduce alucinaciones al anclar respuestas a pasajes recuperados, como muestran los resultados con FTS5.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a una evaluación held-out sin fuga de pasajes:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Question only (`test-closed`) | 2442 | 40.79% | 40.87% | 3.409 | 3.396 |
| With FTS5 retrieval (`test-rag`) | 3040 | 88.95% | 90.16% | 0.607 | 0.565 |

La mejora del adaptador es marginal sin recuperación (40.87% frente a 40.79%) y algo mayor con FTS5 (90.16% frente a 88.95%), con reducción de NLL en ambos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Qwen/Qwen3-Coder-Next y de la cuantización elegida.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el entrenamiento se realizó sin GPU (GPUless), pero la inferencia requiere cargar el modelo base.
- Opciones de despliegue: PEFT sobre Qwen/Qwen3-Coder-Next; el adaptador puede cargarse con la librería PEFT en servidores compatibles (vLLM, TGI u otros), aunque no se detallan configuraciones probadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de comparación aportado es el modelo base Qwen/Qwen3-Coder-Next sin adaptador, cuyos resultados figuran en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente en inglés; el rendimiento en otros idiomas no está documentado.
- El alcance es estrictamente defensivo; la model card no garantiza comportamiento seguro frente a solicitudes ofensivas fuera de dominio.
- La mejora sobre el modelo base sin recuperación es muy pequeña (0.08 puntos porcentuales en Top-1), por lo que el valor añadido del adaptador depende en gran medida del uso conjunto con el índice FTS5.
- No se detallan sesgos conocidos ni tasas de alucinación específicas.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3-Coder-Next tiene sus propias condiciones que deben verificarse.
- El repositorio tiene un tamaño de 0.0 GB y solo 11 descargas, lo que sugiere un artefacto reciente y con poca validación comunitaria.
- No se especifican requisitos de hardware ni configuraciones de despliegue probadas para producción.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-privacy-opsec-hardening
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
