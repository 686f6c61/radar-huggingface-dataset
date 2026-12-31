# BH-Language-AI/lumi-vl-8b-cua-stage3-4mp

## Resumen

`lumi-vl-8b-cua-stage3-4mp` es un adaptador LoRA experimental de BH-Language-AI para el modelo multimodal Qwen/Qwen3.5-9B (9,41 B parámetros, 32 capas, hidden 4096, contexto de 262 768 tokens, visión y texto). Su propósito concreto es el *GUI grounding* dentro de flujos de *computer use agents* (CUA): dado un captura de pantalla y una instrucción en lenguaje natural, localizar el punto de acción sobre un elemento de la interfaz. Se entrenó sobre una resolución de 4 MP (megapíxeles) partiendo del adaptador Stage-2.

El repositorio contiene únicamente pesos de adaptador (0,5 GB en safetensors, formato PEFT), no un modelo fusionado ni GGUF, y exige descargar el modelo base. Está declarado como *experimental* y reemplazado por el release fusionado `BH-Language-AI/lumi-vl-8b-cua-merged`, por lo que se mantiene solo para reproducibilidad. Su interés técnico reside en que documenta un hallazgo negativo medible: el adaptador rinde peor que Stage-2 a todas las resoluciones (59,75 % frente a 64,5 % en 4 MP), lo que sirve como evidencia de que la mejora observada al subir a 4 MP proviene de la resolución y no del entrenamiento adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen/Qwen3.5-9B (32 capas, hidden 4096) |
| Parámetros totales | 9,41 B en el modelo base; adaptador de 0,5 GB en el repo |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 768 tokens (heredada del modelo base) |
| Tipos de cuantización | no disponible (el repo solo contiene pesos de adaptador en safetensors; no hay GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), sin fusionar |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer multimodal de 9,41 B parámetros con 32 capas, dimensión oculta de 4096 y ventana de contexto de 262 768 tokens, con soporte de imagen y texto. En bf16 el modelo base ocupa aproximadamente 18,8 GB.

El entrenamiento de Stage-3 consistió en 800 pasos a 4 MP, con tasa de aprendizaje 4e-5, inicializado desde el adaptador Stage-2. Se añadió un *harvest dataset* de 2 591 muestras con ponderación 4×, compuesto por contenido de web (wiki, documentación, GitHub, Hugging Face, Hacker News) y capturas de interfaces de escritorio (Ajustes y Explorador de Windows, Wordpad y Paint, además de una interfaz de *harness*). El dataset `BH-Language-AI/cua-harvest-data` es privado. El autor concluye que el sesgo hacia datos web perjudicó el resultado y que el siguiente paso debería ser datos específicos de escritorio, más variados y con casos difíciles extraídos de fallos en producción.

## Capacidades

- Localización de elementos de interfaz (GUI grounding) sobre capturas de pantalla: retorna un punto que debe caer dentro del *bounding box* del elemento objetivo, sin tolerancia.
- Generación de texto multimodal imagen-texto a partir de instrucciones en lenguaje natural.
- Razonamiento sobre estado de pantalla y verificación de disponibilidad o precio de artículos, a partir de la instrucción de ejemplo de la tarjeta.
- Hereda las capacidades de chat multimodal del modelo base Qwen/Qwen3.5-9B, aunque la tarjeta no las detalla.
- Soporte de tool calling, agentes, modo de razonamiento extendido, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Agentes de automatización de escritorio: el adaptador convierte una instrucción tipo «pulsa en Ajustes de red» y una captura en un punto de clic dentro del bbox correcto, con la precisión medida en ScreenSpot-Pro (59,75 % en 4 MP). Es la tarea para la que fue entrenado.
- Verificación de estado de aplicación en pipelines RPA: tras cada acción del agente, se toma una captura y el modelo localiza el siguiente control a pulsar, usando la ventana de 262 768 tokens del modelo base para mantener el historial de pasos e imágenes.
- Control de facturación y formularios: localización de campos concretos en interfaces densas (mismas que las capturas de Wordpad y Windows Explorer usadas en el entrenamiento) para rellenar formularios paso a paso.
- Pruebas de regresión de interfaces en CI: generar predicciones de grounding sobre capturas de referencia y comparar con verdaderos positivos por elemento, sirviendo de señal de detección de cambios de maquetación.
- Investigación en grounding con resolución variable: el repo incluye predicciones por ítem a 4 MP y en resolución nativa sobre ScreenSpot-Pro, útiles para reproducir comparativas entre resoluciones.
- Evaluación de sesgo de datos en CUA: como caso de estudio negativo reproducible, mide cuánto degrada un dataset web-heavy el rendimiento en interfaces de escritorio respecto a Stage-2.
- Etiquetado asistido de datos: el adaptador puede preanotar bboxes de elementos en capturas para acelerar la construcción de datasets de grounding, siempre que se revise a mano.

## Benchmarks y rendimiento

Datos medidos por el autor (ScreenSpot-Pro, `likaixin/ScreenSpot-Pro` rev `210e78d38442`, punto dentro del bbox sin tolerancia):

| Conjunto | Métrica | Resultado |
|---|---|---|
| ScreenSpot-Pro completo, resolución nativa (1 581 ítems) | Exactitud global | 64,71 % (1 023/1 581) |
| ScreenSpot-Pro, resolución nativa, texto | Exactitud | 76,05 % (743/977) |
| ScreenSpot-Pro, resolución nativa, icono | Exactitud | 46,36 % (280/604) |
| Subconjunto de 400 ítems a 4 MP | Exactitud | 64,25 % (257/400); la tarjeta declara 64,5 % (258/400), diferencia de 1 ítem |

