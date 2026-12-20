# BigBearKing/Qwen4-35B-A3B-NovelX

## Resumen

BigBearKing/Qwen4-35B-A3B-NovelX es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B orientado a escritura creativa y narrativa, distribuido en formato GGUF y cuantizado con la tecnica imatrix de UD (Unsloth Dynamic). El modelo deriva de la cadena OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3, que a su vez parte del base Qwen/Qwen4-35B-A3B, e incorpora modificaciones de "abliteracion" (uncensoring) y ajuste especifico para generacion de ficcion y prosa en chino e ingles.

La nomenclatura A3B indica una arquitectura Mixture-of-Experts (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, si bien los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, lo que sugiere una discrepancia entre el nombre comercial y el conteo real de parametros almacenados. El modelo esta pensado para generacion de texto conversacional y narrativa sin restricciones de contenido, con soporte para chino y ingles, y se publica bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face.

Su relevancia radica en que combina una arquitectura MoE eficiente en inferencia con cuantizaciones GGUF listas para ejecucion local, lo que permite desplegar un modelo de gran tamano en hardware de consumo o servidores modestos, aunque su naturaleza "uncensored" y su orientacion a contenido para adultos ("not-for-all-audiences") lo hacen inadecuado para entornos de produccion con requisitos de moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), derivada de Qwen4-35B-A3B; detalles de capas y atencion no disponibles |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B); no confirmado en metadatos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix y UD (Unsloth Dynamic); niveles concretos no disponibles |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria basalt); safetensors no disponible en este repo |
| Tamano del repositorio | 37,0 GB |
| Modelo base | OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3; Qwen/Qwen4-35B-A3B |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts (MoE) heredada de Qwen4-35B-A3B, en la que solo una fraccion de los parametros se activa por token (aproximadamente 3.000 millones segun la nomenclatura A3B), lo que reduce el coste computacional de inferencia frente a un modelo denso de tamano equivalente. Los metadatos del Hub indican 56.376.690.560 parametros totales, cifra que no coincide con la denominacion comercial de 35B y que podria reflejar pesos adicionales, embeddings o una version distinta de la arquitectura; no se dispone de informacion para resolver esta discrepancia.

El proceso de entrenamiento incluye al menos dos etapas de ajuste: primero una version "Uncensored-Heretic-v3" que aplica tecnicas de abliteracion para eliminar o reducir los mecanismos de rechazo del modelo base, y despues un ajuste adicional "NovelX" orientado a escritura creativa y narrativa. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o preferencia humana. La cuantizacion se realiza con imatrix y el esquema UD (Unsloth Dynamic), que asigna bits de forma no uniforme segun la importancia de cada capa.

## Capacidades

- Generacion de texto narrativo y escritura creativa en chino e ingles, con enfasis en ficcion y prosa extendida.
- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan resultados especificos.
- Soporte de contenido sin restricciones ("uncensored"), orientado a tematicas para adultos ("not-for-all-audiences").
- Capacidades multilingues limitadas a chino e ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Generacion de novelas y ficcion larga: el modelo esta ajustado especificamente para prosa narrativa en chino e ingles, por lo que puede emplearse en pipelines de escritura asistida por capitulos, manteniendo coherencia estilistica dentro de la ventana de contexto disponible (longitud no confirmada).
- Escritura creativa sin filtros de moderacion: para proyectos editoriales o de entretenimiento que requieren contenido adulto o tematicas sensibles, el ajuste "uncensored" evita los rechazos tipicos de modelos alineados.
- Generacion de dialogos para videojuegos o narrativa interactiva: su naturaleza conversacional y su soporte multi-turno permiten generar respuestas de personajes en chino e ingles dentro de un bucle de interaccion.
- Prototipado local de asistentes creativos: al estar en formato GGUF con cuantizacion imatrix/UD, puede ejecutarse en estaciones de trabajo con GPU de consumo mediante llama.cpp u Ollama, sin depender de infraestructura en la nube.
- Traduccion creativa chino-ingles: el soporte bilingue permite adaptar textos narrativos entre ambos idiomas, aunque sin garantias de calidad documentadas.
- Experimentacion en investigacion sobre alineacion y abliteracion: el modelo sirve como caso de estudio de como los ajustes "heretic" modifican el comportamiento de rechazo del base Qwen4-35B-A3B.
- Generacion de guiones y material de entretenimiento para adultos: su orientacion "not-for-all-audiences" lo hace adecuado para este nicho, con las advertencias legales y de moderacion correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 37,0 GB en GGUF, por lo que la cuantizacion mas grande requiere al menos 40 GB de VRAM o memoria unificada; cuantizaciones de 4 bits rondarian los 20-25 GB y las de 2-3 bits podrian bajar de 15 GB (estimaciones basadas en el tamano del repo, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para las cuantizaciones mayores; RTX 4090 (24 GB) para cuantizaciones de 4 bits o inferiores.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones de 4 bits o menores; en GPUs de 16 GB solo con cuantizaciones agresivas (2-3 bits) y posible descarga a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; la libreria declarada es basalt. No se documenta soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B parametros activos, el throughput por token deberia ser superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BigBearKing/Qwen4-35B-A3B-NovelX | 56,4B totales / ~3B activos (MoE) | No disponible | Apache 2.0 | GGUF | Fine-tune uncensored para narrativa, zh/en, acceso gated |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | No disponible | No disponible | No disponible | Modelo base original, con alineacion estandar |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B (MoE) | No disponible | No disponible | No disponible | Version intermedia uncensored de la que deriva NovelX |
| Alternativas de escritura creativa open source | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste "uncensored" sobre un modelo chino-ingles, es previsible que herede sesgos culturales y linguisticos del base, aunque no hay evaluacion publicada.
- Riesgo de alucinacion: no evaluado; los modelos de escritura creativa tienden a priorizar fluidez sobre veracidad, por lo que no es adecuado para tareas factuales sin verificacion.
- Limitaciones de contexto o idioma: solo chino e ingles; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso es gated y el contenido "not-for-all-audiences" puede incumplir politicas de plataformas, entornos laborales o legislaciones sobre contenido adulto.
- Caveat para produccion: la discrepancia entre el nombre (35B) y los parametros reales (56,4B) debe verificarse antes de dimensionar hardware; el modelo no esta alineado para seguridad y puede generar contenido inapropiado sin filtros.
- El modelo tiene muy baja adopcion (1 descarga, 1 like en el momento de la consulta), por lo que no hay validacion comunitaria de su calidad o estabilidad.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/BigBearKing/Qwen4-35B-A3B-NovelX
- Modelo base intermedio: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
