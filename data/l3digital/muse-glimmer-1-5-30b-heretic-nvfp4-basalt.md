# L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt es un pack cuantizado en formato NVFP4 para el motor de inferencia Basalt, derivado de la edición refusal-reduced (uncensored) que synthetic0x publicó sobre Meta Muse Glimmer 1.5 30B. El modelo original es un transformer denso de 30.000 millones de parámetros con 52 capas y una torre de visión, y esta conversión, realizada por L3Digital, empaqueta los pesos de texto en NVFP4 junto con la torre de visión de Meta y un drafter DFlash 2 en un único fichero `.basalt` de 19,3 GB.

El pack está pensado para decodificación especulativa sin necesidad de un segundo fichero: el drafter va incluido en el mismo contenedor, lo que reduce la huella en disco y en memoria. Requiere una GPU NVIDIA Blackwell (por ejemplo, RTX PRO 6000) y una build de Basalt v0.10.0 o superior compilada con la familia Muse Glimmer; v0.11.0 o superior es necesaria para soportar varias llamadas a herramientas en una misma respuesta.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de 30B con contexto de 1.048.576 tokens en hardware Blackwell con 18,0 GiB de VRAM tras la carga (medido con caché FP16 a contexto completo) y una velocidad de decodificación de 280,9 ± 9,1 tokens/s con el drafter a profundidad 0. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, con torre de visión |
| Parámetros totales | 30B (modelo base Muse Glimmer 1.5 30B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens; entrada más larga probada: 1.000.314 tokens |
| Tipos de cuantización | NVFP4 (pesos de texto); torre de visión y drafter DFlash 2 de Meta incluidos en el mismo fichero |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (contenedor propio del motor Basalt), fichero único de 19,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parámetros con 52 capas y una torre de visión, según la descripción del pack. La edición "Heretic" de synthetic0x es una modificación refusal-reduced (uncensored) del Muse Glimmer 1.5 30B de Meta; L3Digital no reaplicó la edición, sino que cuantizó a NVFP4 los pesos de texto ya editados y empaquetó el resultado junto con la torre de visión de Meta y el drafter DFlash 2 de Meta.

La innovación técnica principal del pack es la inclusión del drafter DFlash 2 dentro del mismo fichero `.basalt`, lo que permite decodificación especulativa con un único contenedor y sin fichero adicional. La cuantización NVFP4 reduce el tamaño de descarga a 19,3 GB (frente a 32,4 GB de la variante MXFP8 del mismo modelo) y la memoria tras la carga a 18,0 GiB. La fidelidad frente al padre BF16 se midió con divergencia KL media de 0,0436 (NVFP4) frente a 0,0072 (MXFP8), lo que indica que NVFP4 se aleja más de las distribuciones originales pero ofrece mayor velocidad y menor uso de VRAM.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento.
- Visión: comprobada solo a nivel funcional con imágenes sintéticas; el vídeo no se ha probado.
- Llamadas a herramientas (tool calling): una llamada por respuesta en Basalt v0.10.0; dos llamadas en una misma respuesta en 7 de 10 intentos con Basalt v0.11.0.
- Decodificación especulativa activada por defecto mediante el drafter DFlash 2 incluido.
- Contexto largo: hasta 1.048.576 tokens en la configuración del modelo.
- Capacidades multilingües: no disponible.
- Modo de pensamiento: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el historial completo de la interacción sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, revisar cambios o invocar herramientas de compilación y pruebas; HumanEval se resolvió al 100% (164 problemas) en las pruebas del pack.
- Análisis de documentos extensos: con entradas probadas de hasta 1.000.314 tokens, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o bases de código completas.
- Razonamiento matemático y técnico: GSM8K (primeros 200 problemas de test) se resolvió al 99,0% y GPQA Diamond alcanzó 87,4%, lo que lo hace útil para asistencia en problemas de dominio científico.
- Agentes con múltiples pasos: el soporte de tool calling (hasta dos llamadas por respuesta en Basalt v0.11.0) permite construir agentes que encadenan consultas a APIs o funciones externas.
- Procesamiento multimodal ligero: la torre de visión incluida permite tareas image-text-to-text, aunque la validación de visión se limitó a comprobaciones funcionales con imágenes sintéticas.
- Entornos con GPU Blackwell de gama alta: con 18,0 GiB de VRAM tras la carga y 280,9 tokens/s de decodificación, es apto para despliegues de baja latencia en una RTX PRO 6000.

## Benchmarks y rendimiento

| Benchmark | Resultado NVFP4 | Resultado MXFP8 (referencia) |
|---|---|---|
| GSM8K (primeros 200 problemas de test) | 99,0% (198 de 200) | 99,0% (198 de 200) |
| HumanEval | 100% (164 de 164) | 100% (164 de 164) |
| GPQA Diamond | 87,4% | 84,3% |
| Tool calling (media) | 90,0 | 90,7 |
| Divergencia KL media frente al padre BF16 | 0,0436 | 0,0072 |
| Decodificación con drafter a profundidad 0 | 280,9 ± 9,1 tokens/s | 172,4 ± 19,2 tokens/s |
| Tasa de rechazos (refusals), 100 consultas, dos jueces | 3 de 100 | No disponible para MXFP8 en esta ficha |

Las cifras de NVFP4 se midieron en Basalt v0.10.0 (commit `693d9dde5`); las de MXFP8, en la build del pull request #3752 (commit `7445719c5`). En Basalt v0.11.0 solo se comprobó que ambos packs funcionan y se contaron los rechazos del pack MXFP8, sin repetir el resto de mediciones. La diferencia de GPQA Diamond entre ambos packs (87,4% frente a 84,3%) no se puede distinguir de la variación entre ejecuciones con una sola pasada de cada uno.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,0 GiB de memoria GPU tras la carga, medido en una RTX PRO 6000 Blackwell (96 GB) con contexto de 1.048.576 tokens y caché FP16; no se midió a contexto completo, por lo que es el uso de la ejecución de prueba y no un mínimo.
- RAM del motor: 2,9 GiB tras la carga.
- GPU recomendadas: NVIDIA Blackwell (RTX PRO 6000 Blackwell, 96 GB). El pack requiere una GPU NVIDIA Blackwell.
- ¿Cabe en GPU de consumo? No disponible; el requisito de Blackwell excluye las generaciones anteriores y no se indica compatibilidad con GPU de consumo Blackwell.
- Opciones de despliegue: motor Basalt v0.10.0 o superior compilado con la familia Muse Glimmer (`museglimmer`); v0.11.0 o superior para varias llamadas a herramientas en una misma respuesta. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 280,9 ± 9,1 tokens/s de decodificación con el drafter a profundidad 0 (NVFP4); 172,4 ± 19,2 tokens/s para MXFP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt (este pack) | 30B denso, 52 capas, con visión | 1.048.576 | NVFP4, `.basalt`, 19,3 GB | Apache 2.0 | Hugging Face, 22.580 descargas |
| Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt | 30B denso, 52 capas, con visión | 1.048.576 | MXFP8, `.basalt`, 32,4 GB | Apache 2.0 | Hugging Face (pack hermano) |
| synthetic0x/Muse-Glimmer-1.5-30B-Heretic | 30B denso, 52 capas, con visión | No disponible | BF16 (modelo base) | No disponible | Hugging Face (modelo base) |

Frente al pack MXFP8, este NVFP4 ofrece menor descarga (19,3 GB frente a 32,4 GB), menor VRAM tras la carga (18,0 GiB frente a 30,3 GiB) y mayor velocidad de decodificación (280,9 frente a 172,4 tokens/s), a costa de mayor divergencia KL frente al padre BF16 (0,0436 frente a 0,0072). Frente al modelo base BF16, el pack añade la cuantización NVFP4 y el empaquetado con torre de visión y drafter en un único fichero, pero no se dispone de sus especificaciones de contexto ni licencia en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una edición refusal-reduced (uncensored) del modelo de Meta; su comportamiento ante contenido sensible difiere del modelo original y debe evaluarse antes de usarlo en producción.
- Riesgo de alucinación: no se han publicado mediciones específicas de alucinación en la información disponible.
- La visión solo se comprobó a nivel funcional con imágenes sintéticas; el vídeo no se ha probado.
- Las capacidades multilingües no están documentadas.
- Las pruebas funcionales en Basalt v0.10.0 dieron 13 superadas, 2 fallidas y 1 sin confirmar; en v0.11.0, 14 superadas, 1 sin confirmar y 0 fallidas.
- El pack requiere una GPU NVIDIA Blackwell y una build de Basalt con la familia Muse Glimmer; no es compatible con motores de inferencia habituales como vLLM, llama.cpp u Ollama según la información disponible.
- La conversión es independiente y no está hecha ni respaldada por Meta, synthetic0x ni el autor de Basalt.
- La licencia Apache 2.0 del pack no implica que el modelo base tenga la misma licencia; no se dispone de la licencia del modelo base en la información proporcionada.
- Las mediciones de memoria no se realizaron a contexto completo; el valor de 18,0 GiB corresponde a la ejecución de prueba y no a un mínimo garantizado.

## Enlaces

- Hugging Face del pack: https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt
- Modelo base: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Pack hermano MXFP8: https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt
- Colección de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Perfil del autor de la conversión: https://huggingface.co/L3Digital
