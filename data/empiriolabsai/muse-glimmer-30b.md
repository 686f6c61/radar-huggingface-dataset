# empiriolabsai/Muse-Glimmer-30B

## Resumen

Muse Glimmer-30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parámetros con un codificador de percepción dedicado, desarrollado por Meta Superintelligence Lab y publicado en agosto de 2026 bajo licencia Apache 2.0. El repositorio analizado (`empiriolabsai/Muse-Glimmer-30B`) es un mirror sin modificaciones del original `meta-models/Muse-Glimmer-30B`, con los mismos ficheros, tamanos y hashes SHA-256. El modelo esta disenado especificamente para tareas agenticas autonomas que se ejecutan en hardware de consumo, sin necesidad de infraestructura en la nube ni acceso a red.

La propuesta central es integrar en un unico modelo el razonamiento multi-paso, el uso fiable de herramientas, la comprension multimodal (texto e imagen intercalados) y la recuperacion ante fallos, con una ventana de contexto de 131.072+ tokens. Para ello combina un transformer causal denso con atencion por patron local/global y un encoder ViT-G/14 de aproximadamente 1,8B parametros. Incorpora ademas decodificacion especulativa mediante un drafter basado en DFlash que predice bloques de 16 tokens en una sola pasada.

Su relevancia actual radica en la optimizacion para despliegue local: segun la model card, la cuantizacion a 4 bits reduce el modelo a menos de 20 GB, permitiendo ejecutarlo dentro de un envelope de 24 GB o 32 GB de VRAM con una degradacion minima en tareas agenticas (0,2% con K-Quant-Dynamic y 1,0% con K-Quant-17GB sobre 15 benchmarks). El corte de conocimiento declarado es el 4 de enero de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | 29.776.626.688 (~29,6B, incluye encoder de vision) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | Full precision, K-Quant-Dynamic (32 GB VRAM), K-Quant-17GB (24 GB VRAM); pesos comprimidos a ~4 bits |
| Idiomas soportados | Entrenado con datos de mas de 100 idiomas (lista explicita no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido; ventana deslizante de 2048 |
| Gated attention | Si |
| Cabezas de atencion (Q / KV) | 32 / 2 (GQA ratio 16:1) |
| Dimension de cabeza | 128 |
| Tipo de FFN | SwiGLU |
| Dimension intermedia FFN | 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Encoder de percepcion | ViT-G/14 de ~1,8B parametros, 50 capas, anchura 1536, patch 14 |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen; salida: texto |
| Fecha de corte de conocimiento | 4 de enero de 2026 |
| Tamano del repo | 59,6 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer causal denso con 52 capas y dimension oculta de 6656. El patron de atencion alterna tres capas locales con ventana deslizante de 2048 tokens y una capa global, lo que reduce el coste computacional en contextos largos manteniendo acceso global periodico. Usa GQA con ratio 16:1 (32 cabezas de query, 2 de clave/valor), gated attention y FFN SwiGLU con dimension intermedia de 19.968. La codificacion posicional RoPE con theta de 500.000 se aplica solo en las capas locales. El encoder de percepcion es un ViT-G/14 de aproximadamente 1,8B parametros, 50 capas, anchura 1536 y patch de 14, que admite hasta 4.096 tokens visuales por imagen.

El modelo se destila a partir de Muse Spark y se entrena con contenido multimodal procedente de datos publicos, datos de terceros e informacion de productos y servicios de Meta, curado y enriquecido por redes de proveedores externos y personal de Meta. La model card no detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset, ni especifica si se aplicaron fases de RLHF o DPO. Como innovaciones tecnicas destacan la decodificacion especulativa con un drafter DFlash de 5 capas que predice bloques de 16 tokens por pasada (verificados en paralelo por el modelo principal), el control de esfuerzo de razonamiento y la compatibilidad con scaffolds de agentes como OpenClaw y Hermes Agent.

## Capacidades

- Generacion de texto y razonamiento multi-paso con cadenas de razonamiento sobre horizontes largos.
- Comprension multimodal de entrada: texto e imagenes intercaladas (capturas de pantalla, graficos, documentos).
- Uso fiable de herramientas y function calling con esquemas precisos a lo largo de flujos extendidos.
- Recuperacion ante fallos: diagnostica errores de llamadas a herramientas y reintenta en lugar de detenerse.
- Finalizacion de tareas agenticas de extremo a extremo dentro de scaffolds (evaluado en DeepSearch QA, MCP-Atlas, tau3-Bench y SWE-Bench).
- Capacidades multilingues sobre mas de 100 idiomas.
- Control de esfuerzo de razonamiento para equilibrar calidad y velocidad.
- Compatibilidad con patrones de orquestacion agentica (OpenClaw, Hermes Agent y otros).
- Modo de razonamiento controlable (etiquetas think segun la model card).

## Casos de uso

- Agentes autonomos locales: el modelo puede ejecutar flujos multi-paso con llamadas a herramientas y recuperacion ante errores en hardware de consumo, sin depender de la nube, gracias a su contexto de 131.072+ tokens y su envelope de 24-32 GB.
- Automatizacion de soporte tecnico: gestiona conversaciones multi-turno largas, interpreta capturas de pantalla o documentos adjuntos mediante el encoder de percepcion y mantiene coherencia en planes extendidos.
- Ingenieria de software asistida: con soporte de tool calling y evaluacion en SWE-Bench, puede integrarse en pipelines para escribir, depurar y corregir codigo dentro de scaffolds de agentes.
- Analisis de documentos y graficos: la entrada multimodal permite extraer e interpretar informacion de charts, PDFs renderizados e imagenes junto al texto de la conversacion.
- Busqueda profunda y respuesta a preguntas: su evaluacion en DeepSearch QA y su ventana de contexto lo hacen adecuado para tareas de investigacion que requieren encadenar consultas y sintetizar fuentes.
- Orquestacion de herramientas empresariales: con MCP-Atlas como referencia, puede invocar funciones con esquemas precisos en flujos de trabajo largos, reintentando ante respuestas inesperadas.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion K-Quant-17GB y el drafter cuantizado permiten inferencia local acelerada en RTX 5090 o Apple Silicon M4/M5 Max.

## Benchmarks y rendimiento

La model card menciona evaluacion en DeepSearch QA, MCP-Atlas, tau3-Bench y SWE-Bench, pero no proporciona cifras numericas de resultados en la informacion disponible. Los unicos datos cuantitativos publicados son las tasas de degradacion por cuantizacion:

| Configuracion | Precision completa | K-Quant-Dynamic | K-Quant-17GB |
|---|---|---|---|
| Degradacion media (15 benchmarks) | - | 0,2% | 1,0% |
| Hardware objetivo | 64 GB VRAM | 32 GB VRAM | 24 GB VRAM |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 64 GB para precision completa; 32 GB con K-Quant-Dynamic; 24 GB con K-Quant-17GB (pesos a ~4 bits, menos de 20 GB para el modelo de lenguaje).
- El envelope de 24-32 GB debe acomodar simultaneamente los pesos, la cache KV, el encoder de percepcion y el drafter de decodificacion especulativa.
- GPU recomendadas: RTX 5090 (medida en la model card), GPUs profesionales tipo A100/H100 para precision completa; Apple Silicon M4-Max y M5-Max medidos con el modelo cuantizado.
- Cabe en GPU de consumo de gama alta: si, con cuantizacion K-Quant-17GB en 24 GB y K-Quant-Dynamic en 32 GB.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles (tag `endpoints_compatible`); otros motores como vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: la model card indica que se midio la velocidad del modelo K-Quant-17GB con drafter cuantizado en M4-Max, M5-Max y RTX 5090, pero las cifras concretas no estan disponibles en el texto proporcionado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse Glimmer-30B | ~29,6B (denso + encoder vision) | 131.072+ | Apache 2.0 | Agentes locales, multimodal, decodificacion especulativa |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card no cuantifica tasas de alucinacion.
- La lista explicita de idiomas soportados no esta disponible, solo la referencia a mas de 100 idiomas de entrenamiento.
- La degradacion por cuantizacion es minima pero no nula (hasta 1,0% con K-Quant-17GB), lo que puede afectar a tareas sensibles a la precision.
- El repositorio es un mirror no oficial de terceros; conviene verificar la integridad y procedencia frente al repositorio original `meta-models/Muse-Glimmer-30B`.
- El corte de conocimiento es el 4 de enero de 2026; informacion posterior no esta cubierta.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo original y las condiciones de uso de datos de terceros citadas en la model card antes de un despliegue comercial.
- La ventana de contexto efectiva puede degradarse mas alla de los 131.072 tokens declarados; no se publican curvas de rendimiento por longitud.

## Enlaces

- Repositorio Hugging Face (mirror): https://huggingface.co/empiriolabsai/Muse-Glimmer-30B
- Repositorio original: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper de DFlash (drafter de decodificacion especulativa): https://arxiv.org/abs/2602.06036
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
