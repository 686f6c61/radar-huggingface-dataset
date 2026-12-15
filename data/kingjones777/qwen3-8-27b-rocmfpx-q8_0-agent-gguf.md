# kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen

Qwen3.8-27B-ROCmFPX-Q8_0-AGENT-GGUF es una cuantización GGUF en 8 bits (8,39 bpw) del modelo Qwen3.8-27B, publicada por el usuario kingjones777. No es un modelo nuevo, sino una variante de empaquetado orientada a hardware AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo) que emplea el formato propietario ROCmFPX, disponible únicamente en el fork `charlie12345/ROCmFPX` de llama.cpp y no en el repositorio oficial. El archivo pesa 26,28 GiB y se cuantizó a partir de un GGUF BF16 de 51,3 GiB.

La particularidad de la variante `_AGENT` es estructural: de los 17 tensores del grupo `output.weight`, mantiene 13 en Q8_0 y solo 4 en ROCmFPX 8-bit (frente a 1 y 16 en la variante plana), lo que preserva 12 proyecciones de salida de atención a mayor precisión. Esto mejora la tasa de aceptación del cabezal de decodificación especulativa MTP (0,953 frente a 0,911) y aporta un 6,2 % de velocidad con MTP activo; sin MTP las dos variantes son indistinguibles. El modelo base es un MoE con 26.895.998.464 parámetros totales, contexto configurable hasta 131.072 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta de arquitectura en GGUF: `qwen35`) |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado y verificado en la medición del autor) |
| Tipos de cuantizacion | Q8_0_ROCMFPX_AGENT (ftype 115), 8,39 bpw; mezcla de tensores Q8_0 y ROCmFPX 8-bit (TYPE_103) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (851 tensores; `token_embd.weight` en Q8_0) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer de mezcla de expertos (MoE) de 26,9 mil millones de parámetros totales, según los metadatos del Hub y la etiqueta `arch=qwen35` del GGUF. El autor no documenta en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base Qwen/Qwen3.8-27B y no está disponible en la información proporcionada.

La innovación técnica de esta ficha es el empaquetado: una cuantización mixta específica para gfx1151 que combina Q8_0 con el formato ROCmFPX de 8 bits, con un ruteo de precisión sesgado hacia el grupo `output.weight` (13 tensores Q8_0 y 4 ROCmFPX frente a 1 y 16 en la variante plana). El autor atribuye la ganancia con MTP a que la mayor precisión en las proyecciones de salida de atención hace que el cabezal borrador acierte más, elevando la aceptación de 0,911 a 0,953 y la velocidad de 25,07 a 26,62 tok/s. Se incluye además un soporte de proyección multimodal (`mmproj-Qwen3.8-27B-BF16.gguf`) verificado como "vision: pass", y un modo de razonamiento controlable por petición mediante `chat_template_kwargs.enable_thinking`.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento activable o desactivable por petición (etiquetas think).
- Razonamiento aritmético y de conocimiento general verificado por el autor: 17×23 = 391, capital de Japón = Tokio, días de 2024 = 366.
- Generación de código (medida a 7,8 tok/s de media en dos prompts de código).
- Tool calling / function calling: 7/7 en modo thinking y 7/7 en modo no-thinking, cubriendo llamadas con múltiples argumentos, objetos anidados, enums, rechazos, multi-turno, streaming y llamadas en paralelo.
- Soporte de agentes y razonamiento multi-paso mediante bucle de tool calling coherente (de ahí la denominación `_AGENT`).
- Capacidad multimodal de visión cuando se carga el `mmproj` BF16 correspondiente (verificado como "pass").
- Decodificación especulativa con cabezal MTP separado (`mtp-Qwen3.8-27B-Q4_0.gguf`), con hasta 4 tokens borrador.
- Caché de prompt eficiente: 6.962 de 6.986 tokens reutilizados en el segundo turno.

## Casos de uso

- Agentes locales con tool calling en estaciones Strix Halo: el modelo encadena llamadas a funciones con coherencia 7/7 en ambos modos de razonamiento, por lo que puede ejecutar bucles de agente (leer, decidir, invocar herramienta, verificar resultado) en local sin depender de la nube.
- Asistente de programación en el escritorio: con 131.072 tokens de contexto y 7,8 tok/s de generación de código, es viable mantener repositorios medianos en contexto y generar parches o explicaciones en un portátil o mini-PC con Ryzen AI Max+ 395.
- Atención al cliente o chat multi-turno con documentos largos: la caché de prompt reutiliza casi todo el prefijo entre turnos (6.962/6.986 tokens), lo que abarata el coste de conversaciones largas con contexto estable.
- Automatización de tareas con visión: cargando el `mmproj` BF16, el modelo puede describir capturas, extraer texto de imágenes o interpretar diagramas dentro de un flujo de agente.
- Servidor de inferencia personal con Super Roc o Lemonade: el autor documenta comandos de despliegue con `superroc serve` y `lemonade pull/chat`, aptos para un endpoint local compatible con la API de chat.
- Evaluación de cuantizaciones para ingeniería de rendimiento: la ficha sirve como caso de estudio reproducible de cómo el ruteo de precisión por tensor afecta a la tasa de aceptación de MTP, con datos de rangos y medianas de tres ejecuciones.
- Procesamiento por lotes de prompts largos: el preprocesado alcanza 496,9 tok/s con 1k de prompt y 508,2 tok/s con 8k, adecuado para indexar o resumir documentos antes de generar respuestas cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia y de calidad funcional en su propio hardware:

