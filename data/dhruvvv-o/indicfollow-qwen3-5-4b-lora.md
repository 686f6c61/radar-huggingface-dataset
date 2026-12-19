# dhruvvv-o/indicfollow-qwen3.5-4b-lora

## Resumen

IndicFollow es un adaptador LoRA para el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario dhruvvv-o y entrenado mediante AutoScientist de Adaption. Su objetivo es el seguimiento verificable de instrucciones en seis idiomas indios (hindi, tamil, bengali, punyabí, malabar y guyaratí) además de inglés, cubriendo restricciones que un programa puede comprobar: límites de longitud, palabras clave obligatorias o prohibidas, formatos fijos de salida (JSON, viñetas, secciones con título), reglas de puntuación y el idioma de la respuesta.

El adaptador se entrenó sobre el conjunto de datos dhruvvv-o/indicfollow-verified-sft, con 5.595 filas de entrenamiento y 300 de validación, filtradas mediante el verificador de IndicIFEval. Se trata de un adaptador de investigación y prototipado, no de un modelo listo para producción: la evaluación publicada se realizó sobre una muestra reducida de 120 prompts en CPU y la mejora principal no es estadísticamente concluyente.

La relevancia de este adaptador radica en su enfoque en el cumplimiento de restricciones verificables en idiomas con recursos limitados, un área poco cubierta por los modelos generalistas, y en la transparencia del autor al documentar los resultados negativos y las limitaciones del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; claves de adaptador con `language_model`, compatibles con `Qwen3_5ForConditionalGeneration` |
| Parametros totales | No disponible (adaptador LoRA r16, alpha 32; 256 tensores de adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | hi, ta, bn, pa, ml, gu, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B mediante LoRA con rango 16 y alpha 32. El entrenamiento se realizó con Adaption AutoScientist en una única iteración, con tasa de aprendizaje 2e-4, 3 épocas, programación coseno, warmup de 0,05, sin aumento de datos, 69 pasos de optimizador y una pérdida de evaluación de 0,93. El adaptador publicado es la versión v2 (run 98935e92-cab1-4f99-b96c-7bf7c7d5ed2f); una versión v1 anterior no fue publicada.

Los datos de entrenamiento provienen de dhruvvv-o/indicfollow-verified-sft (licencia CC-BY-4.0). Las tareas base son peticiones cotidianas escritas de forma nativa en cada idioma (formularios gubernamentales, mensajes bancarios y de pago, salud, escuela, viajes, agricultura, empleo), no traducidas. Se aplicaron 24 identificadores de instrucción activos del registro IndicIFEval de AI4Bharat, rellenados desde plantillas nativas. Las completaciones fueron generadas por el paso adapt de Adaption sobre 6.393 prompts tras el filtro de contaminación; 5.895 filas pasaron el verificador loose de IndicIFEval (tasa de aprobación del 92,2 %), de las cuales 5.595 se usaron para entrenamiento y 300 quedaron reservadas.

Una nota técnica importante: el archivo `adapter_config.json` exportado tenía `base_model_name_or_path` configurado como `togethercomputer/Qwen3.5-4B` y fue reescrito a `Qwen/Qwen3.5-4B`; el original se conserva como `adapter_config.orig.json`. Además, el adaptador debe cargarse con `AutoModelForImageTextToText` o `Qwen3_5ForConditionalGeneration`, no con `AutoModelForCausalLM`, ya que este último descartaría los pesos LoRA.

## Capacidades

- Seguimiento de restricciones verificables por programa: límites de longitud, palabras clave requeridas o prohibidas, formatos de salida fijos (JSON, listas con viñetas, secciones con título), reglas de puntuación y control del idioma de la respuesta.
- Generación de texto en hindi, tamil, bengali, punyabí, malabar, guyaratí e inglés.
- Instrucciones cotidianas escritas de forma nativa en los idiomas objetivo (formularios, banca, salud, educación, viajes, agricultura, empleo).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- El autor indica que el adaptador no ha sido probado para seguridad, precisión factual ni despliegue concreto.

## Casos de uso

- Prototipado de chatbots con restricciones de formato: el adaptador puede generar respuestas en JSON o listas con viñetas en hindi o tamil para integrarse en interfaces que exigen una estructura fija, verificable mediante un chequeador programático.
- Plantillas de SMS y mensajes de pago: el modelo puede producir mensajes con límite de caracteres y palabras clave obligatorias (por ejemplo, importes o referencias) en bengali o guyaratí, un escenario habitual en servicios financieros.
- Rellenado de campos de formularios gubernamentales: entrenado con peticiones nativas de formularios, puede generar respuestas con la longitud y el formato exactos que exige un campo, reduciendo la necesidad de post-procesado.
- Evaluación de cumplimiento de restricciones: el adaptador sirve como referencia para investigar cómo los modelos multilingües siguen instrucciones verificables, comparando su tasa de aprobación en IndicIFEval frente al modelo base.
- Generación de contenido educativo en idiomas indios: respuestas en malabar o punyabí con secciones tituladas y palabras clave requeridas, adecuadas para materiales escolares estructurados.
- Investigación sobre calidad lingüística en idiomas de bajos recursos: permite estudiar la brecha entre el cumplimiento superficial de restricciones y la calidad real del idioma generado, dado que el verificador no evalúa significado ni corrección gramatical.
- Integración en pipelines de evaluación automatizada: al ser un adaptador LoRA ligero (0,1 GB), puede cargarse y descargarse rápidamente para pruebas A/B de restricciones en entornos de CPU o GPU modesta.

## Benchmarks y rendimiento

Evaluación sobre muestra reducida en CPU: 120 prompts Trans (20 por idioma), 512 tokens nuevos, decodificación greedy con pensamiento desactivado. Intervalos de confianza bootstrap pareado al 95 % (2.000 remuestreos, semilla 13).

| Metrica (n = 120) | Base % | v2 % | Diferencia (pp) | IC 95 % (pp) |
|---|---|---|---|---|
| Prompt-level loose (principal) | 45,8 | 55,0 | +9,2 | [-0,8, +18,3] |
| Prompt-level strict | 42,5 | 5... (dato truncado en la información disponible) | No disponible | No disponible |

El autor advierte de que la mejora principal no es estadísticamente clara (el intervalo incluye cero) y que aproximadamente la mitad de las respuestas alcanzaron el límite de tokens tanto en el modelo base como en el adaptador. En bengali el resultado empeoró (prompt-level loose de 70,0 % a 60,0 %), y a nivel de instrucción empeoraron las combinaciones (-28,6 pp), startend (-27,3 pp) y change_case (-16,7 pp); length_constraints y language se mantuvieron planos. El win rate juzgado de Adaption fue de 0,3325 para v2 frente a 0,449 para v1, en dirección opuesta al benchmark basado en reglas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen/Qwen3.5-4B y de la cuantización elegida. El adaptador en sí ocupa 0,1 GB.
- GPU recomendadas: no disponible. La evaluación publicada se realizó en CPU con 120 prompts.
- Cabe en GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: PEFT con `AutoModelForImageTextToText` o `Qwen3_5ForConditionalGeneration` para cargar el adaptador; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la evaluación en CPU con 512 tokens nuevos y decodificación greedy sugiere un coste de inferencia moderado, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicFollow Qwen3.5-4B LoRA (v2) | Adaptador LoRA sobre base de 4B | No disponible | Prompt-level loose 55,0 % (n = 120, CPU) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Prompt-level loose 45,8 % (n = 120, CPU) | No disponible en la información | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores de seguimiento de instrucciones en idiomas indios en la información proporcionada para establecer una comparativa más amplia.

## Limitaciones y advertencias

- Solo se entrenaron seis idiomas objetivo (hi, ta, bn, pa, ml, gu); los idiomas fuera de distribución (te, mr, kn, ne, ur, sa, or, as) no fueron evaluados.
- No se evaluaron la configuración Ground, los splits romanizados ni la regresión en inglés de IFEval (si el seguimiento de instrucciones en inglés empeoró).
- La evaluación es una muestra reducida en CPU (120 prompts, 20 por idioma, 512 tokens nuevos); aproximadamente la mitad de las respuestas alcanzaron el límite de tokens tanto en el modelo base como en el adaptador.
- Los tipos de restricción provienen de la taxonomía pública de IFEval e IndicIFEval; las restricciones reales de usuarios pueden formularse de otra manera.
- Las completaciones fueron generadas por el modelo mediante Adaption, no escritas por personas; errores en esas completaciones pueden haberse aprendido. Una respuesta puede pasar el verificador y aun así ser pobre en hindi o guyaratí.
- Las plantillas en malabar no fueron revisadas por un hablante nativo.
- El verificador comprueba restricciones superficiales (recuentos, palabras clave) y no el significado ni la precisión factual.
- Se usó decodificación greedy con pensamiento desactivado; los resultados pueden variar con otros ajustes.
- El adaptador no ha sido probado para seguridad, precisión factual ni despliegue concreto; el autor recomienda verificar las salidas antes de usarlas en un sistema en producción.
- La licencia Apache 2.0 del adaptador no cubre necesariamente las condiciones de uso del modelo base; deben revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhruvvv-o/indicfollow-qwen3.5-4b-lora
- Conjunto de datos: https://huggingface.co/datasets/dhruvvv-o/indicfollow-verified-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub con documentación de evaluación (referenciado en la model card): no disponible como URL directa en la información proporcionada; los archivos citados son `docs/results/SUMMARY.md`, `docs/adapter_check_v2.md` y `docs/class_parity.md`
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
