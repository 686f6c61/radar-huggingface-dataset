# mradermacher/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-GGUF

## Resumen

Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) orientado a programación y ciberseguridad, derivado de la familia Qwen4. El modelo original fue desarrollado por MubitLabs y posteriormente sometido a una poda estructural del 50 % mediante la técnica REAP (Router-weighted Expert Activation Pruning), que reduce el número de expertos del MoE conservando los más relevantes según su activación. Esta ficha describe la versión cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo cuenta con 39.401.452.672 parámetros totales (aproximadamente 39,4 mil millones) y una arquitectura MoE con 3 mil millones de parámetros activos por token (de ahí el sufijo A3B). Está especializado en tareas de generación de código y seguridad informática, y su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales. La versión GGUF incluye cuantizaciones desde Q2_K hasta Q8_0, además de un proyector multimodal (mmproj) que sugiere capacidades de visión heredadas del modelo base.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo MoE de casi 40 mil millones de parámetros en entornos locales, gracias a la combinación de la poda REAP (que reduce el tamaño efectivo) y las cuantizaciones GGUF (que reducen el peso en disco y VRAM). El repositorio acumula 1.849 descargas y fue actualizado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, derivada de Qwen4 |
| Parametros totales | 39.401.452.672 (≈39,4 mil millones) |
| Parametros activos | 3 mil millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts (MoE) dentro de un transformer, con 39,4 mil millones de parámetros totales de los cuales solo 3 mil millones se activan por token. Esta configuración permite un coste computacional por token comparable a un modelo denso de 3B, mientras que la capacidad total de parámetros se aprovecha mediante el enrutamiento dinámico de expertos. El modelo base fue sometido a una poda REAP del 50 %, que elimina la mitad de los expertos según su peso de activación en el router, reduciendo el tamaño total sin una pérdida proporcional de calidad.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La especialización en código y ciberseguridad (CodeSec) sugiere un ajuste fino sobre dominios técnicos, pero los detalles concretos no están disponibles en la información proporcionada. El modelo incluye un proyector multimodal (mmproj), lo que indica que el modelo base conserva capacidades de visión, aunque no se especifica cómo se integraron durante el entrenamiento.

## Capacidades

- Generación de texto y razonamiento general, con especial énfasis en dominios técnicos.
- Generación y análisis de código (coding), incluyendo tareas de programación y revisión.
- Conocimiento especializado en ciberseguridad (cybersecurity), probablemente orientado a análisis de vulnerabilidades y código seguro.
- Capacidades multimodales: la presencia de archivos mmproj indica soporte de entrada de imágenes (visión), heredado del modelo base.
- Soporte de conversación multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integración en APIs.
- No se especifica soporte explícito de tool calling o function calling en la información disponible.
- No se especifica soporte de agentes o razonamiento multi-paso en la información disponible.
- Idiomas: únicamente inglés según la model card.

## Casos de uso

- Asistente de programación en local: el modelo puede generar y completar código en inglés técnico, y al estar cuantizado en GGUF se ejecuta en estaciones de trabajo sin GPU de datacenter, lo que lo hace adecuado para entornos de desarrollo con requisitos de privacidad.
- Revisión de código orientada a seguridad: su especialización CodeSec permite analizar fragmentos de código en busca de patrones inseguros, inyecciones o malas prácticas, integrándose en pipelines de CI/CD mediante llamadas a una API local compatible con endpoints.
- Análisis de vulnerabilidades asistido: el modelo puede ayudar a interpretar informes de seguridad, CVE y parches, generando explicaciones técnicas en inglés para equipos de respuesta a incidentes.
- Generación de documentación técnica: dado su entrenamiento en código, puede producir docstrings, comentarios y documentación de APIs a partir de fragmentos de código fuente.
- Despliegue en entornos air-gapped: al ser un GGUF con licencia Apache 2.0, puede ejecutarse completamente offline en infraestructura propia, útil en organizaciones que no pueden enviar código a servicios en la nube.
- Prototipado de asistentes conversacionales técnicos: su naturaleza conversacional y su ventana de contexto (no especificada) permiten construir chatbots especializados en soporte de desarrollo y seguridad.
- Experimentación en investigación sobre poda MoE: la versión REAP al 50 % sirve como caso de estudio para evaluar el impacto de la poda de expertos en tareas de código, comparándola con el modelo sin podar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización):
  - Q2_K: ~19,5 GB en disco; requiere aproximadamente 20-22 GB de VRAM o RAM para cargar en memoria.
  - Q4_K_M: ~26,3 GB; requiere aproximadamente 27-29 GB de VRAM para inferencia completa en GPU.
  - Q8_0: ~42,3 GB; requiere aproximadamente 43-45 GB de VRAM.
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 4090 (24 GB) no es suficiente para cargar el modelo completo en VRAM; se necesitan GPU con 32 GB o más (A100 40 GB, A6000 48 GB, H100 80 GB) o bien configuraciones multi-GPU.
- Cabe en GPU de consumo: parcialmente. Con Q2_K (~19,5 GB) podría caber en una RTX 4090 de 24 GB, aunque con poco margen para el contexto. Las cuantizaciones Q4 y superiores requieren offloading a RAM o GPU profesionales.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI (no confirmado para esta variante podada).
- Latencia y throughput: no disponibles. Al ser un MoE con 3B activos, se espera un throughput por token superior al de un modelo denso de 39B, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct (esta ficha) | 39,4B | 3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base, sin podar) | no disponible | 3B | no disponible | no disponible | safetensors |
| Modelos densos de ~7B (p. ej. CodeLlama-7B) | 7B | 7B (denso) | 16K típico | licencia variable | GGUF, safetensors |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer una comparación cuantitativa con alternativas. La comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse principalmente en inglés y en dominios técnicos, puede presentar sesgos hacia ese idioma y ese tipo de contenido.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; en dominios de ciberseguridad, una alucinación puede producir recomendaciones de seguridad incorrectas, por lo que se requiere validación humana.
- Limitaciones de contexto e idioma: solo se declara soporte de inglés; no se especifica la longitud de contexto, lo que impide planificar su uso en tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base y los datos de entrenamiento podrían tener condiciones adicionales no reflejadas en esta ficha.
- La poda REAP del 50 % puede degradar el rendimiento en tareas fuera del dominio de código y seguridad; no hay benchmarks que cuantifiquen esa pérdida.
- El repositorio GGUF tiene un tamaño de 297,4 GB, lo que implica descargas parciales según la cuantización elegida; verificar la integridad de los archivos multi-parte.
- La fecha de creación (diciembre de 2026) y la escasez de metadatos (1 like, sin pipeline declarado) sugieren que el modelo es reciente y poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-GGUF
- Modelo base: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-i1-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
