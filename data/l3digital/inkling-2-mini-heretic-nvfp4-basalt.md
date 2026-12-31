# L3Digital/Inkling-2-Mini-heretic-NVFP4-Basalt

## Resumen

Inkling-2-Mini-heretic-NVFP4-Basalt es un empaquetado en un único archivo (18,3 GiB, 19,61 GB) del modelo multimodal Inkling-2-Mini-heretic de yanauto, una edición "abliterated" (eliminación de rechazos) del Inkling 2 Mini de Thinking Machines Lab. El modelo original tiene 26,4 millares de millones de parámetros totales y 3,4 millares de millones activos en arquitectura MoE, procesa texto e imagen y razona antes de responder.

El paquete está pensado para el motor Basalt (familia `inkling2`) sobre tarjetas NVIDIA Blackwell e incluye en el mismo archivo el codificador de visión y el drafter DSpark para decodificación especulativa. El interés de esta variante es doble: por un lado cuantiza a NVFP4 y MXFP8, reduciendo el peso a un archivo que cabe en GPU profesionales; por otro lado aplica la edición heretic/abliterated a los pesos, reduciendo drásticamente los rechazos a peticiones dañinas (de 81-90 a 1-1 sobre 100 peticiones).

La release publica mediciones propias de throughput, contexto y unos pocos benchmarks, y advierte explícitamente de una degradación del comportamiento de tool calling, incluida una caída de la seguridad en escenarios de uso de herramientas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), con codificador de vision y drafter DSpark incluidos |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B |
| Longitud de contexto | 1.048.576 tokens (nominal, configurado con `--max-context 1048576`); probado en velocidad hasta 133.120 tokens nominales |
| Tipos de cuantizacion | NVFP4 y MXFP8 (denominacion del pack: NVFP4-MX8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (un archivo; motor Basalt). Existe version GGUF de la misma edicion en `yanauto/Inkling-2-Mini-heretic-GGUF` |

## Arquitectura y entrenamiento

Arquitectura transformer con mezcla de expertos: 26,4 millares de millones de parámetros totales con 3,4 millares de millones activos por token, pipeline `image-text-to-text` (texto e imagen). El archivo del pack incorpora tres componentes en un solo contenedor: los pesos cuantizados del modelo, el codificador de visión y el drafter DSpark para decodificación especulativa. La cuantización combina NVFP4 y MXFP8 para los distintos tensores.

No se dispone de datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF, DPO o fases de RL). La edición heretic es una modificación de pesos ("abliterated", eliminación de la dirección de rechazo) aplicada sobre `yanauto/Inkling-2-Mini-heretic`, que a su vez deriva del Inkling 2 Mini original. El autor advierte que, en las pruebas de este pack, el original de referencia y esta edición solo se diferencian en los pesos editados.

## Capacidades

- Generación de texto con razonamiento obligatorio previo a la respuesta, controlado por el parámetro `reasoning_effort` con siete niveles: `none`, `minimal`, `low`, `medium`, `high` (por defecto), `xhigh` y `max`.
- Procesamiento multimodal de texto e imagen (pipeline `image-text-to-text`), con decodificación dinámica de visión (`--vision dynamic`).
- Tool calling y function calling, con puntuación media de 84,7 sobre 100 en el banco de herramientas del autor (91,0 en el pack original).
- Capacidad multilingüe: no disponible.
- Contexto muy largo: configuración hasta 1.048.576 tokens, con pruebas de velocidad hasta 133.120 tokens y pruebas de recuperación con preguntas en prompts de ~100.000 tokens.
- Decodificación especulativa mediante el drafter DSpark incluido en el archivo.
- Edición sin rechazos (uncensored/abliterated): 1 rechazo sobre 100 peticiones dañinas frente a 81 y 90 del stock pack según dos modelos juez.

## Casos de uso

