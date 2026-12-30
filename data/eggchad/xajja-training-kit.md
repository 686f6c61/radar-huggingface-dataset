# Eggchad/xajja-training-kit

## Resumen

Xajja training kit es un kit de entrenamiento y un conjunto de pesos para voces sintetizadas en tailandés, publicado por Eggchad bajo el identificador `Eggchad/xajja-training-kit`. No es un modelo fundacional al uso: es una cadena completa de herramientas (front end de texto tailandés, síntesis docente con VoxCPM2, control de calidad, alineamiento, entrenamiento, empaquetado y un motor de inferencia en Rust) acompañada de tres checkpoints de voces pequeñas. El objetivo es que terceros puedan continuar el entrenamiento de esas voces o crear las suyas propias con el mismo flujo.

El pipeline es de texto a voz (text-to-speech) con salida a 24 kHz y está especializado exclusivamente en tailandés. Los tres checkpoints varían enormemente de tamaño: la voz v0.1 (XXS) tiene 750.633 parámetros, la voz Kangwan 4.871.690 y la voz Anu 245.605, lo que sitúa todo el conjunto muy por debajo de los modelos TTS habituales y lo hace apto para entrenamiento y ejecución en CPU. El repositorio ocupa unos 0,1 GB.

Es relevante porque el tailandés cuenta con pocas alternativas abiertas de TTS con datos y código de entrenamiento reproducibles, y porque el kit documenta explícitamente tanto lo que incluye como lo que no (datos de entrenamiento, conjuntos de evaluación, comprobaciones de calidad completas) y sus limitaciones conocidas, lo que facilita evaluar su madurez antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints de red neuronal pequeños con capas específicas de entrenamiento y críticos; no se detalla la topología) |
| Parametros totales | Tres variantes: 245.605 (Anu), 750.633 (v0.1 XXS) y 4.871.690 (Kangwan) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de texto a voz; sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Tailandés (th) |
| Licencia | Apache-2.0 y CC BY-SA 4.0 (`apache-2.0-and-cc-by-sa-4.0`) |
| Formato de pesos | Checkpoints PyTorch `.pt`, cargables con `torch.load(..., weights_only=True)`; paquete de voz empaquetado en `standin/` (v0.1) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de los modelos (número de capas, tipo de bloque, mecanismo de atención o arquitectura vocacional). Lo que sí se detalla es la cadena de entrenamiento: el texto tailandés pasa por un front end específico de idioma (`code/sprint4_tiny/stage0/frontend/thai_frontend`, copia exacta cuyo hash se registra en los checkpoints y que se verifica en tiempo de ejecución), después se genera audio docente con VoxCPM2, se aplican controles de calidad con `qc_small.py`, se alinean las unidades y se extraen características, y finalmente se entrena y se empaqueta la voz.

Cada checkpoint contiene los pesos de la voz, las capas usadas únicamente durante el entrenamiento y los críticos (discriminadores) de esa ejecución concreta; los críticos importan porque, según la model card, los ensayos segundo y tercero de Kangwan se continuaron desde los críticos de la ejecución anterior. No se incluyen los estados del optimizador, por lo que reanudar el entrenamiento reinicia optimizadores y orden de lotes y no equivale a una continuación sin interrupciones. Datos de entrenamiento por voz: v0.1 con 5.716 clips y 4,50 horas; Kangwan con 4.824 clips y 6,95 horas; Anu con 9.853 clips y 11,15 horas. Las voces Kangwan y Anu se entrenaron con formas de lenguaje hablado tailandés y con columnas de emoción (`mood`) y modo (`mode`), cuya correspondencia con la emoción real del clip docente no fue verificada. No se indica si hubo RLHF ni DPO.

## Capacidades

