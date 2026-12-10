# ArchiveStudio/MiniCPM5-15B-A2.5B

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso perteneciente a la serie MiniCPM5, desarrollado por el equipo OpenBMB (publicado en el repositorio de Hugging Face bajo el usuario ArchiveStudio). Con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, esta disenado especificamente para agentes que se ejecutan en dispositivo (on-device), es decir, en telefonos moviles y ordenadores personales, sin depender de la nube.

El modelo aborda el problema de desplegar capacidades de agente y de codigo en hardware con recursos limitados manteniendo la privacidad de los datos del usuario. Segun la model card, alcanza una velocidad de decodificacion de 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria, y de 30 tokens/s con un consumo de unos 3 GB de memoria. Emplea tecnicas de prefetch de expertos (LES 1.0 con entrenamiento nativo de prefetch-routing) para optimizar la inferencia en el borde.

La relevancia actual del modelo radica en su densidad de capacidad: el autor afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y que obtiene una puntuacion de 11 en el indice AA-Index, liderando entre los modelos de menos de 20B. Ademas, declara un nivel de razonamiento matematico de medalla de oro en olimpiadas (CMO 2026 e IMO 2026). Soporta contexto largo, tool calling y conversacion multilingue en ingles y chino, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, transformer; familia MiniCPM5 |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | Aproximadamente 2.500 millones (2.5B) |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | no disponible (repo en safetensors; se desconoce si hay GGUF oficial) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B es un transformer con capas MoE dispersas: de los 15B parametros totales solo se activan unos 2.5B por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de representacion propia de un modelo de mayor tamano. La model card menciona que se apoya en la tecnologia LES 1.0 e incorpora entrenamiento nativo de prefetch-routing, que mejora la precision de prediccion del prefetch de expertos en torno a un 11% de media, un mecanismo clave para la velocidad de decodificacion en dispositivos con memoria limitada.

El entrenamiento utiliza un conjunto de datos compuesto por los corpus de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, ademas de los conjuntos de instrucciones y agentes UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609, lo que sugiere fases de preentrenamiento, ajuste supervisado (SFT) y aprendizaje por refuerzo (RL). No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset. La model card referencia dos articulos tecnicos (arXiv:2506.07900 y arXiv:2602.09003) que probablemente contienen los detalles de arquitectura y entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en la CMO 2026 (123/126) y puntuacion de 32 en autoevaluacion de la IMO 2026, por encima del corte de oro de 29.
- Capacidades de agente de codigo y de trabajo general: compatible con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling (etiquetado explicitamente en el modelo).
- Razonamiento multi-paso y ejecucion de agentes.
- Contexto largo (etiquetado como long-context; longitud exacta no disponible).
- Inferencia en dispositivo (on-device) en telefonos y PCs, con modos de bajo consumo de memoria (~3 GB).
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Agente de codigo en local: el modelo puede integrarse en arneses como Codex o Claude Code para asistir en tareas de programacion directamente en el portatil del desarrollador, sin enviar el codigo a la nube, gracias a su soporte de tool calling y su naturaleza on-device.
- Asistente personal en movil: con 30 tokens/s y unos 3 GB de memoria en un iPhone 18 Pro Max, puede gestionar conversaciones y tareas de agente en el propio telefono, manteniendo los datos privados en el dispositivo.
- Automatizacion de tareas de oficina: su compatibilidad con WorkBuddy y su capacidad de agente de trabajo general permiten automatizar flujos multi-paso (redaccion, busqueda, gestion de archivos) en un PC de sobremesa.
- Tutoria y resolucion de problemas matematicos: su rendimiento de nivel olimpiada (CMO/IMO) lo hace adecuado para explicar y resolver problemas de matematicas de competicion o de nivel universitario en una aplicacion educativa local.
- Atencion al cliente en ingles y chino: puede gestionar conversaciones multi-turno con contexto largo en ambos idiomas, desplegado en el borde para reducir costes de servidor y latencia.
- Procesamiento de documentos largos: gracias a su ventana de contexto largo (long-context), puede resumir y extraer informacion de documentos extensos en ingles o chino en un entorno local.
- Prototipado de agentes en hardware consumer: al ser un MoE de 2.5B activos con licencia Apache 2.0, sirve para experimentar con pipelines de agentes en GPUs de consumo sin incurrir en costes de API.

