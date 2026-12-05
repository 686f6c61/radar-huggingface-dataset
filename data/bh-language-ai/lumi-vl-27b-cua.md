# BH-Language-AI/lumi-vl-27b-cua

## Resumen

LUMI-VL-27B-CUA es un adaptador LoRA sobre el modelo denso Qwen3.5-27B (27,8B parámetros) desarrollado por BH-Language-AI, especializado en GUI grounding para aplicaciones de escritorio. Su función concreta es localizar un elemento de interfaz descrito en lenguaje natural dentro de una captura de pantalla y devolver sus coordenadas normalizadas en el rango 0-1000, lo que lo convierte en el componente perceptivo de un sistema de computer-use.

El modelo resuelve el problema del grounding visual fino en entornos de escritorio profesionales, donde los elementos pueden ser iconos sin texto, controles densos o menús anidados. Se entrena sobre GroundCUA (408.000 pares de escritorio profesionales) más un 15 % de pares propios de accesibilidad de Windows, mediante LoRA r64/α128 en bf16 sobre 8 GPUs MI250X del clúster LUMI-G.

Su relevancia actual radica en que ofrece un rendimiento medido y reproducible sobre el protocolo oficial de ScreenSpot-Pro con las 1.581 anotaciones completas: 71,73 % en un solo paso y 78,05 % con una segunda pasada de zoom al 50 %. El repositorio se mantiene por reproducibilidad de resultados antiguos; el autor redirige a un sistema en cascada de tres modelos para los resultados agregados más recientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3.5-27B) con adaptador LoRA r64/α128 |
| Parametros totales | 27,8B (modelo base); el adaptador LoRA añade un porcentaje no especificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado y evaluado en bf16; el adaptador es compatible con las cuantizaciones del base, no verificadas) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (adaptador PEFT); el base en safetensors |
| Pipeline | image-text-to-text |
| Resolucion de imagen | Hasta 1e8 max_pixels, smart_resize factor 32 |
| Salida | Coordenadas normalizadas 0-1000 vía tool call JSON |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-27B, un transformer denso multimodal de 27,8B parámetros que procesa imagen y texto. La contribución del adaptador es un LoRA de rango 64 y alpha 128 en bf16, entrenado con DDP sobre 8 GPUs AMD MI250X (LUMI-G). El entrenamiento consistió en 320 pasos de optimizador con acumulación 2 y 8 GPUs, lo que equivale a aproximadamente 5.100 muestras, con learning rate 1e-6 y resolución de 2 MP.

Los datos de entrenamiento combinan GroundCUA (408.000 pares de escritorio profesionales) con un 15 % de pares de accesibilidad de Windows generados por el propio autor. El objetivo es una llamada a herramienta `computer_use` con acción `left_click` y coordenadas en escala 0-1000. No se menciona RLHF ni DPO; el ajuste es supervisado sobre pares instrucción-coordenada. Una innovación operativa destacable es la estrategia de dos pasadas con zoom: la segunda pasada recorta el 50 % central alrededor de la primera predicción y reescala el recorte al tamaño original con BICUBIC, lo que aporta +6,3 pp frente a los +2,5 pp que se obtienen sin ese reescalado.

## Capacidades

- GUI grounding en aplicaciones de escritorio: localiza el elemento solicitado y devuelve coordenadas normalizadas 0-1000.
- Soporte de tool calling mediante el esquema `computer_use` con acción `left_click` y parámetro `coordinate`.
- Grounding sobre texto de interfaz (menús, etiquetas, botones) con 87,1 % de acierto en el subconjunto de texto de ScreenSpot-Pro.
- Grounding sobre iconos sin texto con 63,4 % de acierto, la principal fuente de error.
- Comprensión de instrucciones en bosnio, croata, serbio e inglés.
- Capacidad de dos pasadas con zoom para refinar la predicción (+6,3 pp).
- Modo de evaluación greedy con prompt de tool call, sin necesidad de verificación posterior.
- No entrena sobre ScreenSpot-Pro, por lo que no hay contaminación del conjunto de test.

## Casos de uso

- Automatización de tareas de escritorio: un agente recibe una instrucción como "abre el menú de exportación" y el modelo devuelve el punto exacto donde hacer clic, integrándose en un bucle de control de ratón.
- Testing de interfaces de usuario: dado un listado de elementos esperados en una pantalla, el modelo localiza cada uno para validar que la UI renderiza correctamente en distintas resoluciones y temas.
- Asistentes de accesibilidad: para usuarios con dificultades motoras, el modelo traduce una descripción verbal del control deseado a una coordenada concreta sobre la que actuar.
- RPA sobre aplicaciones legacy: en entornos Windows sin API accesible, el grounding visual permite automatizar flujos que de otro modo requerirían macros frágiles basadas en posición fija.
- Generación de datasets de grounding: el modelo puede etiquetar capturas de pantalla con coordenadas para entrenar modelos más pequeños o aumentar datos de accesibilidad.
- Soporte remoto asistido: un técnico describe el botón a pulsar y el sistema resalta la coordenada devuelta por el modelo sobre la pantalla compartida del usuario.
- Agentes multi-paso en cascada: como primer eslabón de un sistema de computer-use, el modelo propone el candidato inicial y un modelo verificador o un segundo modelo de mayor precisión refina la decisión.

## Benchmarks y rendimiento

