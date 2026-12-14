# ITLL/Muse-Glimmer-30B

## Resumen

Muse Glimmer-30B es un modelo de lenguaje causal de 29.776.626.688 parámetros (aproximadamente 29,6B, incluyendo el codificador visual) desarrollado por Meta Superintelligence Lab, publicado en el Hub bajo el identificador ITLL/Muse-Glimmer-30B con licencia Apache 2.0. Se trata de un transformer causal denso con un codificador de percepción dedicado (ViT-G/14 de unos 1,8B de parámetros) que acepta entradas intercaladas de texto e imagen y produce texto. El modelo está destilado a partir de Muse Spark y diseñado específicamente para tareas agénticas autónomas ejecutadas en hardware de consumo, sin necesidad de infraestructura en la nube ni acceso a red.

Su relevancia actual radica en que combina razonamiento multi-paso, uso fiable de herramientas (tool calling), comprensión multimodal y recuperación ante fallos en un único modelo que cabe en tarjetas gráficas de 24 GB o 32 GB mediante cuantización a 4 bits. La ventana de contexto alcanza 131.072 tokens o más, con un patrón de atención local/global (ventana deslizante de 2048) y atención con compuertas. Incluye además un modelo "drafter" basado en DFlash para decodificación especulativa por bloques de 16 tokens, con aceleraciones medidas de hasta 3,1x en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | 29.776.626.688 (~29,6B, incluye codificador visual de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | K-Quant-Dynamic (objetivo 32 GB VRAM), K-Quant-17GB (objetivo 24 GB VRAM); pesos completos en precision completa para 64 GB VRAM |
| Idiomas soportados | Mas de 100 idiomas (segun la model card); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con dimension oculta de 6656, FFN de tipo SwiGLU con dimension intermedia de 19.968, 32 cabezas de consulta y 2 cabezas KV (GQA con ratio 16:1), dimension de cabeza de 128 y atencion con compuertas. El patron de atencion repite [Local, Local, Local, Global] con ventana deslizante de 2048; la codificacion posicional es RoPE con theta de 500.000 aplicada solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales). El codificador de percepcion es un ViT-G/14 de 50 capas, anchura 1536 y patch de 14, con hasta 4.096 tokens visuales por imagen.

El entrenamiento se realizo sobre contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curado por redes de proveedores externos y personal de Meta. La fecha de corte de conocimiento es el 4 de enero de 2026. La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Como innovaciones tecnicas destacables, el modelo incorpora un drafter DFlash de 5 capas que predice bloques de 16 tokens en una sola pasada forward, con atencion de ventana deslizante de 2048 en todas las capas, 32 cabezas de consulta y 8 KV, y capas de extraccion de caracteristicas en las capas {1, 13, 25, 37, 49} de 52; el modelo principal verifica las propuestas en paralelo.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre horizontes largos, con planes coherentes en flujos de trabajo extendidos.
- Comprension multimodal de entrada: texto e imagenes intercaladas (capturas de pantalla, graficos, documentos), con hasta 4.096 tokens visuales por imagen y salida exclusivamente de texto.
- Uso fiable de herramientas (tool calling / function calling) con esquemas precisos a lo largo de flujos extendidos.
- Recuperacion ante fallos: cuando una llamada a herramienta falla o devuelve un resultado inesperado, el modelo diagnostica el error y reintenta en lugar de detenerse.
- Compatibilidad con scaffolds de agentes como OpenClaw, Hermes Agent y otros patrones de orquestacion agentica.
- Esfuerzo de razonamiento controlable: permite seleccionar distintos niveles de razonamiento para equilibrar calidad y velocidad.
- Capacidades multilingues: entrenado con datos de mas de 100 idiomas.
- Decodificacion especulativa integrada mediante el drafter DFlash para acelerar la generacion sin perdida de calidad.

## Casos de uso

