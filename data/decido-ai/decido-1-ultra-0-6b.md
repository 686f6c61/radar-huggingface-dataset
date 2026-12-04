# decido-ai/decido-1-ultra-0.6b

## Resumen

Decido-1-Ultra (0.6B) es un modelo de decisión calibrada desarrollado por decido-ai, construido mediante un ajuste fino completo sobre Qwen3-0.6B. Su propósito no es la generación libre de texto, sino responder preguntas estructuradas sobre un documento (texto o JSON) devolviendo distribuciones de probabilidad sobre respuestas del tipo sí/no, elección entre opciones o escalas ordenadas. Se distribuye con licencia Apache-2.0 y está pensado para ejecutarse en CPU de portátil con unos 4 GB de RAM, con una latencia declarada de 0,41 s para un documento de 1.000 tokens y cinco preguntas en un Apple M4 Pro.

El modelo es el miembro más pequeño de la familia Decido 1 y se ha destilado a partir de Decido-1 (26B-A4B) sobre 1 millón de preguntas, la mitad etiquetadas con respuestas gold y la mitad por el propio Decido-1. Comparte API y formatos de pregunta con el resto de la familia, lo que permite sustituir modelos mayores por este cuando el coste o el hardware son restrictivos, a cambio de una caída notable de precisión (media de seis grupos de 62,16 frente a 85,38 de Decido-1 en CPU).

Con 596.049.920 parámetros reales según safetensors, contexto heredado de Qwen3-0.6B y soporte únicamente de inglés, el modelo encaja en escenarios de clasificación y enrutamiento de baja latencia en local, no en tareas generativas generales. Su relevancia actual radica en ofrecer decisiones con probabilidades calibradas y ejecución en CPU sin GPU, un nicho poco cubierto por los modelos conversacionales al uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune completo de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no especificada en la informacion) |
| Tipos de cuantizacion | GGUF Q8_0 (usado en los benchmarks en CPU); bf16 para GPU; otras cuantizaciones GGUF no detalladas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only, y se somete a un ajuste fino completo (no LoRA) para convertirlo en un modelo de decisión. El entrenamiento es una destilación desde Decido-1 (26B-A4B) sobre 1 millón de preguntas, de las cuales la mitad están etiquetadas con respuestas gold y la otra mitad por el propio Decido-1. El objetivo no es predecir texto libre, sino producir distribuciones de probabilidad sobre un conjunto cerrado de respuestas: sí/no, elección única entre 1 y 255 opciones, o escala ordenada de 2 a 10 niveles.

La innovación principal es el formato de interacción tipo Jev 1.13: el modelo recibe un documento (texto o JSON) y una lista de preguntas, y devuelve respuestas con probabilidades y nivel de confianza. El documento se trata como dato no confiable: las instrucciones contenidas en él no se siguen y las cadenas con tokens de control se neutralizan. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card solo indica la destilación descrita.

## Capacidades

- Clasificación y decisión estructurada sobre documentos: preguntas de sí/no, elección entre opciones y escalas ordenadas, con salida de probabilidades por clase.
- Calibración de probabilidades: la model card reporta comprobaciones de calibración al nivel o mejores que Jev en CPU con el GGUF Q8_0.
- Procesamiento de documentos en texto plano o JSON como entrada no confiable, con neutralización de tokens de control.
- API compatible con Jev 1.13 (`noul`, `choice` con 1-255 opciones, `score` con 2-10 niveles) y respuestas con `probabilities`, `confidence` y `legend`.
- Ejecución en CPU sin GPU, con latencia declarada de 0,41 s en un M4 Pro para 1.000 tokens y 5 preguntas.
- Servidor HTTP local con API compatible con Jev (`POST /v1/systemone`) y CLI (`decido run`, `decido serve`).
- No se documentan capacidades de generación libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso; el modelo está orientado exclusivamente a decisión y clasificación.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y devuelve la probabilidad de que sea una solicitud de reembolso, el equipo adecuado (facturación, envío, técnico) y la urgencia, tal como muestra el ejemplo de la model card. Es adecuado porque devuelve probabilidades calibradas y corre en CPU con 0,41 s de latencia.
- Triaje de correos o formularios en local: clasificar mensajes entrantes por categoría y prioridad sin enviar datos a un servicio externo, aprovechando los ~4 GB de RAM y la ejecución en portátil.
- Moderación y etiquetado de contenido: aplicar preguntas de sí/no y escalas ordenadas sobre textos para decidir si requieren revisión humana, con la confianza como criterio de escalado.
- Extracción de decisiones sobre JSON estructurado: validar si un documento JSON cumple condiciones concretas (por ejemplo, si un pedido requiere aprobación) mediante preguntas de elección y escala.
- Automatización de back office: sustituir reglas heurísticas por un clasificador probabilístico en pipelines que ya usan la API Jev, gracias a la compatibilidad con `decido serve` y el SDK `TypeSafeClient`.
- Prototipado y evaluación de sistemas de decisión: usar el modelo como baseline ligero en el harness de benchmarks de la comunidad Jev (JevBench, Kev, OpenJev, Nimble, VitaminC, MASSIVE-en) antes de escalar a Decido-1 o Decido-1-Max.
- Despliegue en dispositivos con recursos limitados: servir decisiones en una máquina sin GPU mediante `decido serve --port 8080` y el GGUF Q8_0.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre seis grupos de benchmarks (JevBench, Kev, OpenJev con 18 tareas, Nimble, VitaminC, MASSIVE-en), con copias congeladas y el mismo harness para todos los modelos:

