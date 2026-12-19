# CompiwerAI/YUBA-XV

## Resumen

Mtrini SVL 2.1 Pro (publicado inicialmente en el Hub como YUBA-XV) es un modelo de lenguaje y vision de 9.409.813.744 parametros desarrollado por Compiwer AI (Marruecos) y distribuido con licencia Apache-2.0. Se construye sobre Mtrini SVL 2.0 mediante una ronda de Gated Self-Training, una metodologia en la que cada ronda de entrenamiento solo se conserva si ningun benchmark monitorizado cae mas alla de un margen fijado de antemano. El modelo razona antes de responder, procesa imagenes y cubre ingles, frances, arabe y darija marroqui.

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con 32 capas (24 de atencion lineal y 8 de atencion completa), tamano oculto de 4.096, 16 cabezas de consulta y 4 de clave-valor, y una ventana de contexto de 262.144 tokens. El codificador de vision tiene 27 capas, parches de 16 px y fusion 2 x 2. El vocabulario es de 248.320 tokens y los pesos se publican en BF16 (18,8 GB).

Su relevancia actual reside en dos aspectos: es uno de los pocos modelos abiertos con soporte declarado de darija marroqui junto a arabe estandar, frances e ingles, y aplica un esquema de entrenamiento con control de regresion por ronda que documenta explicitamente las ganancias y perdidas de cada iteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal con atencion hibrida: 24 capas de atencion lineal y 8 de atencion completa) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en BF16) |
| Idiomas soportados | ingles, frances, arabe, darija marroqui |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 18,8 GB) |

Datos adicionales de arquitectura: tamano oculto de 4.096, 16 cabezas de consulta y 4 de clave-valor, vocabulario de 248.320 tokens, codificador de vision de 27 capas con parches de 16 px y fusion 2 x 2.

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo vision-language con atencion hibrida: de las 32 capas, 24 emplean atencion lineal y 8 atencion completa. Esta combinacion permite sostener una ventana de contexto de 262.144 tokens reduciendo el coste cuadratico de la atencion completa en la mayor parte de la red. El codificador de vision consta de 27 capas, opera con parches de 16 px y aplica una fusion 2 x 2 antes de proyectar las representaciones visuales al espacio del modelo de lenguaje. La interfaz de procesamiento es `AutoModelForImageTextToText` y `AutoProcessor` de `transformers`, con la arquitectura `qwen3_5`.

El entrenamiento parte de Mtrini SVL 2.0 y aplica una ronda de Gated Self-Training. El procedimiento es iterativo: tras cada ronda se reevaluan todos los benchmarks monitorizados y la ronda solo se conserva si ninguna puntuacion cae mas alla de un margen preestablecido antes del entrenamiento; en caso contrario se descarta y se mantiene el checkpoint anterior. Esta release corresponde a la ronda 1. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento previo a la respuesta (el modelo razona antes de contestar, por lo que requiere margen suficiente en `max_new_tokens`).
- Comprension de imagenes y respuesta a preguntas sobre contenido visual (pipeline `image-text-to-text`).
- Razonamiento cientifico y matematico de nivel intermedio: 62,6 en GPQA Diamond y 41,7 en HMMT February 2026 (media de 4 intentos).
- Generacion de codigo: 15,0 en LiveCodeBench v6 (hard) con el criterio de que pasen todas las pruebas.
- Generacion de SQL: 52,5 de exactitud de ejecucion en BIRD dev.
- Multilingueismo en ingles, frances, arabe estandar y darija marroqui; 63,7 en DarijaMMLU (400 preguntas).
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo solo texto: basta con omitir la entrada de imagen en los mensajes.
- Compatibilidad con endpoints y servidor OpenAI-compatible via vLLM.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en darija marroqui y arabe: el modelo mantiene conversaciones multi-turno con hasta 262.144 tokens de contexto y responde en darija, lo que permite desplegar asistencia en el dialecto real de los usuarios en lugar de limitarse al arabe estandar.
- Analisis de documentos escaneados en contextos administrativos francoparlantes: al combinar vision y frances, puede extraer y resumir informacion de formularios, facturas o correspondencia oficial sin un pipeline OCR separado.
- Generacion asistida de consultas SQL sobre esquemas de bases de datos: con 52,5 de exactitud de ejecucion en BIRD dev, es util como borrador de consultas que un analista revisa antes de ejecutarlas en produccion.
- Clasificacion y descripcion de imagenes en aplicaciones de inventario o catalogacion: el codificador de vision de 27 capas permite etiquetar productos o describir fotografias en ingles, frances o arabe.
- Tutorizacion de ciencias a nivel de grado: con 62,6 en GPQA Diamond, puede resolver y explicar preguntas de fisica, quimica y biologia, aunque conviene verificar los resultados en temas de alta especialidad.
- Procesamiento de conversaciones largas con recuperacion de informacion: la ventana de 262.144 tokens permite cargar contratos, historiales o documentacion extensa y hacer preguntas sobre ella en una sola pasada.
- Prototipado rapido de asistentes multimodales: al ser compatible con `vLLM serve` y exponer una API OpenAI-compatible, se puede integrar en un stack existente sin adaptadores personalizados.

