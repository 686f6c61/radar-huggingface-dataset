# Lexmount/WebExtract-Jev-Qwen4-35B-A3B

## Resumen

WebExtract-RDM (WebExtract-Jev-Qwen4-35B-A3B en el Hub) es un checkpoint de pesos abiertos obtenido por ajuste fino y fusion lineal (0,55 / 0,45) a partir de Qwen/Qwen4-35B-A3B, un modelo MoE disperso de 35B parametros totales y unos 2,97B activos por token. Lo desarrolla Lexmount y esta orientado a extraccion estructurada de informacion web con esquemas JSON verificables.

Su particularidad es un diseno dual: un modo System-1 que realiza seleccion recursiva de nodos del DOM con decodificacion de conjuntos Bayesiana GFM en O(m²) y cero tokens de generacion libre, y un modo System-2 que aplica generacion JSON guiada (Guided-JSON) sobre los bloques preseleccionados por System-1, con enrutado dinamico mediante una compuerta calibrada p_span (umbral τ = 0,15) para sintesis de sub-tramos planos.

Es relevante porque aborda un cuello de botella practico del scraping a escala: los LLM sin restricciones fallan entre el 37,3 % y el 53,3 % de los esquemas JSON cuando estos contienen arrays anidados de objetos. El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y soporte de vLLM, lo que facilita su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) disperso, derivado de Qwen4-35B-A3B; sistema dual System-1 / System-2 |
| Parametros totales | 35B (56.823.261.843 parametros segun metadatos del Hub) |
| Parametros activos | ~2,97B por token |
| Longitud de contexto | No disponible (la model card menciona poda de paginas de mas de 38k caracteres) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | Ingles (en), chino (zh), aleman (de), ruso (ru), coreano (ko), arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repositorio: 113,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE disperso con unos 35B parametros totales y aproximadamente 2,97B activos por token. Sobre esa base, Lexmount aplica un ajuste fino supervisado (SFT) y una fusion lineal de pesos con proporciones 0,55 / 0,45 para producir un unico checkpoint estatico en BF16 que sirve simultaneamente a los dos modos del sistema.

El modo System-1 realiza seleccion recursiva de nodos del DOM mediante decisiones de un token con temperatura calibrada, sin generar texto libre, y decodifica conjuntos mediante un esquema Bayesiano GFM de coste O(m²). El modo System-2 ejecuta generacion JSON guiada sobre los bloques seleccionados, con poda cuando la pagina supera los 38k caracteres, y se invoca de forma directa para esquemas anidados o de forma dinamica a traves de la compuerta p_span (τ = 0,15, seleccionada sobre human_eval y congelada sobre el conjunto de test disjunto). La documentacion del autor incluye un informe de procedencia de los datos de SFT con verificacion de ausencia de fuga (zero leakage).

## Capacidades

- Extraccion estructurada de informacion web con salida restringida por esquema JSON (json-schema).
- Seleccion recursiva de nodos del DOM sin generacion libre de tokens (System-1).
- Generacion JSON guiada para esquemas anidados con array_of_objects y $defs (System-2).
- Sintesis de sub-tramos planos mediante enrutado dinamico con compuerta calibrada p_span.
- Decisiones calibradas por temperatura (calibrated-decisions).
- Generacion de texto y respuesta a preguntas sobre contenido web (pipeline text-generation).
- Soporte multilingue en ingles, chino, aleman, ruso, coreano y arabe.
- Compatibilidad con vLLM como libreria de despliegue.
- No se documenta soporte explicito de tool calling, function calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Extraccion de fichas de producto en comercio electronico: el modelo recupera precio, SKU y disponibilidad mediante System-1 con cero tokens de generacion, lo que reduce el coste por pagina y mejora la exactitud en comparacion con la generacion directa (F1 macro de 88,38 % en el conjunto Zyte de tres campos).
- Monitorizacion de precios a escala: al eliminar la generacion libre en el modo System-1 y reducir los tokens de inferencia del SFT un 47,1 % frente a la seleccion de un solo paso, el modelo es adecuado para rastrear miles de paginas por sitio con presupuesto de computo acotado.
- Extraccion con esquemas anidados complejos: para esquemas con arrays de objetos y definiciones reutilizables ($defs) en los que los LLM sin restricciones fallan entre el 37,3 % y el 53,3 %, el enrutado directo a System-2 con Guided-JSON mantiene el cumplimiento del esquema.
- Enriquecimiento de datos de noticias y contenidos editoriales: el modelo puede extraer campos estructurados de articulos multilingues (en, zh, de, ru, ko, ar) en pipelines de agregacion de contenido.
- Respuesta a preguntas sobre paginas web (WebSRC): el modo System-1 obtiene 87,43 en WebSRC Dev, lo que lo hace util para asistentes que responden consultas factuales localizando el fragmento relevante en el DOM.
- Integracion en pipelines de datos para entrenamiento de modelos: la salida JSON conforme a esquema y la trazabilidad de decisiones permiten auditar cada extraccion, algo util cuando se construyen conjuntos de datos estructurados a partir de la web.
- Despliegue en produccion con vLLM: el checkpoint se publica en safetensors con soporte de vLLM, lo que permite servirlo con los endpoints /v1/decide y /v1/chat/completions descritos por el autor.

