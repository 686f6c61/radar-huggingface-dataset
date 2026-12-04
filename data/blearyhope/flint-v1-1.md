# blearyhope/flint-v1.1

## Resumen

Flint 1.1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Recursive, disenado especificamente para agentes de programacion. Cuenta con 39.800 millones de parametros totales y aproximadamente 2.500 millones activos por token, lo que lo situa en la categoria "40B-A2.5B". Su proposito es investigar bases de codigo, corregir errores, implementar funcionalidades y escribir pruebas, con soporte nativo de razonamiento y uso de herramientas en multiples turnos.

Esta version actualiza el modelo Flint original mejorando el rendimiento en tareas de codificacion agentica, el uso de herramientas y la generalizacion entre distintos arneses (harnesses) de agentes. Segun la model card, alcanza un 91,5% en SWE-bench Pro v2 y un 76,6% en SWE-bench Verified, ademas de reducir de forma notable los errores de llamada a herramientas y mantener la precision bajo cuantizacion de 4 bits.

El modelo se distribuye como checkpoint BF16 en safetensors junto con la configuracion, el tokenizador, la plantilla de chat y un kit de servicio para SGLang. La arquitectura es un transformer decoder-only con 49 capas (2 densas y 47 MoE), atencion de ventana deslizante combinada con atencion completa, y una configuracion de contexto documentada de 262.144 tokens. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) |
| Parametros totales | 39.800 millones (39,8B) |
| Parametros activos | Aproximadamente 2.500 millones por token (cuerpo activo ~2,2B, incluyendo la cabeza de salida) |
| Longitud de contexto | 262.144 tokens (prompt y salida comparten ventana) |
| Tipos de cuantizacion | BF16 (checkpoint principal); variantes cuantizadas de 4 bits NVFP4 preparadas por separado para NVIDIA y Apple Silicon |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); variantes cuantizadas en preparacion |
| Capas | 49 (2 densas seguidas de 47 MoE) |
| Atencion | 35 capas de ventana deslizante y 14 de atencion completa |
| Ventana deslizante | 513 tokens (token actual mas 512 precedentes) |
| Cabezas de atencion | 32 cabezas de consulta y 4 de clave/valor; dimension de cabeza 128 |
| Normalizacion de atencion | QK RMSNorm por cabeza y sumideros de atencion aprendidos por cabeza |
| Codificacion posicional | RoPE en capas de ventana deslizante; sin codificacion posicional en capas de atencion completa |
| Expertos por capa MoE | 256 expertos enrutados, 6 seleccionados por token, mas un experto compartido siempre activo |
| Vocabulario | 150.144 tokens |
| Entrada / salida | Texto / texto |
| Fecha de corte de conocimiento | Junio de 2026 |
| Tamano del repositorio | 79,6 GB |

## Arquitectura y entrenamiento

Flint 1.1 es un transformer decoder-only con mezcla de expertos. De sus 49 capas, las dos primeras son densas y las 47 restantes son capas MoE con 256 expertos enrutados cada una, de los cuales se seleccionan 6 por token, ademas de un experto compartido siempre activo. La atencion combina 35 capas de ventana deslizante de 513 tokens con 14 capas de atencion completa; las capas de ventana usan RoPE, mientras que las de atencion completa carecen de codificacion posicional. Emplea 32 cabezas de consulta y 4 de clave/valor (dimension 128), con QK RMSNorm por cabeza y sumideros de atencion aprendidos.

El modelo parte del mismo modelo base preentrenado que Flint y se ha ajustado para tareas de codificacion agentica y uso de herramientas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. La model card menciona mejoras en la generalizacion entre arneses de agentes y robustez frente a cuantizacion, pero no describe el proceso de alineamiento. El repositorio incluye un kit de servicio SGLang, y la model card indica que el codigo de modelado para Transformers aun no esta incluido.

## Capacidades

- Generacion de texto y razonamiento: produce cadenas de razonamiento y conserva el contenido de razonamiento en el historial de conversacion.
- Codificacion agentica: investigacion de bases de codigo, correccion de errores, implementacion de funcionalidades y escritura de pruebas.
- Uso de herramientas en multiples turnos: soporta llamadas a herramientas compatibles con la API de OpenAI.
- Razonamiento multi-paso para tareas de agente.
- Generalizacion entre arneses: la model card reporta altas tasas de resolucion en Pi, Mini-SWE-Agent, Claude Code, Cline y Codex.
- Robustez frente a cuantizacion de 4 bits: mantiene la precision con errores de llamada a herramientas proximos a cero.
- Capacidades multilingues: no disponibles (los idiomas soportados no se especifican).
- Vision y audio: no disponibles (entrada y salida solo de texto).

## Casos de uso

