# gilbert2324/MiniCPM5-15B-A2.5B

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso perteneciente a la serie MiniCPM5, desarrollado por OpenBMB (ModelBest) y distribuido en Hugging Face a traves del repositorio gilbert2324/MiniCPM5-15B-A2.5B. Con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, el modelo esta disenado especificamente para su despliegue en dispositivos de borde (telefonos y PCs), manteniendo capacidades de agente y codificacion de nivel general.

El modelo aborda el problema de ejecutar agentes de IA de forma local y privada en hardware con recursos limitados. Segun la model card, alcanza 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de uso de memoria, gracias a la formacion nativa de prefetch-routing que mejora la precision de prediccion de expertos en torno a un 11% respecto a LES 1.0. Es compatible con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.

La relevancia actual del modelo radica en su densidad de capacidad: la model card afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y que obtiene una puntuacion de 11 en el indice AA-Index, liderando entre modelos de menos de 20.000 millones de parametros. Ademas, declara un nivel de razonamiento matematico de medalla de oro, con 123 sobre 126 en la final del CMO 2026 y 32 puntos en autoevaluacion del IMO 2026 (por encima del corte de oro de 29).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE) disperso, tipo minicpm5_moe |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2.500 millones (segun denominacion A2.5B) |
| Longitud de contexto | no disponible (etiquetado como long-context, sin cifra concreta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de Mezcla de Expertos (MoE) dispersa, identificada en el repositorio con el tipo `minicpm5_moe`. El modelo activa aproximadamente 2.500 millones de parametros por token sobre un total de 15.000 millones, lo que reduce el coste computacional por token y lo hace apto para inferencia en dispositivo. Incorpora una innovacion denominada prefetch-routing nativo en el entrenamiento, construida sobre LES 1.0, que mejora la precision de prediccion de expertos en torno a un 11% de media, lo que resulta critico para la velocidad de decodificacion en hardware de borde.

En cuanto a los datos de entrenamiento, la model card lista los conjuntos de OpenBMB utilizados: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de conjuntos SFT y RL sugiere fases de ajuste supervisado y aprendizaje por refuerzo, aunque no se especifica el numero exacto de tokens ni la composicion detallada del dataset. No se dispone de informacion sobre decodificacion especulativa ni sobre mecanismos de atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en el CMO 2026 (123/126) y 32 puntos en autoevaluacion del IMO 2026.
- Capacidades de codificacion y de agente de trabajo general, segun la model card.
- Soporte de tool calling / function calling (etiqueta explicita en el repositorio).
- Compatibilidad con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Razonamiento multi-paso orientado a agentes en dispositivo.
- Contexto largo (etiqueta long-context), aunque sin cifra publicada.
- Inferencia local en telefonos y PCs con datos privados que permanecen en el dispositivo.
- No se mencionan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Agentes de codificacion en local: el modelo puede integrarse en arneses como Claude Code o Codex para asistir en tareas de programacion sin enviar codigo propietario a la nube, gracias a sus capacidades de codificacion y tool calling.
- Asistentes personales en telefono: con 30 tokens/s y unos 3 GB de memoria en un iPhone 18 Pro Max, puede gestionar conversaciones multi-turno y tareas de agente manteniendo los datos privados en el dispositivo.
- Automatizacion de tareas de oficina (work-agent): su compatibilidad con WorkBuddy y DeepSeek Harness permite orquestar flujos de trabajo con llamadas a herramientas en entornos de escritorio.
- Tutoria y resolucion de problemas matematicos: el nivel declarado de medalla de oro en olimpiadas lo hace adecuado para asistencia educativa en matematicas de competicion y explicaciones paso a paso.
- Procesamiento de documentos largos: la etiqueta long-context permite resumir y consultar documentos extensos en ingles y chino en entornos con recursos limitados.
- Despliegue en dispositivos de borde sin conectividad: al ejecutarse localmente en telefonos y PCs, sirve para escenarios de campo, sanidad o industria donde no hay red o la privacidad es critica.
- Integracion en pipelines de CI/CD: mediante tool calling puede automatizar revisiones de codigo y tareas de agente en infraestructura propia.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| AA-Index | 11 | Primero entre modelos de menos de 20.000 millones de parametros |
| CMO 2026 (final oficial) | 123 / 126 | Certificacion de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Por encima del corte de oro de 29 |
| Comparativa global | Supera a Qwen3.6-35B-A3B | Con menos de la mitad de parametros totales |
| Velocidad de decodificacion (iPhone 18 Pro Max, sin limite de memoria) | 52 tokens/s | Model card |
| Velocidad de decodificacion (iPhone 18 Pro Max, ~3 GB de memoria) | 30 tokens/s | Model card |
| Mejora de precision de prefetch-routing | ~11% de media | Frente a LES 1.0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 15.000 millones de parametros totales, en precision de 16 bits los pesos ocuparian en torno a 30 GB, mientras que una cuantizacion a 4 bits los reduciria aproximadamente a 8-9 GB (estimacion orientativa, no confirmada por el autor).
- El autor reporta un uso de memoria de unos 3 GB en un iPhone 18 Pro Max con limitacion de memoria, lo que sugiere un esquema de cuantizacion agresiva o descarga de expertos.
- GPU recomendadas: no especificadas; por tamano, cabria esperar ejecucion en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) en cuantizaciones bajas, aunque no hay confirmacion oficial.
- Cabe en GPU de consumo: probable en cuantizacion de 4 bits segun la estimacion de tamano, sin dato oficial.
- Opciones de despliegue: transformers (libreria declarada); no se confirman vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 52 tokens/s y 30 tokens/s en iPhone 18 Pro Max segun la model card; sin datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15.000 M | ~2.500 M | no disponible | Apache 2.0 | Lider en AA-Index entre modelos de menos de 20.000 M |
| Qwen3.6-35B-A3B | 35.000 M (aprox.) | ~3.000 M (aprox.) | no disponible | no disponible | Superado por MiniCPM5 segun la model card |
| Qwen3.5-35B-A3B | 35.000 M (aprox.) | ~3.000 M (aprox.) | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Gemma-4-26B-A4B-it | 26.000 M (aprox.) | ~4.000 M (aprox.) | no disponible | no disponible | Incluido en el radar comparativo del autor |
| LFM2.5-24B-A2B | 24.000 M (aprox.) | ~2.000 M (aprox.) | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Nemotron-Lightning-30B-A3B | 30.000 M (aprox.) | ~3.000 M (aprox.) | no disponible | no disponible | Incluido en el radar comparativo del autor |