- Agentes autonomos de resolucion de tareas end-to-end: el modelo puede operar dentro de scaffolds de agentes (OpenClaw, Hermes Agent) para completar tareas completas como las evaluadas en DeepSearch QA, MCP-Atlas, tau3-Bench y SWE-Bench, escribiendo y depurando codigo y resolviendo peticiones multi-turno de principio a fin.
- Automatizacion de desarrollo de software: integrado en pipelines de CI/CD para escribir, depurar y corregir codigo, con capacidad de recuperacion cuando una ejecucion o herramienta falla.
- Agentes de escritorio que interpretan pantallas: gracias al codificador de percepcion y a los hasta 4.096 tokens visuales por imagen, el modelo puede leer capturas de pantalla y documentos para decidir acciones sobre interfaces.
- Analisis de documentos y graficos en local: procesamiento de informes con tablas y figuras sin salida a la nube, adecuado para entornos con requisitos de privacidad.
- Asistentes conversacionales en tiempo real en dispositivo: con 131.072+ tokens de contexto y velocidades de 233,4 tok/s en RTX 5090 (con especulacion), es apto para conversacion fluida e interaccion agentica en tiempo real.
- Orquestacion de herramientas empresariales: invocacion de funciones con esquemas precisos en flujos largos, con reintentos automaticos ante errores, util para integraciones con APIs internas.
- Despliegue en hardware de consumo: ejecucion local en equipos con 24 GB o 32 GB de VRAM (K-Quant-17GB o K-Quant-Dynamic) o en MacBook M4-Max/M5-Max, sin infraestructura cloud.

## Benchmarks y rendimiento

La model card menciona evaluacion en DeepSearch QA, MCP-Atlas, tau3-Bench y SWE-Bench, pero no publica las puntuaciones numericas en la informacion disponible.

Si se publican datos de degradacion por cuantizacion y velocidad de generacion:

| Metrica | Precision completa | K-Quant-Dynamic | K-Quant-17GB |
|---|---|---|---|
| Degradacion media (15 benchmarks) | - | 0,2% | 1,0% |
| Hardware objetivo | 64 GB VRAM | 32 GB VRAM | 24 GB VRAM |

| GPU | Sin especulacion (tok/s) | Con DFlash (tok/s) | Aceleracion |
|---|---|---|---|
| Nvidia RTX 5090 | 74,9 | 233,4 | 3,1x |
| Apple M4 Max | 23,7 | 37,8 | 1,5x |
| Apple M5 Max | 26,6 | 50,2 | 1,8x |

Mediciones con batch size 1 y decodificacion greedy.

## Requisitos de hardware

- VRAM estimada: menos de 20 GB para el modelo de lenguaje cuantizado a ~4 bits (K-Quant-17GB); K-Quant-Dynamic para 32 GB; precision completa para 64 GB.
- GPU recomendadas: Nvidia RTX 5090 (233,4 tok/s con DFlash), Apple M4 Max (37,8 tok/s) y M5 Max (50,2 tok/s); el envelope de 24 GB o 32 GB debe alojar simultaneamente pesos, cache KV, codificador de percepcion y drafter.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB y 32 GB con las cuantizaciones indicadas.
- Opciones de despliegue: libreria transformers (formato safetensors); la model card no detalla soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 74,9 tok/s sin especulacion y 233,4 tok/s con DFlash en RTX 5090; 23,7/37,8 tok/s en M4 Max; 26,6/50,2 tok/s en M5 Max (batch size 1, greedy).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card cita Muse Spark como modelo origen de la destilacion, pero sin especificaciones ni resultados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; el entrenamiento con datos de productos y servicios de Meta y de terceros puede introducir sesgos no caracterizados.
- Riesgo de alucinacion no cuantificado en la informacion disponible; en tareas agenticas con tool calling conviene validar las salidas de herramientas.
- La lista concreta de idiomas soportados no esta disponible, solo la cifra de mas de 100 idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y el autor no detalla restricciones adicionales.
- El rendimiento con cuantizacion K-Quant-17GB presenta una degradacion media del 1,0% en 15 benchmarks; K-Quant-Dynamic, del 0,2%.
- El modelo solo produce salida de texto; no genera imagenes.
- La fecha de corte de conocimiento es el 4 de enero de 2026; informacion posterior no esta cubierta.
- El identificador del repositorio (ITLL/Muse-Glimmer-30B) difiere del autor declarado en la model card (Meta Superintelligence Lab); conviene verificar la procedencia antes de uso en produccion.
- No se detallan el numero de tokens de entrenamiento ni el uso de RLHF/DPO, lo que limita la evaluacion de la reproducibilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Muse-Glimmer-30B
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper de DFlash: https://arxiv.org/abs/2602.06036
- Referencia adicional citada en tags: https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
