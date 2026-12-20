# empiriolabsai/spoken-language-id

## Resumen

Spoken Language ID es un modelo de identificación de idioma hablado (spoken language identification) desarrollado por EmpirioLabs. Recibe un fragmento corto de audio y devuelve el código ISO 639-1 del idioma detectado junto con una probabilidad por cada una de las 24 lenguas soportadas. Está diseñado específicamente para segmentos de 1 y 3 segundos, un régimen donde los modelos genéricos de idioma suelen degradarse notablemente.

El modelo parte de `facebook/w2v-bert-2.0` como base y se ha afinado para clasificación de audio, con 580.761.713 parámetros totales (aproximadamente 581 millones). Se integra en el pipeline estándar `audio-classification` de `transformers` sin código personalizado, acepta audio mono a 16 kHz y se distribuye también en formato ONNX (precisión completa e int8) para ONNX Runtime y transformers.js.

Su relevancia práctica radica en dos factores: el rendimiento en clips de 1 segundo (91,8 % de macro recall en habla leída y 90,2 % en FLEURS, frente a 72,9 % y 80,3 % del mejor comparador probado) y un mecanismo de abstención por confianza que permite rechazar idiomas fuera del conjunto soportado. La licencia Apache 2.0 lo habilita para uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-bert (encoder de audio basado en transformer, fine-tuning de facebook/w2v-bert-2.0) |
| Parametros totales | 580.761.713 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el modelo trabaja sobre ventanas de audio de 1 y 3 segundos a 16 kHz mono |
| Tipos de cuantizacion | ONNX en precisión completa e int8 |
| Idiomas soportados | 24: ar, bn, ca, de, en, es, et, fa, fr, gl, hu, it, ja, ka, lv, nl, pl, pt, ru, sw, th, tr, uk, uz |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (precisión completa e int8) |
| Tamano del repositorio | 5,5 GB |
| Pipeline | audio-classification |
| Modelo base | facebook/w2v-bert-2.0 (relación: finetune) |
| Entrada | audio mono a 16 kHz |

## Arquitectura y entrenamiento

El modelo se construye sobre `facebook/w2v-bert-2.0`, un encoder de audio que combina el enfoque de representaciones auto-supervisadas de wav2vec 2.0 con el preentrenamiento tipo BERT sobre características acústicas. Sobre esa base se ha realizado un ajuste fino (finetune) para la tarea de clasificación de idioma hablado, produciendo una cabeza de clasificación de 24 clases correspondientes a los códigos ISO 639-1 listados.

La model card no detalla el número de tokens de audio empleados en el ajuste fino, la composición exacta del conjunto de entrenamiento ni si se aplicaron técnicas de alineamiento como RLHF o DPO (no aplicables en un clasificador de audio). Sí se documenta la metodología de evaluación: 4.800 clips de habla leída en 24 idiomas procedentes de 4.535 hablantes no vistos durante el entrenamiento, y 19.000 clips de test de FLEURS en los mismos 24 idiomas, evaluando ventanas idénticas de 1 y 3 segundos para todos los modelos comparados. Los modelos de comparación con vocabularios más amplios se restringieron a las mismas 24 clases para que la comparación fuese homogénea.

Una innovación destacable es el uso de la probabilidad máxima como criterio de abstención: con un umbral de confianza de 0,970 sobre clips de 3 segundos, el modelo responde al 90,3 % de los clips de habla leída y al 85,8 % de los de FLEURS, rechazando el 99,3 % de los clips de cinco idiomas no vistos (finés, hindi, indonesio, coreano y vietnamita), con solo un 0,7 % de falsas aceptaciones. También se verifica la paridad de la versión int8: sobre 2.400 ventanas balanceadas de 1 y 3 segundos coincide con la versión PyTorch en precisión completa en el 99,0 % de las predicciones.

## Capacidades

- Clasificación de idioma hablado sobre audio mono a 16 kHz, devolviendo el código ISO 639-1 y una puntuación de probabilidad por cada una de las 24 lenguas.
- Diseñado para segmentos cortos: 1 segundo y 3 segundos, con rendimiento sustancialmente mejor en el régimen de 1 segundo que los comparadores.
- Detección de idiomas fuera del conjunto soportado mediante umbral de confianza (abstención calibrada).
- Multilingüe: 24 idiomas que cubren familias indoeuropeas, semíticas, túrquicas, urálicas, sino-tibetanas, tai-kadai, kartvélicas y bantúes.
- Integración directa con el pipeline `audio-classification` de `transformers`, sin código personalizado.
- Exportación ONNX (precisión completa e int8) para ONNX Runtime y transformers.js, lo que permite ejecución en navegador y en entornos sin PyTorch.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No dispone de generación de texto, tool calling, capacidades de agente ni procesamiento de visión: es exclusivamente un clasificador de audio.

## Casos de uso

