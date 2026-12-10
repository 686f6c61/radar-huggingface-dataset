# krexito/DeepSeek-R1-Distill-Qwen-7B-Math-Code-128K-HydraStream

## Resumen

HydraStream Grand Trinity OS es un conjunto de adaptadores ligeros (denominados "cartuchos" `.hstream`) publicado por el usuario krexito sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.000 millones de parámetros destilado por DeepSeek a partir de su familia R1. El paquete no modifica los pesos del modelo base: este permanece congelado al 100 % y las capacidades adicionales se inyectan mediante tres cartuchos de 2 bits (memoria de contexto largo de 128K, razonamiento matemático y generación de código Python) más un router de cuatro clases de 16 KB que decide en tiempo de inferencia qué cartucho activar o si se desactivan todos.

La propuesta es relevante porque plantea una alternativa al ajuste fino tradicional: en lugar de reentrenar el modelo, se acoplan módulos de muy pequeño tamaño (1,36 MB en total) que, según la model card, elevan métricas concretas sin degradar la perplejidad del modelo original cuando el router los deja en modo Off. El autor reporta mejoras de GSM8K del 27,08 % al 73,96 %, de MBPP del 14,06 % al 57,81 % y una precisión del 100 % en el router sobre un conjunto de validación de 80 ejemplos.

