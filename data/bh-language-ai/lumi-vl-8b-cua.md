# BH-Language-AI/lumi-vl-8b-cua

## Resumen

LUMI-VL-8B-CUA es un adaptador LoRA de tipo vision-language especializado en GUI grounding para aplicaciones de escritorio, desarrollado por BH-Language-AI. Se construye sobre el modelo base Qwen/Qwen3.5-9B y su tarea concreta es localizar un elemento de la interfaz descrito en lenguaje natural dentro de una captura de pantalla, devolviendo coordenadas normalizadas en el rango 0-1000. El resultado se emite en un formato JSON con una llamada de herramienta `tap`, pensado para integrarse directamente en agentes de computer-use.

La relevancia del modelo reside en su enfoque medido y reproducible: el autor publica resultados por ítem sobre ScreenSpot-Pro con el protocolo oficial (punto dentro del bbox, sin tolerancia), y documenta que la mayor parte de la mejora no proviene del entrenamiento adicional sino del zoom en inferencia (recorte del 50 % y cascada al 25 %). El adaptador aporta aproximadamente +0,6 pp sobre los pesos base, mientras que el zoom añade +5,0 pp.

El nombre comercial indica "8b", pero el modelo base real es Qwen3.5-9B. El repositorio contiene únicamente el adaptador LoRA (0,5 GB, formato safetensors con PEFT), no los pesos completos, por lo que requiere descargar el modelo base para su uso. La licencia es Apache-2.0 tanto para la base como para el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3.5-9B) con adaptador LoRA r64 / α128 sobre atención y MLP |
| Parametros totales | No disponible (adaptador LoRA sobre base de 9B; el repo solo contiene el adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado y evaluado en bf16; el adaptador es compatible con el ecosistema PEFT) |
| Idiomas soportados | bs, hr, sr, en (bosnio, croata, serbio, inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un modelo vision-language de tipo image-text-to-text. El entrenamiento consiste en un LoRA de rango 64 y alpha 128 aplicado a las capas de atención y MLP, en precisión bf16, ejecutado sobre LUMI-G (8×MI250X). La fase documentada es una Stage-2 sobre 4.165 capturas de pantalla de escritorio propias (aplicaciones Windows, resolución 1280×720, entrada a 2 MP). El modelo se entrenó sin modo de razonamiento y exige `enable_thinking=False` en inferencia; las etiquetas think deben desactivarse obligatoriamente.

El formato de respuesta entrenado es `{"tool":"tap","args":{"x":<0-1000>,"y":<0-1000>}}`, con coordenadas normalizadas. La evaluación se realizó a resolución nativa (`max_pixels ≈ 1e8`, sin reescalado), decodificación greedy y `max_new_tokens=32`. El autor documenta experimentos negativos relevantes: añadir 13,2M pares de GUI web (Aria-UI) degradó el resultado a 61,9 % (−7 pp), y 408k pares profesionales de escritorio (GroundCUA) dieron 67,5 %, sin ganancia sobre la Stage-2.

## Capacidades

- GUI grounding en aplicaciones de escritorio: localiza el elemento solicitado y devuelve coordenadas normalizadas 0-1000.
- Salida estructurada en JSON con llamada de herramienta `tap`, lista para pipelines de agentes.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte multilingüe limitado a bosnio, croata, serbio e inglés.
- Inferencia con zoom iterativo (recorte del 50 % y cascada al 25 %) para mejorar la precisión, con script `zoom_cascade.py` incluido.
- No soporta modo de razonamiento: el thinking debe estar desactivado.
- No se documentan capacidades de tool calling general, agentes multi-paso autónomos, audio ni otras modalidades más allá de imagen y texto.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo localiza botones y campos por descripción en lenguaje natural y devuelve coordenadas que un framework de test puede usar para generar clics sintéticos en aplicaciones Windows.
- Agentes de computer-use de escritorio: integrado como módulo de grounding dentro de un agente mayor que planifica acciones; el formato JSON `tap` encaja directamente en el bucle de ejecución del agente.
- Asistentes de accesibilidad: traducir instrucciones verbales ("pulsa Guardar") en coordenadas sobre la pantalla para usuarios con dificultades motoras, con la limitación de que los iconos sin texto son el punto débil del modelo.
- RPA de escritorio: sustituir selectores frágiles basados en coordenadas fijas por grounding semántico que se adapta a cambios de disposición de la interfaz.
- Extracción de elementos en capturas de pantalla para documentación técnica o generación de guías paso a paso, aprovechando el zoom en cascada para elementos pequeños.
- Evaluación comparativa de modelos de grounding: el repositorio publica predicciones por ítem en formato JSONL, útil como referencia reproducible en investigación sobre ScreenSpot-Pro.
- Automatización de flujos en aplicaciones de escritorio con múltiples pasos, donde un orquestador externo encadena llamadas al modelo con capturas sucesivas.

## Benchmarks y rendimiento

Resultados en ScreenSpot-Pro con protocolo oficial (punto dentro del bbox sin tolerancia, resolución nativa, greedy, `enable_thinking=False`). El shard dev de 593 ítems corresponde a 4.743 anotaciones / 1.581 imágenes / 26 aplicaciones:

| Modo | Precisión | Texto | Icono |
|---|---|---|---|
| Single-shot | 65,8 % | 75,7 % | 50,2 % |
| + zoom (recorte 35 %) | 69,5 % | 79,6 % | 53,7 % |
| + zoom (recorte 50 %) | 69,8 % | 80,4 % | 53,2 % |
| + cascada zoom (50 % → 25 %) | 70,8 % | 81,8 % | 53,7 % |

Medición independiente sobre el test completo de ScreenSpot-Pro (1.581 ítems, revisión `210e78d38442`), resolución nativa: 64,71 % (1.023/1.581), texto 76,05 % (743/977), icono 46,36 % (280/604). Sobre los mismos 400 ítems a 4 MP: 64,25 % (257/400), frente al 64,5 % (258/400) que declara la tarjeta del modelo, con una diferencia de un solo ítem.

Comparación con el modelo base y otras variantes sobre los mismos ítems:

| Modelo | Resultado |
|---|---|
| Qwen3.5-9B stock (proveedor) | 65,2 % |
| Este adaptador (Stage-2, sin zoom) | ~+0,6 pp sobre la base |
| Qwen3.5-27B zero-shot | 64,3 % |
| Indeed-UI-32B | 61,8 % |
| Qwen3.5-122B-A10B (LoRA, mismos datos) | 41 % |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB; los pesos completos corresponden al modelo base Qwen3.5-9B, que debe descargarse aparte.
- Inferencia en bf16 del base de 9B: VRAM estimada en torno a 18-20 GB, más el overhead del procesador de imagen a resolución nativa (`max_pixels = 1e8`), que puede ser significativo en memoria de activaciones.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) es la opción más realista en bf16, y RTX 3090 (24 GB) al límite.
- Cuantización a 8 bits o 4 bits del base permitiría ajustar en GPUs de 12-16 GB, aunque el autor no publica mediciones de precisión con cuantización.
- Despliegue: transformers + peft (flujo documentado con `AutoProcessor`, `AutoModelForImageTextToText` y `PeftModel`); el script `zoom_cascade.py` del repo implementa el zoom en cascada. No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama para este adaptador.
- Latencia y throughput: no disponibles. El zoom en cascada multiplica por tres el número de inferencias por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMI-VL-8B-CUA | Base 9B + LoRA r64 | No disponible | 65,8 % single-shot / 70,8 % con cascada (593 ítems) | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3.5-9B stock | 9B | No disponible | 65,2 % (proveedor) | Apache-2.0 | Hugging Face |
| Indeed-UI-32B | 32B | No disponible | 61,8 % | No disponible | No disponible |
| Qwen3.5-27B zero-shot | 27B | No disponible | 64,3 % | Apache-2.0 (base) | Hugging Face |
| GAMA-Cascade (sistema de 3 modelos) | 27B + 32B + 8B | No disponible | 85,71 % (1.355/1.581) | No disponible | Hugging Face (repo separado) |

