# mangaba-ai/Mangaba-Zero-Ferramentas-14B

## Resumen

Mangaba-Zero-Ferramentas-14B es un adaptador LoRA publicado por Mangaba AI sobre el modelo base Qwen/Qwen3-14B, orientado específicamente a la llamada de herramientas (tool calling y function calling) en contextos de agentes. No es un modelo entrenado desde cero: es un ajuste fino supervisado (SFT) con LoRA que modifica el comportamiento del base para tres tareas concretas: seleccionar la función correcta, rellenar correctamente sus argumentos y abstenerse de invocar herramientas cuando la petición no lo requiere.

El adaptador se entrenó con datos públicos de function calling (Hermes function-calling v1, xLAM function-calling 60k y xLAM irrelevance) sin datos de clientes, en una sola época sobre 2 GPUs L40S. El autor reporta mejoras medibles frente al base en una evaluación propia de 45 casos fuera del conjunto de entrenamiento: la tasa de acierto en selección de herramienta pasa del 97 % al 100 %, la exactitud en la llamada del 80 % al 90 % y la abstención en casos sin herramienta adecuada se mantiene en el 100 %.

Su relevancia radica en que demuestra un patrón económico de especialización: en lugar de entrenar un modelo agéntico completo, se parte de un Qwen3-14B ya competente y se añade un adaptador ligero (el repositorio ocupa 0,1 GB) con licencia Apache-2.0, lo que facilita el despliegue on-premises en Brasil con foco en portugués y agentes empresariales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (modelo base Qwen/Qwen3-14B) |
| Parametros totales | aproximadamente 14 B en el modelo base; adaptador LoRA configurado con r=16 y alpha=32 (número exacto de parámetros del adaptador: no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada del base Qwen3-14B) |
| Tipos de cuantizacion | no disponible (al ser LoRA, deberá cuantizarse el base fusionado o usar cuantización del base; no se documentan formatos concretos) |
| Idiomas soportados | portugués (pt, pt-br) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; librería `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen/Qwen3-14B, un transformer denso de aproximadamente 14 mil millones de parámetros. El adaptador está configurado con rango 16 y alpha 32, y se ha entrenado con un learning rate de 1e-4 durante una sola época en dos GPUs NVIDIA L40S. El ajuste se hizo con SFT (supervised fine-tuning) sobre el dataset propio mangaba-ai/mangaba-ferramentas-sft, que a su vez se compone de datos abiertos: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). No se usaron datos de clientes. No se indica si hubo etapas de RLHF o DPO posteriores; la información disponible solo menciona SFT con LoRA.

La innovación técnica es de proceso más que de arquitectura: el objetivo del ajuste es triple — call selection, argument grounding y abstention — y se mide explícitamente sobre casos sin herramienta pertinente para evitar invocaciones espurias. Esa métrica de "no llamó cuando no debía" (100 % tanto en base como en ajustado) es la que diferencia este adaptador de muchos ajustes de function calling centrados solo en el formato. No se documentan técnicas como decodificación especulativa ni atención lineal; al heredar el base Qwen3-14B, el modelo conserva las capacidades de razonamiento y generación del original.

## Capacidades

- Generacion de texto en portugués y en inglés, con especial calidad declarada en portugués de Brasil.
- Tool calling y function calling: selección de función correcta y generación exacta de argumentos en formato JSON según el esquema.
- Capacidad de abstención: cuando la petición no corresponde a ninguna herramienta disponible, el modelo no emite llamadas (100 % de acierto en 15 casos de prueba fuera de entrenamiento).
- Soporte de flujos de agentes: razonamiento multi-paso con invocaciones encadenadas de herramientas, heredado del base Qwen3-14B.
- Conversación multi-turno, al ser un modelo de generación de texto conversacional.
- Razonamiento y matemáticas: capacidades herdadas del base Qwen3-14B (no re-evaluadas específicamente para este adaptador).
- Capacidades de visión y audio: no disponibles (el base no las incluye).
- Modo "thinking": no se documenta en la ficha del adaptador; el base Qwen3-14B puede soportarlo, pero no hay evidencia de rendimiento tras el ajuste.

## Casos de uso

- Atención al cliente automatizada con agentes: el modelo decide si la consulta requiere una herramienta (consultar pedido, abrir ticket, recuperar factura) y construye los argumentos correctos; su fiabilidad de abstención evita llamadas innecesarias a sistemas internos.
- Orquestación de agentes de back office: en flujos con decenas de funciones disponibles (facturación, RR. HH., logística), el adaptador selecciona la función correcta con alta tasa de acierto y rellena parámetros, reduciendo errores de esquema en pipelines de producción.
- Automatización de integraciones CRM/ERP en portugués: el foco del ajuste en pt-br y en datos xLAM/Hermes lo hace adecuado para asistentes que interpretan peticiones coloquiales en portugués brasileño y las traducen a llamadas a API REST internas.
- Enrutado de consultas en sistemas RAG: el modelo puede usarse como "router" que decide si una pregunta debe ir a búsqueda documental, a una base de datos estructurada o responderse directamente, evitando recuperaciones innecesarias.
- Agentes de automatización de tareas dentro de IDEs o asistentes de código: invocación de herramientas como ejecutar tests, consultar documentación o crear issues, con generación de argumentos validable contra JSON Schema.
- Despliegue soberano on-premises en empresas brasileñas: al ser un adaptador Apache-2.0 de bajo coste sobre un base abierto, encaja en entornos con requisitos de propiedad de datos que no admiten dependencias de APIs de terceros, tal como promueve el autor.
- Servicios de soporte en inglés y portugués con presupuesto de cómputo limitado: al poder servir el base con cuantización estándar y fusionar el adaptador, el coste por instancia es menor que usar un modelo agéntico específicamente entrenado de mayor tamaño.

## Benchmarks y rendimiento

El autor reporta una evaluación propia de 45 casos fuera del conjunto de entrenamiento (30 con herramienta aplicable y 15 sin herramienta adecuada). No hay resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Métrica | Original (Qwen3-14B) | Ajustado (Mangaba-Zero-Ferramentas-14B) |
|---|---|---|
| Selección correcta de herramienta | 97 % | 100 % |
| Llamada con argumentos exactos | 80 % | 90 % |
| Abstención cuando no hubo herramienta (no llamada incorrecta) | 100 % | 100 % |
| Evaluación | 45 casos, fuera de entrenamiento (30 con herramienta + 15 sin) | misma evaluación |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia sobre el modelo base (Qwen3-14B denso): ~28 GB en FP16/BF16; ~15-16 GB en 8 bits; ~9-10 GB en cuantización de 4 bits tipo GGUF Q4. El adaptador LoRA añade muy poco (repositorio de 0,1 GB), pero su fusión no es opcional si se cuantiza el modelo.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S (el autor entrenó con 2× L40S) para inferencia en BF16 sin comprimir; para 4 bits, GPU consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) pueden servir en función del backend.
- GPU consumer: cabe en modelos de 12 GB o más con cuantización de 4 bits; en 8 bits requiere franja de 16 GB (RTX 4090, RTX 5070 Ti o similares).
- Opciones de despliegue: vLLM (con soporte PEFT o con el adaptador fusionado), Hugging Face TGI, llama.cpp (tras fusionar el adaptador y convertir a GGUF), Ollama si se publica una variante GGUF; el repositorio usa `peft`, por lo que en producción conviene fusionar el LoRA con el base antes de servir.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Especialización | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Mangaba-Zero-Ferramentas-14B | ~14 B + LoRA | Tool calling (pt-br/en) | Heredado del base (no disponible en la ficha) | Apache-2.0 | 100 % selección, 90 % argumentos, 100 % abstención en test propio |
| Qwen/Qwen3-14B (base) | ~14 B | Uso general | Según el base | Apache-2.0 | 97 % selección, 80 % argumentos, 100 % abstención en el mismo test |
| Modelos xLAM (family) | Varios tamaños | Function calling | Depende de variante | Apache-2.0 / CC-BY-4.0 | Usados como datos de entrenamiento; comparación directa no disponible |
| Hermes function-calling (v1) | Varios tamaños | Function calling | Depende de variante | Apache-2.0 | Usados como datos de entrenamiento; comparación directa no disponible |

La comparación se limita al test propio del autor; no hay datos públicos de benchmarks para situar este adaptador frente a los modelos xLAM o Hermes originales.

## Limitaciones y advertencias

- Evaluación de alcance limitado: el único dato de rendimiento proviene de 45 casos propios fuera del entrenamiento del autor, sin benchmarks estándar ni protocolo reproducible publicado.
- Riesgo de alucinación en argumentos: aunque la exactitud de argumentos sube del 80 % al 90 %, un 10 % de llamadas sigue sin ser exacta, lo que obliga a validar contra JSON Schema en producción.
- Idiomas: la evaluación se centra en portugués (pt-br) e inglés; el adaptador no está verificado en castellano ni en otros idiomas.
- Herramientas no vistas en entrenamiento: el adaptador se ajustó con un conjunto de datos público (Hermes, xLAM); no hay evidencia de generalización robusta a esquemas de herramientas propios.
- Cuantización: no se publican resultados para variantes cuantizadas; el rendimiento del adaptador en 4 bits puede degradarse y no está medido.
- Licencia: el adaptador y el base son Apache-2.0, lo que permite uso comercial con atribución; los datasets de entrenamiento tienen condiciones propias (Hermes Apache-2.0, xLAM CC-BY-4.0) que conviene revisar si se redistribuyen datos derivados.
- Autor: Mangaba AI está "em constituição" según la model card; la titularidad está registrada a nombre del fundador (Dheiver Santos) hasta la apertura del CNPJ, lo que puede afectar a la seguridad jurídica en uso empresarial.
- Repositorio con 61 descargas y 0 likes: estadísticas muy reducidas, sin validación comunitaria todavía.
- No se documenta manejo de prompt injection sobre herramientas; en agentes expuestos a entrada de usuario conviene aplicar capas sanitizadoras.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/mangaba-ai/Mangaba-Zero-Ferramentas-14B
- Modelo base Qwen/Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de entrenamiento: mangaba-ai/mangaba-ferramentas-sft (referenciado en la ficha; no se proporcionó URL directa)
- Colección de agentes y tool-calling de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Organización en Hugging Face: https://huggingface.co/mangaba-ai
- Web del autor: https://mangaba.ia.br / https://www.mangaba.ia.br
- Otras fuentes (papers, blogs, demos): no disponibles.
