# muyleanging/Citta-NPC-Khmer

## Resumen

Citta-NPC-Khmer (ចិត្ត, "mente" o "corazón" en jemer) es un ajuste fino de Qwen2.5-1.5B-Instruct orientado a la generación de diálogo de PNJ (personajes no jugadores) en videojuegos indie con interacción por voz, con el jemer como idioma principal y el inglés como secundario. Lo desarrolla el usuario independiente muyleanging y su propósito es devolver, en cada turno, un JSON estricto que el motor del juego pueda consumir directamente para disparar síntesis de voz, emoción facial y acciones de juego.

El modelo resuelve un problema muy concreto: los motores de juego necesitan salidas estructuradas y deterministas, no texto libre, y además deben ejecutarse en dispositivo (Android, iOS, Apple Silicon) sin depender de la nube. Para ello se apoya en la ventana de contexto de Qwen2.5 y en un esquema de salida fijo con tres campos (respuesta, emoción y acción), más un campo objetivo opcional.

Con 1.543.714.304 parámetros y un repositorio de 3,1 GB en formato MLX más safetensors, es un modelo pequeño pensado para inferencia local. Su relevancia actual radica en la combinación de un caso de uso de nicho (PNJ de RPG en jemer) con un pipeline completo de voz a voz publicado por el mismo autor: ASR, LLM y TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct; el autor no la especifica) |
| Tipos de cuantizacion | 4 bits (variante publicada Citta-NPC-Khmer-4bit, 839 MB); pesos base en safetensors/MLX |
| Idiomas soportados | jemer (km), ingles (en); mezcla de codigo jemer-ingles en registro de videojuegos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y MLX; variante cuantizada a 4 bits |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención causal estándar, y se ajusta mediante fine-tuning supervisado sobre diálogo de PNJ en jemer. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; esa información figura como no disponible.

La innovación principal no está en la arquitectura sino en el formato de salida y en los datos: cada turno se emite como JSON estricto con los campos `reply`, `emotion`, `action` y `target`. El modelo cubre ocho emociones (neutral, happy, curious, angry, sad, fearful, proud, mysterious), once acciones de juego (none, offer_quest, complete_quest, open_shop, give_item, give_clue, heal_player, attack, flee, follow_player, end_dialogue) y tres registros de habla (casual, polite, royal), incluyendo jemer histórico de la época de Angkor y jemer moderno. El entrenamiento incorpora jemer hablado y mezcla de código jemer-inglés propia de videojuegos, de modo que el modelo tolera entradas ruidosas procedentes de un sistema ASR.

## Capacidades

- Generación de diálogo de PNJ en jemer con salida JSON estricta y parseable por el motor del juego.
- Clasificación de emoción facial entre ocho categorías por turno.
- Selección de acción de juego entre once tipos, con campo objetivo para items y entidades.
- Control de registro lingüístico: casual, cortés y real (jemer histórico de Angkor y jemer moderno).
- Robustez frente a transcripciones ASR y mezcla de código jemer-inglés.
- Conversación multi-turno orientada a rol e interacción con el jugador.
- Integración en cadena con ASR (Sota-ASR-Khmer-26M-ONNX) y TTS (Katha-Lite-TTS-Khmer, VoxPocket-v6) del mismo autor.
- No se documentan capacidades de tool calling genérico, visión, audio nativo ni modo de razonamiento explícito.

## Casos de uso

