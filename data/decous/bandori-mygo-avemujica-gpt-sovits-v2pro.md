# decous/Bandori-MyGO-AveMujica-GPT-SoVITS-v2Pro

## Resumen

Bandori-MyGO-AveMujica-GPT-SoVITS-v2Pro es un banco de voces (voice bank) para síntesis de voz y clonación de voz construido sobre GPT-SoVITS v2Pro, publicado por el usuario decous en Hugging Face. No es un modelo de lenguaje: es un conjunto de 12 pesos S1 (`.ckpt`) afinados para personajes del universo BanG Dream!, concretamente los grupos MyGO!!!!! (5 personajes), Ave Mujica (6 personajes, con separación estricta entre Wakaba Mutsumi y Mortis) y sumimi (1 personaje). El repositorio ocupa 2,0 GB e incluye además una biblioteca de audio de referencia clasificada por escenarios.

La propuesta del autor se centra en la calidad acústica: todos los pesos se han entrenado sobre fuentes de anime procesadas con separación vocal HDEMUCS, normalización de sonoridad a RMS 0,175 y filtro paso alto de 80 Hz en fase cero. El repositorio solo contiene los pesos S1 afinados; la inferencia requiere descargar aparte la base oficial `s2Gv2Pro.pth` de GPT-SoVITS, lo que según el autor evita artefactos metálicos típicos de fuentes de baja tasa de bits.

