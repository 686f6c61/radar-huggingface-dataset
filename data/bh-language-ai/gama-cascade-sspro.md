# BH-Language-AI/gama-cascade-sspro

## Resumen

GAMA Cascade (repositorio `BH-Language-AI/gama-cascade-sspro`) es un sistema de *computer-use* y *GUI grounding* desarrollado por BH-Language-AI que combina tres modelos de grounding visual con una regla de decisión en cascada. El objetivo es localizar el punto exacto (clic) sobre una captura de pantalla a partir de una instrucción en lenguaje natural, una tarea crítica para agentes que operan interfaces gráficas. Es relevante porque demuestra que una composición bien diseñada de modelos abiertos puede superar a los modelos individuales en el benchmark ScreenSpot-Pro.

El repositorio **no contiene pesos** (0 B de modelo): es un informe de medición con predicciones por ítem, reglas de decisión y scripts de verificación. Los pesos reales residen en tres repositorios separados: `BH-Language-AI/lumi-vl-27b-cua` (LoRA de 27B sobre Qwen3.5-27B, Apache-2.0), `intelligence-indeed/Indeed-UI-32B` (Apache-2.0) y `vocaela/KV-Ground-8B-BaseGuiOwl1.5-0315` (CC-BY-NC-SA, sin uso comercial). El sistema reporta un 85,71 % de precisión media en ScreenSpot-Pro (1.581 ítems), con 92,9 % en texto y 74,0 % en iconos.

