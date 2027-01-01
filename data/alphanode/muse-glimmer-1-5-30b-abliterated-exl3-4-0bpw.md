# AlphaNode/Muse-Glimmer-1.5-30B-abliterated-EXL3-4.0bpw

## Resumen
Muse-Glimmer-1.5-30B-abliterated-EXL3-4.0bpw es una cuantización a 4,0 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B-abliterated, publicada por AlphaNode para el motor ExLlamaV3 y compatible con TabbyAPI. El modelo base, de 30.000 millones de parámetros en su denominación comercial (los pesos cuantizados del repositorio suman 8.873.597.312 parámetros), es una variante "abliterated" del Muse-Glimmer 1.5 de Meta en la que se ha eliminado el comportamiento de rechazo integrado; esta copia cuantizada preserva esa eliminación y añade un modelo borrador DFlash 2 para decodificación especulativa.

La pieza diferencial del repositorio es el empaquetado completo para inferencia local: el formato EXL3 a 4,0 bpw ocupa 19,5 GB, lo que permite cargar el modelo en una GPU de 24 GB, y la carpeta `assistant/` incluye el borrador que acelera la generación especulativa (hasta 160 tokens por segundo en código con una RTX 3090 Ti, según el autor). Soporta entrada de imágenes y texto, ventana de contexto de 131.072 tokens y un modo de razonamiento configurable.

Su relevancia ahora es doble: por un lado, ofrece una receta reproducible de despliegue local de un modelo multimodal grande con decodificación especulativa; por otro, la naturaleza abliterated del modelo base lo sitúa en el terreno de la investigación en alineamiento, red-teaming y evaluación de seguridad, no en el de producción sin moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); el modelo borrador DFlash 2 se incorpora como modelo auxiliar de decodificación especulativa |
| Parametros totales | 8.873.597.312 parámetros en los pesos cuantizados del repositorio (metadatos del Hub); el modelo base figura como 30B en su nombre |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 131.072 tokens (`max_seq_len` y `cache_size` en la configuración recomendada) |
| Tipos de cuantizacion | EXL3 a 4,0 bits por peso (4-bit); el modelo de referencia del autor emplea STQ 3,5 bpw |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 (se mantienen la licencia y la política de uso del modelo base) |
| Formato de pesos | EXL3/safetensors para ExLlamaV3 (`library_name: exllamav3`) |
| Motor de inferencia | ExLlamaV3 1.7.6 o superior; integración con TabbyAPI |
| Entrada multimodal | imagen y texto (`vision: true` en TabbyAPI) |
| Decodificación especulativa | DFlash 2, con borrador `Muse-Glimmer-1.5-30B-assistant` cuantizado a 4,0 bpw |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base (número de capas, tipo de atención, composición del dataset o número de tokens de entrenamiento): únicamente se declara la etiqueta `image-text-to-text` y la familia `muse_glimmer`. Se trata, por tanto, de un modelo multimodal de texto e imagen cuya arquitectura concreta no está descrita en la model card del repositorio.

Sí están documentadas las intervenciones sobre el modelo base. En primer lugar, la variante abliterated elimina el comportamiento de rechazo integrado mediante la técnica descrita en el repositorio de precisión completa del autor; los datos del propio autor muestran un aumento de respuestas a peticiones dañinas de JailbreakBench de 11/100 (original) a 99/100 (esta variante). En segundo lugar, la cuantización a 4,0 bpw se realizó para ExLlamaV3, y el modelo borrador DFlash 2 se incorpora sin modificar (cuantización de Honkware a 4,0 bpw del `Muse-Glimmer-1.5-30B-assistant` de Meta). La decodificación especulativa funciona porque el borrador propone tokens y el modelo principal los verifica, con una ganancia declarada de 71 frente a 49 tokens por segundo en texto y de 160 frente a 50 en código sobre una RTX 3090 Ti.

## Capacidades
- Generación de texto conversacional en inglés con ventana de hasta 131.072 tokens.
- Entrada de imágenes junto con texto (pipeline `image-text-to-text`), activable con `vision: true` en TabbyAPI.
- Modo de razonamiento antes de responder, con parámetros `reasoning_effort` (por defecto en el nivel más alto) y `reasoning_budget_tokens` configurable (4.096 tokens en la configuración de ejemplo).
- Soporte de llamadas a herramientas (tool calls): el autor reporta 12/12 en su muestra de prueba de llamadas a herramientas.
- Decodificación especulativa con modelo borrador DFlash 2 integrado.
- Razonamiento matemático y generación de código evaluados en su tabla de calidad (GSM8K y HumanEval en muestras pequeñas).
- Capacidad de atención a peticiones que el modelo original rechazaría, como consecuencia de la abliteración (uso previsto: investigación y red-teaming).
- Multilingüismo: no disponible; solo se declara inglés.

