# gitcommit90/spotext

## Resumen

Spotext 4B es un modelo de detección de texto generado por IA construido mediante el ajuste fino del modelo base `Qwen/Qwen3-4B-Instruct-2507` (Apache-2.0). Lo desarrolla Joseph Yaksich (`@gitcommit90`) como participante independiente en la competición White Circle Halo (diciembre de 2026, pista de post-entrenamiento `ft-hf`). El modelo se distribuye como un clasificador de tokens (pipeline `token-classification`) con una cabeza de tres clases —`Human`, `AI` y `AI-assisted`— que etiqueta fragmentos de texto para determinar su procedencia.

El problema que aborda es la detección asequible y privada de texto generado por IA en contextos educativos. El autor argumenta que muchas herramientas comerciales de detección tienen costes prohibitivos para docentes (planes de ~20 USD/mes o ~207 USD/profesor/año en contratos de distrito) y que Spotext puede ejecutarse localmente, incluso cuantizado a unos 2,6 GiB en 4 bits para WebGPU en el navegador. El modelo se entrena con el framework White Circle Halo 1.3.0 y se compara explícitamente con Pangram 4 según las métricas publicadas en su informe técnico.

Con 4.022.475.779 parámetros y un repositorio de 8,1 GB en safetensors, Spotext 4B está pensado para ser compacto y desplegable en entornos con recursos limitados, manteniendo un rendimiento competitivo en las pruebas de detección publicadas por el autor. La licencia es Apache-2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabeza de clasificación de tokens de 3 clases |
| Parámetros totales | 4.022.475.779 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (WebGPU, ~2,6 GiB); se distribuye en safetensors (BF16/fp32 fusionado) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de 4.022 millones de parámetros, y le añade una cabeza de clasificación de tokens de tres clases (`Human`, `AI`, `AI-assisted`) mediante el framework White Circle Halo 1.3.0 (`scripts/training/token_classification.py`). El ajuste se realiza con adaptadores LoRA de rango 32 y alpha 64 en etapas, que posteriormente se fusionan en fp32. La receta concreta combina dos variantes: `v8m = 0.50·v7m + 0.50·v8-halo` (época 2, paso 13.154), con un hash sha256 documentado para el fichero de pesos.

Además del modelo ajustado, se entrena una sonda de documento (`l27l36-tok-3cls-probe-v8m-l23000.pt`) consistente en una regresión logística multinomial (L2 = 3000, 10.252 dimensiones) que combina la media y desviación típica de los estados ocultos de las capas 27 y 36 con 12 estadísticos de los logits de tokens. En inferencia se aplica una lectura por ventanas con `WIN = 512`, `STRIDE = 256`, repetición 2, ponderación `Ramp-128` (peso máximo 0,25) y un umbral fijo `t = 0.5025`. El entrenamiento se apoya en el dataset `gitcommit90/spotext` y no se documentan en la información disponible detalles sobre el volumen total de tokens ni sobre el uso de RLHF o DPO.

## Capacidades

- Detección de texto generado por IA a nivel de token, con tres etiquetas: humano, IA y asistido por IA.
- Clasificación a nivel de documento mediante la sonda de regresión logística sobre estados ocultos de las capas 27 y 36.
- Análisis de textos cortos (evaluado en fragmentos de menos de 50 palabras en el benchmark UChicago).
- Detección de texto "humanizado" o manipulado (benchmarks GEDESub y DetectRL).
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio; el modelo es un clasificador, no un generador de propósito general.

## Casos de uso

- Detección de trabajos académicos en entornos educativos: el modelo permite a docentes comprobar la procedencia de redacciones en inglés, con una tasa de falsos positivos sobre humanos de 0/7.968 documentos en el benchmark UChicago Humans y 0/1.000 en la evaluación interna.
- Ejecución local en el navegador: la cuantización a 4 bits (~2,6 GiB) permite desplegar el detector mediante WebGPU en una pestaña del navegador, sin enviar el texto a servidores externos, lo que resulta adecuado para instituciones con requisitos de privacidad.
- Moderación de contenido en plataformas: el modelo puede integrarse en pipelines de revisión para marcar contribuciones generadas por IA en foros, comentarios o envíos, gracias a su capacidad de clasificación por ventanas deslizantes.
- Detección de texto manipulado o "humanizado": los benchmarks GEDESub y DetectRL evalúan específicamente textos sometidos a ataques de evasión, por lo que el modelo es adecuado para escenarios donde los usuarios intentan ocultar el origen automático.
- Verificación en publicaciones y revisión por pares: el benchmark Saha Peer Review mide falsos positivos sobre humanos y detección en textos pulidos, lo que respalda su uso en flujos editoriales que requieren distinguir asistencia de generación completa.
- Investigación sobre detección de IA: al ser Apache-2.0 y de pequeño tamaño, sirve como base reproducible para experimentos de atribución de autoría y evaluación de detectores, con pesos y sonda publicados.
- Despliegue en infraestructura limitada: con 4.000 millones de parámetros, puede servirse en una única GPU de consumo o incluso en CPU con cuantización, lo que facilita su adopción por parte de proyectos independientes.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluación `eval_public`, Baby MELD con 4.016 filas y 0 solapamiento, y benchmarks públicos según protocolos del informe de Pangram 4, `arXiv:2607.27183`):