La arquitectura subyacente es de tipo *image-text-to-text* basada en transformers, con modelos de la familia Qwen3.5 como base y una capa de orquestación (cascada con *gate* por desacuerdo, *Set-of-Mark* con juez de 32B y PACE basado en logprobs de los dígitos de coordenadas). Los idiomas declarados son bosnio, croata, serbio e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con composición en cascada de tres modelos de grounding |
| Parametros totales | No disponible como sistema único; componentes: 27B (LoRA sobre Qwen3.5-27B), 32B (Indeed-UI-32B) y 8B (KV-Ground-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (las mediciones se hicieron en bf16) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 (repositorio); el componente KV-Ground-8B es CC-BY-NC-SA (sin uso comercial) |
| Formato de pesos | El repositorio no contiene pesos (0 B); los checkpoints están en los repositorios de los modelos base |

## Arquitectura y entrenamiento

El sistema no es un modelo monolítico, sino una **composición en cascada** de tres *grounders* públicos más una regla de decisión. La base principal es Qwen3.5-27B, sobre la que se aplica un LoRA (r64, 320 pasos) que constituye el modelo `lumi-vl-27b-cua`. Se combina con Indeed-UI-32B y con KV-Ground-8B (derivado de Qwen3.5-9B) como *fallback*. La regla de cascada incorpora tres mecanismos acumulativos: *gate* por autodesacuerdo entre crops (v5), Set-of-Mark con un juez de 32B (v6) y PACE, que usa la probabilidad logarítmica de los dígitos de las coordenadas predichas (v7).

El protocolo de evaluación usa el harness oficial `likaixin2000/ScreenSpot-Pro-GUI-Grounding` (ruta Qwen-VL), con 1.581 anotaciones (977 de texto, 604 de icono), preprocesado nativo `max_pixels=1e8`, `smart_resize(factor=32)`, decodificación greedy (`do_sample=False`, `enable_thinking=False`) y métrica `point-in-bbox` sin tolerancia. Se ejecutó en LUMI-G con 8× AMD MI250X (64 GB/GCD) en bf16. Una innovación destacable es la **receta de zoom**: recortar el 50 % de la imagen alrededor de la predicción inicial y redimensionar a resolución original (`resize_to_origin`), lo que aporta +6,3 pp frente a no redimensionar (+2,5 pp).

## Capacidades

- Localización de puntos (clic) sobre capturas de pantalla a partir de instrucciones en lenguaje natural (*GUI grounding*).
- *Computer-use* y operación de interfaces gráficas mediante predicción de coordenadas.
- Razonamiento visual multimodal (entrada imagen + texto, salida de coordenadas).
- Composición en cascada con mecanismos de confianza: *gate* por desacuerdo, Set-of-Mark y PACE.
- Receta de zoom con recorte y redimensionado para aumentar la resolución efectiva.
- Soporte multilingüe limitado a bosnio, croata, serbio e inglés.
- Evaluación reproducible con predicciones por ítem y scripts de verificación.
- No se declara soporte de *tool calling*, agentes multi-paso ni modos de razonamiento explícitos más allá de `enable_thinking=False` en la evaluación.

## Casos de uso

- Automatización de pruebas de interfaz: el sistema localiza elementos (botones, iconos, campos) sobre capturas para generar clics en pipelines de QA de aplicaciones de escritorio y web, aprovechando la precisión en texto (92,9 %) e iconos (74,0 %).
- Agentes RPA de escritorio: integrado en un agente que recibe una instrucción y debe pulsar el control correcto; la cascada con *fallback* de 8B reduce fallos cuando el modelo principal duda.
- Asistencia a personas con discapacidad motriz: traducción de instrucciones en lenguaje natural a coordenadas de clic sobre la pantalla, con la receta de zoom para objetivos pequeños.
- Análisis de accesibilidad de interfaces: detección y localización de controles para auditar si son identificables por instrucción textual.
- Generación de datasets de grounding: uso del sistema para etiquetar automáticamente pares instrucción-coordenada sobre capturas nuevas, con verificación mediante los scripts publicados.
- Evaluación comparativa de modelos de grounding: el repositorio sirve como banco de pruebas reproducible (harness, predicciones y reglas) para medir modelos propios frente a los públicos en ScreenSpot-Pro.
- Operación de aplicaciones heredadas sin API: clics guiados por descripción textual donde no existe integración programática.

## Benchmarks y rendimiento

Resultados en ScreenSpot-Pro (1.581 ítems, harness oficial, greedy, sin tolerancia):

| Modelo / versión | avg | text | icon |
|---|---|---|---|
| Qwen3.5-27B stock + zoom 50 % | 77,48 % | 86,49 % | 62,91 % |
| + LoRA propio (r64, 320 pasos) | 78,05 % | 87,10 % | 63,41 % |
| Qwen3.5-27B stock sin zoom | 71,73 % | 83,01 % | 53,48 % |
| GAMA Cascade v5 | 84,63 % | 91,4 % | 73,7 % |
| GAMA Cascade v6 | 85,58 % | 92,7 % | 74,0 % |
| **GAMA Cascade v7** | **85,71 %** | **92,9 %** | **74,0 %** |

Reproducciones de modelos públicos con el mismo harness:

| Modelo | Publicado | Medición propia | Δ |
|---|---|---|---|
| Indeed-UI-32B + zoom 50 % | 82,7 % | 82,61 % | −0,09 |
| Indeed-UI-8B + zoom 50 % | 81,0 % | 80,33 % | −0,67 |
| KV-Ground-8B + zoom 50 % | 80,5 % | 80,20 % | −0,30 |
| GUI-Owl-1.5-32B + zoom 50 % | 80,3 % | 80,86 % (corregido a 81,09 %) | +0,56 |
| Qwen3.5-27B stock + zoom 50 % | — | 77,48 % | — |

Validación *split-half* ×20: v7 con media 86,00 % y mínimo 84,83 %; v6 con media 85,85 % y mínimo 84,70 %; v7 ≥ v6 en 20/20 particiones. Distribución de la fuente de decisión en v7: 834 ítems por el 27B propio (4 crops de acuerdo), 331 por Indeed-32B (2 crops de acuerdo), 282 por SoM (juez 32B), 100 por *fallback* KV-Ground-8B y 34 por SoM tras caída de PACE. La entrada `GAMA-Cascade` figura en el leaderboard oficial con avg 0,85705, text 0,92938 e icon 0,74007.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; las mediciones se hicieron en bf16 sobre 8× AMD MI250X (64 GB/GCD). Por tamaño de componentes, el 32B y el 27B requieren GPUs de centro de datos en bf16.
- GPU recomendadas: AMD MI250X (usada en la evaluación); por tamaño, alternativas equivalentes como A100 80 GB o H100 para los componentes de 27B/32B.
- GPU de consumo: no cabe en GPUs de consumo en bf16 para los componentes grandes; el componente de 8B podría ejecutarse en GPUs de gama alta con cuantización, aunque no se publican datos al respecto.
- Opciones de despliegue: transformers (librería declarada); no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | ScreenSpot-Pro (avg) | Licencia | Disponibilidad |
|---|---|---|---|---|
| GAMA Cascade v7 | 27B + 32B + 8B (composición) | 85,71 % | Apache-2.0 (con componente CC-BY-NC-SA) | Pesos en repos separados |
| Indeed-UI-32B + zoom | 32B | 82,61 % (medido) | Apache-2.0 | Público |
| KV-Ground-8B + zoom | 8B | 80,20 % (medido) | CC-BY-NC-SA | Público |
| GUI-Owl-1.5-32B + zoom | 32B | 81,09 % (medido) | No disponible | Público |
| Qwen3.5-27B stock + zoom | 27B | 77,48 % (medido) | No disponible | Público |

## Limitaciones y advertencias

- El repositorio **no contiene pesos**: `from_pretrained()` no funciona; es un informe de evidencia.
- El componente KV-Ground-8B tiene licencia CC-BY-NC-SA, lo que **impide el uso comercial** de la cascada completa tal como está compuesta.
- El autor no reclama el puesto número uno ni récord mundial: la diferencia con los números publicados (85,1 / 85,33) está dentro del intervalo de confianza y el mínimo *split-half* (84,83 %) queda por debajo.
- Riesgo de alucinación de coordenadas en interfaces densas o con iconos ambiguos (precisión en iconos del 74,0 % frente al 92,9 % en texto).
- Idiomas limitados a bs, hr, sr y en; no se declara soporte de español.
- Longitud de contexto y cuantizaciones no disponibles; las mediciones son en bf16 con hardware de centro de datos.
- Los espejos (GitCode, CSDN) pueden estar desactualizados; la versión oficial es la de Hugging Face.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica adopción aún nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Modelo LoRA 27B: https://huggingface.co/BH-Language-AI/lumi-vl-27b-cua
- Modelo Indeed-UI-32B: https://huggingface.co/intelligence-indeed/Indeed-UI-32B
- Modelo KV-Ground-8B: https://huggingface.co/vocaela/KV-Ground-8B-BaseGuiOwl1.5-0315
- Leaderboard oficial de grounding: https://gui-agent.github.io/grounding-leaderboard
- Predicciones y scripts: https://github.com/gamai-io/cua/tree/main/predictions
- Harness de evaluación: `likaixin2000/ScreenSpot-Pro-GUI-Grounding`