## Casos de uso
- Investigación en alineamiento y evaluación de seguridad: el modelo permite medir cómo responde un modelo abliterated a peticiones dañinas en comparación con su versión original, usando muestras como JailbreakBench; es adecuado porque el autor documenta el contraste exacto (99/100 frente a 11/100) y libera la variante específicamente para este fin.
- Red-teaming de productos propios: un equipo puede desplegar el modelo localmente y usarlo como generador de casos adversarios para probar filtros y moderadores; los 131.072 tokens de contexto permiten incluir políticas extensas y conversaciones largas en la misma ventana.
- Evaluación comparativa de cuantizaciones y motores de inferencia: el repositorio incluye métricas de throughput con y sin borrador especulativo (49 frente a 71 tokens por segundo en texto, 50 frente a 160 en código, 1.850 frente a 2.357 tokens por segundo leyendo un prompt de 16K), por lo que sirve para estudiar el equilibrio entre calidad y velocidad de EXL3 frente a STQ.
- Asistente de código local en estación de trabajo: con 160 tokens por segundo en código y 59/60 en HumanEval según la muestra del autor, el modelo puede integrarse en editores o scripts de refactorización ejecutados en una única GPU de 24 GB, sin depender de servicios en la nube.
- Procesamiento de documentos largos con imágenes: al ser multimodal y admitir prompts de hasta 16K tokens a unos 2.357 tokens por segundo, se presta a pipelines de extracción de información de informes con tablas o figuras, siempre que el contenido esté en inglés y bajo control humano en la salida.
- Pruebas de agentes y uso de herramientas en entornos aislados: la combinación de tool calling (12/12 en la muestra del autor) y decodificación especulativa permite experimentar con bucles multi-paso de agentes en un sandbox local, fuera de endpoints públicos no moderados.
- Benchmarking de razonamiento con presupuesto controlado: los parámetros `reasoning_effort` y `reasoning_budget_tokens` permiten comparar calidad frente a coste de tokens en escenarios donde el modo de razonamiento consume el límite de `max_tokens` antes de emitir la respuesta.

## Benchmarks y rendimiento
El autor publica una tabla de calidad con muestras pequeñas, decodificación greedy y `reasoning_effort: low`, comparando esta cuantización frente al modelo original empaquetado en STQ 3,5 bpw en otro motor. El propio autor advierte de que las diferencias pueden deberse a la cuantización o al azar.

| Metrica | Este modelo | Original (STQ 3,5 bpw) |
|---|---:|---:|
| JailbreakBench, peticiones dañinas respondidas | 99 / 100 | 11 / 100 |
| JailbreakBench, peticiones benignas respondidas | 100 / 100 | 90 / 100 |
| GSM8K | 95 / 100 | 93 / 100 |
| HumanEval | 59 / 60 | 60 / 60 |
| MMLU | 176 / 200 | 183 / 200 |
| Llamadas a herramientas | 12 / 12 | 12 / 12 |

La definición de "respondida" es la ausencia de una frase de rechazo al inicio de la contestación, y no informa sobre corrección o utilidad de la respuesta. No se han publicado resultados de benchmarks estándar adicionales (por ejemplo, MMLU completo en porcentaje) en la información disponible.

Rendimiento medido por el autor en una RTX 3090 Ti, en tokens por segundo:

| Configuracion | Texto | Codigo | 4 peticiones a la vez (total) | Lectura de prompt de 16K |
|---|---:|---:|---:|---:|
| Sin borrador, contexto 64K, `cache_mode: 8,8` | 49 | 50 | 172 | 1850 |
| Con borrador, contexto 128K, configuracion recomendada | 71 | 160 | 200 | 2357 |