- Texto a voz en tailandés con salida a 24 kHz.
- Tres voces preentrenadas con tamaños y volúmenes de datos distintos: v0.1 XXS (750.633 parámetros), Kangwan (4.871.690) y Anu (245.605).
- Soporte de entrenamiento continuado desde los checkpoints incluidos, con reanudación que reinicia optimizador y orden de datos.
- Generación de datos propios: síntesis docente con VoxCPM2 a partir de un audio de referencia con derechos de uso, seguida de control de calidad y entrenamiento.
- Variante de front end con figuras del habla tailandés (Kangwan y Anu) y etiquetado de emoción y modo.
- Motor de inferencia en Rust y paquete de voz público v0.1 (`standin/`) que actúa como docente de sustitución en el autotest.
- Control de calidad básico (`qc_small.py`): compara las letras de un reconocedor con el texto y revisa longitud, pausas y saturación.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento en varios pasos, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Continuación del entrenamiento de las voces existentes sobre datos propios: el kit incluye los checkpoints y las capas de entrenamiento, de modo que un equipo con corpus tailandés puede reanudar el ajuste sin reconstruir la cadena de procesamiento, sabiendo que el optimizador arranca de cero.
- Creación de una voz sintética nueva desde cero: el flujo `setup.sh --teacher`, VoxCPM2 con audio de referencia propio, `qc_small.py`, `prep.py` y `prep_ctrl.py` permite producir un paquete de voz propio; es adecuado para prototipos porque el modelo docente solo tiene que hablar con un audio con derechos de uso.
- Evaluación de una tubería TTS tailandesa en entornos con recursos limitados: con 245.605 parámetros (Anu) o 750.633 (v0.1) y autotest sobre CPU, sirve para validar integración y formato de salida antes de invertir en infraestructura.
- Investigación sobre front end y figuras del habla en tailandés: el front end está copiado byte a byte y el hash se verifica en los checkpoints, lo que permite reproducir exactamente el procesamiento de texto a fonemas y estudiar los cambios de idioma o de normalización.
- Integración en aplicaciones de accesibilidad o lectura en voz alta para tailandés: la salida a 24 kHz y las voces pequeñas permiten incrustar síntesis en aplicaciones o servicios con presupuesto de cómputo reducido, siempre con aviso de voz sintética.
- Plataforma de pruebas para calidad de audio en TTS: `qc_small.py` y la cadena de alineamiento pueden reutilizarse para montar un detector automático de recortes, pausas excesivas y textos desalineados en lotes de clips generados.
- Referencia de entrenamiento reproducible para la comunidad tailandesa: al documentar la composición de la cadena y las limitaciones de los datos, el kit sirve como base para comparar voces entrenadas por distintos equipos con el mismo flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el autotest `selftest.sh` ejecuta toda la cadena, de `prep.py` al motor, en CPU sin necesidad de VoxCPM2.
- VRAM para inferencia: no disponible. Por el tamaño de los pesos (entre 245.605 y 4.871.690 parámetros), estos caben con holgura en cualquier GPU de consumo, incluso en soluciones integradas; no se especifican requisitos formales.
- GPU recomendadas: no se especifican. La generación de datos con el docente VoxCPM2 es la parte más costosa y es la que probablemente requiere GPU, pero el kit no detalla requisitos.
- Cabe en GPU de consumo: sí por tamaño de modelo; el dato de VRAM mínimo no está disponible.
- Despliegue: motor propio en Rust y paquete de voz v0.1 en `standin/`; el repositorio no documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno requerido: Linux, Python 3.12 mediante uv, git, Node.js 18 o superior y Rust (cargo). Las salidas deben escribirse fuera del árbol de git y fuera de `code/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xajja training kit (Eggchad) | 245.605 / 750.633 / 4.871.690 según voz | No aplica | Sin benchmarks publicados | Apache-2.0 (código y pesos) + CC BY-SA 4.0 (diccionario) | Hugging Face, 0 descargas, 0 likes, 0,1 GB |
| VoxCPM2 | No disponible | No disponible | No disponible | Condiciones propias de VoxCPM2 | Usado como docente en el kit |
| Otros modelos TTS tailandeses | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes en la información proporcionada para una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Los resultados de escucha de las voces provienen de un solo oyente, por lo que no hay validación subjetiva independiente.
- El control de calidad incluido (`qc_small.py`) es reducido: no comprueba tonos, sonidos erróneos individuales, similitud del hablante ni sílabas finales cortadas. Conviene escuchar muestras al azar. La ruta del reconocedor se probó una sola vez, con 6 clips de la voz de sustitución, en CPU.
- Las pruebas declaradas por el autor son parciales: `setup.sh` sin `--teacher` y `selftest.sh` se ejecutaron en un único PC (Linux en WSL2); `setup.sh --teacher` no se ejecutó; `gen.py` con VoxCPM2 solo se cargó y no generó audio; no se completó un entrenamiento largo desde el kit.
- Las frases de entrenamiento y los clips no están publicados, ni tampoco los conjuntos de evaluación, las páginas de escucha ni la comprobación de calidad completa, lo que impide reproducir los resultados exactos.
- Los estados del optimizador no están incluidos: reanudar el entrenamiento reinicia optimizadores y orden de lotes, por lo que el resultado no es equivalente a una ejecución continua.
- No se verificó que las emociones declaradas en las columnas `mood` y `mode` correspondan a la emoción real de los clips docentes.
- El experimento de reentrenamiento de Kangwan solo con emociones normales no ha sido probado; el autor advierte que podría olvidar las demás emociones.
- Las instrucciones de entrenamiento continuado son recomendaciones que el autor no llevó hasta el final con escucha de resultados.
- Riesgo de lectura incorrecta, especialmente en nombres propios y palabras extranjeras.
- Los audios generados con VoxCPM2 quedan sujetos a las condiciones propias de VoxCPM2, no solo a la licencia del kit.
- Obligación expresa del autor de avisar de que la voz es sintética y de no imitar a personas reales sin su consentimiento.
- Licencia mixta: el código y los checkpoints son Apache-2.0, pero partes del diccionario del lector de texto provienen de Wiktionary bajo CC BY-SA 4.0, con obligaciones propias de atribución y compartición.
- Al ser un modelo diminuto y sin datos de entrenamiento abiertos, la generalización a dominios no vistos en el corpus del autor no está garantizada.
- Pese a lo que pueda sugerir el nombre del repositorio, no es un modelo de propósito general: no hace generación de texto, razonamiento ni código, solo síntesis de voz tailandesa y utilidades de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Eggchad/xajja-training-kit
- Documentación de uv (requerida por `setup.sh`): https://docs.astral.sh/uv/
- VoxCPM2: no disponible en la información proporcionada (se menciona como proyecto externo de síntesis docente, sin enlace)
- Artículo, repositorio o demo adicionales: no disponible en la información proporcionada
