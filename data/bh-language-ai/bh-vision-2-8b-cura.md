# BH-Language-AI/bh-vision-2-8b-cura

## Resumen

BH-Vision-2-8B-CURA es un adaptador LoRA de tipo vision-language orientado a computer-use, desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B. El modelo resuelve el problema de convertir una captura de pantalla más una intención textual en una llamada a herramienta en JSON estricto que un ejecutor puede interpretar directamente (tap, click, type, scroll). Es la segunda generación de la familia BH-Vision: la primera se centraba en documentos, OCR y tablas, mientras que esta generación se presenta como un agente que pulsa y desplaza la interfaz.

El adaptador tiene un tamano de repositorio de 0,5 GB (LoRA r64 de aproximadamente 465 MB) y se distribuye bajo licencia Apache-2.0. La denominación comercial es 8B, aunque el modelo base declarado es Qwen3.5-9B, por lo que la cifra de parámetros del adaptador no coincide estrictamente con la del modelo subyacente. Soporta cuatro idiomas: bosnio, croata, serbio e inglés.

Su relevancia actual radica en que ataca el problema del GUI-grounding y la ejecución de acciones sobre interfaces reales, un componente crítico para agentes de automatización de escritorio y navegador. El autor publica resultados medidos con procedimiento de producción (thinking desactivado, 4 MP) y ofrece ficheros de predicción por ítem para auditoría, lo que facilita la evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language sobre Qwen3.5-9B (encoder visual Qwen3.5-VL + LLM) con adaptador LoRA r64 |
| Parametros totales | no disponible (modelo base Qwen3.5-9B; adaptador LoRA de ~465 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el adaptador puede combinarse con el base en bfloat16) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder visual de Qwen3.5-VL con el LLM Qwen3.5-9B, sobre el que se aplica un adaptador LoRA de rango 64. El flujo es: captura de pantalla de 2-4 MP más instrucción textual, el encoder visual procesa la imagen, el LLM genera un JSON de acción y un ejecutor lo aplica (tap, click, type, scroll), produciendo una nueva captura que realimenta el bucle. La inferencia se realiza con thinking desactivado, resolución de 4 MP, salida JSON estricta y coordenadas normalizadas en el rango 0-1000.

El entrenamiento se llevó a cabo en LUMI-G (8×MI250X) el 24 de noviembre de 2026, con 4.165 pantallas recolectadas, learning rate 2e-6 y 200 pasos, inicializando desde el adaptador de la etapa 2 (lumi-vl-8b-cua). La distribución de acciones de entrenamiento es muy desigual: tap 3.639, click 623, scroll 355 y type 76 muestras. Esa escasez de datos para type y click derecho explica las debilidades observadas en la model card.

## Capacidades

- Generación de acciones GUI en JSON estricto a partir de captura de pantalla e intención textual.
- Grounding visual: localización de elementos de interfaz con coordenadas normalizadas 0-1000.
- Acción `tap` estable, heredada de la etapa 2 de grounding.
- Acción `scroll` aprendida, con 100 % de acierto en 14 muestras de su evaluación interna.
- Acción `click` con posición estimada, aunque el campo `button` a menudo no se emite.
- Acción `type` débil (0 % en su evaluación), limitada por solo 76 muestras de entrenamiento.
- Salida JSON válida en el 100 % de los casos evaluados.
- Soporte multilingüe en bosnio, croata, serbio e inglés.
- No se documentan capacidades de tool calling genérico, agentes multi-paso fuera del bucle CUA, audio ni modo thinking.

## Casos de uso

- Automatización de tareas de escritorio repetitivas: el modelo recibe una captura y una instrucción como "abre el menú de ajustes" y devuelve un `tap` con coordenadas que un ejecutor aplica, reduciendo la necesidad de selectores frágiles.
- Testing de interfaces gráficas: integrado en pipelines de QA, puede generar acciones sobre una aplicación y verificar visualmente el resultado en cada iteración del bucle screenshot-acción.
- Asistentes de accesibilidad: traduce instrucciones en lenguaje natural a acciones concretas sobre la pantalla, útil para usuarios con dificultades motoras que operan mediante comandos de voz.
- RPA (automatización robótica de procesos) sobre aplicaciones legacy sin API: al basarse en visión, funciona sobre interfaces que no exponen endpoints programáticos.
- Navegación web guiada por agente: combinado con un ejecutor de navegador, permite desplazar páginas (`scroll`) y pulsar elementos identificados visualmente.
- Soporte en idiomas del sudeste europeo: cubre bosnio, croata y serbio, lo que permite desplegar agentes de interfaz en mercados donde los modelos generalistas tienen menor cobertura.
- Recolección de datos de interacción: el bucle CUA puede usarse para generar trazas de acciones etiquetadas que alimenten posteriores entrenamientos.

