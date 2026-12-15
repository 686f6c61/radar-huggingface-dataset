# BH-Language-AI/bh-decision-1-2b

## Resumen

BH-Decision-1-2B v1 es un modelo especializado en toma de decisiones estructurada en bosnio (variante ijekavica) e inglés, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.). En lugar de generar texto libre, devuelve JSON legible por máquina con la decisión, una lista clasificada de opciones, puntuaciones, evaluación de riesgo y nivel de confianza.

Se construye como un adaptador LoRA/rsLoRA sobre Qwen/Qwen3-1.7B, entrenado con 7.849 ejemplos en el supercomputador europeo LUMI. Está orientado a triaje de peticiones, clasificación de riesgo, ranking multicriterio y priorización dentro de agentes de IA y aplicaciones empresariales.

Su relevancia radica en que, con un tamaño reducido (ejecutable en CPU), mejora la tasa de acierto del modelo base en un conjunto de evaluación retenido: 13/19 (68 %) frente a 7/19 (37 %) del Qwen3-1.7B original, en modo de lectura directa (readout) sin parseo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA/rsLoRA sobre Qwen/Qwen3-1.7B) |
| Parametros totales | No disponible (modelo base de 1.7B; el repo pesa 0.1 GB y contiene solo el adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bosnio (ijekavica) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; los pesos base no se re-suben) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA/rsLoRA de rango 32 y alpha 64 montado sobre Qwen/Qwen3-1.7B. El entrenamiento se realizó durante 4 épocas con programación de learning rate coseno y longitud de 1024, sobre el conjunto de datos "mix v10" compuesto por 7.849 ejemplos, ejecutado en el supercomputador europeo LUMI. La evaluación se realizó sobre el conjunto retenido `bs-decision-heldout-v01`.

La innovación principal es el modo de lectura directa (readout): el modelo evalúa las opciones ofrecidas en un único forward pass sin generar ni parsear texto posterior. Según la model card, la receta A (r32/rsLoRA/coseno/1024, 4 épocas, mix v10) rompió el sesgo previo del modelo base, pasando de una distribución por defecto hacia la opción 2 a una distribución o1 11 / o2 7 / o3 1.

## Capacidades

- Toma de decisiones estructurada con salida JSON (decisión, opciones clasificadas, puntuaciones, riesgo y confianza).
- Triaje de peticiones y clasificación de riesgo.
- Ranking multicriterio y comparación de alternativas.
- Priorización de opciones dentro de flujos automatizados.
- Integración en agentes de IA y aplicaciones empresariales mediante API de decisión (`Tacit.decide`).
- Soporte bilingüe bosnio (ijekavica) e inglés.
- Modo readout (un solo forward pass, sin parseo de texto) y modo generación (rendimiento inferior: 3/19).
- No soporta conversación libre ni generación de justificaciones textuales.

## Casos de uso

- Triaje de solicitudes en atención al cliente: el modelo clasifica y prioriza tickets entrantes devolviendo JSON con la categoría y el nivel de riesgo, lo que permite enrutarlos automáticamente a los equipos adecuados sin intervención humana.
- Clasificación de riesgo en procesos financieros o de seguros: evalúa solicitudes y asigna una puntuación de riesgo y confianza estructurada que puede consumirse directamente en sistemas de decisión existentes.
- Ranking multicriterio en sistemas de recomendación empresarial: compara alternativas (proveedores, productos, rutas) y devuelve una lista ordenada con puntuaciones, útil para motores de compra o logística.
- Orquestación de agentes autónomos: actúa como "motor de decisión" compacto que un agente consulta para elegir entre acciones candidatas, devolviendo la opción seleccionada en JSON sin necesidad de parsear lenguaje natural.
- Automatización de flujos de aprobación: en pipelines internos, decide si una petición cumple criterios y prioriza según reglas, con evaluación de riesgo integrada.
- Despliegue local en entornos sin conectividad: al ser ejecutable en CPU, permite tomar decisiones estructuradas en sistemas embebidos o aislados donde no se puede depender de servicios de IA externos.
- Procesamiento de documentación en bosnio: extrae decisiones estructuradas de formularios o consultas en ijekavica, cubriendo un nicho lingüístico poco atendido por modelos generalistas.

