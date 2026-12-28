# experimentalmachines/Qwen3-0.6B-q8kv-ExecuTorch

## Resumen

`experimentalmachines/Qwen3-0.6B-q8kv-ExecuTorch` es una exportación cuantizada de Qwen/Qwen3-0.6B pensada para ejecución local en Android mediante ExecuTorch y el backend CPU XNNPACK. Su rasgo diferencial es que la caché KV se almacena en 8 bits en lugar de 32, mientras los pesos se mantienen en fp32. La anchura de la caché queda fijada dentro de cada archivo `.pte`, por lo que la distribución se ofrece en cinco variantes con ventanas de 2.048, 4.096, 8.192, 16.384 y 32.768 tokens.

El autor, experimentalmachines, no modifica la arquitectura del modelo base: el objetivo es reducir la memoria y el coste de escritura de la caché KV durante la generación, algo crítico cuando la ventana de contexto está casi llena en dispositivos móviles con memoria limitada. En el estudio del autor sobre otros cuatro modelos, la caché de 8 bits escribió respuestas entre 1,2 y 3,4 veces más rápido que la de 32 bits con la ventana casi completa, con mayores ganancias en ventanas largas, y consumió menos memoria.

La relevancia actual es doble: demuestra un flujo de trabajo reproducible para llevar modelos LLM pequeños a terminales Android con ExecuTorch 1.5.1, y expone honestamente una advertencia de calidad: los archivos no superan el "decision check" del autor (mantener el primer token del modelo original en el 90 % de los prompts de confianza), lo que los sitúa como material experimental más que como candidato listo para producción. El repo ocupa 12,8 GB y tiene 0 descargas y 0 likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-0.6B); exportada a formato ExecuTorch para CPU XNNPACK |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B, revisión `c1899de289a0`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Fijada por archivo: 2.048, 4.096, 8.192, 16.384 o 32.768 tokens |
| Tipos de cuantizacion | Caché KV en int8; pesos en fp32 (kspq fix: sin cuantización de pesos) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (derivada de Qwen/Qwen3-0.6B, mismas condiciones) |
| Formato de pesos | `.pte` (ExecuTorch portable), cinco archivos en `xnnpack/`; tamaños de 2,55 a 2,61 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. Esta distribución no reentrena ni afina el modelo: es una exportación cuantizada que congelación la revisión `c1899de289a0` del modelo original y compila cinco variantes `.pte` con XNNPACK como backend de CPU. La innovación técnica está en la caché KV: en lugar de almacenar las claves y valores en fp32, se almacenan en int8, lo que reduce el pico de memoria durante la decodificación y la escritura de cada paso. Los pesos, sin embargo, permanecen en fp32, a diferencia de otras cuantizaciones que también comprimen los pesos.

La ejecución requiere ExecuTorch 1.5.1 con los custom ops de LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados. El autor indica que las apps para Android `openweights` y ExecuServe ya incorporan esos kernels; en ExecuServe el nombre corto del modelo termina en `-q8kv`. No se informa de datos de entrenamiento propios (el modelo base no publica el desglose de tokens en esta ficha), ni de fases de RLHF o DPO; el autor no añade entrenamiento alguno. El repo no incluye tiempos medidos en teléfono real: la afirmación de velocidad procede de un estudio del autor sobre otros cuatro modelos, no de estos archivos.

## Capacidades

- Generación de texto en streaming con ventana de contexto fija seleccionable (hasta 32.768 tokens).
- Ejecución local en CPU de Android mediante ExecuTorch + XNNPACK, sin GPU ni servidor.
- Soporte de tool calling heredado del modelo base (el autor valida con prompts de tool calling, aunque el resultado del check es fallido).
- Razonamiento y matemáticas básicas del modelo base; no hay benchmarks propios en esta ficha.
- Capacidades multilingües: no disponibles declaradas; heredadas del Qwen3-0.6B original, sin detalle en este repo.
- Integración con las apps Android `openweights` y ExecuServe (nombre corto `-q8kv`).
- No incluye visión, audio ni otras modalidades; solo texto.

## Casos de uso