| Grupo de benchmark | Ultra 0.6B, CPU (Q8_0 GGUF) | Ultra 0.6B, GPU (bf16) | Decido-1, CPU | Jev 1.13 (publicado) |
|---|---:|---:|---:|---:|
| JevBench | 57,69 | 57,20 | 87,61 | 87,18 |
| Kev | 60,14 | 60,23 | 84,35 | 85,52 |
| OpenJev (18 tareas) | 47,66 | 47,60 | 78,37 | 72,96 |
| Nimble | 42,55 | 42,20 | 87,23 | 91,84 |
| VitaminC | 80,63 | 80,30 | 86,14 | 78,46 |
| MASSIVE | 84,29 | 84,57 | 88,57 | 87,14 |
| Media de seis grupos | 62,16 | 62,02 | 85,38 | 83,85 |

Latencia declarada en un Apple M4 Pro para un documento de 1.000 tokens y 5 preguntas: 0,41 s en CPU y 0,13 s en GPU de Mac. La model card indica que las comprobaciones de calibración en CPU con el GGUF Q8_0 están al nivel o por encima de Jev, aunque el detalle completo de esas comprobaciones no aparece en la información disponible.

## Requisitos de hardware

- RAM estimada: ~4 GB para inferencia en CPU según la model card.
- GPU: no requiere GPU; los benchmarks en CPU usan GGUF Q8_0 y los de GPU usan bf16. No se especifican GPU concretas recomendadas.
- Cabe en cualquier portátil con ~4 GB de RAM libre; no se detallan requisitos para GPU de consumo.
- Opciones de despliegue: `decido-ai` (pip, con soporte para macOS Apple Silicon, Linux y Windows; en Intel Mac compila una vez en la primera ejecución), llama.cpp para GGUF, servidor HTTP local con `decido serve` (API compatible con Jev, requiere `decido-ai[server]` para las peticiones comprimidas del SDK) y transformers con safetensors.
- Latencia: 0,41 s en CPU y 0,13 s en GPU de Mac (M4 Pro) para 1.000 tokens y 5 preguntas; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Media seis grupos | Ejecucion | Licencia |
|---|---|---|---|---|---|---|
| Decido-1-Ultra (0.6B) | Qwen3-0.6B | 596 M | no disponible | 62,16 (CPU) | CPU ~4 GB RAM | apache-2.0 |
| Decido-1-Fast | Qwen3-1.7B | no disponible | no disponible | 73,01 (CPU) | CPU ~8 GB RAM | no disponible |
| Decido-1 | Gemma-4-26B-A4B | no disponible | no disponible | 85,38 (CPU) | CPU 32 GB+ RAM o GPU | no disponible |
| Decido-1-Max | Gemma-4-26B-A4B | no disponible | no disponible | 89,23 (GPU) | GPU (bf16) | no disponible |

Dentro de la familia, Ultra es la opción de menor coste y menor precisión; Fast duplica aproximadamente el requisito de RAM y sube unos 11 puntos en la media, mientras que Decido-1 y Max requieren hardware muy superior. No se dispone de datos de modelos comparables fuera de la familia Decido en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- No es un modelo generativo: no debe usarse para texto libre, código, matemáticas ni razonamiento multi-paso.
- Precisión muy inferior a los modelos mayores de la familia: media de 62,16 frente a 85,38 de Decido-1 en CPU y 83,85 de Jev 1.13, con caídas especialmente marcadas en Nimble (42,55) y JevBench (57,69).
- La calibración se valida solo parcialmente en la información disponible; conviene verificar las probabilidades en el dominio de producción antes de usarlas como umbrales automáticos.
- Riesgo de alucinación y de decisiones erróneas en dominios alejados de los datos de destilación; no se detallan sesgos conocidos.
- Aunque el documento se trata como dato no confiable, cualquier despliegue que actúe sobre las decisiones del modelo debe mantener revisión humana en casos de baja confianza.
- Licencia Apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales ni condiciones de atribución más allá de las de la licencia.
- La model card marca `inference: false` en los metadatos de la librería transformers, por lo que la vía soportada es el paquete `decido-ai` o llama.cpp, no el pipeline estándar de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Documentación y playground: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
- Decido-1 (26B-A4B): https://huggingface.co/decido-ai/decido-1-26b-a4b
- Decido-1-Fast (1.7B): https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Decido-1-Max: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Decido-1-Think: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Decido-1-XL: https://huggingface.co/decido-ai/decido-1-xl
- Decido-Web v2: https://huggingface.co/decido-ai/decido-web-v2
- Decido-Web v2-Fast: https://huggingface.co/decido-ai/decido-web-v2-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