Comparativa interna de adaptadores sobre el mismo subconjunto de 400 ítems:

| Adaptador | 2 MP (n=400) | 4 MP (n=400) |
|---|---|---|
| Stage-2 (recomendado) | 51,25 % | 64,5 % |
| Stage-3 (este repo) | 48,5 % | 59,75 % |

Nota importante: el 85,71 % (1 355/1 581) publicado en el DOI `10.5281/zenodo.24732632` corresponde a una cascada de tres modelos (`GAMA-Cascade`, 27B + Indeed-UI-32B + KV-Ground-8B) y no a este adaptador. Las predicciones por ítem están publicadas en `BH-Language-AI/gama-cascade-sspro`.

## Requisitos de hardware

- El adaptador PEFT por separado ocupa 0,5 GB, pero requiere el modelo base Qwen/Qwen3.5-9B, de 9,41 B parámetros.
- VRAM estimada: aproximadamente 18,8 GB en bf16 según la tarjeta; en cuantizaciones de menor precisión no se han publicado mediciones.
- GPU recomendadas: con 18,8 GB en bf16 no cabe en GPUs de 16 GB; cabe en A100 40 GB, H100 80 GB o en dos GPUs consumer de 24 GB si se reparte el modelo con `device_map="auto"`.
- No se han publicado datos de latencia ni throughput.
- Despliegue: el adaptador se carga con `transformers` y `peft`; para vLLM, llama.cpp, Ollama o TGI el autor remite al release fusionado `BH-Language-AI/lumi-vl-8b-cua-merged`, ya que este repo no incluye pesos fusionados ni GGUF.
- El fragmento de uso de la tarjeta carga el adaptador con `AutoModelForCausalLM.from_pretrained` y `device_map="auto"`, `torch_dtype="auto"`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lumi-vl-8b-cua-stage3-4mp` (este) | 9,41 B base + LoRA | 262 768 | ScreenSpot-Pro 59,75 % (400 ítems, 4 MP); 64,71 % en evaluación nativa de 1 581 ítems | Apache-2.0 | Hugging Face, solo adaptador |
| `lumi-vl-8b-cua-stage2` | 9,41 B base + LoRA | 262 768 | 64,5 % (400 ítems, 4 MP); 51,25 % en 2 MP | Apache-2.0 (presumida por la misma familia) | Hugging Face |
| `lumi-vl-8b-cua-merged` | 9,41 B | 262 768 | no disponible | Apache-2.0 | Hugging Face, release fusionado recomendado |
| `GAMA-Cascade` (27B + Indeed-UI-32B + KV-Ground-8B) | cascada de tres modelos | no disponible | 85,71 % (1 355/1 581), ScreenSpot-Pro | véase la tarjeta de cada modelo | Hugging Face (`gama-cascade-sspro`), predicciones publicadas |
| Qwen/Qwen3.5-9B | 9,41 B | 262 768 | no disponible para grounding de GUI | Apache-2.0 | Hugging Face, modelo base |

## Limitaciones y advertencias

- Estado experimental y reemplazado por `lumi-vl-8b-cua-merged`; el autor desaconseja explícitamente su uso en producción. Este repo se conserva solo para reproducibilidad.
- Rinde peor que Stage-2 a todas las resoluciones medidas (59,75 % frente a 64,5 % a 4 MP), de modo que no debe elegirse como adaptador por defecto de la familia.
- El repo no contiene pesos fusionados ni GGUF: requiere descargar el modelo base Qwen/Qwen3.5-9B y aplicar la LoRA. La carga debe hacerse con `peft`, no como un modelo autocontenido.
- El resultado global desglosado muestra una brecha grande entre texto (76,05 %) e iconos (46,36 %), por lo que el grounding de iconos sin etiqueta es poco fiable.
- La cifra de 85,71 % de ScreenSpot-Pro corresponde a la cascada `GAMA-Cascade`, no a este adaptador; no debe atribuirse a un único modelo de 8 B.
- La evaluación exige que el punto caiga dentro del bbox sin tolerancia, lo que penaliza predicciones visualmente razonables que se caen por uno o dos píxeles.
- Existen réplicas en GitCode/AtomGit, CSDN y sitios similares que no se actualizan; la única versión oficial es el repo de Hugging Face (incluye una corrección de tokenizer del 5 de diciembre de 2026 que puede faltar en los espejos).
- Licencia Apache-2.0 sobre un modelo base Apache-2.0; no se declaran restricciones adicionales de uso comercial.
- No se han publicado datos sobre idiomas soportados, sesgos ni tasas de alucinación; el ejemplo de la tarjeta está en una lengua distinta del castellano y no hay evidencia publicada de rendimiento multilingüe.
- El dataset de entrenamiento es privado, por lo que la composición exacta y posibles sesgos de dominio no son auditables.

## Enlaces

- Repo Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-stage3-4mp
- Release fusionado recomendado: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-merged
- Cascada de referencia y predicciones: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones nativas (1 581 ítems): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones a 4 MP (400 ítems): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark CUA y metodología: https://github.com/gamai-io/cua
- DOI del benchmark: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas (`gama-mandate` 1.0.58): https://doi.org/10.5281/zenodo.24732646
- Dataset de entrenamiento (privado): `datasets/BH-Language-AI/cua-harvest-data`