| Benchmark | Métrica | Spotext 4B | Pangram 4 |
|---|---|---:|---:|
| Base sin entrenar (3 semillas) | TPR @ 1% FPR | 3,7356% ± 3,24 | — |
| Spotext 4B (3 semillas) | TPR @ 1% FPR | 99,9668% ± 0,00 | — |
| Spotext 4B (3 semillas) | AUROC | 99,9908% ± 0,00 | — |
| Spotext 4B (3 semillas) | FPR humano @ t | 0,0000% (0/1.000) | — |
| Spotext 4B (3 semillas) | FNR IA @ t | 0,0332% (1/3.016) | — |
| T25–26 Full MELD (227.998 filas) | TPR @ 1% FPR | 99,995% (11 FN) | 99,990% (21 FN) |
| T18 UChicago Standard | TPR @ 1% FPR (AUROC) | 99,86% (99,99%) | 100,00% (99,9997%) |
| T18 UChicago Standard <50w | TPR @ 1% FPR (AUROC) | 97,42% (99,82%) | 99,70% (99,9888%) |
| T18 UChicago StealthGPT | TPR @ 1% FPR (completo / <50w) | 87,87% / 47,26% | 98,93% / 73,32% |
| T19 UChicago Humans (7.968 docs) | Falsos positivos humanos | 0/7.968 (0,00%) | 0/7.968 (0,00%) |
| T20 VUB (40 docs IA) | Recall IA completa | 100,0% (40/40) | 100,0% (39/39) |
| T21 GEDESub (569 docs) | TPR @ 1% (global / completo / mejorado / humanizado) | 99,16 / 100,0 / 98,42 / 98,94% | 100,0 / 100,0 / 100,0 / 100,0% |
| T22 Perkins et al. (114 docs) | Precisión media (base / IA manipulada) | 100,0% / 96,9% | 100,0% / 94,1% |
| T23 Epoch AI (1.089 docs) | FNR doc / FPR humano | 2,36% / 0,61% (3/495) | 2,86% / 0,00% (0/495) |
| T24 DetectRL (72.548 filas) | F1 medio / F1 escritura humana | 94,07 / 93,60 | 95,30 / 90,77 |
| T24 DetectRL | AUROC multidominio / multi-LLM / multiataque | 99,18 / 98,75 / 98,93 | 97,02 / 97,32 / 97,22 |
| T27 Sem-Detect | AUROC / TPR @ 1% / TPR @ 0,1% | 99,874% / 96,28% / 82,73% | 97,8% / 95,5% / 95,5% |
| T28 Saha Peer Review | FP humano / fácil BP-EP-HI / difícil BP-EP-HI | 0,0% · 100/100/99,9 · 100/100/99,6% | 0,0% · 98,2/100/96,3 · 100/100/98,9% |

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 8 GB para los pesos (4.022 millones de parámetros × 2 bytes) más memoria para activaciones y ventanas de inferencia; en 4 bits, alrededor de 2,6 GiB según la model card.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, una GPU con 8–16 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4) debería alojar el modelo en BF16 o 4 bits.
- GPU de consumo: sí, cabe en tarjetas de 8 GB o más en cuantización de 4 bits; en BF16 requiere al menos 8–10 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según los tags del Hub; WebGPU en navegador mediante la cuantización de 4 bits; llama.cpp/Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Spotext 4B | 4.022 M | no disponible | Detección de texto IA (3 clases) | Apache-2.0 | Hugging Face |
| Pangram 4 | no disponible | no disponible | Detección de texto IA | propietaria (comercial) | API comercial |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | LLM generativo | Apache-2.0 | Hugging Face |

La comparación directa con Pangram 4 se basa en los benchmarks publicados por el autor, donde Spotext 4B obtiene resultados superiores en varias métricas (T24 DetectRL AUROC, T27 Sem-Detect, T25–26 Full MELD) e inferiores en otras (T18 UChicago StealthGPT, T21 GEDESub). No se dispone de datos de otros detectores de código abierto comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés; su rendimiento en otros idiomas no está documentado.
- Riesgo de falsos positivos en textos humanos atípicos: aunque los benchmarks reportan 0 falsos positivos en varios conjuntos, la detección de texto humanizado o manipulado (T18 StealthGPT <50w: 47,26% TPR) muestra una caída notable frente a Pangram 4.
- Sesgos potenciales derivados del dataset de entrenamiento (`gitcommit90/spotext`), cuya composición no se detalla en la información disponible.
- El umbral fijo `t = 0.5025` y la ventana de 512 tokens condicionan el comportamiento; textos muy cortos o con formato peculiar pueden degradar la precisión.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos de los evaluados.
- El modelo es un clasificador, no un generador: no debe emplearse para tareas de generación de texto.
- La fecha de creación (diciembre de 2026) y la referencia a la competición White Circle Halo indican que se trata de un modelo reciente con escasa validación independiente; las métricas proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gitcommit90/spotext
- Dataset de entrenamiento: https://huggingface.co/datasets/gitcommit90/spotext
- Writeup y informe técnico (Space): https://huggingface.co/spaces/gitcommit90/spotext
- Fork de Halo (rama `work`): https://github.com/gitcommit90/halo/tree/work
- Sitio web: https://spotext.com
- Informe técnico de Pangram 4: `arXiv:2607.27183`