## Benchmarks y rendimiento

La model card proporciona los siguientes datos declarados por el autor. No se incluyen cifras de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primero entre modelos de menos de 20B (segun el autor) |
| CMO 2026 (final) | 123/126 | Certificacion oficial de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Por encima del corte de oro de 29 |
| Comparacion global | Supera a Qwen3.6-35B-A3B | Con menos de la mitad de parametros totales (segun el autor) |
| Velocidad de decodificacion (iPhone 18 Pro Max, sin restriccion de memoria) | 52 tokens/s | Dato del autor |
| Velocidad de decodificacion (iPhone 18 Pro Max, ~3 GB de memoria) | 30 tokens/s | Dato del autor |
| Mejora de precision de prefetch de expertos | ~11% de media | Respecto a LES 1.0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 15B parametros en safetensors ocupa unos 30 GB en precision de 16 bits; con cuantizacion a 8 bits rondaria los 15 GB y a 4 bits unos 7,5-8 GB, aunque estas cifras son estimaciones y no datos del autor.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cabria esperar buen rendimiento en A100, H100, RTX 4090 y GPUs con 16-24 GB de VRAM en cuantizaciones bajas.
- Cabe en GPU consumer: probablemente si en cuantizacion de 4 bits en GPUs de 8-12 GB (estimacion no confirmada); el modelo esta disenado para ejecutarse incluso en telefonos moviles con unos 3 GB de memoria.
- Opciones de despliegue: transformers (libreria oficial); se desconoce el soporte oficial de vLLM, llama.cpp, Ollama o TGI en la informacion disponible. El modelo esta etiquetado como compatible con endpoints.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restriccion de memoria y 30 tokens/s con ~3 GB de uso de memoria (datos del autor). No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | ~2.5B | no disponible (long-context) | Apache 2.0 | AA-Index 11; lider segun el autor entre <20B |
| Qwen3.6-35B-A3B | 35B | ~3B | no disponible | no disponible | Superado por MiniCPM5 en capacidad global segun el autor |
| Qwen3.5-35B-A3B | 35B | ~3B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Gemma-4-26B-A4B-it | 26B | ~4B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| LFM2.5-24B-A2B | 24B | ~2B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Nemotron-Lightning-30B-A3B | 30B | ~3B | no disponible | no disponible | Incluido en el radar comparativo del autor |

Los datos de los modelos comparables provienen unicamente de la model card del autor y no se han verificado de forma independiente; los valores de contexto, licencia y rendimiento de los competidores no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con corpus web (Ultra-FineWeb) es probable que herede sesgos de esos datos, pero no se detallan.
- Riesgo de alucinacion: no cuantificado en la model card; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente fuera de matematicas y codigo.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; no hay soporte oficial de castellano ni de otros idiomas. La longitud exacta de contexto no esta disponible.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo se presenta como on-device, por lo que el rendimiento en servidores GPU no esta documentado; los datos de velocidad corresponden a un dispositivo concreto (iPhone 18 Pro Max) y pueden no extrapolarse. Las cifras de benchmarks son autoevaluaciones del autor y no se han verificado de forma independiente. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicacion reciente y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArchiveStudio/MiniCPM5-15B-A2.5B
- Modelo original (OpenBMB): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- MiniCPM Tech Report (arXiv:2506.07900): https://arxiv.org/pdf/2506.07900
- Segundo articulo tecnico (arXiv:2602.09003): https://arxiv.org/abs/2602.09003
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
