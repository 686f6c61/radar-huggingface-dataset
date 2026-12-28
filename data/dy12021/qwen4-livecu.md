# dy12021/Qwen4-LiveCU

## Resumen

Qwen4-LiveCU 1.0 es un adaptador experimental de voz a embedding desarrollado por el usuario independiente dy12021 para realizar apuntado visual (visual pointing) con el modelo base Qwen4 congelado. El sistema proyecta instrucciones de voz directamente a vectores ordenados de 2048 dimensiones que, junto con la codificación de los píxeles de una ventana, entran en Qwen4 para proponer una coordenada de clic dentro de esa ventana. No se realiza transcripción de voz en tiempo de inferencia.

El proyecto se apoya en dos modelos upstream: Qwen4-35B-A3B como cerebro de razonamiento visual y Qwen3-Omni-30B-A3B-Instruct como torre de audio congelada (AuT). El repositorio publicado contiene únicamente los pesos del adaptador y las tablas de objetivos (99.590.932 bytes en total, unos 0,1 GB), no los modelos base ni binarios de escritorio. Es relevante como ejemplo de arquitectura de control de interfaz por voz sin ASR intermedio, con soporte para comandos en chino e inglés, instrucciones continuas, correcciones y cancelación antes del clic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PyTorch de voz a embedding (proyector + rechazador) sobre Qwen4-35B-A3B congelado, con torre de audio AuT de Qwen3-Omni-30B-A3B-Instruct |
| Parametros totales | No disponible como cifra global; proyector por defecto: 8.565.458; rechazador: 1.269.293; repositorio: 99.590.932 bytes en 5 ficheros de pesos y 2 tablas de objetivos |
| Parametros activos | No disponible (el modelo base es MoE, pero el adaptador no activa pesos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base Qwen4 se ejecuta con Strata UD-Q4_K_M; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (adaptador y ficheros liberados); la torre de audio Qwen3-Omni se rige por sus términos upstream y debe obtenerse por separado |
| Formato de pesos | safetensors (PyTorch); tablas de objetivos en formato .npz (sequence-targets.npz y targets.npz) |

## Arquitectura y entrenamiento

Qwen4-LiveCU no es un modelo completo, sino un adaptador entrenado sobre dos modelos congelados. El proyector recibe audio a 16 kHz (mono, PCM de 16 bits) y lo transforma en hasta 10 vectores de 2048 dimensiones ordenados, que se combinan con la codificación de píxeles de una ventana para que Qwen4 proponga una posición de clic. Un clasificador auxiliar de intención se emplea para comprobación de confianza y para decidir si la instrucción se rechaza o se detiene. No hay transcripción de voz a texto en el bucle de inferencia.

El entrenamiento emplea datos sintéticos locales de comandos cortos y frases de corrección en chino; el modo de palabras cortas añade muestras en inglés de Mini Speech Commands. No se ha ajustado por completo Qwen4 ni la torre AuT. El repositorio ofrece tres configuraciones de pesos: direct (combinación por defecto de instrucciones en chino), varied (más formulaciones naturales) y word (palabras cortas en chino e inglés). Cada modo empareja proyector, rechazador y tabla de objetivos, y los pesos no son intercambiables entre sí. La generación estándar con Transformers y la carga como PEFT LoRA no son compatibles: se requiere el runtime LiveCU del repositorio.

## Capacidades

- Apuntado visual por voz: convierte una instrucción hablada en una coordenada de clic dentro de una única ventana.
- Instrucciones continuas en chino con referencias, continuación, corrección o cancelación antes de ejecutar el clic.
- Modo de palabras cortas en chino e inglés ("计数", etc.) usando la torre AuT y el adaptador word.
- Rechazo de instrucciones mediante un rechazador entrenado o un umbral de confianza interno, según el modo.
- Procesamiento de audio a 16 kHz, mono, PCM de 16 bits, sin ASR intermedio.
- Hasta 10 vectores de 2048 dimensiones por instrucción.
- Integración con Qwen4-35B-A3B para la parte visual y de razonamiento de la ventana.
- Sin soporte de tool calling genérico, agentes multi-paso ni capacidades de visión autónoma más allá del apuntado descrito.

## Casos de uso

- Control de escritorio por voz en un entorno Windows x64: el runtime LiveCU procesa la voz y la imagen de una ventana para emitir un clic en la posición indicada, con latencia mediana de 162,8 ms desde la primera visualización de la imagen hasta el clic procesado (sin contar el tiempo de habla).
- Automatización de tareas repetitivas en una aplicación concreta: con comandos cortos en chino preentrenados, se puede señalar un botón o campo de una ventana identificada previamente.
- Interfaces de accesibilidad para usuarios que prefieren interacción por voz en lugar de ratón, siempre que las instrucciones encajen en el vocabulario entrenado y se use una ventana aislada sin contenido sensible.
- Investigación en control de agentes visuales sin ASR: el sistema permite estudiar el apuntado mediante embeddings de voz frente a pipelines clásicos de reconocimiento de voz y planificación textual.
- Prototipado de comandos de voz para aplicaciones internas con confirmación por paso: las instrucciones pueden cancelarse o corregirse antes del clic, y las ventanas externas requieren confirmación individual.
- Experimentación con modelos MoE congelados y adaptadores ligeros: el adaptador (unos 9,8 millones de parámetros entrenables en total entre proyector y rechazador) se puede estudiar como ejemplo de adaptación eficiente sobre Qwen4-35B-A3B.
- Evaluación comparativa de modos de proyección: los modos direct, varied y word permiten medir el equilibrio entre aceptación y falsos positivos en distintos tipos de instrucción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de evaluación propios del autor son:

| Evaluación | Modo | Resultado |
|---|---|---|
| Prueba de ventana en escritorio Windows aislado (180 intentos) | No especificado | 177 aciertos verificados, 3 rechazos; mediana de 162,8 ms desde la primera imagen hasta el clic procesado |
| Desafío sintético independiente de lenguaje coloquial (228 positivos, 312 negativos) | direct | 86 positivos aceptados, 4 negativos apuntados por error |
| Desafío sintético independiente de lenguaje coloquial (228 positivos, 312 negativos) | varied | 154 positivos aceptados, 25 negativos apuntados por error |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial. El autor indica que la inferencia visual completa se probó en Windows x64 con dos RTX 3080 de 20 GB cada una, distribuyendo las capas del modelo base.
- GPU recomendadas: la configuración reportada es dual RTX 3080 (20 GB); no se han publicado pruebas con A100, H100, RTX 4090 ni otras GPU.
- Ajuste en GPU de consumo: no confirmado para una sola GPU de consumo; la configuración documentada precisa dos tarjetas.
- Opciones de despliegue: runtime LiveCU propio (Python 3.11, PyTorch, NumPy, safetensors, requests) y modelo base Qwen4-35B-A3B con configuración Strata UD-Q4_K_M, proyector visual y runtime autocompilado; no se admite Transformers estándar ni PEFT LoRA.
- Latencia: mediana de 162,8 ms en el flujo de ventana descrito, sin incluir habla ni preparación de instrucción y calentamiento del modelo. Throughput no disponible.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos de apuntado visual por voz o control de escritorio en la información proporcionada.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-LiveCU 1.0 | Adaptador voz-embedding para Qwen4 | Proyector 8,57 M + rechazador 1,27 M | No disponible | Apache-2.0 | Hugging Face, ModelScope, GitHub |
| Qwen4-35B-A3B | Modelo base MoE | No disponible | No disponible | No disponible | Hugging Face |
| Qwen3-Omni-30B-A3B-Instruct | Torre de audio / modelo omni | No disponible | No disponible | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El entrenamiento con chino se basa principalmente en comandos cortos y correcciones sintéticas locales; el modo de palabras cortas añade inglés de Mini Speech Commands. No se puede inferir generalización a cualquier hablante, aplicación o tarea de escritorio.
- Solo se soporta el clic izquierdo dentro de una única ventana; las ventanas externas requieren confirmación en cada acción.
- No hay verificación de hablante y los sonidos de fondo pueden disparar falsos positivos.
- Una instrucción de voz nueva puede invalidar una acción pendiente, pero no se puede deshacer un clic ya enviado.
- En el desafío sintético independiente, el modo direct aceptó 86 de 228 positivos (alto índice de rechazo), mientras que varied aceptó 154 pero con 25 falsos positivos sobre 312 negativos; ambos modos requieren validación en el caso concreto.
- Los modos y ficheros de pesos no son intercambiables: proyector, rechazador y tabla de objetivos deben coincidir y verificarse con livecu_config.json y los SHA-256.
- No es compatible con Transformers estándar ni PEFT LoRA; requiere el runtime LiveCU.
- La torre de audio AuT y el modelo base Qwen4 no se redistribuyen en este repositorio y están sujetos a sus términos upstream.
- Uso comercial permitido por Apache-2.0 para el adaptador, pero debe revisarse la licencia de cada componente upstream por separado.
- Proyecto experimental e independiente sin afiliación con los equipos upstream; se recomienda probar en ventanas temporales sin contenido sensible.

## Enlaces

- Hugging Face: https://huggingface.co/dy12021/Qwen4-LiveCU
- GitHub: https://github.com/dy12021/Qwen4-LiveCU
- ModelScope: https://modelscope.cn/models/dy12021/Qwen4-LiveCU
- Configuración y SHA-256: https://github.com/dy12021/Qwen4-LiveCU/blob/main/livecu_config.json
- Guía de compilación y reproducción: https://github.com/dy12021/Qwen4-LiveCU/blob/main/REPRODUCE.md
- Informe de pruebas: https://github.com/dy12021/Qwen4-LiveCU/blob/main/REPORT.md
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Torre de audio Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