- Enrutamiento de llamadas en atención al cliente: en los primeros segundos de una llamada, el modelo identifica el idioma del interlocutor y permite dirigir la llamada al agente o al flujo IVR correspondiente. Los 1-3 segundos de audio necesarios encajan con el tiempo típico de saludo inicial.
- Moderación y clasificación de contenido de audio en plataformas: etiquetar automáticamente clips cortos subidos por usuarios para aplicar políticas por región o activar subtitulado en el idioma correcto.
- Preprocesado de pipelines de ASR: seleccionar el modelo de reconocimiento de voz adecuado (por ejemplo, un Whisper o un modelo específico por idioma) antes de transcribir, evitando ejecutar detección de idioma dentro del propio ASR.
- Análisis de encuestas y entrevistas telefónicas: segmentar grabaciones multilingües por idioma para dirigir cada tramo al transcriptor y al analista correctos.
- Detección de fraude y verificación de coherencia: comprobar si el idioma declarado por el usuario coincide con el idioma realmente hablado en una verificación de identidad por voz.
- Indexación y búsqueda en archivos multimedia: etiquetar automáticamente grandes volúmenes de audio (podcasts, archivos de archivo, grabaciones de reuniones) con el idioma detectado para habilitar filtros y búsqueda.
- Filtrado previo en sistemas de traducción simultánea: descartar o marcar segmentos en idiomas no soportados por el pipeline de traducción usando el umbral de confianza de 0,970, evitando traducciones erróneas de idiomas fuera de catálogo.
- Despliegue en navegador con transformers.js: aplicaciones web que detectan el idioma de un clip grabado por el micrófono sin enviar el audio a un servidor, usando los pesos ONNX int8.

## Benchmarks y rendimiento

Macro recall (media no ponderada del recall por idioma) sobre ventanas idénticas de 1 y 3 segundos. Evaluación realizada por EmpirioLabs el 2026-12-20 sobre 4.800 clips de habla leída (4.535 hablantes no vistos) y 19.000 clips de test de FLEURS en los 24 idiomas.

| Modelo | Habla leída 1 s | Habla leída 3 s | FLEURS 1 s | FLEURS 3 s |
|---|---:|---:|---:|---:|
| Spoken Language ID | 91,8 % | 98,8 % | 90,2 % | 99,5 % |
| speechbrain/lang-id-voxlingua107-ecapa | 72,9 % | 91,4 % | 80,3 % | 97,6 % |
| openai/whisper-small | 48,4 % | 79,5 % | 53,1 % | 83,4 % |

Recall por idioma (habla leída 1 s / 3 s; FLEURS 1 s / 3 s):

| Código | Idioma | Leída 1 s | Leída 3 s | FLEURS 1 s | FLEURS 3 s |
|---|---|---:|---:|---:|---:|
| ar | Árabe | 94,5 % | 98,5 % | 85,7 % | 99,8 % |
| bn | Bengalí | 94,5 % | 100,0 % | 83,9 % | 98,9 % |
| ca | Catalán | 90,5 % | 98,5 % | 90,7 % | 99,6 % |
| nl | Neerlandés | 92,0 % | 98,0 % | 95,6 % | 99,7 % |
| en | Inglés | 91,5 % | 99,0 % | 95,8 % | 100,0 % |
| et | Estonio | 95,5 % | 99,5 % | 95,9 % | 100,0 % |
| fr | Francés | 96,0 % | 98,0 % | 97,0 % | 100,0 % |
| gl | Gallego | 92,0 % | 98,5 % | 86,9 % | 98,9 % |
| ka | Georgiano | 92,5 % | 99,5 % | 94,4 % | 100,0 % |
| de | Alemán | 93,0 % | 99,5 % | 86,3 % | 98,6 % |
| hu | Húngaro | 94,5 % | 99,5 % | 71,9 % | 98,3 % |
| it | Italiano | 84,5 % | 98,0 % | 93,3 % | 99,9 % |
| ja | Japonés | 95,0 % | 99,5 % | 97,7 % | 100,0 % |
| lv | Letón | 93,0 % | 99,0 % | 90,8 % | 99,6 % |
| fa | Persa | 89,5 % | 98,0 % | 91,4 % | 99,9 % |
| pl | Polaco | 90,5 % | 98,5 % | 87,6 % | 99,7 % |
| pt | Portugués | 88,5 % | 96,5 % | 90,9 % | 99,9 % |
| ru | Ruso | 89,0 % | 99,0 % | 88,1 % | 97,7 % |
| es | Español | 83,5 % | 99,0 % | 94,7 % | 100,0 % |
| sw | Suajili | 98,0 % | 100,0 % | 88,1 % | 99,4 % |
| th | Tailandés | 96,5 % | 100,0 % | 95,4 % | 100,0 % |
| tr | Turco | 92,0 % | 99,0 % | 98,0 % | 100,0 % |
| uk | Ucraniano | 87,5 % | 99,5 % | 87,5 % | 99,3 % |
| uz | Uzbeko | 89,5 % | 97,5 % | 78,1 % | 97,9 % |

Abstención sobre idiomas no soportados: con umbral 0,970 en clips de 3 segundos, cobertura del 90,3 % en habla leída y 85,8 % en FLEURS, con un rechazo del 99,3 % (0,7 % de falsas aceptaciones) sobre 3.262 clips de FLEURS en finés, hindi, indonesio, coreano y vietnamita.

