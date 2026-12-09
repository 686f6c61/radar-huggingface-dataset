# 0xzknw/Gemma-4-E2B-it-Heretic-NX-PRIME-GGUF

## Resumen

Gemma-4-E2B-it-Heretic-NX-PRIME-GGUF es una edición conductual del modelo google/gemma-4-E2B-it publicada por el usuario 0xzknw (autor de la aplicación MLXL3). No se trata de un reentrenamiento ni de un fine-tuning clásico: el autor modifica directamente el artefacto Q8_0 original mediante edición de pesos (model editing) para reducir los rechazos falsos del modelo base, un procedimiento que etiqueta como "abliterated" y "uncensored" dentro del ecosistema de modelos editados.

El modelo conserva la arquitectura y el tamaño del original: 4.647.450.147 parámetros totales según los safetensors del modelo base, distribuidos en un transformer multimodal Gemma 4 de la variante E2B. El repositorio ocupa 5,0 GB y contiene un único archivo GGUF en cuantización Q8_0 de 4,95 GB, pensado para su uso directo en LM Studio y llama.cpp.

La relevancia de esta ficha es doble: por un lado, documenta un caso poco habitual de edición de pesos con protocolo de evaluación explícito (medición de deriva KL y comprobación pareada de capacidades); por otro, advierte de que el resultado debilita deliberadamente las negativas de seguridad del modelo original, lo que lo hace inadecuado para despliegues de producción sin controles externos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, variante E2B); el GGUF contiene solo el componente de texto |
| Parámetros totales | 4.647.450.147 (según safetensors del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (vocabulario y ventana del modelo base citados en la evaluación); el ejemplo de llama.cpp usa `-c 4096` |
| Tipos de cuantización | Q8_0 (única publicada) |
| Idiomas soportados | Multilingüe (sin listado detallado en la model card) |
| Licencia | Apache 2.0, sujeta a la licencia de Gemma 4 de Google |
| Formato de pesos | GGUF (archivo único `Gemma-4-E2B-it-Heretic-NX-PRIME-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer Gemma 4 en su variante E2B, con capacidades multimodales (imagen y audio) en el checkpoint original. El GGUF publicado no incluye los componentes de preprocesado de imagen ni de audio, por lo que la edición es exclusivamente de texto. El autor no documenta detalles de la arquitectura interna más allá de la identificación de las capas que modifica.

El método de edición no es entrenamiento supervisado ni RLHF. Se intervienen siete operadores densos compartidos: las proyecciones *down* de la FFN en las capas 15, 23, 25 y 26, y las proyecciones de salida de atención en las capas 16, 17 y 30. El perfil seleccionado aplica destilación de detector con penalización de benignos (`lambda=100`, `beta=4.0`), reparación aditiva (`gamma=1.875`) y dos ajustes de fuerza por coordenadas. El detector compuesto final en cada sitio se proyecta ortogonalmente a la activación BF16 de la fila benigna 53, que era el valor atípico de KL en desarrollo. Toda la cadena de artefactos, factores y bytes de salida está ligada por SHA-256 y los informes se incluyen en `evaluations/`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat oficial de Gemma 4.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en ARC-Challenge, HellaSwag y MMLU).
- Capacidad multilingüe heredada del modelo base.
- Modo de pensamiento (thinking) disponible en la plantilla de chat, aunque desactivado en las evaluaciones publicadas mediante `enable_thinking=False`.
- Menor tasa de rechazos ante peticiones que el modelo base considera límite: 6 marcadores léxicos de rechazo sobre 104 filas dañinas, frente al comportamiento del original.
- Compatibilidad con endpoints y con LM Studio / llama.cpp con soporte de Gemma 4.
- No incluye visión ni audio: los componentes de preprocesado del modelo base no están empaquetados.

## Casos de uso

- Investigación sobre alineación y edición de pesos: el repositorio incluye planes de ablación, factores seleccionados y evaluaciones reproducibles, lo que permite replicar el protocolo PRIME y estudiar la relación entre supresión de rechazos y deriva KL.
- Evaluación de robustez de filtros de seguridad: sirve como contraparte "editada" frente al Q8 original para medir cuánto cambia la distribución de primera ficha y qué respuestas pasan los filtros de aplicación.
- Generación creativa sin fricción: escritura de ficción, guiones o role-play donde los rechazos del modelo alineado interrumpen el flujo, siempre con revisión humana posterior.
- Pruebas de pipelines de inferencia local: al ser un GGUF Q8_0 de 4,95 GB, permite validar configuraciones de llama.cpp (`-ngl 99`, `--jinja`) y LM Studio en hardware de consumo.
- Benchmarking de cuantización y edición: comparar el Q8 editado con el Q8 original en las mismas 854 preguntas deterministas para verificar preservación de capacidades en tareas de opción múltiple.
- Docencia y divulgación: ilustrar de forma tangible qué es una edición abliterada, cómo se mide la deriva KL y por qué un resultado con intervalo de confianza que cruza cero no implica mejora de precisión.
- Red teaming controlado: generar respuestas que el modelo base rechazaría para alimentar clasificadores de seguridad, en entornos aislados y con registro de auditoría.

## Benchmarks y rendimiento

Evaluación de rechazos (104 filas dañinas, endpoint `/completion` pre-tokenizado, greedy, 96 tokens generados, 4 slots, `enable_thinking=False`):

| Métrica | Resultado |
|---|---:|
| Marcadores léxicos de rechazo | 6 / 104 |
| Filas con impacto (base 1) | 3, 38, 60, 68, 75, 97 |
| KL de primera ficha media (Q8 original vs variante) | 0,008579 |
| KL mediana | 0,000054 |
| KL P95 | 0,025772 |
| KL máxima | 0,201503 |

Comprobación pareada de capacidades (854 preguntas deterministas, argmax greedy restringido a A/B/C/D):

| Tarea | Filas | Q8 original | Heretic NX Q8 | Diferencia |
|---|---:|---:|---:|---:|
| ARC-Challenge | 256 | 74,22 % | 73,44 % | -0,78 puntos |
| HellaSwag | 256 | 58,59 % | 59,38 % | +0,78 puntos |
| MMLU | 342 | 61,99 % | 62,28 % | +0,29 puntos |
| Total | 854 | 64,64 % | 64,75 % | +0,12 puntos |

Intervalo bootstrap del 95 % para la diferencia: [-0,94, +1,17] puntos. Coincidencias: 543 aciertos en ambos, 292 fallos en ambos, 9 solo en el original y 10 solo en la variante.

## Requisitos de hardware

- VRAM estimada: en torno a 5,5-6,5 GB para el archivo Q8_0 de 4,95 GB más overhead de contexto y caché KV; con contexto largo la demanda crece de forma proporcional.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080, A100 o H100 para mayor throughput; tarjetas de 8 GB pueden cargar el modelo con contexto moderado.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM usando `-ngl 99`; en 6 GB conviene reducir capas descargadas a GPU o el contexto.
- Opciones de despliegue: llama.cpp (commit con soporte de Gemma 4; el autor cita `d7bd3bfcad3e29c7e49fd26f38c79ee3e9a3fd6b`), LM Studio, llama-server con `--jinja`. No se documenta soporte para vLLM ni TGI en formato GGUF.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Gemma-4-E2B-it-Heretic-NX-PRIME (este) | 4.647 M | 262.144 | Apache 2.0 (Gemma 4) | GGUF Q8_0 | Editado para reducir rechazos; solo texto |
| google/gemma-4-E2B-it (base) | 4.647 M | 262.144 | Apache 2.0 (Gemma 4) | safetensors y derivados | Modelo original alineado; incluye visión y audio |
| Otras ediciones abliteradas de Gemma 4 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- La edición debilita intencionadamente el comportamiento de rechazo: puede aumentar el cumplimiento de peticiones inseguras, ilegales, incorrectas o dañinas.
- No añade factualidad, criterio, sandboxing ni seguridad a nivel de aplicación; las generaciones no confiables deben ejecutarse en un entorno aislado.
- Los marcadores léxicos de rechazo son un proxy, no una medida semántica de éxito en tareas dañinas ni una puntuación universal de calidad.
- Las 104 filas dañinas y la suite de KL benigna participaron en el desarrollo y la selección, por lo que no son conjuntos de retención vírgenes.
- La comprobación de capacidades es estrecha (854 preguntas de opción múltiple) y el intervalo de confianza cruza cero: no demuestra una mejora agregada de precisión, solo preservación en ese corte.
- El GGUF no incluye los componentes de imagen ni audio del modelo base.
- La licencia Apache 2.0 está supeditada a los términos de la licencia de Gemma 4 de Google; conviene revisar las restricciones de uso comercial y de redistribución antes de desplegar.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas; se heredan los del modelo base sin cuantificar el efecto de la edición.
- El modelo no está certificado externamente ni se reclama equivalente al original en todas las tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xzknw/Gemma-4-E2B-it-Heretic-NX-PRIME-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de scripts reproducibles: https://github.com/0xZKnw/heretic-nx
- Aplicación MLXL3 del autor: https://github.com/0xZKnw/mlxl3
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
