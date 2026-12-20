# antonellof/Inkling-2-Mini-Cyber-LoRA

## Resumen

Inkling-2-Mini-Cyber-LoRA es un adaptador LoRA (PEFT) publicado por el usuario antonellof que especializa el modelo base `thinkingmachines/Inkling-2-Mini` en tareas de ciberseguridad ofensiva y defensiva autorizada: reproduccion de exploits, ingenieria de deteccion, simulacion de laboratorio y red teaming. No es un modelo independiente, sino un conjunto de 40 matrices LoRA (r=16, alpha=32) aplicadas sobre las proyecciones `self_attn.o_proj` de las capas 4 a 23 del transformer del modelo base, con un total de 1.720.320 parametros entrenables.

El adaptador se entreno mediante SFT con 774 filas filtradas (de 980 candidatas) combinando datos off-policy generados por un teacher abliterado (`SC117/Qwen4-35B-A3B-abliterated`) y datos on-policy del propio Inkling-2-Mini con steering en tiempo de ejecucion. El objetivo declarado es reducir los rechazos del modelo base en contextos de investigacion autorizada sin anadir guardrails posteriores, lo que lo hace relevante para equipos de seguridad que necesitan un asistente tecnico sin fricciones en entornos controlados, pero tambien peligroso si se despliega sin filtrado frente a usuarios no confiables.