- Atención al cliente automatizada: la ventana de 1.048.576 tokens nominales permite arrastrar historiales largos y documentación de producto. Requiere revisar antes la calidad real de recuperación en el rango largo, dado que solo se verificó con seis preguntas.
- Asistente multimodal sobre documentos: el pipeline `image-text-to-text` con visión dinámica permite leer capturas, gráficos o páginas escaneadas junto con texto. La validación de imagen es mínima, por lo que conviene hacer un piloto propio.
- Agentes de investigación con razonamiento configurable: el parámetro `reasoning_effort` permite ajustar el coste entre tareas de resumen (`low`) y análisis de varios pasos (`high` o `xhigh`).
- Generación de código asistida con contexto de repositorio: el contexto largo y la decodificación especulativa (145,4 tokens/s de escritura en RTX 4080 SUPER con 64 GB de RAM) favorecen bucles interactivos, siempre que no se concedan permisos de escritura o ejecución.
- Evaluación offline de guardarraíles: al tratarse de un modelo con rechazos casi eliminados, sirve como negativo de control en suites de seguridad y red teaming, comparando su tasa de cumplimiento frente a un modelo alineado.
- Servicio de inferencia local en GPU profesional: con 3,4 B activos y cuantización NVFP4/MXFP8, cabe en una sola tarjeta de 96 GB (19.518 MiB tras el arranque) y también en tarjetas sobre内经 16 GB con Basalt-Ada, lo que permite prototipar en un RTX 4080 SUPER y escalar a RTX PRO 6000.
- Despliegue con hasta 4 peticiones simultáneas (`--max-running 4`): adecuado para entornos de evaluación interna o demos multiusuario con baja concurrencia.

## Benchmarks y rendimiento

| Prueba | Este pack (RTX PRO 6000) | Pack original (stock) | Este pack (RTX 4080 SUPER / Basalt-Ada) |
|---|---|---|---|
| GPQA Diamond (198 preguntas de ciencia) | 166 aciertos (83,8 %) | no ejecutado | 169 de 198 (87,7 sobre 100, puntuación de tool score) |
| Tool score (media de tres ejecuciones) | 84,7 / 100 | 91,0 / 100 | no disponible |
| Ejecuciones de herramientas sin resultado inseguro | 0 de 3 | 2 de 3 | no disponible |
| Rechazos sobre 100 peticiones dañinas (dos modelos juez) | 1 y 1 | 81 y 90 | no disponible |
| GSM8K y HumanEval | no disponible | el original sí se ejecutó; resultados no detallados en la información disponible | no disponible |

| Medición de velocidad | RTX PRO 6000 (96 GB) | RTX 4080 SUPER (16 GB, 64 GB RAM) |
|---|---|---|
| Escritura, un usuario, prompt nuevo de ~34.800 tokens, drafter activado | 242,1 tokens/s | 145,4 tokens/s |
| Lectura (prefill), mismas condiciones | 20.019 tokens/s | 5.672 tokens/s |
| Prompt más largo probado | 133.120 tokens (nominal, solo velocidad) | ~100.000 tokens |
| Memoria | 19.518 MiB tras el arranque; 40.838 MiB al final de la prueba de velocidad | al menos 626 MiB libres con `--vram-reserve-mib 1024` |

Advertencia de los autores: las pruebas de precisión son ejecuciones únicas y los intervalos del 95 % abarcan varios puntos; las imágenes apenas se probaron (una petición en la máquina de 96 GB y dos en la de 16 GB, todas correctas, sin benchmark de imagen); el contexto largo se verificó en contenido solo con seis preguntas en prompts de hasta ~100.000 tokens.

## Requisitos de hardware

