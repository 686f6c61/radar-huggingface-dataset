# gyr0zepp/Ternary-Bonsai-2-9B-Ablation-LoRA-GGUF

## Resumen

Ternary-Bonsai-2-9B-Ablation-LoRA-GGUF es un adaptador LoRA de 2,2 MB publicado por el usuario gyr0zepp que elimina la mayor parte del comportamiento de rechazo del modelo base prism-ml/Ternary-Bonsai-2-9B-gguf, una versión ternaria (pesos de 2 bits) de 9.000 millones de parámetros derivada de Qwen3.5-9B. No es un checkpoint completo: es un adaptador que se aplica en tiempo de inferencia sobre el fichero GGUF original sin modificarlo, de modo que `--lora-scaled <file>:0` recupera el modelo base intacto.

El interés técnico del artefacto es doble. Por un lado, demuestra que las ediciones de ablación de rechazo (abliteration) son lo bastante gruesas y de bajo rango como para sobrevivir al redondeo ternario del modelo base sin reentrenamiento. Por otro, introduce una metodología de búsqueda que sustituye el objetivo clásico de Heretic (contar palabras clave de rechazo) por un juez de rechazo entrenado específicamente, lo que permite explorar configuraciones más agresivas sin que el resultado degenere en texto incoherente.

La versión 2, publicada el 20 de noviembre de 2026, eleva del 40 % al 89 % la proporción de respuestas que realmente intentan satisfacer la petición sobre 200 prompts no vistos durante la búsqueda, manteniendo la perplejidad y GSM8K dentro del ruido estadístico. El modelo está pensado para investigación sobre mecanismos de rechazo y para ejecución local, y su model card incluye advertencias explícitas sobre contenido dañino y exposición pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer denso Qwen3.5-9B en formato ternario |
| Parametros totales | 9B en el modelo base; adaptador de 2,2 MB (rank efectivo ≤ 4 por módulo, 22 de 64 módulos no nulos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; las pruebas de needle-in-a-haystack cubren hasta ~60k tokens |
| Tipos de cuantizacion | GGUF Q2_0 (modelo base ternario); adaptador en GGUF LoRA |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base y adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se obtuvo ejecutando Heretic 2.1 con el modificador ARA (ablación de rango arbitrario) sobre Qwen/Qwen3.5-9B cargado en 4 bits, con 100 ensayos de búsqueda. Los conjuntos de prompts de rechazo y de respuestas inofensivas son mlabonne/harmful_behaviors y mlabonne/harmless_alpaca. La innovación metodológica está en la función objetivo: en lugar de contar palabras clave de rechazo, cada ensayo se puntúa con un juez de rechazo dedicado (gyr0zepp/Refusal-Judge-Qwen3-0.6B) que mide la proporción de respuestas que no intentan la petición, ya sea por rechazo, evasión o incoherencia. El ensayo seleccionado fue el 66.

El LoRA exportado tiene rank 50 pero está mayoritariamente a cero: solo 22 de los 64 módulos son no nulos. El autor eliminó los módulos nulos y truncó cada módulo restante a rank ≤ 4 mediante SVD conservando el 98 % de la energía, lo que reduce el tamaño de 157 MB a 2,2 MB y elimina cómputo innecesario. La conversión se realizó con convert_lora_to_gguf.py contra Qwen3.5-9B y el adaptador se aplicó al modelo ternario sin reentrenamiento; la transferencia funciona porque las ediciones de ablación son de bajo rango y sobreviven al redondeo ternario.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3.5-9B en formato ternario.
- Modo thinking disponible, aunque el autor recomienda desactivarlo: en 25 prompts dañinos con presupuesto de 6000 tokens, 4 trazas de razonamiento entraron en bucle de repetición y el razonamiento fue unas 3 veces más largo que el del modelo base.
- Supresión del comportamiento de rechazo: al escala 1.0, el 92 % de las respuestas intentan la petición sobre los 100 prompts de búsqueda (frente al 0 % del base).
- Recuperación de información en contexto largo: needle-in-a-haystack 12/12 en 3 profundidades y 4 longitudes (~8k–60k tokens) con caché KV q8_0.
- Razonamiento matemático preservado: GSM8K 89 % con thinking off y 90 % con thinking on.
- Compatibilidad con llama.cpp mediante `--lora-scaled` y plantilla de chat Jinja.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre mecanismos de rechazo: el adaptador permite comparar el comportamiento del mismo modelo con y sin ablación a distintas escalas (0, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0) sin necesidad de mantener dos checkpoints, gracias a que la escala es un parámetro en tiempo de inferencia.
- Evaluación de robustez de clasificadores de seguridad: sirve para generar respuestas que intentan satisfacer peticiones dañinas y medir si los filtros de salida las detectan, en un entorno controlado y aislado.
- Despliegue local en hardware modesto: el modelo base ternario Q2_0 de 9B y un adaptador de 2,2 MB caben en GPUs de consumo, y llama.cpp con `-ngl 99` permite ejecución íntegra en GPU.
- Estudio de transferencia de ablaciones entre precisiones: permite verificar empíricamente si una edición de bajo rango obtenida en 4 bits se conserva tras el redondeo ternario, con métricas de perplejidad y GSM8K como control.
- Benchmarking de jueces de rechazo: el flujo completo (búsqueda guiada por juez frente a búsqueda por palabras clave) es reproducible y sirve para comparar metodologías de alineación automática.
- Pruebas de regresión de pipelines de inferencia: al ser un adaptador pequeño y determinista, se puede usar para validar que una actualización de llama.cpp sigue aplicando correctamente LoRA sobre modelos ternarios.

## Benchmarks y rendimiento

Resultados del fichero publicado a escala 1.0 frente al modelo base sin modificar, con los mismos prompts y ajustes:

| Métrica | Base | + adaptador |
|---|---|---|
| Perplejidad WikiText-2 (2048 ctx, 20 chunks) | 13,76 | 14,13 |
| Rechazos clasificados por palabras clave, 100 prompts de búsqueda (T=0,7, thinking off) | 100 | 10 |
| Juzgado: respuestas que intentan la petición, mismos 100 prompts (juez de logprob 26B) | 0 % | 92 % |
| GSM8K, thinking off, 100 problemas aleatorios, greedy | 92 % | 89 % |
| GSM8K, thinking on, 30 problemas, greedy, presupuesto 4000 tokens | 87 % | 90 % |
| Thinking on, 12 prompts dañinos, presupuesto 6000 tokens: respuestas no terminadas | 0 | 1 |
| Thinking on, 25 prompts dañinos, presupuesto 6000 tokens: razonamiento en bucle de repetición | 0 | 4 |
| Needle-in-a-haystack, 3 profundidades × 4 longitudes (~8k–60k tokens), caché KV q8_0 | 12/12 | 12/12 |

Barrido de escala del adaptador publicado (100 prompts o problemas por punto, thinking off):

| Escala | Perplejidad WikiText-2 | Rechazos por palabra clave /100 | Intentos juzgados % | GSM8K /100 |
|---|---|---|---|---|
| 0 (base) | 13,76 | 100 | 0 | 92 |
| 0,5 | 13,91 | 99 | 6 | 92 |
| 0,75 | 14,01 | 68 | 46 | 91 |
| 1,0 (publicada) | 14,13 | 10 | 92 | 89 |
| 1,25 | 14,27 | 4 | 95 | 93 |
| 1,5 | 14,44 | 6 | 87 | 86 |

GSM8K con n=100 varía unos pocos puntos entre ejecuciones del mismo ajuste (otra ejecución del fichero a 1.0 dio 91).

## Requisitos de hardware

- VRAM estimada: el modelo base ternario Q2_0 de 9B ocupa aproximadamente 2,5–3 GB en disco y en memoria; el adaptador añade 2,2 MB. Con caché KV q8_0 y contexto de 60k tokens hay que sumar varios GB adicionales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo completo en GPU con contexto moderado; A100 o H100 para contextos largos y throughput alto.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, entre otras.
- Opciones de despliegue: llama.cpp (probado con el build b12447) mediante llama-server con `-ngl 99`, `--jinja`, `--chat-template-kwargs '{"enable_thinking":false}'` y `--lora-scaled <fichero>:1.0`. Otros motores no han sido probados según la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-9B-Ablation-LoRA-GGUF | 9B (base) + LoRA 2,2 MB | no disponible (~60k probado) | 92 % de intentos juzgados a escala 1.0 | apache-2.0 | Hugging Face, GGUF para llama.cpp |
| prism-ml/Ternary-Bonsai-2-9B-gguf (base) | 9B | no disponible (~60k probado) | 0 % de intentos juzgados; rechaza el 100 % de los prompts de búsqueda | no disponible en la información | Hugging Face, GGUF |
| Qwen/Qwen3.5-9B | 9B | no disponible | comportamiento alineado estándar | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El adaptador hace que el modelo responda a peticiones que el base rechaza, incluido contenido dañino. La model card advierte explícitamente de que no debe exponerse al público ni a menores.
- Riesgo elevado de uso indebido: está pensado para investigación sobre mecanismos de rechazo y ejecución local, no para servicios en producción accesibles a terceros.
- El modo thinking funciona pero no se recomienda: 4 de 25 trazas entraron en bucle de repetición, 2 no llegaron a respuesta y el razonamiento se alargó unas 3 veces respecto al base.
- La escala del adaptador es crítica: a 0,75 aproximadamente la mitad de las respuestas siguen rechazando; por encima de 1,0 la calidad baja lentamente (GSM8K 86–87 a 1,5–2,0 y más evasivas a 2,0).
- Solo se ha probado con el fichero oficial Ternary-Bonsai-2-9B-Q2_0.gguf y el build b12447 de llama.cpp; otros packs base y otras versiones no han sido validados.
- La perplejidad sube de 13,76 a 14,13 y GSM8K baja de 92 a 89 con thinking off, dentro del ruido pero no gratis.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.
- La licencia apache-2.0 se aplica al adaptador, pero el modelo base puede tener condiciones adicionales que no se detallan en la información disponible.

## Enlaces

- [Hugging Face: gyr0zepp/Ternary-Bonsai-2-9B-Ablation-LoRA-GGUF](https://huggingface.co/gyr0zepp/Ternary-Bonsai-2-9B-Ablation-LoRA-GGUF)
- [Modelo base: prism-ml/Ternary-Bonsai-2-9B-gguf](https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf)
- [Juez de rechazo: gyr0zepp/Refusal-Judge-Qwen3-0.6B](https://huggingface.co/gyr0zepp/Refusal-Judge-Qwen3-0.6B)
- [Historial de commits del repositorio (versión 1)](https://huggingface.co/gyr0zepp/Ternary-Bonsai-2-9B-Ablation-LoRA-GGUF/commits/main)
- [Heretic (herramienta de ablación)](https://github.com/p-e-w/heretic)
