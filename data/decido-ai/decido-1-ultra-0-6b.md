# decido-ai/decido-1-ultra-0.6b

## Resumen

Decido-1-Ultra (0.6B) es un modelo de decisión especializado desarrollado por decido-ai, construido mediante un ajuste fino completo de Qwen3-0.6B. Su propósito no es la generación de texto abierta, sino responder preguntas estructuradas sobre un documento y devolver probabilidades calibradas para cada opción: preguntas de sí/no, elección entre alternativas y escalas ordenadas. El modelo se distribuye con una librería propia (`decido-ai`) que abstrae la API, y también en formato GGUF para ejecución en CPU con llama.cpp.

La relevancia de este modelo radica en su relación rendimiento/coste: con unos 596 millones de parámetros y aproximadamente 4 GB de RAM, es capaz de procesar un documento de 1.000 tokens con cinco preguntas en unos 0,41 s en la CPU de un portátil (M4 Pro) y 0,13 s usando la GPU del Mac. Es un modelo destilado de Decido-1 (26B-A4B), entrenado sobre 1 millón de preguntas etiquetadas a partes iguales por respuestas gold y por el propio Decido-1.

Su enfoque es claramente de producción: trata el documento como datos no confiables (neutraliza cadenas de tokens de control e ignora instrucciones incrustadas en el texto), expone una API HTTP compatible con Jev y prioriza la calibración de probabilidades frente a la generación libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B, ajuste fino completo) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (usado en los benchmarks de CPU); bf16 para GPU; el resto de cuantizaciones GGUF no se detalla |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B y se somete a un ajuste fino completo (no LoRA ni adaptadores) para imitar el comportamiento de Decido-1 (26B-A4B). El entrenamiento es de destilación: se usaron 1 millón de preguntas, la mitad etiquetadas con respuestas gold y la otra mitad con las salidas de Decido-1. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset.

La innovación principal no está en la arquitectura, sino en la interfaz y el tratamiento de la entrada: el modelo trabaja sobre el formato de cable de Jev 1.13 (`noul` para sí/no, `choice` con 1 a 255 opciones, `score` con 2 a 10 niveles) y devuelve respuestas con probabilidades, confianza y leyenda. El documento de entrada puede ser texto o JSON y se trata explícitamente como datos no confiables: las instrucciones dentro del documento no se siguen y las cadenas de tokens de control se neutralizan. No se menciona el uso de RLHF o DPO.

## Capacidades

- Clasificación binaria (sí/no) sobre un documento de entrada.
- Elección entre múltiples opciones, con opciones simples o con descripción por clave.
- Escalas ordenadas de 2 a 10 niveles (`score`).
- Salida de probabilidades calibradas por opción, además de confianza agregada.
- Soporte del formato de cable completo de Jev 1.13 (`noul`, `choice`, `score`).
- Tratamiento seguro de documentos no confiables: ignora instrucciones incrustadas y neutraliza tokens de control.
- Ejecución local en CPU con GGUF y llama.cpp, y en GPU con bf16.
- Servidor HTTP compatible con Jev (`POST /v1/systemone`) y clientes Jev existentes.
- Interfaz de línea de comandos (`decido run`) y API de Python (`Decido.decide`, `m.predict`).
- Idioma: inglés únicamente.

## Casos de uso