Los datos de parametros de los modelos comparados son aproximados a partir de su denominacion y no estan confirmados en la informacion proporcionada. No se dispone de resultados numericos detallados de benchmarks por modelo mas alla de la afirmacion de superioridad global frente a Qwen3.6-35B-A3B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con corpus web (Ultra-FineWeb) es previsible que herede sesgos de esos datos.
- Riesgo de alucinacion: no cuantificado por el autor; como modelo generativo de 15.000 millones de parametros, es susceptible de fabricar informacion, especialmente en dominios fuera de matematicas y codigo.
- Cobertura linguistica limitada a ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no publicada: la etiqueta long-context no viene acompanada de una cifra verificable, lo que dificulta planificar su uso en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos de los datasets de entrenamiento de OpenBMB por posibles condiciones adicionales.
- El repositorio pertenece a un usuario (gilbert2324) y no al espacio oficial de OpenBMB; conviene verificar la procedencia e integridad de los pesos antes de usarlos en produccion.
- No se confirman soportes de cuantizacion ni de motores de inferencia alternativos (vLLM, llama.cpp, Ollama, TGI), lo que limita las opciones de despliegue documentadas.
- Los resultados de IMO 2026 son de autoevaluacion, no de una competicion oficial, y deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/gilbert2324/MiniCPM5-15B-A2.5B
- Model card en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/README-cn.md
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Informe tecnico MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Segundo paper referenciado (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