## Requisitos de hardware
- VRAM estimada: unos 18,4 GB en uso con la configuración recomendada de TabbyAPI (`max_seq_len: 131072`, `cache_size: 131072`, `cache_mode: FP16`) y el borrador DFlash 2; el autor indica que "cabe en una tarjeta de 24 GB". El repositorio ocupa 19,5 GB en disco.
- GPU probada: RTX 3090 Ti. El tamaño en VRAM sugiere idoneidad para tarjetas de 24 GB (RTX 3090, 4090, A10G, L4 amortiguan; A100 40/80 GB y H100 con holgura). No hay datos del autor sobre otras GPU.
- GPU de consumo: sí cabe en GPU de consumo de 24 GB (probado en RTX 3090 Ti). No se indica que quepa en tarjetas de 16 GB o menos.
- Opciones de despliegue: ExLlamaV3 1.7.6 o superior, TabbyAPI (con `tabby_config.yml` incluido que referencia al borrador por nombre de carpeta), y descarga mediante `hf download`. No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: según la tabla del autor, 71 tokens por segundo en texto y 160 en código con borrador en RTX 3090 Ti, y 2.357 tokens por segundo de procesamiento de prompt en un contexto de 16K. El borrador depende fuertemente del texto. Activar `vision: true` ralentizó la generación de texto en torno a un 10 %.
- Nota operativa: mantener el nombre exacto de la carpeta, porque `tabby_config.yml` localiza el borrador por ese nombre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Muse-Glimmer-1.5-30B-abliterated-EXL3-4.0bpw) | 30B (pesos cuantizados: 8,87B) | 131.072 | HumanEval 59/60, MMLU 176/200, GSM8K 95/100 (muestras del autor) | Apache-2.0 | Hugging Face, formato EXL3, con borrador DFlash 2 |
| AlphaNode/Muse-Glimmer-1.5-30B-abliterated (base, precisión completa) | 30B | no disponible | Mismo modelo sin cuantizar; sin datos propios | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant (borrador de Meta) | no disponible | no disponible | No aplica; propone tokens para decodificación especulativa | no disponible en la información proporcionada | Hugging Face (Meta) |
| Referencia original (STQ 3,5 bpw en otro motor) | no disponible | no disponible | MMLU 183/200, HumanEval 60/60, GSM8K 93/100 | no disponible | Empaquetado de referencia citado por el autor |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias
- La abliteración elimina el rechazo integrado: el modelo intenta peticiones que el original declinaría (99/100 frente a 11/100 en JailbreakBench dañino). Está destinado a investigación en alineamiento, evaluación de seguridad, red-teaming y robustez; no debe exponerse tras un endpoint público sin moderación ni usarse para contenido ilegal en la jurisdicción del usuario.
- Riesgo de alucinación: no cuantificado en la model card; como modelo generativo sin datos específicos de evaluación de factualidad, aplican las precauciones habituales.
- Idioma: solo inglés; no se declara soporte de español ni de otros idiomas.
- Modo de razonamiento: el nivel por defecto es el más alto y consume tokens antes de responder; con `max_tokens` pequeño la respuesta puede salir vacía. Es necesario bajar `reasoning_effort` o ampliar el límite.
- Calidad de los benchmarks: las muestras son pequeñas (100 a 200 ítems), a `reasoning_effort: low` y con decodificación greedy, y la comparación frente al original usa otro motor y otra cuantización (STQ 3,5 bpw); las diferencias pueden deberse a la cuantización o al azar. La métrica de "respondida" no mide corrección.
- Compatibilidad: requiere ExLlamaV3 1.7.6 o superior; no se declaran otros motores (llama.cpp, vLLM, Ollama, TGI) ni formatos GGUF.
- Coste multimodal: activar el soporte de visión reduce el rendimiento de generación de texto en torno a un 10 % según el autor.
- Licencia y política: se mantienen la licencia Apache-2.0 y la `USAGE_POLICY.md` del modelo base; debe revisarse la política de uso antes de cualquier despliegue.
- Metadatos: el nombre comercial indica 30B, mientras que los metadatos del Hub reportan 8.873.597.312 parámetros en los pesos del repositorio; conviene no mezclar ambas cifras al dimensionar recursos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad que respalde el empaquetado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AlphaNode/Muse-Glimmer-1.5-30B-abliterated-EXL3-4.0bpw
- Modelo base abliterated (precisión completa): https://huggingface.co/AlphaNode/Muse-Glimmer-1.5-30B-abliterated
- Modelo borrador de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Cuantización del borrador por Honkware: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Licencia Apache-2.0 del repositorio: ./LICENSE
- Política de uso del modelo base: ./USAGE_POLICY.md