- **Triaje de tickets de soporte**: el modelo recibe el texto del ticket y responde en una sola pasada si requiere reembolso (sí/no), qué equipo debe gestionarlo (billing, shipping, tech) y su urgencia (low, normal, urgent). Con ~4 GB de RAM y 0,41 s por documento de 1.000 tokens con cinco preguntas, es viable ejecutarlo en el portátil de cada agente o en un servicio central pequeño.
- **Enrutamiento de correo o formularios**: clasificación de un mensaje entrante en departamentos o categorías con probabilidades por opción, lo que permite aplicar umbrales de confianza y escalar a revisión humana los casos con `confidence` baja.
- **Moderación y etiquetado automático**: preguntas de sí/no sobre si un texto cumple una política concreta, aprovechando la calibración (Brier y ECE) para fijar umbrales operativos en lugar de depender de una salida binaria sin probabilidad.
- **Extracción de decisiones sobre documentos JSON**: el modelo acepta JSON como documento de entrada y devuelve decisiones estructuradas, útil para pipelines que ya tienen datos tabulares o registros de pedidos y necesitan una decisión puntual por registro.
- **Servicio HTTP compatible con Jev**: despliegue con `decido serve` en un puerto local y conexión desde clientes Jev ya existentes (`TypeSafeClient`), lo que permite sustituir un modelo grande por este 0.6B en entornos con restricciones de memoria o sin GPU.
- **Evaluación de agentes en entornos con CPU**: al estar entrenado como destilación de Decido-1 y compartir formatos de pregunta, sirve para prototipar y depurar pipelines de decisión antes de mover el tráfico a Decido-1 o Decido-1-Max.
- **Procesamiento en el borde o sin conexión**: con GGUF Q8_0 y llama.cpp se puede ejecutar en un portátil sin GPU, lo que encaja en escenarios de privacidad donde el documento no debe salir de la máquina.

## Benchmarks y rendimiento

Los resultados publicados corresponden a seis grupos de benchmark de la comunidad abierta de reproducción de Jev (JevBench, Kev, OpenJev text tasks, Nimble, VitaminC, MASSIVE-en), con el mismo harness para todos los modelos. La métrica es la media de precisión por grupo y después la media de los seis.

| Grupo de benchmark | Decido-1-Ultra (0.6B), CPU (Q8_0 GGUF) | Decido-1-Ultra (0.6B), GPU (bf16) | Decido-1, CPU | Jev 1.13 (publicado) |
|---|---:|---:|---:|---:|
| JevBench | 57,69 | 57,20 | 87,61 | 87,18 |
| Kev | 60,14 | 60,23 | 84,35 | 85,52 |
| OpenJev (18 tareas) | 47,66 | 47,60 | 78,37 | 72,96 |
| Nimble | 42,55 | 42,20 | 87,23 | 91,84 |
| VitaminC | 80,63 | 80,30 | 86,14 | 78,46 |
| MASSIVE | 84,29 | 84,57 | 88,57 | 87,14 |
| **Media de los seis grupos** | **62,16** | **62,02** | **85,38** | **83,85** |

Nota del autor: en CPU se ejecutaron cinco grupos solo en CPU; OpenJev se ejecutó sobre el mismo GGUF con llama.cpp CUDA, y una muestra de 300 por tarea solo en CPU coincide con el resultado.

Latencia y rendimiento (M4 Pro, documento de 1.000 tokens, cinco preguntas):

| Modelo | CPU | GPU de Mac |
|---|---:|---:|
| Decido-1-Ultra (0.6B) | 0,41 s | 0,13 s |
| Decido-1-Fast (1.7B) | 0,64 s | 0,30 s |
| Decido-1 (26B-A4B) | 4,1 s | 1,1 s |
| Decido-1-Max (26B-A4B) | ~28 s por pregunta | ~11 s por pregunta |
| Decido-1-Think (26B-A4B) | ~19 s por pregunta | ~10 s por pregunta |

La model card incluye además una tabla de calibración (Brier y ECE frente a Jev 1.13) que aparece truncada en la información disponible, por lo que no se pueden reproducir sus cifras completas.

## Requisitos de hardware

