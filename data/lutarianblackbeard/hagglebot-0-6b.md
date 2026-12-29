# LutarianBlackBeard/hagglebot-0.6b

## Resumen
Hagglebot 0.6B es un modelo de lenguaje especializado en tareas de negociación telefónica, desarrollado por LutarianBlackBeard como componente interno del proyecto Hagglebot, un sistema en el que los agentes de dos personas negocian el precio de un artículo durante una llamada en directo. Parte de Qwen3-0.6B y se ha afinado para cuatro tareas concretas: interpretar lo que un usuario comunica a su agente antes de la llamada, entender comentarios privados durante la conversación, seleccionar una táctica de negociación de un menú previamente tarifado por código, y formular la frase final usando un marcador `PRICE` para el importe.

Con 596 millones de parámetros y un único archivo GGUF Q8 de aproximadamente 0,6 GB, está pensado para ejecutarse en un procesador convencional con alrededor de 1 GB de memoria, sin necesidad de GPU. Su licencia es Apache 2.0 y el idioma soportado es únicamente inglés. Es relevante como ejemplo de fine-tuned de tamaño muy reducido orientado a una aplicación vertical concreta, donde el código externo fija todos los números y valida las respuestas del modelo, en lugar de confiar en el modelo como razonador general.

No es un modelo de chat general: el propio autor advierte explícitamente de que no debe usarse para negociar sin los controles de código que acompañan al proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-0.6B (no disponible el detalle interno exacto) |
| Parametros totales | 596.049.920 (≈0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (archivo `hagglebot-0.6b-q8.gguf`) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento
El modelo se construye a partir de Qwen3-0.6B (Qwen team, Apache 2.0) mediante un fine-tuning que modifica únicamente las **14 capas superiores**, manteniendo el resto de la red base. Los datos de entrenamiento proceden de tres fuentes propias: un banco de frases elaborado por el equipo, self-play entre dos agentes y líneas generadas por agentes basados en Qwen3-4B que debatieron entre sí. No se han usado llamadas reales ni datos personales.

Los pesos publicados son la media de dos ejecuciones de entrenamiento, almacenados en formato de 8 bits (`hagglebot-0.6b-q8.gguf`, SHA-256 `955fd4a0003c49bd9f82bcf8e4cb2f9e63687785cafa6f6dadc6e83070b38449`). El pipeline de entrenamiento es público en el repositorio de GitHub del proyecto. No se menciona uso de RLHF o DPO, ni detalles sobre número de tokens o composición exacta del dataset.

## Capacidades
- Interpretación de instrucciones prellamada: entender qué quiere el usuario antes de iniciar la negociación.
- Comprensión de comentarios privados durante la llamada (los que el usuario comunica solo a su agente).
- Selección de tácticas de negociación por nombre, a partir de un menú cuyos precios y condiciones fija el código externo.
- Generación de la frase de réplica con el hueco `PRICE` reservado para que el código inserte el importe.
- Abstención ante baja confianza: cuando no entiende una pista o jerga, el sistema pide aclaración al usuario.
- Modo conversacional en inglés, orientado a diálogo corto de negociación.

## Casos de uso
- Negociación telefónica automatizada entre agentes: el modelo se integra en el backend de Hagglebot para generar turnos de negociación en tiempo real durante una llamada, apoyándose en el control de precios por código.
- Asistente de voz para venta de segunda mano: el modelo interpreta el objetivo del vendedor o comprador antes de la llamada y formula ofertas consistentes con el menú de tácticas.
- Sistemas de puja con reglas de negocio externas: la combinación de un modelo pequeño y código que valida cada importe sirve para entornos donde no se puede confiar en un LLM generalista para fijar cifras.
- Despliegue local en hardware sin GPU: al caber en ~1 GB de RAM ejecutado con llama.cpp, encaja en entornos de borde, Raspberry Pi o portátiles sin aceleración.
- Prototipado de agentes de voz dentro de hackathons o demos: el modelo y su pipeline público facilitan reproducir el flujo completo sin dependencias de nube.
- Investigación sobre fine-tuning de modelos pequeños para tareas verticales: sirve como referencia metodológica por el ajuste limitado a las 14 capas superiores y el uso de self-play.

## Benchmarks y rendimiento
Únicos resultados publicados en la model card, correspondientes a exámenes propios del equipo:

| Metrica | Este modelo | Solo reglas escritas |
| --- | --- | --- |
| Examen de práctica (207 casos), aciertos | 89,4% | 50,2% |
| Examen de práctica, errados sin preguntar antes | 4,8% | 29,0% |
| Examen final (77 casos), aciertos | 89,6% | 50,6% |
| Examen final, errados sin preguntar antes | 0 de 77 | 19 de 77 |
| Frases excluidas del entrenamiento (95), aciertos | 77,9% | no ejecutado |

El autor advierte de que los exámenes y los datos de entrenamiento fueron creados por el propio equipo, por lo que en llamadas reales cabe esperar prestaciones inferiores. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados.

## Requisitos de hardware
- Memoria estimada: ~1 GB de RAM con la cuantización Q8 publicada.
- GPU recomendadas: no necesaria; funciona en CPU (procesador ordinario).
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo, aunque está diseñado para no requerirla.
- Opciones de despliegue: llama.cpp / GGUF; el proyecto ofrece scripts (`uv sync --extra local` y `hagglebot.get_model`) para descargar e integrar el modelo localmente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hagglebot 0.6B | ~0,6B | no disponible | 89,4–89,6% en exámenes propios | Apache 2.0 | GGUF en HF + repo GitHub |
| Qwen3-0.6B (base) | ~0,6B | no disponible | no disponible en esta ficha | Apache 2.0 | HF |
| Qwen3-4B (usado en entrenamiento) | ~4B | no disponible | no disponible en esta ficha | Apache 2.0 | HF |

No se dispone de datos comparativos con otros modelos de negociación especializados en la información proporcionada.

## Limitaciones y advertencias
- Solo inglés; no cubre otros idiomas.
- Entrenado con intercambios simulados de segunda mano entre dos personas, no con llamadas reales.
- Puede malinterpretar jerga y pistas implícitas; el sistema debe pedir aclaración cuando la confianza baja.
- Puede describir artículos de manera que no coincida con el anuncio original; los controles de código cubren solo los casos conocidos.
- No debe usarse como modelo generalista de chat.
- Riesgo de alucinación en importes o descripciones si no se aplica la validación por código descrita por el autor.
- Resultados de los benchmarks autoinformados y con exámenes propios, sin validación externa.

## Enlaces
- Hugging Face: https://huggingface.co/LutarianBlackBeard/hagglebot-0.6b
- Proyecto GitHub: https://github.com/RatChakraborty/TwilioVoiceAIHackathonProject
- Pipeline de entrenamiento: https://github.com/RatChakraborty/TwilioVoiceAIHackathonProject/tree/hagglebot/model
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