- Correccion automatica de errores en repositorios: el modelo puede explorar una base de codigo, localizar el fallo y proponer un parche, apoyandose en su contexto de 262.144 tokens para manejar repositorios grandes y multiples archivos.
- Implementacion de funcionalidades en pipelines de desarrollo: integrado mediante tool calling en flujos de CI/CD para generar codigo, ejecutar pruebas y validar resultados de forma iterativa.
- Agente de pruebas automatizadas: puede escribir y ejecutar pruebas unitarias, interpretar los fallos y refinar el codigo hasta que pasen, gracias a su razonamiento multi-paso.
- Asistente de codigo en IDE o terminal: desplegado con SGLang y una API compatible con OpenAI, sirve como backend para herramientas tipo Claude Code o Cline con tasas de resolucion reportadas del 91,0% al 93,5%.
- Migracion y refactorizacion de codigo: su ventana de contexto larga permite analizar modulos extensos y aplicar cambios coherentes en varios archivos.
- Despliegue en hardware de una sola GPU: con el kit SGLang puede servirse en una B300 o H200 por replica, lo que facilita su uso en entornos de produccion con requisitos controlados.
- Evaluacion de agentes en investigacion: util como modelo de referencia para estudiar generalizacion entre arneses y robustez frente a cuantizacion.

## Benchmarks y rendimiento

Resultados reportados en la model card (temperatura 1.0, top-p 0.95, top-k 20; pass@1 medio sobre 5 intentos salvo donde se indica):

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 | 64,5% |
| SWE-bench Pro v2 | 91,5% |
| SWE-bench Verified | 76,6% |
| MCP-Atlas (filtrado) | 66,8% (pass@0.75 sobre subconjunto filtrado de 407/500) |
| WideSearch | 66,6% (Item F1) |
| IFEval | 96,2% |

Generalizacion de uso de herramientas: en seis arneses de agentes de codificacion (200 tareas cada uno, un intento), Flint 1.1 mantiene tasas de resolucion del 91,0% al 93,5% con errores de llamada a herramientas no ejecutables de 0,4% o menos.

Robustez de cuantizacion: promediado sobre los seis arneses, la cuantizacion NVFP4 de 4 bits reduce la tasa de resolucion en 1,2 puntos (92,0% a 90,8%), frente a 3,4 puntos en Flint (81,6% a 78,2%), con errores de llamada a herramientas proximos a cero (0,1% en BF16, 0,0% en 4 bits). No se proporcionan datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa aproximadamente 80 GB (tamano del repositorio de 79,6 GB), por lo que la inferencia en BF16 requiere al menos una GPU con esa capacidad.
- GPU recomendadas: una B300 o una H200 por replica, segun la model card. Se ofrecen scripts de servicio especificos (serve_b300.sh y serve_h200.sh).
- GPU de consumo: no disponible; el modelo no cabe en GPU de consumo en BF16 y la model card no confirma despliegue en dichas tarjetas.
- Opciones de despliegue: SGLang mediante el kit incluido en el repositorio, con API compatible con OpenAI. La model card indica que el codigo de modelado para Transformers aun no esta incluido. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- Cuantizacion: variantes de 4 bits NVFP4 preparadas por separado para NVIDIA y Apple Silicon, con perdida de precision reportada de 1,2 puntos en la tasa de resolucion.

## Comparativa con modelos similares

La informacion proporcionada solo permite comparar con el modelo predecesor, Flint. No se dispone de datos de otros modelos de la misma categoria en la informacion disponible.

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia |
|---|---|---|---|---|
| Flint 1.1 | 39,8B totales / ~2,5B activos | 262.144 | 76,6% | Apache 2.0 |
| Flint | No disponible | No disponible | No disponible | No disponible (predecesor) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos especificos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de codigo, puede producir APIs o soluciones inexistentes.
- Limitaciones de contexto e idioma: la ventana de 262.144 tokens incluye prompt y salida, por lo que el espacio efectivo para la respuesta se reduce con prompts largos. Los idiomas soportados no estan especificados.
- Licencia: Apache 2.0, lo que permite uso comercial, pero conviene verificar las condiciones de los componentes y del kit de servicio incluidos.
- Dependencia de infraestructura: el despliegue recomendado requiere SGLang y GPU de gama alta (B300 o H200); el codigo de modelado para Transformers no esta incluido, lo que limita la integracion directa con la libreria transformers.
- Robustez de cuantizacion: aunque se reporta una perdida pequena con 4 bits NVFP4, esta se simulo en BF16 y las variantes cuantizadas se distribuyen por separado.
- Configuracion de generacion: requiere temperatura 1.0, top-p 0.95 y top-k 20, y un presupuesto de salida de al menos 32.768 tokens para problemas dificiles, lo que incrementa el coste de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/blearyhope/flint-v1.1
- Organizacion en Hugging Face: https://huggingface.co/RecursiveSI
- Motor local (GitHub): https://github.com/recursive-oss/rec
- Documentacion: https://docs.recursive.com/getting-started