## Limitaciones y advertencias

- Los iconos son el punto débil: 46-54 % de precisión frente a 76-82 % en texto; los iconos sin texto concentran la mayoría de errores.
- Los modelos más grandes no mejoran en esta tarea: Qwen3.5-122B-A10B con los mismos datos cayó al 41 %.
- Los datos web degradan el rendimiento: 13,2M pares de Aria-UI bajaron el resultado a 61,9 % (−7 pp).
- El thinking debe desactivarse obligatoriamente (`enable_thinking=False`); el modelo se entrenó sin modo de razonamiento.
- Los resultados de la tarjeta principal se midieron sobre el shard dev de 593 ítems; el test completo de 4.743 anotaciones no se repitió para esta tarjeta, y la medición independiente completa da 64,71 %, ligeramente por debajo del 65,8 % del shard.
- El modelo es un adaptador LoRA: no funciona de forma autónoma sin descargar Qwen3.5-9B y aplicar PEFT.
- Cobertura lingüística limitada a bosnio, croata, serbio e inglés; el prompt del sistema de ejemplo está en serbio.
- Riesgo de alucinación de coordenadas en interfaces no representadas en los 4.165 screenshots de entrenamiento (aplicaciones Windows a 1280×720).
- Los espejos en GitCode/AtomGit y CSDN no se actualizan; solo la versión de Hugging Face es la oficial (incluye la corrección del tokenizer del 2026-12-05).
- El 85,71 % publicado corresponde a la cascada de tres modelos (GAMA-Cascade), no a este modelo; no debe atribuirse a esta tarjeta.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de la cascada GAMA-Cascade: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones nativas completas (1.581 ítems): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones a 4 MP (400 ítems): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Dataset ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro (revisión `210e78d38442`)