Es relevante para quien trabaje en doblaje de personajes, generación de audio para contenido derivado (MAD/AMV, teatro 2D) o investigación en clonación de voz con pocos datos. El modelo está pensado exclusivamente para japonés y su licencia restringe el uso a fines personales no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS v2Pro (S1 GPT afinado + S2 SoVITS oficial `s2Gv2Pro.pth`) |
| Parametros totales | no disponible (el autor indica ~148 MB por fichero `.ckpt` S1; no se publica el recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (referencias de audio de 4-7 s; frases objetivo recomendadas de hasta 70 caracteres) |
| Tipos de cuantizacion | no disponible (pesos `.ckpt` de PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | japones (`ja`); el autor menciona soporte cruzado a chino pero recomienda japones puro |
| Licencia | other (uso personal no comercial: aprendizaje, investigacion y creacion derivada tipo MAD/AMV/teatro 2D; prohibido uso comercial) |
| Formato de pesos | `.ckpt` (PyTorch) en `GPT_weights_v2Pro/`; requiere base `s2Gv2Pro.pth`, `pretrained_eres2netv2w24s4ep4.ckpt`, `chinese-hubert-base` y `chinese-roberta-wwm-ext-large` |

## Arquitectura y entrenamiento

El sistema sigue el esquema de dos etapas de GPT-SoVITS v2Pro. La etapa S1 es un modelo GPT autorregresivo que predice tokens semánticos a partir de la referencia de audio y el texto; la etapa S2 (SoVITS) convierte esos tokens en forma de onda. En este repositorio solo se distribuyen los pesos S1 afinados por personaje, mientras que la S2 debe ser la oficial `s2Gv2Pro.pth`, sin modificaciones. El autor insiste en no mezclar con SoVITS de versiones v1 o v2 antiguas.

El entrenamiento se realizó sobre fuentes de anime sometidas a un pipeline de limpieza: separación vocal con HDEMUCS, conservación de voz seca nativa de 60-100 dB en fuentes de alta pureza (por ejemplo, Nyamu), eliminación de fragmentos con acompañamiento o gritos, filtro paso alto de 80 Hz en fase cero y normalización de sonoridad a RMS 0,175. Para Mutsumi se aplicó además un límite de frecuencia fundamental (`<= 290 Hz`) y se restringió el corpus a los episodios 1-3 de MyGO!!!!! y Ave Mujica (etapa previa al despertar), mientras que Mortis se entrenó por separado para preservar su registro dramático. No se documentan número de tokens, composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (TTS) en japonés para 12 personajes concretos del universo BanG Dream!.
- Clonación de voz few-shot mediante audio de referencia de 4-7 segundos.
- Control de estilo por escenario gracias a las referencias clasificadas: saludo, alegría, tristeza, enfado/queja, timidez tsundere, monólogo interno, grito escénico y susurro nocturno.
- Separación estricta de registros para Mutsumi y Mortis, tratados como voces independientes.
- Ajuste de expresividad mediante parámetros de muestreo (`top_k=10`, `top_p=0,80`, `temperature=0,68`, `repetition_penalty=1,35`).
- Soporte de lectura de texto con notación en kana para evitar lecturas erróneas de kanji en nombres propios.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Doblaje de contenido derivado (MAD/AMV): el modelo permite generar líneas de diálogo en japonés con la voz de un personaje concreto usando una referencia de `01_core_real/` y el texto objetivo, manteniendo el timbre gracias a la normalización acústica del banco.
- Teatro 2D y cortometrajes de fans: las 8 referencias de `02_scenarios/` cubren arcos emocionales completos (saludo, enfado, susurro), lo que facilita escenas multi-turno sin necesidad de regrabar referencias.
- Prototipado de videojuegos o novelas visuales no comerciales: integración vía API de GPT-SoVITS para generar voces de personaje en tiempo de ejecución con frases cortas (≤70 caracteres, modo `cut0`).
- Investigación en clonación de voz con datos ruidosos: el pipeline HDEMUCS + normalización RMS documentado sirve como referencia metodológica para limpiar corpus de anime.
- Evaluación de separación de registros vocales: el par Mutsumi/Mortis permite estudiar hasta qué punto un modelo S1 distingue subregistros de un mismo personaje.
- Generación de audiolibros o radionovelas de fans: el modo de segmentación por frase japonesa (`cut3`) permite procesar párrafos largos manteniendo coherencia de timbre.
- Pruebas de robustez de TTS en japonés: útil para medir sensibilidad a notación kana frente a kanji y a la posición de signos de puntuación.

## Benchmarks y rendimiento

El autor publica una métrica de similitud de voz (coseno de voz a 30 s) por personaje, no benchmarks estándar de TTS:

| Personaje | ID | Similitud coseno (30 s) |
|---|---|---|
| Sumita Mana | `mana` | 0,878 |
| Nagasaki Soyo | `soyo` | 0,858 |
| Chihaya Anon | `anon` | 0,851 |
| Takamatsu Tomori | `tomori` | 0,845 |
| Togawa Sakiko | `sakiko` | 0,825 |
| Wakaba Mutsumi | `mutsumi` | 0,817 |
| Shiina Taki | `taki` | 0,802 |
| Yutenji Nyamu | `nyamu` | 0,800 |
| Kaname Rana | `rana` | 0,799 |
| Mortis | `mortis` | 0,782 |
| Misumi Uika | `uika` | 0,781 |
| Yahata Umiri | `umiri` | 0,772 |

No se han publicado resultados de benchmarks estandar (MOS, WER, MCD) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; GPT-SoVITS v2Pro con pesos S1 de ~148 MB y S2 oficial requiere típicamente una GPU con al menos 6-8 GB de VRAM para inferencia en fp32, aunque el autor no lo especifica.
- GPU recomendadas: no disponible; por el tamaño del modelo, una RTX 3060/4060 o superior debería ser suficiente, pero es una estimación no confirmada por el autor.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido de los pesos S1 y la S2 oficial; sin confirmación oficial.
- Opciones de despliegue: WebUI y API de GPT-SoVITS (el autor documenta configuración de inferencia para ambas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Contexto / referencia | Disponibilidad |
|---|---|---|---|---|---|
| Bandori-MyGO-AveMujica-GPT-SoVITS-v2Pro | TTS/clonación GPT-SoVITS v2Pro | ja | other (no comercial) | Referencias de 4-7 s; frases ≤70 caracteres | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| GPT-SoVITS oficial (lj1995) | TTS/clonación | multiidioma (zh, en, ja, ko, yue) | MIT (según repositorio oficial) | Referencias de 3-10 s | Hugging Face, GitHub |
| XTTS-v2 (Coqui) | TTS/clonación zero-shot | 17 idiomas | Coqui Public Model License (no comercial) | Referencias de ~6 s | Hugging Face |
| Style-Bert-VITS2 | TTS con control de estilo | ja, en, zh | MIT / variantes | Modelos por personaje | Hugging Face, GitHub |

La comparativa es orientativa: el modelo de decous es un banco de voces de personaje, no un modelo base, por lo que la comparación directa con bases TTS solo es válida en términos de licencia y flujo de inferencia.

## Limitaciones y advertencias

- Solo soporta japonés de forma nativa; el soporte cruzado a chino se menciona pero se recomienda evitarlo.
- Depende obligatoriamente de la base oficial `s2Gv2Pro.pth`; mezclar con SoVITS v1/v2 provoca artefactos.
- Licencia restrictiva: prohibido el uso comercial, así como la suplantación de las actrices de voz o usos difamatorios, violentos o sexuales.
- Riesgo de alucinación acústica: el autor advierte de posibles fallos de pronunciación con kanji y recomienda escribir nombres propios en kana; también desaconseja `……` al inicio o final de frase por silencios largos.
- Sensibilidad a la segmentación: frases demasiado cortas pueden provocar que el modelo no emita el token de fin.
- Sesgos: al entrenarse sobre diálogos de anime, el registro puede sonar exagerado o estereotipado fuera de contextos dramáticos.
- Los derechos de imagen y voz pertenecen a Bushiroad, Craft Egg y las actrices de voz; el autor se compromete a retirar el repositorio si los titulares lo solicitan.
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha: no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/decous/Bandori-MyGO-AveMujica-GPT-SoVITS-v2Pro
- Repositorio oficial GPT-SoVITS (base): https://huggingface.co/lj1995/GPT-SoVITS
- Repositorio GitHub oficial GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
- Demos incluidas en el repositorio: `demos/<char>_intro_ja_30s.wav`
- Referencias por personaje: `references/<char>/references.csv`