| Metrica | Valor |
|---|---|
| Tamano del archivo | 26,2767 GiB (28.214.425.952 bytes) |
| Bits por peso (bpw) | 8,39 |
| Tiempo de carga | 13 s |
| Prompt tok/s (p1k) | 496,9 |
| Prompt tok/s (p8k) | 508,2 |
| Generacion tok/s (p1k) | 7,77 |
| Generacion tok/s (p8k) | 7,57 |
| Generacion de codigo tok/s | 7,8 |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6.962 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Decodificacion con MTP (mediana de 3) | 26,62 tok/s (rango 26,61–27,15) |
| Tasa de aceptacion del borrador MTP | 0,953 |

Comparación interna entre variantes del mismo autor, con MTP activo en Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4):

| Build | Tamano | Decode con MTP | Aceptacion del borrador |
|---|---|---|---|
| `Q8_0_ROCMFPX` plana | 25,92 GiB | 25,07 tok/s | 0,911 |
| `Q8_0_ROCMFPX_AGENT` (esta) | 26,28 GiB | 26,62 tok/s | 0,953 |
| `Q4_0_ROCMFP4_STRIX` (4 bits) | 14 GiB | 38,32 tok/s | 1,000 |

Sin MTP, las dos variantes de 8 bits rinden 7,92 frente a 7,82 tok/s, sin diferencia medible.

## Requisitos de hardware

- VRAM/unified memory estimada: el archivo GGUF ocupa 26,28 GiB, por lo que se necesita al menos ~28–30 GiB de memoria unificada o VRAM para cargarlo con contexto. El autor lo ejecuta en un Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- GPU objetivo: AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo) con ROCm 7.2.4. No es compatible con llama.cpp oficial: requiere el fork `charlie12345/ROCmFPX` o el repositorio `ROCmFPX/ROCmFPX`, o bien el motor Super Roc.
- GPU consumer: no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) en esta cuantización; la variante de 4 bits del mismo autor (14 GiB) sí sería candidata en ese rango, aunque está orientada a Strix Halo.
- Opciones de despliegue: Super Roc (`superroc serve`), Lemonade (`lemonade pull` / `lemonade chat`) y llama-server del fork ROCmFPX con los flags `--spec-type draft-mtp --model-draft mtp-Qwen3.8-27B-Q4_0.gguf --spec-draft-ngl 99 --spec-draft-n-max 4 -ngl 999 -fa on -fit off --jinja --ctx-size 32768`.
- Latencia y throughput: 496,9–508,2 tok/s de preprocesado de prompt, 7,57–7,77 tok/s de generación sin MTP y 26,62 tok/s con MTP (mediana de 3, con calentamiento descartado y máquina en reposo). El autor reporta además 24–31 tok/s en la línea oficial de ROCmFPX con el camino MTP corregido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-ROCmFPX-Q8_0-AGENT (esta) | 26,9 mil M (MoE) | 131.072 | 26,62 tok/s con MTP en gfx1151; tools 7/7 | Apache 2.0 | Hugging Face, requiere fork ROCmFPX o Super Roc |
| Qwen3.8-27B-ROCmFPX-Q8_0 (variante plana) | 26,9 mil M (MoE) | 131.072 | 25,07 tok/s con MTP; tools 7/7 | Apache 2.0 | Hugging Face, mismo requisito de fork |
| Qwen3.8-27B-ROCmFP4-STRIX (4 bits) | 26,9 mil M (MoE) | no disponible | 38,32 tok/s con MTP; ~1,44× mas rapido | Apache 2.0 | Hugging Face, mismo requisito de fork |
| Qwen/Qwen3.8-27B (BF16) | 26,9 mil M (MoE) | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp oficial: el tipo `Q8_0_ROCMFPX_AGENT` (ftype 115) solo existe en el fork `charlie12345/ROCmFPX`; el llama.cpp de serie no cargará el archivo.
- Dependencia de hardware: el formato ROCmFPX está orientado a AMD gfx1151 (Strix Halo); no se documenta compatibilidad con NVIDIA ni con otras arquitecturas AMD.
- La ganancia de rendimiento solo se materializa con MTP activo; sin decodificación especulativa la variante `_AGENT` es igual o marginalmente más lenta que la plana (7,82 frente a 7,92 tok/s).
- Bugs conocidos en el camino `draft-mtp` de la línea heredada de `charlie12345/ROCmFPX` en Windows 11 / gfx1151 / HIP SDK 7.2 (cinco fallos encadenados, con desajuste de anchura de fila en el buffer de embeddings del borrador). El autor recomienda compilar el repositorio oficial `ROCmFPX/ROCmFPX`.
- Idioma: la model card solo declara inglés (`en`); el comportamiento multilingüe no está verificado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; las comprobaciones del autor son puntuales (tres preguntas de conocimiento y aritmética).
- Sesgos: no se documenta ningún análisis de sesgos del modelo base ni de la cuantización.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar los términos de la licencia del modelo base Qwen/Qwen3.8-27B y del fork ROCmFPX antes de desplegar en producción.
- Las métricas de rendimiento proceden de un único equipo (Ryzen AI Max+ 395, 128 GB, una petición a la vez) y no deben extrapolarse a otros entornos.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-AGENT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork ROCmFPX (línea heredada): https://github.com/charlie12345/ROCmFPX
- Repositorio oficial ROCmFPX: https://github.com/ROCmFPX/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Herramientas Strix Halo de kyuz0: https://github.com/kyuz0