## Benchmarks y rendimiento

Resultados publicados por Compiwer AI, comparando Mtrini SVL 2.1 Pro con su modelo base Mtrini SVL 2.0 bajo los mismos tests y ajustes. Las puntuaciones son porcentajes.

| Categoria | Benchmark | Ajuste | Mtrini SVL 2.0 | Mtrini SVL 2.1 Pro | Delta |
|---|---|---|---:|---:|---:|
| Razonamiento | Humanity's Last Exam | solo texto, correccion estricta | 6,2 | 7,7 | +1,5 |
| Ciencia | GPQA Diamond | no especificado | 58,6 | 62,6 | +4,0 |
| Matematicas | HMMT February 2026 | media de 4 intentos | 40,2 | 41,7 | +1,5 |
| Matematicas | MathArena Apex 2025 | media de 4 intentos | 0,0 | 0,0 | 0,0 |
| Programacion | LiveCodeBench v6 (hard) | deben pasar todas las pruebas | 7,5 | 15,0 | +7,5 |
| Programacion | Codeforces 2000+ | pruebas oficiales | 1,7 | 1,7 | 0,0 |
| SQL | BIRD dev | exactitud de ejecucion | 54,2 | 52,5 | -1,7 |
| Darija | DarijaMMLU | 400 preguntas | 64,5 | 63,7 | -0,8 |

Advertencias del propio autor: no son resultados oficiales de leaderboard; cada pregunta se respondio una sola vez salvo que el ajuste indique lo contrario; Humanity's Last Exam se corrigio sin modelo juez, por lo que la cifra es inferior a la de los numeros oficiales; las caidas en BIRD dev y DarijaMMLU quedan dentro del margen preestablecido por la puerta de entrenamiento.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 18,8 GB solo de pesos, por lo que el autor recomienda una GPU con al menos 24 GB de memoria.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 de 24 GB para BF16 en el limite; para contextos muy largos (hasta 262.144 tokens) es necesario mas memoria por la cache KV.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y modelos equivalentes con 24 GB o mas, siempre que se reserve margen para la cache KV y los tokens de razonamiento.
- Opciones de despliegue: `vLLM` mediante `vllm serve CompiwerAI/Mtrini-SVL-2.1-Pro`, que levanta un servidor compatible con la API de OpenAI; tambien `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`. No se mencionan soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Requisito de version: es necesaria una version reciente de `transformers` que soporte la arquitectura `qwen3_5`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de terceros. La unica comparacion documentada es frente a Mtrini SVL 2.0, el modelo base del mismo autor, con los resultados recogidos en la seccion de benchmarks. Los modelos alternativos de la misma categoria (vision-language de ~9-10B con licencia permisiva) no aparecen citados en la model card.

## Limitaciones y advertencias

- Matematicas de competicion: puntuacion de 0,0 en MathArena Apex 2025; el autor lo desaconseja explicitamente para matematicas de nivel competitivo.
- Programacion competitiva: 1,7 en Codeforces 2000+, por lo que no es adecuado para problemas de nivel avanzado.
- Text-to-SQL: la exactitud en BIRD dev cayo de 54,2 a 52,5 en esta ronda, dentro del margen de la puerta de entrenamiento pero en direccion negativa.
- DarijaMMLU: descenso de 64,5 a 63,7, tambien dentro del margen preestablecido.
- Alucinacion: el autor advierte de que, como cualquier modelo de lenguaje, puede equivocarse con confianza y recomienda verificar las salidas importantes.
- Razonamiento previo: el modelo genera tokens de razonamiento antes de la respuesta, lo que exige configurar `max_new_tokens` con margen suficiente y aumenta el coste por peticion.
- Idiomas: la cobertura declarada se limita a ingles, frances, arabe y darija marroqui; no hay datos sobre castellano ni otros idiomas.
- Evaluacion: los resultados no son oficiales de leaderboard, se respondio una sola vez por pregunta en la mayoria de los casos y Humanity's Last Exam se corrigio sin modelo juez, lo que infravalora la cifra frente a numeros oficiales.
- Licencia: Apache-2.0, permisiva para uso comercial; el repositorio incluye la licencia y avisos del modelo base.
- Madurez del ecosistema: el modelo requiere una version reciente de `transformers` con soporte de `qwen3_5`, lo que puede limitar su uso en entornos con dependencias fijadas.

## Enlaces

- Hugging Face: https://huggingface.co/CompiwerAI/YUBA-XV
- Model card de referencia citada: https://huggingface.co/CompiwerAI/Mtrini-SVL-2.1-Pro
- Contacto del autor: hello@compiwer.ai
- X (Twitter) del autor: https://x.com/compiwer_ai
- Paper, blog o demo adicionales: no disponible
