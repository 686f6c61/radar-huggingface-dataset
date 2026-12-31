# BH-Language-AI/lumi-vl-8b-cua-merged

## Resumen
LUMI-VL-8B-CUA (Stage-2, full merged) es un modelo de vision-lenguaje afinado por BH-Language-AI sobre Qwen/Qwen3.5-9B para tareas de GUI grounding y agentes de uso de ordenador (computer-use agents). Dado una captura de pantalla y una instrucción en lenguaje natural, devuelve un punto de pulsación normalizado en el rango 0-1000 en formato JSON estricto (`{"tool":"tap","args":{"x":...,"y":...}}`), lo que permite construir pipelines de automatización de interfaces sin motores de reglas.

La base Qwen3.5-9B tiene 9,41 B de parámetros, 32 capas, dimensión oculta 4096 y una ventana de contexto de 262k tokens, y es multimodal (visión y texto). El ajuste se realizó en dos etapas mediante LoRA de rango 64 que después se fusionó en los pesos, de modo que el repositorio contiene un único modelo en bf16 (unos 18,8 GB) que no requiere PEFT para inferirse.

La relevancia actual radica en que los agentes de ordenador dependen críticamente de la precisión de localización de elementos en interfaces densas. Este modelo sube la precisión en el subconjunto de 400 muestras de ScreenSpot-Pro del 2,5 % de la base sin adaptador al 51,25 % con el adaptador Stage-2 a 2 MP, y en la evaluación completa de 1.581 ítems a resolución nativa reporta un 64,71 % (1.023/1.581).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) basado en Qwen3.5-9B, con adaptador LoRA fusionado |
| Parametros totales | 9,41 B (base); 116,4 M entrenables en el LoRA (1,22 %) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.000 tokens (262k) |
| Tipos de cuantizacion | bf16 (pesos publicados); entrenamiento en 4-bit NF4 con doble cuantización y cómputo en bf16 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-9B, un transformer multimodal de 32 capas y 4096 de dimensión oculta con 262k tokens de contexto, y le aplica un adaptador LoRA de rango 64, alpha 128 y dropout 0,05 sobre 7 módulos de proyección. El entrenamiento se hizo en dos etapas sobre 102.974 muestras de GUI grounding (mezclas de Jedi, UI-Vision y GTA1), con el objetivo de respuesta fijado a un JSON de punto de pulsación y coordenadas normalizadas a 0-1000.

La etapa 1 usó 6.437 pasos, 1.048.576 píxeles máximos y un tope de secuencia de 2.048 tokens; la etapa 2 usó 1.200 pasos, 2.097.152 píxeles máximos y un tope de secuencia de 3.400 tokens. En ambas se empleó AdamW con scheduler coseno (lr 1e-4 → 1e-5 en la etapa 1 y 5e-5 en la etapa 2), batch efectivo de 16 (8 acumulaciones × 2 GPU) y hardware de 2× NVIDIA L40S.

La innovación práctica es la resolución de entrada: aumentar de 1 MP a 2 MP aporta unos 11 puntos de precisión en ScreenSpot-Pro, porque las interfaces densas requieren ver texto e iconos pequeños. El adaptador final se fusionó en los pesos en bf16, eliminando la dependencia de PEFT en inferencia.

## Capacidades
- Generación de texto y razonamiento multimodal sobre capturas de pantalla e instrucciones textuales.
- GUI grounding: devuelve un punto de pulsación normalizado (0-1000) en JSON con el esquema `{"tool":"tap","args":{"x":...,"y":...}}`.
- Soporte de tool calling implícito: la salida es un objeto JSON de herramienta, consumible por agentes de computer-use.
- Agentes multiturno y multi-paso: encaja en bucles de acción verificada (texto → modelo → zoom → SoM) con reintentos.
- Capacidad de procesamiento de imágenes a alta resolución, configurable mediante `image_processor.max_pixels` (recomendado 2.097.152 píxeles).
- Capacidades multilingües: no disponible.

## Casos de uso
- Automatización de escritorios y navegadores: el modelo recibe una captura y una instrucción tipo "pulsa el botón de exportar" y devuelve las coordenadas normalizadas, que el orquestador traduce a clics reales. En evaluación propia de 20 muestras de escritorio y navegador real reportan un 85-92 % de precisión cuando el objetivo tiene texto de UI visible.
- Agentes de computer-use con verificación: encadenar el modelo en un bucle "texto → modelo → zoom → SoM" con dos intentos verificados; el autor reporta objetivos textuales prácticamente deterministas (5/5 en el primer intento) y objetivos visuales en torno al 99 % antes de recurrir a intervención humana.
- Testing de aplicaciones GUI: generar clics automáticos sobre flujos de regresión (formularios, menús, diálogos) sin escribir selectores por aplicación, aprovechando la ventana de 262k tokens para mantener el histórico de la sesión.
- Soporte remoto asistido: sugerir al usuario dónde pulsar en una captura compartida, devolviendo coordenadas que la aplicación superpone como indicador visual.
- Automatización de tareas ofimáticas repetitivas (hojas de cálculo, editores): el autor reporta un 70 % en Excel y un 95 % en EViews con el adaptador a 2 MP, suficiente para asistentes con confirmación humana.
- Integración en pipelines de agentes en Python: al ser un modelo transformers con salida JSON determinista (corte en `}}`), se puede envolver en una función de localización de elementos dentro de un framework de agentes propio.