No obstante, el repositorio no contiene pesos en el momento de redactar esta ficha (tamaño de 0,0 GB), no hay descargas ni validación independiente, y la librería `hydrastream_trinity` que aparece en el código de ejemplo no está referenciada en el README como dependencia publicada. Todo el rendimiento descrito procede exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2 de 7B, destilado de DeepSeek-R1); los cartuchos son módulos de adaptación de 2 bits propietarios |
| Parametros totales | 7.000 millones (modelo base); cartuchos: 1,36 MB en disco |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (capacidad declarada del cartucho Vault; contexto nativo del base no especificado) |
| Tipos de cuantizacion | Cartuchos en 2 bits (`.hstream`); router en FP32 o INT8; pesos base en BF16 según el ejemplo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hstream` (cartuchos), `.pt` (router); pesos base en safetensors vía transformers |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7B parámetros obtenido por destilación de trazas de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2.5. Sobre ese modelo congelado, el autor superpone tres cartuchos de 2 bits que actúan como módulos de adaptación de bajo rango o memoria externa comprimida, junto con un router de cuatro clases entrenado para clasificar el prompt entrante en `[Off, Vault_128K, Trim_Math, Trim_Code]`. El router se evalúa con una precisión del 100 % (80/80) sobre un conjunto held-out de 80 ejemplos, un tamaño muestral reducido que limita la confianza estadística.

La innovación declarada es la preservación bit-exacta del comportamiento del modelo base cuando el router selecciona Off: la model card afirma una diferencia máxima de logits de 0,000000 sobre WikiText-2, es decir, que el modelo sin cartuchos activos produce exactamente las mismas salidas que el original. No se detalla la composición del dataset de entrenamiento de los cartuchos, el número de tokens utilizados, ni si hubo RLHF o DPO. Tampoco se especifica el mecanismo interno de los archivos `.hstream` más allá de su cuantización a 2 bits y su tamaño (308,4 KB para el Vault y 544,2 KB para cada cartucho de Math y Code).

## Capacidades

- Generación de texto y razonamiento en cadena mediante etiquetas think, heredadas del modelo base destilado de DeepSeek-R1.
- Razonamiento matemático reforzado: el cartucho Trim_Math eleva GSM8K del 27,08 % al 73,96 % y MATH-500 del 36,67 % al 45,00 %, con trazas de razonamiento más cortas (2,80× y 1,46× respectivamente).
- Generación de código Python: el cartucho Trim_Code eleva MBPP pass@1 (ejecución real) del 14,06 % al 57,81 %.
- Memoria de contexto largo de 128K tokens mediante el cartucho Vault, con recuperación de 1 salto y 3 saltos al 100 % según el autor.
- Enrutamiento automático por prompt: el router clasifica la consulta y activa el cartucho adecuado en menos de 1 ms.
- Conmutación en caliente disco-GPU de cartuchos (16,3 ms a 37,6 ms por cartucho).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües específicas más allá de las del modelo base.

## Casos de uso

- Resolución de problemas matemáticos en producción: el cartucho Trim_Math permite usar el modelo como solucionador de problemas de nivel escolar y competición con una tasa de acierto de GSM8K del 73,96 %, adecuado para tutores automáticos o verificación de cálculos.
- Generación de código Python en pipelines de CI/CD: con MBPP pass@1 del 57,81 % y ejecución real validada, el cartucho Trim_Code sirve para autocompletar funciones, generar tests unitarios o proponer parches en entornos controlados.
- Análisis de documentos largos: el cartucho Vault habilita consultas sobre contratos, informes o bases de código de hasta 128K tokens con recuperación multi-salto, útil para asistentes de investigación documental.
- Enrutamiento automático en un servicio multi-propósito: el router de cuatro clases permite exponer una única API que detecte si la consulta es matemática, de código o de contexto largo y active el cartucho correspondiente sin intervención del usuario.
- Despliegue con presupuesto de VRAM ajustado: al ocupar los cartuchos solo 1,36 MB en disco y unos 3 GB adicionales en VRAM (de 15,3 GB a 18,21 GB en BF16), es viable en una única GPU de 24 GB para prototipos e investigación.
- Experimentación académica sobre adaptación sin reentrenamiento: el paquete sirve como banco de pruebas para estudiar inyección de capacidades sobre modelos congelados y comparar la preservación bit-exacta del comportamiento base.
- Evaluación de técnicas de cuantización extrema: los cartuchos de 2 bits son un caso de estudio para medir cuánta capacidad se puede añadir con módulos de muy baja precisión.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (GPU A100-40GB):

| Benchmark | Base congelado 7B | Con Grand Trinity OS |
|---|---|---|
| Router 4 clases (n=80 held-out) | — | 100,0 % (80/80) |
| Guardia de prosa Off (WikiText-2) | 22,020 PPL | 0,000000 diferencia máxima de logits (bit-exact) |
| Vault 128K (1 salto / temporal / 3 saltos) | — | 100,0 % / 100,0 %-0,0 % / 100,0 % |
| GSM8K (n=96 / n=48 enrutado) | 27,08 % (493,2 tokens think) | 73,96 % (176,3 tokens think) / 68,75 % (n=48) |
| MATH-500 zero-shot OOD (n=60) | 36,67 % (928,6 tokens think) | 45,00 % (1,46× más corto) |
| MBPP (n=64, exec() real) | 14,06 % (571,4 tokens think) | 57,81 % (1,74× más corto) |
| VRAM pico (7B BF16 + 3 cartuchos) | 15,3 GB | 18,21 GB |

No se han publicado resultados de benchmarks independientes en la información disponible; todas las cifras proceden del autor y no han sido replicadas.

## Requisitos de hardware

- VRAM estimada: 15,3 GB para el modelo base en BF16 sin cartuchos; 18,21 GB con los tres cartuchos activos simultáneamente (según el autor, en A100-40GB).
- GPU recomendadas: A100-40GB o H100 para la configuración completa con cartuchos; RTX 4090 (24 GB) es viable en BF16 con los tres cartuchos según las cifras reportadas.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en RTX 3090 (24 GB); en GPUs de 16 GB requeriría cuantización adicional del modelo base no documentada.
- Opciones de despliegue: transformers con la librería `hydrastream_trinity` (referenciada en el ejemplo pero sin enlace de instalación en la model card); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: conmutación de cartuchos de 16,3 ms a 37,6 ms; router en menos de 1 ms. No se reportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B (base) | 7B | No disponible | 27,08 % (según autor) | 14,06 % (según autor) | Apache 2.0 | Hugging Face |
| HydraStream Grand Trinity OS | 7B + 1,36 MB | 128K (cartucho) | 73,96 % (según autor) | 57,81 % (según autor) | Apache 2.0 | Repositorio sin pesos (0,0 GB) |
| Qwen2.5-7B-Instruct | 7B | 128K nativo | No disponible | No disponible | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Llama-8B | 8B | No disponible | No disponible | No disponible | MIT (modelo base Llama) | Hugging Face |

La comparación con Qwen2.5-7B-Instruct y DeepSeek-R1-Distill-Llama-8B se ofrece como referencia de categoría; no se dispone de resultados de benchmarks de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos en el momento de la consulta (tamaño de 0,0 GB), por lo que el modelo no es descargable ni ejecutable tal como está publicado.
- Todas las métricas proceden de la model card del autor y no han sido verificadas de forma independiente; los tamaños muestrales son reducidos (n=48 a n=96 en GSM8K, n=64 en MBPP, n=60 en MATH-500, n=80 en el router).
- La librería `hydrastream_trinity` utilizada en el ejemplo no aparece enlazada ni publicada en el README, lo que impide reproducir el flujo de uso sin acceso al código.
- La afirmación de preservación bit-exacta (0,000000 de diferencia de logits) y de 0 % de olvido o interferencia son declaraciones del autor no contrastadas.
- No se documentan sesgos conocidos, riesgo de alucinación específico, ni limitaciones idiomáticas más allá de las del modelo base.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar que los cartuchos `.hstream` y el router `.pt` estén cubiertos por la misma licencia, ya que el autor no lo explicita más allá de la etiqueta.
- El formato `.hstream` y el router `.pt` son propietarios y no estándar, lo que limita la portabilidad a otros stacks de inferencia.
- No se documenta soporte de tool calling, agentes multi-paso ni multimodalidad; cualquier uso en esos escenarios depende exclusivamente del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/krexito/DeepSeek-R1-Distill-Qwen-7B-Math-Code-128K-HydraStream
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio DeepSeek-R1 (referencia del linaje): https://huggingface.co/deepseek-ai/DeepSeek-R1
- Paper de DeepSeek-R1: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
