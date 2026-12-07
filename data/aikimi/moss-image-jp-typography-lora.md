# Aikimi/MOSS-Image-JP-Typography-LoRA

## Resumen

MOSS-Image-JP-Typography-LoRA es un adaptador LoRA experimental para el modelo de generación de imágenes OpenMOSS-Team/MOSS-Image-SFT, desarrollado por el usuario Aikimi. Su objetivo es mejorar la representación de tipografía japonesa en imágenes generadas, con especial énfasis en texto vertical, maquetación multicolumna y composición de caracteres verticales dentro de una misma celda (縦中横, tate-chū-yoko), problemas notoriamente difíciles para los modelos de difusión de texto a imagen.

El adaptador no es un modelo autónomo: se aplica sobre los pesos congelados de MOSS-Image-SFT y modifica 252 proyecciones (q, k, v, o, ffn_up_gate, ffn_down) en 42 bloques con rank 16 y alpha 16. Se entrenó con 1.000 imágenes sintéticas en japonés más 450 salidas sin procesar del modelo base, y se distribuye bajo licencia Apache 2.0 con un tamaño de repositorio de 0,1 GB.

La relevancia de esta ficha radica en su honestidad metodológica: el autor publica una evaluación sobre 52 casos no vistos que muestra mejoras claras en texto largo multicolumna (CER de pantalla completa de 3,063 a 1,084) pero también degradaciones en texto horizontal, vertical simple y retención de fondos. Es, por tanto, una herramienta de investigación acotada, no una solución de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion (flow matching) MOSS-Image-SFT |
| Parametros totales | no disponible (adaptador LoRA, repositorio de 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no especificado en la model card; el autor cita int8 y w4a8 para el modelo base en ComfyUI |
| Idiomas soportados | japones (ja); el modelo base admite otros idiomas no detallados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / formato de pesos compatible con ComfyUI (claves por proyeccion); no compatible con load_lora_weights estandar de Diffusers |

## Arquitectura y entrenamiento

El adaptador se inyecta en los 42 bloques del transformer de difusión del modelo base, afectando a las proyecciones de atención (q, k, v, o) y a las de la red feed-forward (ffn_up_gate, ffn_down), con un total de 252 proyecciones modificadas. Se usa rank 16 y alpha 16. El VAE y el codificador de texto (un modelo de 9B parámetros) permanecen congelados y se precalculan sus representaciones. El entrenamiento emplea AdamW8bit con weight decay 0,01, learning rate máximo 5e-5, 60 pasos de warmup con decaimiento coseno y logit-normal shift 5.

El conjunto de entrenamiento consta de 1.000 imágenes sintéticas en japonés (300 de texto horizontal largo, 300 de texto vertical multicolumna, 200 de tate-chū-yoko y 200 de titulares cortos y kanji), con longitudes de texto de 15 a 54 caracteres, más 500 descripciones en lenguaje natural y 500 con formato JSON Layout. A ello se añaden 450 salidas sin procesar del modelo SFT congelado, con una proporción de retención de 450/1.450 (31,03%). La función de pérdida de flow matching pondera con 1,0 el interior de la rejilla latente y con 0,12 el exterior de las regiones de texto, mientras que las imágenes de retención usan peso 1,0 en toda la superficie. Los fondos sintéticos se generaron con el SFT congelado (200 para entrenamiento, 4 para desarrollo) registrando los rectángulos de colocación del texto. La selección de checkpoint comparó 725 y 1.450 pasos con cuatro intensidades, exigiendo umbrales de retención de fondos (CLIP ≥ 0,90 y DINOv2 ≥ 0,85 en dos fotos; medias de CLIP ≥ 0,88 y DINOv2 ≥ 0,80 en ocho pruebas japonesas).

## Capacidades

- Generación de texto a imagen con tipografía japonesa, incluyendo texto horizontal y vertical.
- Composición de texto vertical multicolumna con orden de columnas de derecha a izquierda.
- Soporte parcial de tate-chū-yoko (dos dígitos en horizontal dentro de una celda vertical); funciona en algunos casos ("29秒", "18日") y falla en otros ("25日", "35分", "42巻").
- Generación de titulares cortos y kanji con menor tasa de adornos extra en algunos casos.
- Composición mediante JSON Layout para posicionar cadenas de texto en coordenadas concretas.
- Integración con ComfyUI mediante flujos de trabajo JSON proporcionados (horizontal, vertical y layout).
- Ejecución mediante script de Diffusers (generate.py) con pesos en formato ComfyUI.
- No dispone de tool calling, capacidades de agente, visión de entrada, audio ni modo de razonamiento; es exclusivamente un adaptador de generación de imágenes.

## Casos de uso

- Investigación en tipografía generativa japonesa: permite reproducir el experimento de mejora de CER en texto largo multicolumna y comparar con el modelo base bajo las mismas semillas y prompts, tal como documenta el autor con 52 casos.
- Prototipado de carteles y banners con texto vertical: el flujo de ComfyUI vertical reproduce frases como "雨がやむまで" y "ここで待とう。" en columnas separadas, útil para maquetas de diseño editorial.
- Pruebas de concepto de señalética y rótulos en japonés: el flujo horizontal genera titulares como "夏の途中下車", aunque el autor advierte de la aparición de caracteres extra en los bordes.
- Evaluación comparativa de adaptadores LoRA en difusión: la model card incluye métricas CER por suite, CLIP, DINOv2 y LPIPS que sirven como referencia metodológica para otros investigadores.
- Docencia y divulgación sobre límites de los modelos de difusión: los ejemplos de fallo documentados (desaparición de figuras, adición de columnas no solicitadas) ilustran de forma concreta los modos de error de la tipografía generada.
- Integración en pipelines de ComfyUI para experimentos controlados: los JSON de flujo fijan intensidad de modelo 0,7 y de CLIP 0, y permiten iterar sobre seeds y prompts con resultados reproducibles.

## Benchmarks y rendimiento

Datos de la evaluación del autor sobre 52 casos no vistos, comparando SFT frente a LoRA con intensidad 0,7 (CER menor es mejor; la métrica de pantalla completa puede superar 1 cuando hay caracteres sobrantes):

| Suite | CER pantalla completa SFT → LoRA | CER region de texto SFT → LoRA | Coincidencia exacta pantalla | Coincidencia exacta region |
|---|---:|---:|---:|---:|
| A (horizontal) | 4,853 → 4,868 | 0,647 → 1,147 | 2/12 → 2/12 | 3/12 → 3/12 |
| B (vertical) | 10,370 → 10,630 | 3,274 → 4,151 | 0/12 → 1/12 | 1/12 → 1/12 |
| C (JSON Layout) | 12,227 → 9,932 | 0,114 → 0,091 | 1/8 → 0/8 | 5/8 → 4/8 |
| D (retencion ingles/chino) | 13,357 → 11,607 | 0,071 → 4,786 | 1/4 → 0/4 | 3/4 → 2/4 |
| E (texto largo multicolumna) | 3,063 → 1,084 | 0,599 → 0,439 | 0/12 → 1/12 | 0/12 → 0/12 |
| Total | 6,056 → 4,724 | 0,960 → 1,384 | 4/48 → 4/48 | 12/48 → 10/48 |

Métricas de similitud entre pares SFT/LoRA con la misma semilla (52 pares): CLIP 0,929 en pantalla completa y 0,932 en fondo sin texto; DINOv2 0,835 y 0,820; LPIPS AlexNet 0,257 y 0,240. En la suite D, la degradación del CER de región de texto se atribuye casi por completo a un caso ("RIVER TRAIL"), donde el detector CRAFT extendió la región a un párrafo pseudoinglés (errores de 0 a 133). En las 44 pruebas japonesas, la sustitución de glifos japoneses por simplificados chinos fue de 0/41 tanto en SFT como en LoRA. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM: el autor indica una A100 de 40 GB como máquina de validación; el codificador de texto de 9B se carga en bf16 y se libera tras procesar el prompt. No se publica una estimación de VRAM mínima para el adaptador.
- GPU recomendadas: A100 40 GB (verificada por el autor). No se documentan pruebas en H100, RTX 4090 u otras consumer.
- En ComfyUI se ejecutó con el SFT en int8 (`moss_image_sft_int8_convrot`) y el codificador de texto en w4a8 con `--lowvram`, lo que sugiere que es posible en GPUs de menor VRAM, aunque sin cifras publicadas.
- Despliegue: ComfyUI (revisión `8624999ebff41d7977b60bdb40a8726f36f24aab` y Comfy-Org/MOSS-Image `2929efe3cdd506c0a430bcfca70a9a8d805cc095`) y Diffusers (≥ 0,38) con Transformers ≥ 5.3, accelerate ≥ 1.10, safetensors ≥ 0.6 y Pillow ≥ 10. La carga estándar `load_lora_weights` no es compatible con el formato de claves del adaptador; se usa el script `generate.py` incluido.
- Parámetros de inferencia fijados: 50 pasos Euler, CFG 3,0, shift 5,0, `uncond_skip_layers=[22]`, intensidad de modelo 0,7 y de CLIP 0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-JP-Typography-LoRA | LoRA sobre MOSS-Image-SFT | no disponible (repo 0,1 GB) | no disponible | Apache 2.0 | Hugging Face, ComfyUI, Diffusers |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo base de difusion texto-imagen | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de LoRA tipografico japones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores tipográficos japoneses comparables en la información proporcionada; la comparación cuantitativa más directa es la que el propio autor ofrece frente al modelo base SFT en la tabla de benchmarks.

## Limitaciones y advertencias

- El propio autor califica la versión de experimental y sin garantías.
- El CER de región de texto empeora globalmente (0,960 → 1,384) y en las suites A (horizontal) y B (vertical) se degradan ambas métricas; en la suite D (inglés/chino) el CER de región pasa de 0,071 a 4,786.
- Aparición de cadenas de texto no solicitadas y de caracteres de otros idiomas.
- Desaparición o aplanamiento de fondos, personas y patrones: casos documentados como la desaparición del barco y la figura (test-0014), del corredor en una ilustración deportiva (test-0051) y del flameado del horno (test-0048).
- El tate-chū-yoko solo funciona en parte de los casos; en otros los dígitos se apilan en vertical.
- En la suite E, de las 469 reducciones de error en pantalla completa, 265 se concentran en dos casos (simplificación del muro de ladrillo y desaparición del corredor), lo que limita la generalización del resultado global.
- Riesgo de alucinación tipográfica: el modelo puede añadir columnas, decoraciones o texto extra; requiere revisión visual completa de texto y fondo antes de cualquier uso comercial, tal como advierte el autor.
- La licencia Apache 2.0 cubre el adaptador; el uso de las fuentes de entrenamiento (Shippori Mincho, Zen Maru Gothic, Yomogi, Noto Sans CJK JP, Noto Serif CJK JP, todas SIL OFL 1.1) no se distribuye con el modelo.
- La compatibilidad con la API estándar de LoRA de Diffusers es nula; es necesario usar el script proporcionado o el flujo de ComfyUI.
- El comando CLI de ejemplo para el modelo SFT no está verificado según el autor; solo se comprobó la ejecución con `--model Base` en un caso horizontal y otro vertical.
- No se documentan sesgos sociales ni de contenido más allá de los modos de fallo visual descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aikimi/MOSS-Image-JP-Typography-LoRA
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Instrucciones del modelo base (revisión f972bd4b): https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT/blob/f972bd4b4b9e3852133cc5da954d87bc32cd8fb9/README.md
- Flujo ComfyUI horizontal: comfyui-horizontal.json (en el repositorio del modelo)
- Flujo ComfyUI vertical: comfyui-vertical.json (en el repositorio del modelo)
- Flujo ComfyUI de layout: comfyui-layout.json (en el repositorio del modelo)
- Script de inferencia: generate.py (en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0, en el repositorio del modelo)
- Repositorio Comfy-Org/MOSS-Image: https://huggingface.co/Comfy-Org/MOSS-Image