## Benchmarks y rendimiento

| Test | Baseline (Stage-2) | actions-v1 | Delta |
|---|---|---|---|
| ScreenSpot-Pro (593 de 4.743, 26 apps) | 67,28 % | 66,10 % | −1,18 pp (< 1 SE) |
| ScreenSpot-Pro completo (1.581 items, resolución nativa) | no disponible | 64,71 % (1.023/1.581) | no disponible |
| ScreenSpot-Pro texto (nativo) | no disponible | 76,05 % (743/977) | no disponible |
| ScreenSpot-Pro icono (nativo) | no disponible | 46,36 % (280/604) | no disponible |
| ScreenSpot-Pro 400 items @ 4 MP | no disponible | 64,25 % (257/400) | no disponible |
| Validez JSON | 100 % | 100 % | = |
| `scroll` (evaluación propia) | no disponible | 100 % (14/14) | nueva |
| `tap` bajo prompt de acción | no disponible | 16,7 % como `tap` (resto `click`, semánticamente equivalente) | no disponible |
| `click` (posición) | no disponible | posición estimada, `button` no emitido | débil |
| `type` | no disponible | 0 % | débil |

El ScreenSpot-Pro completo del modelo Stage-2 publicado alcanza 67,05 % (4.743 items, thinking activado). La model card indica que el benchmark de GUI-grounding de la línea computer-use se publica con predicciones por ítem y scorer, con un resultado de 1.355/1.581 = 85,71 % para el conjunto `cua` (DOI 10.5281/zenodo.24732632), aunque no queda claro en el texto si ese 85,71 % corresponde a este modelo o a otro de la línea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al cargar Qwen3.5-9B en bfloat16 más el adaptador LoRA, se requiere un mínimo aproximado de 18-20 GB, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: A100, H100 para despliegue en producción; el entrenamiento se realizó en 8×MI250X (LUMI-G).
- GPU de consumo: no se documenta; un modelo de 9B en bf16 probablemente no cabe en GPUs de 16 GB sin cuantización, y no se ofrecen pesos cuantizados.
- Opciones de despliegue: transformers con PEFT (procedimiento documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Formato |
|---|---|---|---|---|---|
| BH-Vision-2-8B-CURA | base 9B + LoRA | no disponible | 66,10 % (593 items) / 64,71 % (1.581 items) | Apache-2.0 | safetensors (PEFT) |
| Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible | safetensors |
| lumi-vl-8b-cua (Stage-2) | base 9B + LoRA | no disponible | 67,28 % (593 items) | no disponible | safetensors (PEFT) |

No se dispone de datos de otros modelos de computer-use comparables en la información proporcionada.

## Limitaciones y advertencias

- Las acciones están limitadas por los datos: `type` (76 muestras) y click derecho (86) son demasiado escasos frente a 3.639 taps. El autor estima que se necesitan aproximadamente 10 veces más datos para esas acciones.
- `type` obtiene 0 % en la evaluación interna; no es fiable para producción.
- `click` estima la posición pero a menudo no emite el campo `button`.
- El grounding se mantiene en el nivel de la etapa 2, con una caída de 1,2 pp dentro del ruido; el autor recomienda usar el prompt de Stage-2 para grounding y añadir acciones solo cuando sea necesario.
- Riesgo de alucinación en coordenadas no cuantificado; la evaluación usa regla estricta (el punto debe caer dentro del bbox, sin tolerancia).
- Cobertura lingüística limitada a bs, hr, sr, en.
- Los espejos en GitCode, AtomGit y CSDN no se actualizan; la única versión oficial es la de Hugging Face, y las correcciones (por ejemplo, el tokenizer del 2026-12-05) pueden faltar en los espejos.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-9B antes de desplegar en producción.
- La discrepancia entre el nombre comercial (8B) y el modelo base (9B) debe tenerse en cuenta al planificar requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-2-8b-cura
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo Stage-2 de grounding: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Colección BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Predicciones ScreenSpot-Pro nativo (1.581 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones ScreenSpot-Pro 4 MP (400 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- DOI del benchmark de GUI-grounding: https://doi.org/10.5281/zenodo.24732632
- Repositorio del benchmark: https://github.com (URL truncada en la model card)