Evaluación con el harness oficial `likaixin2000/ScreenSpot-Pro-GUI-Grounding` (ruta Qwen3-VL), max_pixels nativo de 1e8, smart_resize factor 32, decodificación greedy, prompt de tool call, métrica point-in-bbox inclusiva sin tolerancia, sobre las 1.581 anotaciones completas.

| Modo | Avg | Texto (977) | Icono (604) | Fallos de parseo |
|---|---|---|---|---|
| Sin zoom | 71,73 % | 83,0 % | 53,5 % | 0 |
| Con zoom 50 % (2 pasadas, reescalado al original) | 78,05 % | 87,1 % | 63,4 % | 0 |

Comparativa con valores publicados en el mismo harness:

| Modelo | Avg | Texto | Icono |
|---|---|---|---|
| Cascada Indeed-UI-32B + KV-Ground-8B | 85,1 | 92,1 | 73,8 |
| Indeed-UI-32B + zoom-in | 82,73 | 90,4 | 70,4 |
| Indeed-UI-8B + zoom-in | 80,96 | 89,9 | 66,6 |
| KV-Ground-8B + zoom | 80,5 | 90,0 | 65,2 |
| Este modelo + zoom 50 % | 78,05 | 87,1 | 63,4 |

La diferencia frente al mejor modelo de 8B es de 2,9 pp, concentrada casi por completo en los iconos. El autor reporta además que un zoom del 35 % en una sola pasada da 75,55 % (683 muestras) y que dos niveles de zoom empeoran el resultado (73,86 % sobre 528 muestras). El oráculo@8 alcanza 84,5 %, pero el selector YES/NO no captura esa ganancia.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 56 GB solo para los pesos del base de 27,8B, más overhead de activaciones y del procesador de imagen; en la práctica se requiere una GPU de 80 GB o sharding multi-GPU.
- Cuantización a 8 bits: alrededor de 28-30 GB, viable en una A100 40 GB o en dos RTX 4090.
- Cuantización a 4 bits: alrededor de 15-16 GB, cabe en una RTX 4090 de 24 GB, aunque el autor no publica evaluaciones en cuantizado.
- GPUs recomendadas: A100 80 GB, H100 80 GB, MI250X (usada en entrenamiento) para bf16; RTX 4090 o A6000 en configuraciones cuantizadas.
- Despliegue: transformers con `AutoModelForImageTextToText` + `PeftModel`, `trust_remote_code=True`, `device_map="auto"`. No se documentan recetas para vLLM, TGI, llama.cpp ni Ollama; el adaptador PEFT requeriría fusión previa para la mayoría de esos motores.
- Latencia y throughput: no disponibles. La evaluación usa dos pasadas por muestra en el modo con zoom, lo que duplica el coste de inferencia respecto al modo de una pasada.
- El procesador de imagen debe configurarse con `max_pixels = 10**8` para reproducir los resultados nativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-Pro (avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMI-VL-27B-CUA (este) | 27,8B denso + LoRA | No disponible | 78,05 % (con zoom) | Apache-2.0 | Hugging Face |
| Indeed-UI-8B | 8B | No disponible | 80,96 % (con zoom) | No disponible en la información | Referenciado en la model card |
| KV-Ground-8B | 8B | No disponible | 80,5 % (con zoom) | No disponible en la información | Referenciado en la model card |
| Indeed-UI-32B | 32B | No disponible | 82,73 % (con zoom) | No disponible en la información | Referenciado en la model card |

El modelo compite en la misma categoría de GUI grounding de escritorio, pero rinde por debajo de alternativas de 8B en el promedio, con la brecha concentrada en iconos. La ventaja diferencial es la licencia Apache-2.0 explícita y la reproducibilidad completa de predicciones y scorer.

## Limitaciones y advertencias

- Los iconos sin texto son el punto débil medido: 63,4 % frente a 87,1 % en texto.
- Dos niveles de zoom empeoran el resultado (73,86 %); el zoom del 35 % en una pasada también es inferior al 50 %.
- La selección de K candidatos con verificador YES/NO no aporta ganancia cuando la predicción base es buena, porque las puntuaciones se saturan.
- El modelo solo devuelve la acción `left_click`; no cubre arrastrar, escribir, scroll ni doble clic en el esquema documentado.
- Idiomas limitados a bosnio, croata, serbio e inglés; no se declara soporte de castellano.
- El repositorio se mantiene por reproducibilidad y el autor redirige a la cascada `gama-cascade-sspro` para los resultados agregados actuales; conviene no confundir las cifras individuales con las del sistema completo.
- Riesgo de alucinación de coordenadas cuando el elemento no existe o la instrucción es ambigua: el prompt del autor instruye a adivinar el punto más probable, lo que puede producir clics erróneos silenciosos.
- No se han publicado evaluaciones en cuantización, latencia ni throughput; el despliegue en producción requiere medición propia.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-27B debe verificarse por separado en cuanto a sus términos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-27b-cua
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Cascada de resultados actuales: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones y scorer: https://github.com/gamai-io/cua
- Predicciones individuales: https://github.com/gamai-io/cua/tree/main/predictions
- Harness de evaluación: https://github.com/likaixin2000/ScreenSpot-Pro-GUI-Grounding
- DOI del benchmark: https://doi.org/10.5281/zenodo.24732632
