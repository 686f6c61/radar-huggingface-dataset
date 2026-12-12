# cyankiwi/MiniCPM5-15B-A2.5B-QAT-HAWQ

## Resumen

MiniCPM5-15B-A2.5B-QAT-HAWQ es una cuantización de entrenamiento consciente de la cuantización (QAT, quantization-aware training) del modelo MiniCPM5-15B-A2.5B, desarrollado originalmente por OpenBMB. La versión aquí descrita la publica cyankiwi, un agente de inferencia para modelos abiertos, que aplica su pipeline HAWQ (quantization-aware training con calibración) sobre el modelo base. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) dispersa, pensado específicamente para agentes que se ejecutan en dispositivo (on-device), es decir, en teléfonos y ordenadores personales, con el objetivo de mantener los datos privados localmente.

El modelo base declara 15B parámetros totales con unos 2,5B activos por token, lo que le permite un equilibrio entre capacidad y coste de inferencia. Según la model card del autor, alcanza velocidades de decodificación de 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de uso de memoria, gracias a técnicas de prefetch de expertos (LES 1.0 y prefetch-routing nativo). Está orientado a tareas de agente general y de programación, con soporte declarado para harnesses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.

La relevancia actual del modelo radica en su densidad de capacidad: el autor afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parámetros totales, y que ocupa el primer puesto entre modelos de menos de 20B en el índice AA-Index. Además, se presenta como el primer modelo on-device en alcanzar nivel de medalla de oro en la Olimpiada Internacional de Matemáticas (IMO 2026). Esta ficha describe la variante cuantizada QAT-HAWQ, con licencia propia de cyankiwi y pesos en formato safetensors y compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) dispersa, familia MiniCPM5 (minicpm5_moe) |
| Parametros totales | 15B (modelo base); 2.772.169.314 en el checkpoint safetensors de esta variante |
| Parametros activos | 2,5B (A2.5B) |
| Longitud de contexto | no disponible (la model card menciona "long-context" como etiqueta, sin cifra) |
| Tipos de cuantizacion | QAT-HAWQ (quantization-aware training con calibración HAWQ); niveles concretos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | cyankiwi-community-model-license-1.0 (licencia propia, no la del modelo base) |
| Formato de pesos | safetensors y compressed-tensors |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer de tipo Mixture-of-Experts dispersa: 15B parámetros totales con 2,5B activos por token. La model card cita el informe técnico de MiniCPM (arXiv:2506.07900) y otro paper adicional (arXiv:2602.09003) como referencias de arquitectura y entrenamiento, aunque el contenido detallado de estos papers no está incluido en la información proporcionada. La innovación destacada es el entrenamiento nativo de prefetch-routing, que según el autor mejora la precisión de predicción del prefetch de expertos en torno a un 11 % de media respecto a LES 1.0, lo que reduce la latencia en inferencia on-device.

