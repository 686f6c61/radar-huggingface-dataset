# ElioramaZotti/MiniCPM5-15B-A2.5B

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso perteneciente a la serie MiniCPM5, desarrollado por OpenBMB (ModelBest). Con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, esta disenado especificamente para agentes que se ejecutan en dispositivo (on-device), es decir, en telefonos moviles y ordenadores personales, manteniendo los datos privados del usuario completamente en local. El modelo combina capacidades de agente general y de agente de programacion con una huella de memoria muy reducida.

La propuesta de valor principal es la densidad de capacidad: con menos de la mitad de parametros totales que Qwen3.6-35B-A3B, el modelo supera a este en capacidad global segun la model card. Ademas, incorpora entrenamiento nativo de prefetch-routing (mejora de aproximadamente un 11% en la precision de prediccion de expertos) que permite alcanzar 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria, y 30 tokens/s con unos 3 GB de uso de memoria.

El modelo es relevante ahora porque demuestra que un LLM de menos de 20B puede alcanzar nivel de medalla de oro en olimpiadas matematicas (certificacion oficial en CMO 2026 con 123/126 y 32 puntos en autoevaluacion de IMO 2026, por encima del corte de oro de 29) ejecutandose en hardware de consumo. Esta publicado con licencia Apache 2.0 y soporta contextos largos, tool calling y harnesses de agentes como Codex, Claude Code, DeepSeek Harness y WorkBuddy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, familia MiniCPM5 |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | Aproximadamente 2.500 millones (2.5B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se trata de un transformer con arquitectura de mezcla de expertos dispersa (MoE), en la que solo una fraccion de los 15B parametros totales se activa por token (aproximadamente 2.5B). Esta configuracion permite un rendimiento de inferencia propio de un modelo de 2.5B manteniendo la capacidad de representacion de un modelo de 15B. La innovacion tecnica destacada es la incorporacion de entrenamiento nativo de prefetch-routing sobre la base de LES 1.0, que mejora la precision de prediccion de expertos en aproximadamente un 11% de media, facilitando la precarga de expertos en memoria limitada.

El entrenamiento emplea los datasets de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets especificos de SFT y RL para agentes indica un post-entrenamiento orientado a tareas de agente y razonamiento multi-paso. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en CMO 2026 (123/126) y 32 puntos en autoevaluacion de IMO 2026.
- Capacidades de agente de programacion (coding-agent) y de agente de trabajo general.
- Soporte de tool calling / function calling.
- Compatibilidad con harnesses de agentes: Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Razonamiento multi-paso para tareas de agente.
- Inferencia on-device optimizada para telefonos y PCs.
- Soporte de contexto largo (segun tags del modelo).
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Agente de programacion local: el modelo puede integrarse en harnesses como Claude Code o Codex para asistir en tareas de escritura y refactorizacion de codigo directamente en el portatil del desarrollador, sin enviar codigo propietario a la nube.
- Asistente personal on-device en movil: con unos 3 GB de memoria y 30 tokens/s en un iPhone 18 Pro Max, puede gestionar conversaciones multi-turno y tareas de agente en el propio telefono, manteniendo la privacidad de los datos del usuario.
- Atencion al cliente automatizada en dispositivo: desplegado localmente en terminales de punto de venta o quioscos, gestiona conversaciones en ingles y chino sin conexion a servicios externos.
- Resolucion de problemas matematicos y educacion: su nivel de olimpiada matematica lo hace adecuado para tutoria de matematicas avanzadas y generacion de soluciones paso a paso.
- Automatizacion de flujos de trabajo con tool calling: puede orquestar llamadas a funciones y APIs en pipelines de agentes multi-paso para tareas de oficina (WorkBuddy) o gestion documental.
- Inferencia en entornos con recursos limitados: su bajo numero de parametros activos y su velocidad en hardware movil permiten desplegarlo en dispositivos edge donde modelos densos de 15B no cabrian.
- Prototipado de agentes con privacidad estricta: sectores como sanidad o legal pueden ejecutar el modelo en local para procesar documentos sensibles sin salida de datos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primero entre modelos de menos de 20B |
| CMO 2026 (final oficial) | 123 / 126 | Certificacion de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Por encima del corte de oro de 29 |
| Velocidad de decodificacion (iPhone 18 Pro Max, sin limite de memoria) | 52 tokens/s | — |
| Velocidad de decodificacion (iPhone 18 Pro Max, ~3 GB de memoria) | 30 tokens/s | — |

La model card indica que el modelo supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales. No se han publicado en la informacion disponible resultados detallados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo reporta unos 3 GB de uso de memoria en un iPhone 18 Pro Max en configuracion optimizada para dispositivo.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano (15B totales, 2.5B activos) es plausible su ejecucion en GPUs de consumo, aunque no se confirma.
- Cabe en GPU de consumo: probablemente si, dado el bajo numero de parametros activos, aunque no se aporta confirmacion oficial.
- Opciones de despliegue: transformers (libreria declarada); el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia. No se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52 tokens/s sin restriccion de memoria y 30 tokens/s con ~3 GB en iPhone 18 Pro Max.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | ~2.5B | No disponible | Apache 2.0 | Primero en AA-Index entre modelos <20B |
| Qwen3.6-35B-A3B | 35B | 3B | No disponible | No disponible | Superado por MiniCPM5 segun la model card |
| Qwen3.5-35B-A3B | 35B | 3B | No disponible | No disponible | Incluido en el radar comparativo de la model card |
| Gemma-4-26B-A4B-it | 26B | 4B | No disponible | No disponible | Incluido en el radar comparativo de la model card |
| LFM2.5-24B-A2B | 24B | 2B | No disponible | No disponible | Incluido en el radar comparativo de la model card |
| Nemotron-Lightning-30B-A3B | 30B | 3B | No disponible | No disponible | Incluido en el radar comparativo de la model card |

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; no hay soporte confirmado de castellano ni de otros idiomas.
- Longitud de contexto: no se especifica el valor exacto, aunque el tag long-context sugiere ventanas amplias; conviene verificarlo antes de usarlo en produccion.
- Riesgo de alucinacion: como todo LLM generativo, puede producir contenido incorrecto, especialmente en tareas de agente con tool calling.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento si se redistribuye el modelo.
- Despliegue on-device: el rendimiento reportado (52 y 30 tokens/s) corresponde a un dispositivo concreto (iPhone 18 Pro Max) y puede no reproducirse en otro hardware.
- Resultados de IMO 2026: el dato de 32 puntos proviene de una autoevaluacion, no de una evaluacion oficial independiente.
- Datos de benchmarks clasicos (MMLU, HumanEval, GSM8K) no publicados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ElioramaZotti/MiniCPM5-15B-A2.5B
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