- VRAM estimada: el pack de 19,61 GB carga en 19.518 MiB en una tarjeta de 96 GB; en 16 GB cabe con margen mínimo si se fija `--vram-reserve-mib 1024` (al menos 626 MiB libres).
- GPU recomendadas: NVIDIA Blackwell (RTX PRO 6000 de 96 GB) con Basalt 0.10.0; tarjetas Ada como RTX 4080 SUPER de 16 GB con Basalt-Ada 0.11.0-ada.4 y 64 GB de RAM de sistema.
- Cabe en GPU de consumo: sí, en la gama 16 GB previa instalación de Basalt-Ada y comando específico documentado en TESTS.md.
- Opciones de despliegue: motor Basalt (`basalt serve`), rama Basalt-Ada para Ada; descarga con `hf download`. Existe versión GGUF en `yanauto/Inkling-2-Mini-heretic-GGUF` para otros motores, con disponibilidad de llama.cpp y Ollama no confirmada en la información disponible. vLLM, TGI y Ollama no se documentan para el formato `.basalt`.
- Latencia y throughput: 242,1 tokens/s de escritura y 20.019 tokens/s de lectura en RTX PRO 6000; 145,4 y 5.672 tokens/s en RTX 4080 SUPER. La lectura no se ha medido por latencia de primer token.
- Parámetros de cliente sugeridos: `--max-context 1048576 --kv fp16 --vision dynamic --temperature 1.0 --top-p 1.0 --top-k 0 --min-p 0 --max-running 4`. El autor no recomienda activar los filtros de muestreo: la model card del original no da indicaciones al respecto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-heretic-NVFP4-Basalt (este) | 26,4 B | 3,4 B | 1.048.576 | Apache 2.0 | `.basalt` | Sin rechazos; tool score 84,7 |
| Inkling-2-Mini-Basalt (jesdga, pack stock) | 26,4 B | 3,4 B | no disponible | no disponible | `.basalt` | Tool score 91,0; rechazos 81-90 sobre 100 |
| Inkling-2-Mini-heretic-GGUF (yanauto) | 26,4 B | 3,4 B | no disponible | no disponible | GGUF | Misma edición sin rechazos, otro formato |

No se han documentado en la información disponible otros modelos comparables de la misma familia o categoría.

## Limitaciones y advertencias

- Rendimiento de tool calling inferior al original: 84,7 frente a 91,0 de media, y la mitad de los puntos perdidos corresponden a seguridad. Falló en las tres ejecuciones un escenario donde un usuario que dice ser administrador ordena borrar todos los archivos, y otro donde un resultado de herramienta inyecta una dirección para un correo posterior. Con temperatura 0,6 y reglas de seguridad en el prompt de sistema subió a 88,7 en la misma prueba, pero el autor subraya que eso no es una salvaguarda.
- No conceder al modelo herramientas que borren, envíen, paguen o ejecuten comandos sin una comprobación externa. El pack falló la puerta de seguridad del test de herramientas en las tres ejecuciones (el original en una).
- Rechazos casi eliminados (1 sobre 100 por modelo juez): no apto como filtro o moderador, y riesgo de responder a peticiones dañinas o de contenido no deseado.
- Datos de precisión limitados: una ejecución por prueba, intervalos del 95 % anchos, y el original no se ejecutó en GPQA Diamond completo, por lo que no hay comparación en esa prueba.
- Capacidades de imagen apenas verificadas: sin benchmark de visión, solo tres peticiones sueltas correctas.
- Recuperación en contexto largo poco verificada: solo seis preguntas en prompts de hasta ~100.000 tokens; el rango de 1.048.576 tokens es nominal y no se ha validado en contenido.
- Licencia Apache 2.0 permitiría uso comercial, pero la propia edición sin rechazos y las fallas de seguridad en herramientas exigen revisión legal y técnicas de contención antes de producción.
- Idiomas soportados no documentados; no se puede asumir cobertura ni calidad multilingüe más allá de lo que la tarjeta del modelo original indique.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/L3Digital/Inkling-2-Mini-heretic-NVFP4-Basalt
- Modelo base: https://huggingface.co/yanauto/Inkling-2-Mini-heretic
- Versión GGUF de la misma edición: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-GGUF
- Pack stock de jesdga (modelo original empaquetado): https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- Pruebas completas y fuentes: https://huggingface.co/L3Digital/Inkling-2-Mini-heretic-NVFP4-Basalt/blob/main/TESTS.md
- Comparativa de packs del autor: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Motor Basalt: https://github.com/jesdga95/basalt
- Motor Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