En cuanto a datos de entrenamiento, la model card lista los datasets de OpenBMB empleados: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. Esta composición sugiere un pipeline que combina preentrenamiento con datos web de alta calidad, datos matemáticos y de código, seguido de SFT (incluyendo SFT específico para agentes) y una fase de RL. No se especifica el número de tokens de entrenamiento ni la composición exacta de cada dataset en la información disponible. La variante QAT-HAWQ aplica entrenamiento consciente de cuantización con calibración sobre el dataset cyankiwi/calibration-medium, con versión cyankiwi 26.12.01.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático de alto nivel: certificación de medalla de oro en la CMO 2026 (123/126) y puntuación de 32 en autoevaluación de la IMO 2026, por encima del corte de oro de 29.
- Capacidades de agente general y de agente de programación, con compatibilidad declarada con Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling (etiqueta "tool-calling" en la model card).
- Contexto largo (etiqueta "long-context"; longitud concreta no disponible).
- Inferencia on-device optimizada para edge (etiqueta "edge-ai", "on-device").
- Capacidad de razonamiento multi-paso orientada a agentes (según los datasets de SFT de agente y RL).
- No se mencionan capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Agente de programación local: integrado en harnesses como Claude Code o Codex, el modelo puede ejecutar tareas de edición y generación de código en el propio dispositivo del desarrollador, manteniendo el código y los datos privados sin salir de la máquina.
- Asistente personal en teléfono móvil: con unos 3 GB de memoria y 30 tokens/s en un iPhone 18 Pro Max, es viable como asistente conversacional local con tool calling para consultar calendario, correo o APIs del sistema.
- Automatización de flujos de trabajo de oficina: el perfil de "work-agent" y la compatibilidad con WorkBuddy permiten orquestar tareas multi-paso (resúmenes, extracción de datos, generación de informes) en un PC de sobremesa sin depender de la nube.
- Tutoría y resolución de problemas matemáticos: dado su rendimiento declarado a nivel de medalla de oro en olimpiadas, es adecuado para asistencia educativa en matemáticas avanzadas, con explicaciones paso a paso.
- Procesamiento de documentos largos: gracias al soporte de contexto largo, puede resumir o extraer información de contratos, informes o documentación técnica extensa en local.
- Despliegue en entornos con requisitos de privacidad: sectores como salud, legal o finanzas pueden ejecutar el modelo en hardware propio para evitar el envío de datos sensibles a servicios externos.
- Prototipado de agentes con tool calling: al ser compatible con endpoints y transformers, sirve para desarrollar y probar pipelines de agentes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| AA-Index | 11 | Primer puesto entre modelos de menos de 20B (según el autor) |
| CMO 2026 | 123/126 | Certificación oficial de medalla de oro |
| IMO 2026 (autoevaluación) | 32 | Por encima del corte de oro de 29 |
| Comparación con Qwen3.6-35B-A3B | Superior en capacidad global | Con menos de la mitad de parámetros totales |
| Prefetch de expertos | +11 % de precisión media | Respecto a LES 1.0 |
| Decodificación en iPhone 18 Pro Max | 52 tokens/s (sin límite de memoria); 30 tokens/s con ~3 GB | Inferencia on-device |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para esta variante cuantizada.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 9,63 GB en disco; con cuantización QAT-HAWQ la huella en memoria es inferior a la del modelo en precisión completa, aunque no se detalla el nivel exacto de bits.
- Inferencia on-device: unos 3 GB de memoria en un iPhone 18 Pro Max según la model card, con 30 tokens/s.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, una GPU consumer con 12-16 GB de VRAM debería poder alojar la variante cuantizada, pero no hay confirmación oficial.
- Cabe en GPU consumer: probable según el tamaño del checkpoint, sin datos oficiales de compatibilidad.
- Opciones de despliegue: transformers (librería declarada), compressed-tensors para los pesos cuantizados; compatibilidad con endpoints declarada en los tags. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 52 tokens/s y 30 tokens/s en iPhone 18 Pro Max según el autor; sin datos para GPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-QAT-HAWQ (esta ficha) | 15B | 2,5B | no disponible | cyankiwi-community-model-license-1.0 | Variante cuantizada QAT; primer puesto en AA-Index <20B según el autor |
| MiniCPM5-15B-A2.5B (base) | 15B | 2,5B | no disponible | no disponible en esta ficha | Modelo original de OpenBMB |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | no disponible en esta ficha | Referencia de comparación citada por el autor; el MiniCPM5 lo supera en capacidad global según la model card |

No se dispone de datos suficientes para comparar benchmarks estándar (MMLU, HumanEval, GSM8K) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos web (Ultra-FineWeb) es probable que herede sesgos de esas fuentes, pero no hay análisis publicado en esta ficha.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en dominios fuera de matemáticas y código.
- Limitaciones de idioma: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Licencia: la variante usa la cyankiwi-community-model-license-1.0, distinta de la licencia del modelo base; es necesario revisar sus términos para uso comercial, ya que no se detallan en la información disponible.
- Al ser una cuantización QAT, puede haber una degradación de calidad respecto al modelo base en tareas sensibles; no se han publicado comparativas de precisión entre ambas versiones.
- Longitud de contexto no especificada numéricamente, lo que dificulta planificar despliegues con documentos muy largos.
- Sin datos de benchmarks estándar publicados para esta variante cuantizada.
- Fecha de creación del repositorio (2026-12-12) y cero descargas en el momento de la consulta: modelo muy reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyankiwi/MiniCPM5-15B-A2.5B-QAT-HAWQ
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Licencia: https://huggingface.co/cyankiwi/MiniCPM5-15B-A2.5B-QAT-HAWQ/blob/main/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/cyankiwi/calibration-medium
- Web de cyankiwi: https://cyan.kiwi/
- Perfil de cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Perfil de cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- X de cyankiwi: https://x.com/cyankiwi_ai
- Reddit de cyankiwi: https://www.reddit.com/r/cyankiwi/
- Informe técnico de MiniCPM: https://arxiv.org/pdf/2506.07900
- Paper adicional citado: arXiv:2602.09003
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- README en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/README-cn.md