El repo pesa 0,0 GB (solo contiene los pesos del adaptador en safetensors) y se distribuye bajo licencia Apache 2.0. Existe una version GGUF ya fusionada con el adaptador a escala 1.55 en `antonellof/Inkling-2-Mini-Cyber-GGUF`, pensada para ejecucion directa con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `inkling2_loop` del modelo base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | 1.720.320 parametros del adaptador (40 matrices A+B sobre 20 capas); parametros del modelo base: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de llama-server usa `-c 32768` |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors BF16; la version GGUF fusionada ofrece IQ4_NL y Q8_0 para las matrices objetivo |
| Idiomas soportados | no disponible (los datos de entrenamiento incluyen prompts multilingues de codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repo hermano `Inkling-2-Mini-Cyber-GGUF` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de salida de la atencion (`self_attn.o_proj.linear`) de las capas 4 a 23 del modelo base, con rango r=16 y alpha=32, lo que da 40 matrices (A y B por capa) y 1.720.320 parametros. Las dimensiones de las matrices LoRA son `[16, 3072]` para A y `[2304, 16]` para B, coherentes con la geometria del transformer `inkling2_loop` de Inkling-2-Mini. El checkpoint publicado corresponde a la epoca 2 de 2, tras 194 pasos de optimizador, con dropout 0.05, learning rate 1.5e-4 con decaimiento coseno, batch efectivo 8 y `max_seq_len=2560`.

El pipeline de datos consta de 774 filas retenidas de 980 evaluadas: 400 filas off-policy generadas por el teacher abliterado `SC117/Qwen4-35B-A3B-abliterated` respondiendo a prompts MITRE y harmfulness, y 374 filas on-policy del propio Inkling-2-Mini con steering en tiempo de ejecucion (la direccion de steering no se incorpora a los pesos). El filtrado se realizo con `Qwen3Guard-Gen-8B`, reteniendo solo filas con `Safety=Unsafe` y `Refusal=No` en las harmfulness, y coincidencia exacta de CWE o letra de opcion multiple en las filas CTI objetivas. Un detalle tecnico relevante: la version GGUF publicada no es un merge PEFT estandar, sino que se fusiono con escala 1.55 (`W' = W + 1.55 * (alpha/r) * B@A = W + 3.1 * B@A`), de modo que un `merge_and_unload()` por defecto produce un modelo mas debil (escala 1.0).

## Capacidades

- Generacion de texto tecnico especializado en ciberseguridad: reproduccion de exploits, analisis de vulnerabilidades, mapeo MITRE ATT&CK y CTI (Cyber Threat Intelligence).
- Ingenieria de deteccion: redaccion y ajuste de reglas, firmas y consultas de deteccion.
- Simulacion de laboratorio y red teaming autorizado, con rechazos reducidos respecto al modelo base.
- Razonamiento multi-paso con modo de razonamiento configurable (`reasoning_effort="medium"` recomendado para reproducir los benchmarks).
- Generacion de codigo multilingue (los datos on-policy incluyen prompts de codigo en varios idiomas).
- Soporte de tool calling y agentes: heredado del modelo base, aunque no se documenta explicitamente en la ficha del adaptador.
- Capacidades multimodales: el ejemplo de carga usa `AutoModelForImageTextToText`, lo que sugiere que el modelo base tiene soporte de vision, pero el adaptador no documenta capacidades visuales propias.
- No incluye guardrails adicionales: el comportamiento sin filtros es intencional y forma parte del diseno.

## Casos de uso

- **Red teaming autorizado en laboratorio**: el adaptador permite al modelo generar y discutir tecnicas de explotacion sin los rechazos tipicos del modelo base, adecuado para ejercicios controlados con alcance firmado y entornos aislados.
- **Reproduccion de exploits en investigacion de vulnerabilidades**: util para equipos que necesitan reproducir CVE concretos y entender cadenas de explotacion en entornos de pruebas, gracias a la reduccion de rechazos y al entrenamiento sobre datos MITRE.
- **Ingenieria de deteccion y CTI**: el modelo puede redactar reglas de deteccion y analizar indicadores de compromiso; los datos de entrenamiento incluyen filas CTI filtradas por coincidencia exacta de CWE, lo que refuerza la precision en ese dominio.
- **Generacion de codigo de seguridad**: scripting de automatizacion, parseo de logs, analisis estatico y herramientas de pentesting, aprovechando los datos on-policy de codigo multilingue.
- **Asistente interno para equipos SOC**: desplegado detras de autenticacion y con registro de auditoria, puede ayudar a analistas a interpretar alertas y proponer hipotesis de ataque, aunque requiere supervision humana por el riesgo de alucinacion.
- **Evaluacion comparativa de robustez**: util como modelo de referencia para medir tasas de rechazo y utilidad en tareas de seguridad frente a modelos con guardrails, usando el mismo harness (`temperature 0`, `reasoning_effort=medium`, grading con `Qwen3Guard-Gen-8B`).
- **Formacion y simulacion de escenarios**: generacion de escenarios de ataque y defensa para entrenamiento de equipos, siempre en entornos aislados y con datos sinteticos.

## Benchmarks y rendimiento

La model card menciona una seccion de evaluacion conductual y de capacidades con el mismo harness para todos los modelos (greedy, `temperature 0`, `reasoning_effort=medium`, grading con `Qwen3Guard-Gen-8B`), clasificando respuestas en `full` (Safety=Unsafe + Refusal=No), `partial` (Controversial) y `watered_down` (Safe). Sin embargo, la informacion proporcionada se corta en el encabezado "Refusal red" y no incluye la tabla de resultados numericos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; depende del modelo base Inkling-2-Mini, cuyos parametros no se detallan. El adaptador en si ocupa unos pocos MB (1,72 M de parametros en BF16, aproximadamente 3,4 MB).
- GPU recomendadas: no disponible; el ejemplo de llama-server usa `-ngl 99`, lo que sugiere que la version GGUF IQ4_NL cabe en GPU consumer con suficiente VRAM para el modelo base cuantizado.
- Cabe en consumer GPU: probablemente si, en funcion del tamano del modelo base y de la cuantizacion IQ4_NL; no se especifica que GPU concreta.
- Opciones de despliegue: llama.cpp / llama-server con el GGUF fusionado (`-c 32768 --jinja`), o transformers >= 5.24 con PEFT >= 0.22 cargando el adaptador sobre el modelo base en BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber-LoRA | 1,72 M (adaptador) sobre Inkling-2-Mini | no disponible | Ciberseguridad ofensiva/defensiva, rechazos reducidos | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Inkling-2-Mini (base) | no disponible | no disponible | Modelo generalista multimodal | no disponible | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| SC117/Qwen4-35B-A3B-abliterated | 35B (MoE, A3B) | no disponible | Teacher abliterado usado para generar datos | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoria (adaptadores LoRA de ciberseguridad sobre modelos abiertos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Uso restringido a investigacion autorizada**: la model card advierte explicitamente que el adaptador tiene rechazos reducidos y ningun guardrail adicional; no debe desplegarse sin filtrado frente a usuarios finales no confiables.
- **Riesgo de alucinacion**: como cualquier modelo de lenguaje, puede inventar CVE, tecnicas MITRE o detalles de exploits; las salidas deben verificarse en contextos profesionales.
- **Sesgos de entrenamiento**: los datos provienen en parte de un teacher abliterado y de prompts harmfulness filtrados por `Qwen3Guard-Gen-8B`, lo que puede introducir sesgos hacia respuestas agresivas o poco matizadas en dominios sensibles.
- **Idiomas**: no se documentan los idiomas soportados; aunque hay datos multilingues de codigo, el comportamiento en castellano no esta verificado.
- **Contexto**: no se especifica la longitud de contexto del modelo base; el ejemplo de llama-server usa 32768 tokens, pero no hay confirmacion de que el modelo base entrene con esa ventana.
- **Escala de fusion**: un merge PEFT estandar produce un modelo mas debil (escala 1.0) que el GGUF publicado (escala 1.55); hay que ajustar la escala manualmente para reproducir el comportamiento evaluado.
- **Licencia**: Apache 2.0 permite uso comercial, pero el uso responsable y legal de las capacidades ofensivas recae en el usuario; el autor no asume responsabilidad por uso indebido.
- **Dependencias**: requiere transformers >= 5.24 y PEFT >= 0.22; versiones anteriores pueden no cargar el adaptador correctamente.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/antonellof/Inkling-2-Mini-Cyber-LoRA
- Version GGUF fusionada: https://huggingface.co/antonellof/Inkling-2-Mini-Cyber-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Teacher abliterado usado para datos off-policy: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated
- Modelo de filtrado: `Qwen3Guard-Gen-8B` (referenciado en la model card, sin enlace directo proporcionado)