## Benchmarks y rendimiento

ScreenSpot-Pro, subconjunto retenido de 400 muestras (resultados reportados en la model card):

| Configuración | Precisión |
|---|---|
| Qwen3.5-9B base sin adaptador, 1 MP | 2,5 % (mayoría de salidas no parseables) |
| Adaptador Stage-1, 1 MP | 39,0 % |
| Adaptador Stage-1, 2 MP (n=120) | 45,8 % |
| Adaptador Stage-2, 1 MP | 40,5 % |
| Adaptador Stage-2, 2 MP | 51,25 % |
| Servidor desplegado (base 8-bit + adaptador, 2 MP, n=120) | 51,7 % (0 salidas no parseables frente a 87/120 de la base) |

Precisión por aplicación a 2 MP: eviews 95 %, excel 70 %, android_studio 49 %, blender 47 %, macos_common 46 %, davinci 46 %, windows_common 45 %, linux_common 45 %, autocad 38 %.

Medición independiente posterior (7 de diciembre de 2026), ScreenSpot-Pro completo de 1.581 ítems a resolución nativa con regla de punto dentro del bbox sin tolerancia: 64,71 % (1.023/1.581); text 76,05 % (743/977); icon 46,36 % (280/604). En los mismos 400 ítems a 4 MP: 64,25 % (257/400).

Evaluación en escritorios reales (22 de noviembre de 2026): 64,5 % en ScreenSpot-Pro (400 muestras, 4 MP), 85-92 % en 20 capturas reales de escritorio/navegador con objetivos de texto de UI cortos, y 5/5 en primer intento para objetivos textuales con bucle de verificación UIA/OCR.

## Requisitos de hardware
- Inferencia en bf16: los pesos fusionados ocupan unos 18,8 GB, por lo que se recomienda una GPU de 24 GB o más (RTX 4090, L40S, A100/H100).
- Con cuantización 4-bit/8-bit (no publicada como fichero en el repo) cabría en GPUs de 16-24 GB, aunque la model card no reporta ficheros cuantizados de este modelo.
- La card menciona un despliegue en servidor con base en 8-bit más el adaptador a 2 MP, pero no detalla la VRAM resultante.
- No cabe en GPUs consumer de gama media (12 GB o menos) en bf16, especialmente con `max_pixels = 2097152`, que añade memoria de activaciones de visión.
- El autor recomienda `max_pixels = 2097152` (2 MP); bajar a 1 MP cuesta unos 11 puntos de precisión en ScreenSpot-Pro.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`, `AutoProcessor`); no hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-Pro (reportado) | Licencia |
|---|---|---|---|---|
| LUMI-VL-8B-CUA (este) | 9,41 B | 262k | 64,71 % (1.581 ítems, nativo); 64,5 % (400, 4 MP) | other |
| GAMA-Cascade (3 modelos: 27B + Indeed-UI-32B + KV-Ground-8B) | n/a (cascada) | n/a | 85,71 % (1.355/1.581) | no disponible |
| Qwen3.5-9B base | 9,41 B | 262k | 2,5 % (400 muestras, 1 MP) | según la base |

La cascada GAMA-Cascade no es comparable 1:1 porque combina tres modelos y no es un único modelo; el autor lo indica expresamente en la card.

## Limitaciones y advertencias
- Bajo rendimiento en aplicaciones CAD y especializadas: AutoCAD en torno al 38 % y Blender en torno al 47 % a 2 MP; el autor lo atribuye a la falta de datos de alta resolución de esos dominios.
- Dependencia fuerte de la resolución: rendir a 1 MP cuesta unos 11 puntos de precisión en ScreenSpot-Pro.
- El modelo puede emitir tokens especiales repetidos (decodificados como `!`) tras la respuesta; hay que cortar la generación en `}}` o truncar tras el objeto JSON balanceado.
- Riesgo de alucinación en salidas no parseables: en la base Qwen3.5-9B sin adaptador, 87 de 120 salidas fueron no parseables; el adaptador elimina este problema en la evaluación reportada, pero conviene validar el JSON en producción.
- Evaluaciones en escritorios reales se basaron en solo 20 muestras, con tolerancia de 8-18 px en la caja de verdad fundamental; los números de ScreenSpot-Pro usan una regla estricta sin tolerancia.
- Licencia "other": no se detallan términos en la información disponible; hay que revisar la licencia completa antes de uso comercial.
- El repositorio está asociado a una línea de evaluación publicada (Zenodo DOI 10.5281/zenodo.24732632, repositorio github.com/gamai-io/cua) con números que el autor indica como verificados o retirados; conviene comprobar la metodología antes de citar.
- Existen espejos automáticos (GitCode/AtomGit, CSDN) cuyas fichas no se actualizan; la versión oficial y actualizada es el repo de Hugging Face.
- Idiomas soportados no disponibles; el prompt de sistema usado en entrenamiento está en serbocroata, lo que puede sesgar la calidad en otros idiomas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-merged
- Predicciones per-item (nativo): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones per-item (4 MP, 400 ítems): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Cascada relacionada: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Repositorio de evaluación `cua`: https://github.com/gamai-io/cua
- DOI benchmark GUI-grounding: https://doi.org/10.5281/zenodo.24732632
- DOI evidencia firmada de agentes (`gama-mandate` 1.0.58): https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