Paridad int8: sobre 2.400 ventanas balanceadas de 1 y 3 segundos (50 clips por idioma), el archivo ONNX int8 coincide con PyTorch en precisión completa en el 99,0 % de las predicciones; macro recall de 91,6 % frente a 91,1 % a 1 segundo y de 98,6 % frente a 98,8 % a 3 segundos.

## Requisitos de hardware

- VRAM estimada en precisión completa (fp32, ~581 M de parámetros): aproximadamente 2,3 GB de pesos más activaciones; en la práctica, entre 3 y 4 GB de VRAM para inferencia por lotes pequeños.
- VRAM estimada con ONNX int8: del orden de 0,6-0,8 GB de pesos, apto para CPU y para GPUs de gama baja.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son opciones válidas. La carga es lo suficientemente ligera como para que el cuello de botella sea el preprocesado de audio, no el cálculo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más de VRAM en fp32, y en GPUs integradas o incluso CPU con la versión ONNX int8.
- Opciones de despliegue: `transformers` (pipeline `audio-classification`), ONNX Runtime, transformers.js (navegador), endpoints de Hugging Face. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje y no a clasificadores de audio.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del repositorio (5,5 GB) incluye pesos en varios formatos y conviene descargar solo el archivo necesario para el runtime elegido.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto de audio | Macro recall 1 s (leída) | Macro recall 3 s (leída) | Licencia |
|---|---|---|---|---|---|---|
| empiriolabsai/spoken-language-id | 580,8 M | 24 | clips de 1-3 s (16 kHz mono) | 91,8 % | 98,8 % | Apache 2.0 |
| speechbrain/lang-id-voxlingua107-ecapa | no disponible en la información | 107 | clips cortos | 72,9 % | 91,4 % | Apache 2.0 (según el repositorio del modelo) |
| openai/whisper-small | no disponible en la información | multilingüe amplio | ventanas de 30 s | 48,4 % | 79,5 % | MIT (según el repositorio del modelo) |

La comparación se realizó restringiendo los modelos con vocabularios más amplios a las mismas 24 clases. La ventaja de Spoken Language ID es más pronunciada en clips de 1 segundo, donde supera en casi 19 puntos porcentuales a VoxLingua107 ECAPA y en más de 40 puntos a Whisper small. A 3 segundos la brecha se reduce, especialmente frente a VoxLingua107 (98,8 % frente a 91,4 %). La contrapartida es la cobertura: VoxLingua107 cubre 107 idiomas frente a los 24 de este modelo.

## Limitaciones y advertencias

- Cobertura limitada a 24 idiomas. Para idiomas fuera de esa lista el modelo no debe usarse como clasificador directo; hay que aplicar el umbral de confianza de 0,970 y tratar las salidas por debajo como "desconocido", asumiendo un 0,7 % de falsas aceptaciones medido sobre cinco idiomas no vistos.
- Los resultados publicados proceden de una evaluación del propio autor (EmpirioLabs) sobre habla leída y FLEURS; no hay una evaluación independiente ni datos sobre audio espontáneo, ruidoso, con música de fondo, con acento fuerte o con cambio de idioma dentro del clip.
- El rendimiento en clips de 1 segundo es notablemente inferior al de 3 segundos en varios idiomas: español (83,5 % frente a 99,0 %), italiano (84,5 % frente a 98,0 %), portugués (88,5 % frente a 96,5 %) y uzbeko (89,5 % frente a 97,5 %). En producción conviene usar ventanas de 3 segundos cuando la latencia lo permita.
- La evaluación se limita a ventanas fijas de 1 y 3 segundos; el comportamiento con clips más largos o más cortos no está documentado.
- Riesgo de confusión entre lenguas cercanas (por ejemplo, español, catalán, gallego y portugués; o ruso y ucraniano) en clips muy cortos, aunque no se publican matrices de confusión.
- No se documentan sesgos por género, edad, acento o calidad de grabación más allá de la evaluación con 4.535 hablantes no vistos.
- La licencia Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene revisar las obligaciones de la licencia del modelo base `facebook/w2v-bert-2.0` (también Apache 2.0 según el repositorio de Hugging Face, aunque no se detalla en la información proporcionada).
- El repositorio ocupa 5,5 GB por incluir múltiples formatos; en despliegues con almacenamiento limitado hay que seleccionar solo el archivo de pesos correspondiente al runtime.
- No es un modelo de reconocimiento de voz: no transcribe ni traduce, solo clasifica el idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/spoken-language-id
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Comparador 1: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Comparador 2: https://huggingface.co/openai/whisper-small
- Demo en navegador (Speech and text classifiers): https://huggingface.co/spaces/empiriolabsai/speech-and-text-classifiers
- Web de EmpirioLabs: https://empiriolabs.ai
- Todos los modelos de EmpirioLabs: https://huggingface.co/empiriolabsai
- Plataforma: https://platform.empiriolabs.ai
- Discord: https://discord.gg/bM52azW4ZD