- Diálogo de PNJ en RPG indie: el motor envía el turno del jugador y recibe un JSON con respuesta, emoción y acción, que se usa para disparar la animación facial y el evento de juego en una sola pasada.
- Integración voz a voz en dispositivo: combinado con el ASR y el TTS del autor, permite conversaciones habladas con PNJ en Android, iOS o Apple Silicon sin conexión a la nube.
- Misiones y economía del juego: las acciones `offer_quest`, `complete_quest`, `open_shop`, `give_item` y `give_clue` permiten que el PNJ modifique el estado del juego de forma controlada y validable.
- Combate y comportamiento reactivo: las acciones `attack`, `flee`, `heal_player` y `follow_player` habilitan PNJ hostiles, aliados o curanderos que reaccionan al jugador mediante lenguaje natural.
- Ambientación histórica: el registro `royal` con jemer de Angkor sirve para PNJ de templos, cortesanos o narradores en juegos de temática histórica jemer.
- Prototipado rápido en Unity, Godot o Flutter: al ser un modelo de 1,5B parámetros con variante de 4 bits de 839 MB, se puede embeber en builds de desarrollo y probar guiones sin infraestructura de servidor.
- Localización y doblaje asistido: el JSON estructurado facilita generar líneas de diálogo con emoción etiquetada para su posterior grabación o síntesis.

## Benchmarks y rendimiento

Evaluación del autor sobre 40 turnos de RPG en jemer reservados (held-out):

| Metrica | Resultado |
|---|---|
| JSON estricto válido | 100,0 % (40/40) |
| Precisión de emoción | 92,5 % (37/40) |
| Precisión de acción | 87,5 % (35/40) |
| Precisión de objetivo | 87,5 % (35/40) |
| Pérdida de validación final | 0,012 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3 GB en precisión completa (fp16) para los 1,54B parámetros; aproximadamente 1 GB en la variante de 4 bits (839 MB de pesos más overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más para fp16; para la variante de 4 bits basta con 2 GB, por lo que cabe en RTX 3050, RTX 4060, Apple Silicon (M1 en adelante) y GPUs integradas recientes.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluida la mayoría de portátiles.
- Despliegue: MLX (formato nativo del repositorio, para Apple Silicon), llama.cpp/Ollama mediante conversión a GGUF, y vLLM o TGI para servir el modelo base en fp16. Para móvil, la vía prevista es la variante de 4 bits embebida en la app.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera inferencia interactiva en tiempo real en Apple Silicon y en GPU consumer, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Citta-NPC-Khmer | 1,54B | no disponible | Diálogo de PNJ en jemer con JSON estructurado | Apache 2.0 | Hugging Face (MLX, 4 bits) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (según el modelo base) | Instrucción general multilingüe | Apache 2.0 | Hugging Face, amplia adopción |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (según el modelo base) | Instrucción general multilingüe | Qwen Research License | Hugging Face |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Instrucción general ligera | Llama 3.2 Community License | Hugging Face, Ollama |

La ventaja de Citta-NPC-Khmer frente a los modelos generales es la salida JSON garantizada y el ajuste específico al jemer y a la semántica de juego; su desventaja es la ausencia de benchmarks estándar y una adopción prácticamente nula (0 descargas y 0 likes en el momento de la consulta).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre diálogo de RPG en jemer, puede reproducir estereotipos de género o de rol propios del género.
- Riesgo de alucinación: bajo en el formato (100 % de JSON válido en la evaluación del autor), pero el contenido de las respuestas no está verificado y puede inventar detalles de la trama o del mundo.
- Cobertura de idioma limitada a jemer e inglés; el rendimiento fuera de esos idiomas no está evaluado.
- La evaluación se basa en solo 40 turnos, una muestra pequeña que no garantiza el comportamiento en producción con contextos largos o entradas ASR muy degradadas.
- La longitud de contexto efectiva no está documentada; conviene validarla antes de diseñar conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio está en formato MLX; para otros entornos hay que convertir los pesos, y la variante de 4 bits es la única cuantización publicada.
- Adopción mínima: sin descargas ni validación de la comunidad, no se recomienda como dependencia crítica sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muyleanging/Citta-NPC-Khmer
- Variante de 4 bits: https://huggingface.co/muyleanging/Citta-NPC-Khmer-4bit
- Repositorio y estudio de playtest: https://github.com/MuyleangIng/Citta-NPC-Khmer
- ASR asociado: https://huggingface.co/muyleanging/Sota-ASR-Khmer-26M-ONNX
- TTS asociado: https://huggingface.co/muyleanging/Katha-Lite-TTS-Khmer
- TTS alternativo: https://huggingface.co/muyleanging/VoxPocket-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
