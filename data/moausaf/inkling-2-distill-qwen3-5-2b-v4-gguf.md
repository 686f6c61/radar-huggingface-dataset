# MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4-GGUF

## Resumen

Inkling-2-Distill-Qwen3.5-2B-v4-GGUF es un ajuste fino experimental de Qwen/Qwen3.5-2B orientado a tool calling, function calling y busqueda multi-salto, publicado por el autor MoAusaf en formato GGUF. El modelo se entrena en dos etapas (SFT con LoRA enmascarado y RL on-policy con GRPO) y se fusiona con WiSE-FT al 50/50 para conservar las capacidades de instrucciones del modelo base junto con las mejoras especializadas en uso de herramientas.

El modelo esta pensado para entornos edge y despliegues ligeros: el checkpoint Q4_K_M ocupa aproximadamente 1,26 GB y el repositorio completo 2,6 GB, lo que permite ejecutarlo en GPUs de consumo e incluso en hardware de borde. Su propuesta de valor es mejorar la fiabilidad en llamadas a funciones y la abstencion ante herramientas irrelevantes en un modelo de 2B, a costa de renunciar a parte del rendimiento generalista del base.

La relevancia actual radica en que demuestra que un modelo pequeno puede alcanzar tasas altas de abstencion en BFCL v3 Irrelevance (91,25% en modo No-Think) y mejorar la precision AST en BFCL Live Simple respecto al base en modo con etiquetas think (69,38% frente a 59,69%), manteniendo una huella de memoria muy reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B; la model card menciona proyecciones de compuerta Gated DeltaNet recurrentes en la variante 0.8B) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; el checkpoint de referencia es Q4_K_M (~1,26 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint complementario MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante un pipeline de dos etapas. Primero se aplica SFT con LoRA enmascarado por segmentos (r=32, 1,5 epocas, lr=6e-5) sobre un dataset unificado de herramientas nativas con etiquetas tools: 850 trayectorias SFT y 266 escenarios GRPO. Los datos incluyen trayectorias multi-salto de web_search y calc adaptadas de MuSiQue (CC-BY-4.0), function calling contrastivo 1:1 y abstencion ante irrelevancia adaptados de APIGen (CC-BY-4.0) y OASST2 (Apache-2.0), replay de formato verificado de Tulu-3 (ODC-BY), aritmetica de GSM8K train-split (MIT) y trayectorias de profesor de Inkling-2-Mini (Apache-2.0).

La segunda etapa es RL on-policy con GRPO (r=16, 32 actualizaciones activas no nulas de varianza sobre 7 verificadores RLVR deterministas, lr=1e-5). Finalmente, el modelo se fusiona con WiSE-FT a alpha=0,5 (0,5 * W_base + 0,5 * W_ft) para retener el seguimiento de instrucciones del base junto con las ganancias en herramientas; el repositorio incluye tanto el artefacto WiSE-FT 0,5 como el LoRA completo (1,0). La model card menciona etiquetas think en el modo de razonamiento, y las evaluaciones se realizaron en Q4_K_M con temperatura 0,0 usando un bucle tools nativo reimplementado en Python sobre llama-server.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling con formato nativo de etiquetas tools.
- Razonamiento multi-salto con busqueda web (web_search) y calculo (calc).
- Abstencion ante herramientas irrelevantes (BFCL v3 Irrelevance: 91,25% en modo No-Think).
- Razonamiento aritmetico asistido por herramienta calc (GSM8K: 67,5% exact match en modo No-Think).
- Seguimiento de instrucciones con formato estricto (IFEval: 58,78% prompt-level strict en No-Think).
- Modo de razonamiento con etiquetas think y modo No-Think.
- Capacidades multilingues limitadas al ingles.
- Integracion con endpoints compatibles (tag endpoints_compatible).

## Casos de uso

- Orquestacion de agentes en edge: el modelo puede ejecutar bucles de tool calling con web_search y calc en dispositivos con poca memoria (Q4_K_M ~1,26 GB), siendo adecuado para asistentes locales que necesitan consultar datos externos sin depender de la nube.
- Atencion al cliente automatizada con derivacion fiable: su alta tasa de abstencion en BFCL v3 Irrelevance (91,25%) permite que el modelo rechace llamadas a funciones cuando la herramienta no aplica, reduciendo invocaciones erroneas en flujos de soporte.
- Razonamiento multi-salto en busqueda documental: con un 20% de Sub-Span EM en Bamboogle, puede encadenar varias consultas web_search para responder preguntas que requieren combinar fuentes, util en asistentes de investigacion ligeros.
- Calculo asistido en pipelines financieros o educativos: el uso de la herramienta calc con verificadores deterministas permite resolver problemas aritmeticos (67,5% en GSM8K) en entornos donde no se quiere depender de un modelo grande.
- Generacion de codigo de llamadas a API: con 69,38% de AST accuracy en BFCL v3 Live Simple (modo think), es util para prototipar agentes que generan llamadas a funciones en entornos de desarrollo con recursos limitados.
- Despliegue en GPUs de consumo para prototipado: al caber en GGUF Q4_K_M en tarjetas de gama media, sirve para validar flujos de function calling antes de escalar a modelos mayores.
- Clasificacion y enrutado de intenciones con abstencion: su comportamiento conservador en irrelevancia lo hace apto para decidir cuando no invocar una herramienta en sistemas de enrutado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en Q4_K_M, temperatura 0,0, N=1.514 items por ejecucion. La columna 2B-v4 (think) usa el checkpoint WiSE-FT 0,5:

| Benchmark | 2B No-Think Base | 2B-v3 | 2B-v4 (think) | 2B-v4 (No-Think) |
|---|---:|---:|---:|---:|
| Bamboogle (N=125, SubEM) | 24,00% | 23,20% | 19,20% | 20,00% |
| Bamboogle (N=125, Token F1) | 8,22% | 16,44% | 12,61% | 9,77% |
| Google FRAMES (N=150, SubEM) | 13,33% | 8,00% | 14,00% | 10,00% |
| BFCL v3 Live Simple (N=258, AST) | 59,69% | 68,99% | 69,38% | 55,43% |
| BFCL v3 Irrelevance (N=240, abstencion) | 90,83% | 74,17% | 74,58% | 91,25% |
| Google IFEval (N=541, prompt strict) | 64,88% | 39,93% | 55,08% | 58,78% |
| OpenAI GSM8K (N=200, exact match) | 66,00% | 53,50% | 66,00% | 67,50% |
| Media no ponderada de 6 benchmarks (N=1.514) | 53,12% | 44,63% | 49,71% | 50,49% |

El autor reporta que 0.8B-v4 mejora al base en 3 de 6 benchmarks y empata en 1, pero en el caso de 2B-v4 la media global (49,71% en think y 50,49% en No-Think) queda por debajo del base (53,12%), con ganancias claras en BFCL Live Simple (+9,69 pts en think) y GSM8K (+1,5 pts en No-Think) y perdidas en Bamboogle e IFEval.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB para el checkpoint Q4_K_M (~1,26 GB de pesos) mas overhead de contexto y KV cache; el repositorio completo ocupa 2,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para Q4_K_M; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes con holgura. En el extremo profesional, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp / llama-server (el autor evalua con llama-server), Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponible. La model card omite los tiempos totales porque las ejecuciones base difieren ~4-4,6x en tiempo de pared con cache de busqueda no fijada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-2B-v4-GGUF | No disponible (base 2B) | No disponible | BFCL Live Simple 69,38% (think); BFCL Irrelevance 91,25% (No-Think); GSM8K 67,5% (No-Think) | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | BFCL Live Simple 59,69%; BFCL Irrelevance 90,83%; GSM8K 66,00% | No disponible en la informacion | Hugging Face |
| Inkling-2-Distill-Qwen3.5-0.8B-v4 | 0,8B (segun nombre) | No disponible | BFCL Live Simple 60,08% (think); GSM8K 47,50% (think); BFCL Irrelevance 63,33% (think) | Apache-2.0 | Hugging Face (mencionado en la model card) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse solo en ingles, el comportamiento en otros idiomas no esta caracterizado.
- Riesgo de alucinacion: moderado; en tareas de busqueda multi-salto el rendimiento es bajo (Bamboogle SubEM 19,20-20,00%, FRAMES 10,00-14,00%), por lo que no es fiable para respuestas factuales sin verificacion.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveat de produccion: los benchmarks son declarados por el autor y no estan verificados (verified: false); el rendimiento global del 2B-v4 queda por debajo del base en la media de 6 benchmarks (49,71-50,49% frente a 53,12%), con trade-offs en IFEval y Bamboogle.
- El modelo es experimental y de version v4; el autor advierte de artefactos de timing inconsistentes en algunas ejecuciones.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4-GGUF
- Pesos complementarios (safetensors): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
- Dataset de trayectorias y logs de evaluacion: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