- **Asistentes offline en Android**: usar la variante de 2.048 o 4.096 tokens para responder consultas sin conexión; la caché int8 reduce el pico de memoria en móviles con 6-8 GB de RAM.
- **Prototipado de agentes con tool calling en dispositivo**: emplear la ventana de 8.192 tokens para cadenas cortas de llamadas a herramientas; el autor ha validado (aunque sin superar el umbral) con prompts de tool calling.
- **Resumen y clasificación de texto corto local**: la ventana de 2.048 tokens cubre notas, correos y mensajes; la ejecución en CPU evita enviar datos sensibles a la nube.
- **Investigación sobre cuantización de caché KV**: el repo sirve como banco de pruebas reproducible para medir la pérdida de calidad (primer token, probabilidad) frente a la caché de 32 bits.
- **Autocompletado o chat embebido en apps de productividad**: la variante de 4.096 tokens con 2,55 GB encaja en un APK de app; el modelo redacta respuestas breves a velocidad moderada.
- **Evaluación de infraestructura ExecuTorch**: verificar que el entorno de despliegue Android cumple ExecuTorch 1.5.1 con `llama::custom_quantized_sdpa` antes de migrar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es el "decision check" del autor, que compara cada archivo con el modelo original en unos pocos prompts de tool calling: en todos los casos se conserva el primer token del original en 3 de 4 prompts (75 %), por debajo del umbral del 90 % exigido; se indica también que no se ha ejecutado una comparación amplia con la caché de 32 bits. El estudio de velocidad (1,2 a 3,4 veces más rápido escribiendo respuestas con la ventana casi llena) se refiere a otros cuatro modelos, no a estos archivos, y no se han tomado tiempos en teléfono.

## Requisitos de hardware

- **VRAM/RAM de inferencia**: no disponible como cifra medida; los archivos `.pte` pesan entre 2,55 GB (2k) y 2,61 GB (32k) con pesos en fp32, y la caché int8 añade una fracción de eso según la ventana.
- **GPU recomendadas**: no aplica; el backend es XNNPACK sobre CPU. No se declara soporte de GPU.
- **Compatibilidad consumer**: diseñado para CPU de Android y dispositivos de consumo con memoria suficiente para ~3 GB de estado del modelo; no hay lista de móviles validados.
- **Opciones de despliegue**: ExecuTorch 1.5.1 (runtime obligatorio) con las apps Android `openweights` y ExecuServe; no se documenta vLLM, llama.cpp, Ollama ni TGI para estos archivos `.pte`.
- **Latencia y throughput**: no medidos en estos archivos; el autor solo reporta la ganancia relativa (1,2-3,4×) de la caché de 8 bits frente a la de 32 bits en su estudio de otros modelos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / librería | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `experimentalmachines/Qwen3-0.6B-q8kv-ExecuTorch` | 0,6 B | 2k / 4k / 8k / 16k / 32k (fijo por archivo) | `.pte` ExecuTorch (KV int8, pesos fp32) | Apache-2.0 | HF, 0 descargas, 0 likes |
| `experimentalmachines/Qwen3-0.6B-ExecuTorch` (hermano, KV 32 bits) | 0,6 B | según archivo | `.pte` ExecuTorch (KV fp32) | Apache-2.0 | HF (mismo autor) |
| `Qwen/Qwen3-0.6B` (base) | 0,6 B | 32.768 tokens | safetensors / transformers | Apache-2.0 | HF oficial |

La diferencia frente al hermano de 32 bits y al base es la caché KV en int8, que en el estudio del autor da 1,2-3,4× más velocidad de escritura; el resto de datos comparativos (benchmarks, licencias de terceros, otros modelos de 0,6 B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: el decision check no se supera (3 de 4 prompts con primer token coincidente, frente al 90 % exigido). No es apto como sustituto directo del modelo original sin validación.
- No se ha ejecutado la comparación amplia contra la versión de 32 bits de la caché; la magnitud real de la degradación es desconocida.
- Sin tiempos medidos en teléfono: las cifras de velocidad son extrapolaciones de un estudio con otros modelos.
- Dependencia estricta de ExecuTorch 1.5.1 con custom ops `llama::custom_quantized_sdpa` y kernels cuantizados; entornos sin esos kernels fallarán al cargar.
- Contexto fijo por archivo: cambiar de ventana exige cargar otro `.pte`, no hay ajuste dinámico.
- Sesgos y alucinaciones heredados del modelo base; no se documenta ningún mitigación específica en esta distribución.
- Modelo de 0,6 B: razonamiento, matemáticas y tool calling complejos son limitados; no apto para tareas que requieran precisión factual alta sin verificación.
- Idiomas no declarados: no hay garantía explícita de cobertura multilingüe en esta ficha.
- Licencia Apache-2.0 con los archivos de licencia upstream incluidos sin cambios; el uso comercial está permitido siempre que se respeten las atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/Qwen3-0.6B-q8kv-ExecuTorch
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Diccionario de archivos (carpeta `xnnpack/`): https://huggingface.co/experimentalmachines/Qwen3-0.6B-q8kv-ExecuTorch/tree/main/xnnpack
- Distribución hermana con KV en 32 bits: https://huggingface.co/experimentalmachines/Qwen3-0.6B-ExecuTorch
- Estudio del autor sobre caché KV (mencionado en la model card): https://experimentalmachines.org/experiments/kv-cache-apps/
- App Android `openweights`: https://github.com/alpharomercoma/openweights
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- ExecuTorch (framework, no enlazado en la card pero referenciado por `library_name: executorch`): no disponible como URL en la información proporcionada.