## Benchmarks y rendimiento

Evaluación retenida: 20 ejemplos no vistos, 19 puntuados. El producto es un readout (un forward pass, sin parseo de texto).

| Modelo | Readout | Generación |
|---|---|---|
| Qwen3-1.7B (stock) | 7/19 (37 %) | — |
| BH-Decision-1-2B v1 (este modelo) | 13/19 (68 %) | 3/19 |

La mejora en readout es de 31 puntos porcentuales, aproximadamente un 86 % más de respuestas correctas respecto al modelo base. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un adaptador sobre Qwen3-1.7B, la inferencia requiere cargar el modelo base (1.7B parámetros), lo que en fp16 supone aproximadamente 3,4 GB de VRAM y en cuantización de 4 bits alrededor de 1 GB.
- GPU recomendadas: no especificadas; cualquier GPU con al menos ~4 GB de VRAM debería ser suficiente para el modelo base en fp16.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores con cuantización; también en CPU según la model card ("small enough to run on a CPU").
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM`), librería `anyjev` (`Tacit.from_pretrained`), y presumiblemente llama.cpp/Ollama si se convierte el modelo base a GGUF (no confirmado en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Rendimiento (held-out readout) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BH-Decision-1-2B v1 | Qwen3-1.7B | 1.7B (adaptador LoRA) | No disponible | 13/19 (68 %) | Apache-2.0 | Hugging Face |
| BH-Decision-1-4B | No disponible | No disponible | No disponible | 18/19 (95 %) | No disponible | Hugging Face |
| BH-Decision-1-9B | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Qwen3-1.7B (stock) | — | 1.7B | No disponible | 7/19 (37 %) | Apache-2.0 | Hugging Face |

La model card recomienda `bh-decision-1-4b` (18/19) para usos serios, al ser el modelo de 2B demasiado pequeño para producción. También indica que `bh-decision-2-2b` comparte los mismos pesos que este modelo.

## Limitaciones y advertencias

- Modelo pequeño (13/19 en el conjunto retenido): la propia model card recomienda usar `bh-decision-1-4b` (18/19) para uso serio.
- No se abstiene ante entradas sin sentido: devolverá una decisión aunque la consulta sea incoherente.
- No soporta generación de texto libre ni justificaciones textuales; el modo generación rinde mucho peor (3/19) que el readout.
- El repositorio solo contiene el adaptador LoRA (0.1 GB); es necesario descargar Qwen/Qwen3-1.7B por separado.
- Sesgos conocidos: no disponibles de forma explícita; al estar entrenado en bosnio ijekavica e inglés, el rendimiento en otras variantes del bosnio o en otros idiomas no está evaluado.
- Riesgo de alucinación: no evaluado de forma específica; el modo readout reduce el riesgo de parseo pero no garantiza corrección de la decisión.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3-1.7B.
- Los espejos en GitCode, CSDN y similares no se actualizan; la única versión oficial y actualizada está en Hugging Face (según la model card, el tokenizer se corrigió el 2026-12-05).
- Los benchmarks de la línea computer-use (`cua`, ScreenSpot-Pro 85,71 %) y `gama-mandate` pertenecen a otros productos de la organización y no son resultados de este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-1-2b
- Modelo relacionado (1-4B): https://huggingface.co/BH-Language-AI/bh-decision-1-4b
- Modelo relacionado (1-9B): https://huggingface.co/BH-Language-AI/bh-decision-1-9b
- Modelo relacionado (2-2B, mismos pesos): https://huggingface.co/BH-Language-AI/bh-decision-2-2b
- Repositorio GitHub: https://github.com/BH-Language-AI/bh-decision
- Benchmark computer-use (cua): https://github.com/gamai-io/cua
- DOI benchmark ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