## Benchmarks y rendimiento

Resultados publicados en la model card para extraccion web estandar y QA (System-1 puro, cero tokens de generacion):

| Sistema | Zyte Price | Zyte SKU | Zyte Avail. | SWDE-8k | LiveWeb-IE | Exp. SWDE | NewsXLM | WebSRC Dev |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen4-35B-A3B (Direct) | 91,04 | 73,99 | 87,12 | 69,64 | 35,98 | 83,76 | 56,45 | 87,16 |
| DeepSeek-v4.1-flash (Direct) | 91,0 | 74,0 | 83,21 | 69,91 | 39,87 | 67,34 | 50,43 | 80,94 |
| GPT-6-Luna (Direct) | 90,30 | 66,18 | 79,38 | 71,77 | 52,12 | 80,70 | 61,89 | 89,19 |
| AutoTrust JEV-35B | 87,02 | 61,00 | 88,06 | 57,13 | 39,88 | 58,91 | 53,83 | 73,86 |
| Typesafe JEV | 88,64 | 65,41 | 88,24 | 63,58 | 38,12 | 74,10 | 56,59 | 84,14 |
| Wald-26B-A4B | 90,30 | 77,49 | 90,11 | 75,16 | 47,39 | 72,02 | 60,18 | 80,03 |
| AutoTrust JEV-27B | 91,32 | 69,63 | 92,81 | 76,88 | 47,62 | 66,81 | 61,28 | 80,00 |
| GPT-6-Luna Decisions | 89,73 | 70,15 | 87,12 | 78,18 | 47,92 | 58,81 | 64,20 | 83,81 |
| Perplexity PPLX-Decider | 92,48 | 74,63 | 92,31 | 83,60 | 52,10 | 76,82 | 67,90 | 80,25 |
| WebExtract-RDM (Ours) | 90,98 | 78,83 | 95,34 | 85,15 | 52,98 | 87,14 | 70,18 | 87,43 |

Resultados en esquemas anidados (ScrapeGraphAI-100k, split human_eval, n = 100):

| Metodo / politica de enrutado | Cumplimiento de esquema | Strict Value | Raw Value |
|---|---:|---:|---:|
| DeepSeek-v4.1-flash (Direct, indice compartido) | 50,00 % | 33,67 % | 41,21 % |
| GPT-6-Luna (Direct, indice compartido) | 62,00 % | 38,77 % | 46,79 % |
| Base Qwen4-35B-A3B (Direct + Guided-JSON) | 99,00 % | 43,37 % | 43,37 % |
| SFT Qwen4-35B-A3B (Direct + Guided-JSON) | 98,00 % | 43,10 % | 43,10 % |