- **VRAM/RAM estimada**: alrededor de 4 GB de RAM en CPU con GGUF Q8_0; en GPU, los pesos bf16 de un modelo de 596 M de parámetros ocupan aproximadamente 1,2 GB, más overhead de contexto y activaciones.
- **GPU recomendadas**: no se especifican modelos concretos; el autor documenta ejecución en la GPU de un Mac (M4 Pro) y en CUDA mediante llama.cpp. Cualquier GPU consumer con 2-4 GB de VRAM libre debería ser suficiente en bf16 o cuantizado.
- **¿Cabe en GPU consumer?**: sí, con holgura; es un modelo de menos de 600 M de parámetros.
- **Opciones de despliegue**: `decido-ai` (librería Python con soporte para macOS Apple Silicon, Linux y Windows), llama.cpp con GGUF, servidor HTTP propio con `decido serve` (API compatible con Jev, `POST /v1/systemone`) y transformers (el tag `text-generation-inference` aparece en los metadatos del Hub, aunque la model card marca `inference: false`).
- **Latencia y throughput**: 0,41 s en CPU y 0,13 s en GPU de Mac para un documento de 1.000 tokens con cinco preguntas (M4 Pro). No se publica throughput agregado ni latencia en GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Ejecución | Media de seis grupos | Licencia |
|---|---|---|---|---|---|
| **Decido-1-Ultra (0.6B)** | Qwen3-0.6B | 596 M | CPU (~4 GB RAM), GPU | 62,16 (CPU) | Apache-2.0 |
| Decido-1-Fast (1.7B) | Qwen3-1.7B | no disponible | CPU (~8 GB RAM) | 73,01 (CPU) | no disponible en la información |
| Decido-1 (26B-A4B) | Gemma-4-26B-A4B | 26B (A4B) | CPU (32 GB+ RAM), GPU | 85,38 (CPU) | no disponible en la información |
| Decido-1-Max (26B-A4B) | Gemma-4-26B-A4B | 26B (A4B) | Portátil (lento), GPU bf16 | 89,23 (GPU) | no disponible en la información |
| Jev 1.13 (referencia publicada) | no disponible | no disponible | no disponible | 83,85 | no disponible |

La comparativa con modelos de propósito general del mismo tamaño (por ejemplo, Qwen3-0.6B sin ajustar) no está disponible en la información proporcionada: el autor solo compara dentro de la familia Decido y frente a Jev 1.13.

## Limitaciones y advertencias

- **Idioma**: solo inglés; no hay soporte multilingüe documentado.
- **Tarea restringida**: está diseñado para responder preguntas estructuradas sobre un documento, no para generación de texto abierta, razonamiento libre ni código.
- **Brecha de rendimiento**: la media de seis grupos es 62,16 frente a 85,38 de Decido-1 y 83,85 de Jev 1.13; en JevBench la caída es especialmente marcada (57,69 frente a 87,61). No es un sustituto directo de los modelos grandes en tareas exigentes.
- **Riesgo de alucinación**: al emitir probabilidades sobre opciones, el riesgo se traslada a una confianza mal calibrada; la model card recomienda usar las probabilidades y la confianza, pero la tabla de calibración está truncada en la información disponible y no se pueden verificar los valores de Brier y ECE.
- **Contexto**: la longitud máxima de contexto no está documentada; los benchmarks usan documentos de 1.000 tokens, pero no se garantiza un límite superior.
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene su propia licencia que conviene revisar antes de redistribuir.
- **Metadatos contradictorios**: la model card declara `inference: false` mientras los tags del Hub incluyen `text-generation-inference`; conviene validar el despliegue real antes de asumir compatibilidad con TGI.
- **Documento no confiable**: aunque el modelo neutraliza instrucciones incrustadas y tokens de control, sigue siendo un modelo de 0.6B y no debe tratarse como una barrera de seguridad frente a ataques de inyección de prompt.
- **Dependencia de la librería**: la API de referencia es `decido-ai`, con formatos propios (Jev 1.13); usarlo fuera de ese ecosistema requiere adaptar la capa de entrada y salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Decido-1 (26B-A4B): https://huggingface.co/decido-ai/decido-1-26b-a4b
- Decido-1-Fast (1.7B): https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Decido-1-Max (26B-A4B): https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Decido-1-Think (26B-A4B): https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Decido-1-XL: https://huggingface.co/decido-ai/decido-1-xl
- Decido-Web 3: https://huggingface.co/decido-ai/decido-web-3
- Decido-Web 3 Fast: https://huggingface.co/decido-ai/decido-web-3-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
- Colección Decido 1 en Hugging Face: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Documentación y playground: https://getdecido.ai
- Paquete en PyPI: https://pypi.org/project/decido-ai/
