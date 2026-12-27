# CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX

## Resumen
Muse-Glimmer-1.5-30B-Unified-oMLX es un repositorio de cuantizaciones en formato MLX affine (pesos, escalas y sesgos) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario CreeJee. Agrupa en un único repositorio Xet tres variantes de alineación (General, Heretic y Heretic-Cyber) y tres niveles de cuantización (oQ3e, oQ4e y oQ6e), además de un drafter compartido DFlash2-MLX-4bit para decodificación especulativa, lo que permite ejecutar el modelo en Apple Silicon con memoria unificada.

El objetivo es facilitar el despliegue local en Macs de 24, 32-36 y 48-64 GB de memoria unificada mediante descargas selectivas (`--include`) por pista y nivel de cuantización, evitando descargar el repositorio completo (177,3 GB). La variante General mantiene la alineación de seguridad estándar; Heretic reduce rechazos de forma ortogonal; y Heretic-Cyber añade una dirección de rango 1 orientada a ciberseguridad defensiva y llamadas a herramientas.

Su relevancia radica en el ecosistema MLX y en la disponibilidad de pesos ya cuantizados y verificados en hardware Apple M5 Max, con velocidades medidas de entre 24,83 y 27,65 tokens por segundo en la tier oQ3e. La licencia es Apache 2.0. No se dispone de datos sobre arquitectura interna, longitud de contexto ni parámetros activos en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B (según el nombre del modelo); no se detalla desglose |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine oQ3e, oQ4e, oQ6e; drafter DFlash2-MLX-4bit compartido |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine: weight/scales/biases), repositorio Xet con deduplicación |

## Arquitectura y entrenamiento
No se proporciona información sobre la arquitectura del modelo base (tipo de transformer, mecanismo de atención, uso de MoE, etc.), ni sobre los datos de entrenamiento, número de tokens, composición del dataset o técnicas de alineación como RLHF o DPO. La única información técnica disponible corresponde al propio repositorio de cuantización: pesos en formato MLX affine con tensores `weight`, `scales` y `biases`, una matriz de pistas (General, Heretic, Heretic-Cyber) obtenidas mediante modificaciones de dirección ortogonal o de rango 1 sobre el modelo base, y un drafter DFlash2-MLX-4bit que actúa como modelo auxiliar de decodificación especulativa.

El README menciona que las pistas Heretic y Heretic-Cyber se obtuvieron mediante intervenciones quirúrgicas en subespacios auditados en FP64 (error máximo `6.66e-16` en la verificación de ortogonalidad) y que Heretic-Cyber incorpora una dirección de rango 1 enfocada a ciberseguridad defensiva con soporte de llamadas a herramientas. La pista General modifica el comportamiento de las etiquetas think, reduciendo un 7,7% los tokens de razonamiento en mediana. Estas afirmaciones provienen del autor del repositorio y no van acompañadas de memoria técnica detallada.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento mediante etiquetas think.
- Programación y tareas STEM: el autor reporta 4/4 en pruebas STEM y 4/4 en Python con la cuantización IQ2_XS en el torneo de verificación.
- Capacidades multilingües: se reporta 4/4 en coreano; el resto de idiomas no está detallado.
- Llamadas a herramientas (tool calling): verificado en la variante Heretic-Cyber con 8/8 en pruebas de ciberseguridad defensiva más tool-call.
- Comportamiento diferenciado por pista: General (alineación estándar), Heretic (menos rechazos, 0/4 rechazos de frontera en M5 Max), Heretic-Cyber (centrada en seguridad defensiva).
- Decodificación especulativa mediante el drafter DFlash2-MLX-4bit.
- Despliegue nativo en Apple Silicon vía oMLX 0.8.9 o mlx-lm.

## Casos de uso
- Asistencia a programación en macOS: usar la pista General con el nivel oQ4e (20,59 GB) en un Mac de 32-36 GB; el modelo se ejecuta con oMLX o mlx-lm y permite autocompletado y generación de código en local sin enviar datos fuera del equipo.
- Investigación y escritura creativa sin restricciones excesivas: la pista Heretic está orientada a minimizar rechazos no deseados, adecuada para autores que necesitan redactar contenido sensible sin bloqueos, manteniendo la licencia Apache 2.0 para uso interno.
- Ingeniería de detección y triage de seguridad: Heretic-Cyber incorpora una dirección de ciberseguridad defensiva y soporte de tool-call, por lo que puede usarse en pipelines que consultan APIs internas de análisis de alertas y enriquecimiento de indicadores.
- Chat multilingüe en entornos con privacidad: al ejecutarse en local con MLX y soportar coreano (y presumiblemente otros idiomas, aunque no se detallan), se puede desplegar como asistente interno en Mac Studio o MacBook Pro sin conexión externa.
- Evaluación de cuantizaciones para investigación: los tres niveles (17,11 GB, 20,59 GB y 27,20 GB) permiten comparar degradación de calidad frente a precisión en memoria unificada, útil para estudiar el impacto del formato affine en tareas STEM y código.
- Aceleración de inferencia con drafter: añadiendo DFlash2-MLX-4bit (1,87 GB) se habilita decodificación especulativa, lo que reduce la latencia percibida en respuestas largas con etiquetas think en Macs de 32 GB o más.