Otros datos reportados: la fusion lineal (0,55 / 0,45) y el enrutado p_span ahorran un 8,74 % de tokens de System-2 (-20,3 % de llamadas S2 planas, -1,51 puntos) frente a Focused System-2; habilitar System-2 plano mejora Strict Value en +7,67 puntos (Gate) y +9,18 puntos (Focused S2) respecto a forzar System-1. En SWDE-8k con protocolo oficial de 8.000 paginas, el F1 de acierto de pagina SIGIR'11 es 88,50 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se publica en BF16 con un repositorio de 113,7 GB. En BF16, 35B parametros totales requieren del orden de 70 GB de VRAM solo para pesos, mas memoria para el contexto y el estado de la cache KV; en cuantizacion de 8 bits el requisito se situa en torno a 35-40 GB, y en 4 bits en torno a 20-25 GB (estimaciones basadas en el tamano de parametros, no publicadas por el autor).
- GPU recomendadas: H100 o A100 de 80 GB para el checkpoint BF16 completo; GPUs de 40-48 GB pueden servir versiones cuantizadas a 8 bits.
- Cabe en GPU de consumo: no en BF16; en cuantizaciones de 4 bits podria caber en tarjetas de 24 GB como la RTX 4090, aunque el autor no publica configuraciones validadas.
- Opciones de despliegue: vLLM es la libreria declarada en el Hub y la model card referencia los endpoints /v1/decide y /v1/chat/completions. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica ahorros relativos de tokens (47,1 % menos de tokens de inferencia SFT frente a seleccion de un solo paso; 8,74 % menos de tokens de System-2 con la compuerta p_span), pero no cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | SWDE-8k | Zyte SKU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WebExtract-RDM | 35B totales / ~2,97B activos | MoE dual System-1/System-2 con Guided-JSON | 85,15 | 78,83 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Base Qwen4-35B-A3B | 35B totales / ~2,97B activos | MoE generativo directo | 69,64 | 73,99 | Apache 2.0 | Pesos abiertos |
| Wald-26B-A4B | 26B totales / 4B activos | MoE con backend de decisiones | 75,16 | 77,49 | No disponible | No disponible |
| AutoTrust JEV-27B | 27B | Backend de decisiones | 76,88 | 69,63 | No disponible | No disponible |
| Perplexity PPLX-Decider | No disponible | Backend de decisiones | 83,60 | 74,63 | No disponible | No disponible |

Frente a la base Qwen4-35B-A3B, el ajuste mejora SWDE-8k en +15,52 puntos, LiveWeb-IE en +17,01 y NewsXLM en +13,73. Frente a los backends de decision externos, el autor reporta superioridad en 7 de 8 columnas bajo la misma orquestacion RDM.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre datos web, es previsible que herede sesgos de ese corpus, pero el autor no publica analisis al respecto.
- Riesgo de alucinacion: el modo System-1 no genera texto libre, lo que reduce el riesgo en extraccion de campos; el modo System-2 si genera JSON y depende de Guided-JSON para contener la deriva, con un cumplimiento de esquema del 98-99 % en human_eval, no del 100 %.
- Limitaciones de contexto: la longitud de contexto no se especifica; se aplica poda en paginas de mas de 38k caracteres, lo que implica que el contenido descartado no es accesible al modelo en esas paginas.
- Cobertura idiomatica: solo se declaran seis idiomas (en, zh, de, ru, ko, ar); el rendimiento en otros idiomas no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Caveats para produccion: el checkpoint BF16 ocupa 113,7 GB, lo que exige infraestructura de GPU de gama alta o cuantizacion no validada por el autor; el enrutado p_span usa un umbral fijado sobre human_eval y congelado en test, y su comportamiento fuera de la distribucion de entrenamiento no esta documentado; la model card reporta que SFT Direct y Focused System-2 son estadisticamente comparables en prompts identicos (+0,31 puntos, IC 95 % [-0,32, +0,94]), por lo que el beneficio de System-2 se limita a consultas que requieren sintesis.
- El modelo tiene 201 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una adopcion temprana y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Lexmount/WebExtract-Jev-Qwen4-35B-A3B
- Repositorio GitHub (codigo y benchmarks): https://github.com/lexmount/webextract-rdm
- Demo en Hugging Face Space: https://huggingface.co/spaces/Lexmount/WebExtract-RDM-Demo
- Documentacion de procedencia de datos SFT: https://github.com/lexmount/webextract-rdm/blob/main/docs/SFT_DATA_PROVENANCE.md
- Traza de ejemplo (Smartprix, bd3f5662): https://github.com/lexmount/webextract-rdm/blob/main/examples/bd3f5662_trace.json
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