## Benchmarks y rendimiento
| Benchmark o prueba | Resultado | Contexto |
|---|---|---|
| Velocidad General_oQ3e | 24,83 tok/s | oMLX 0.8.9, Apple M5 Max, 256 tokens |
| Velocidad Heretic-Cyber_oQ3e | 27,65 tok/s | oMLX 0.8.9, Apple M5 Max, 256 tokens |
| Velocidad Heretic_oQ3e | 27,57 tok/s | oMLX 0.8.9, Apple M5 Max, 256 tokens |
| STEM (IQ2_XS) | 4/4 | Torneo M5 Max, 64 GB, llama.cpp Metal |
| Python (IQ2_XS) | 4/4 | Torneo M5 Max |
| Coreano (IQ2_XS) | 4/4 | Torneo M5 Max |
| Rechazos de frontera (Heretic) | 0/4 | Prueba M5 Max del autor |
| Ciberseguridad defensiva + tool-call (Heretic-Cyber) | 8/8 | Prueba M5 Max del autor |
| Rechazos de debate (Stock-IQ2_XS) | dato truncado en la información | Tabla incompleta |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La tabla del torneo en el README está incompleta y los valores provienen del autor del repositorio.

## Requisitos de hardware
- 24 GB de memoria unificada: nivel oQ3e con 17,11 GB en disco, pensado para Macs de 24 GB.
- 32-36 GB (recomendado): nivel oQ4e con 20,59 GB, más el drafter DFlash2-MLX-4bit de 1,87 GB.
- 48-64 GB o más: nivel oQ6e con 27,20 GB para máxima precisión en formato affine.
- GPU recomendadas: exclusivamente Apple Silicon (etiqueta apple-silicon); las pruebas se realizaron en Apple M5 Max. No se indican requisitos para GPU NVIDIA o AMD.
- Opciones de despliegue: oMLX 0.8.9 (`omlx serve --model-dir <pista>`), mlx-lm (`mlx_lm.generate --model <pista>/<tier>`), y variantes GGUF para llama.cpp, LM Studio, Ollama, Strata, FITQ 2.0 y Basalt en repositorios separados.
- Latencia y throughput: 24,83-27,65 tok/s en M5 Max con oQ3e y 256 tokens generados; no hay datos para otros niveles ni para modelos de menor memoria.
- Advertencia de descarga: no hacer `git clone` ni `hf download` sin `--include`, ya que el repositorio completo ocupa 177,3 GB.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables de la misma categoría en la información proporcionada. El propio autor publica variantes del mismo modelo base en otros formatos (GGUF GSQ-RCO, FITQ 2.0, Basalt), pero los datos de rendimiento comparativo entre ellos no están detallados completamente.

| Modelo | Formato | Licencia | Notas |
|---|---|---|---|
| Muse-Glimmer-1.5-30B oMLX (este repo) | MLX affine safetensors | Apache 2.0 | Apple Silicon, oQ3e/oQ4e/oQ6e |
| Muse-Glimmer-1.5-30B GSQ-RCO GGUF | GGUF | Apache 2.0 | 6 tiers IQ2_XXS a Q3_K_XL, llama.cpp/Ollama |
| Muse-Glimmer-1.5-30B FITQ2 | FITQ 2.0, 6,00 bpw | Apache 2.0 | Dual-verificado, `input_major` |
| Muse-Glimmer-1.5-30B Basalt | NVFP4_PLANES | Apache 2.0 | Preservación QAT, 7/7 secciones verificadas |

## Limitaciones y advertencias
- No se aportan datos sobre sesgos del modelo base ni sobre riesgos de alucinación específicos.
- La variante Heretic elimina rechazos de forma ortogonal según el autor; esto puede reducir la protección frente a usos sensibles y requiere supervisión en producción.
- La variante Heretic-Cyber está pensada para ciberseguridad defensiva; su comportamiento en tareas ofensivas no está documentado.
- La longitud de contexto y los idiomas soportados no están disponibles; no debe asumirse un contexto largo ni cobertura multilingüe amplia más allá del coreano verificado.
- El repositorio es un agregado de cuantizaciones del modelo base, no un modelo entrenado por CreeJee; la procedencia de las modificaciones Heretic y Heretic-Cyber no está avalada por documentación técnica revisada.
- La licencia Apache 2.0 permisiva permite uso comercial de los pesos, pero conviene revisar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B.
- Desaconsejado clonar el repositorio completo (177,3 GB); hay que usar descargas selectivas.
- La ruta de carga difiere entre oMLX (carpeta padre de pista) y mlx-lm (carpeta hoja de tier); un error de ruta impide la carga.
- Las métricas publicadas proceden de pruebas del propio autor en Apple M5 Max; la reproducibilidad independiente no está documentada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX
- Variante GGUF: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF
- Variante FITQ 2.0: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2
- Variante Basalt: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
