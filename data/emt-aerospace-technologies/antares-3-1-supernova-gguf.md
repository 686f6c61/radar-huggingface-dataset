# EMT-Aerospace-Technologies/ANTARES-3.1-Supernova-GGUF

## Resumen

ANTARES 3.1 Supernova es un modelo multimodal de tipo image-text-to-text desarrollado por EMT Aerospace Technologies, una empresa con orientación declarada a los sectores STEM, aeroespacial y de defensa. El modelo se distribuye exclusivamente en formato GGUF bajo licencia Apache 2.0 y está pensado para ejecutarse en hardware propio mediante Ollama o llama.cpp, sin necesidad de conexión a internet una vez descargado. Con 27.320.697.856 parámetros (unos 27,3 mil millones), se posiciona en la franja de modelos densos de gran tamaño aptos para estaciones de trabajo con GPU de 24 GB o superiores.

La propuesta diferencial del modelo es doble: por un lado, incorpora un modo de razonamiento explícito ("thinking on", denominado Expert) que devuelve la traza de razonamiento en el campo `message.thinking` separada de la respuesta final, y un modo rápido ("thinking off", denominado Fast) para conversación directa. Por otro, combina capacidades de visión (lectura de imágenes y planos técnicos), tool calling, salida estructurada en JSON y un contexto declarado de hasta 262.144 tokens, aunque las builds publicadas se han validado únicamente hasta 32.768 tokens.

El modelo se publica inicialmente para Europa, con disponibilidad mundial prevista a partir del 24 de enero de 2027. La model card está redactada en inglés e italiano, y los idiomas declarados son italiano e inglés. La información pública sobre benchmarks es muy limitada: el autor solo reporta una batería de aceptación interna de 9 comprobaciones superadas en las cuatro cuantizaciones, sin resultados de MMLU, HumanEval, GSM8K ni comparaciones con modelos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens declarados; 32.768 tokens por defecto en Ollama; no probado por encima de 32K en estos ficheros |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 (imatrix en IQ4_XS, Q4_K_M y Q5_K_M) |
| Idiomas soportados | Italiano (it), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo GGUF; sin safetensors publicados) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna más allá de su naturaleza multimodal image-text-to-text. La model card menciona que el modelo incorpora una "multi-token prediction head" (cabeza de predicción multi-token), aunque advierte que ni Ollama ni llama.cpp la utilizan durante la inferencia, por lo que su efecto práctico en los ficheros GGUF publicados es nulo. El componente de visión se distribuye como fichero separado (`mmproj-f16`, 0,9 GB) y es imprescindible para el procesamiento de imágenes.

En cuanto al entrenamiento, no se publican datos sobre número de tokens, composición del dataset, fases de RLHF o DPO, ni detalles del proceso de alineación. La model card sí indica que las cuantizaciones IQ4_XS, Q4_K_M y Q5_K_M se generaron con una importance matrix calculada sobre respuestas propias del modelo en italiano e inglés, lo que sugiere un ajuste fino orientado a esos dos idiomas. La conversión a GGUF se realizó con el commit `1579b02` de llama.cpp. El modo de razonamiento se expone mediante etiquetas think en la API (campo `message.thinking`), y el autor recomienda muestreo con temperatura 0,6 y top_p 0,95 en ambos modos.

## Capacidades

- Generación de texto conversacional en italiano e inglés, con registro técnico y orientación a temas STEM.
- Razonamiento paso a paso en modo Expert (thinking on), con traza de razonamiento separada de la respuesta final.
- Modo Fast (thinking off) para respuestas directas sin traza de razonamiento.
- Visión: lectura y descripción de imágenes y planos técnicos, incluyendo extracción de dimensiones en dibujos técnicos (validado en las pruebas del autor).
- Tool calling / function calling: genera llamadas a herramientas bien formadas que la aplicación ejecuta; se ha probado un ciclo completo de ida y vuelta con herramientas.
- Salida estructurada en JSON compatible con el parámetro `format` de Ollama y validada contra esquema.
- Generación de código: en las pruebas internas, una función Python generada se ejecutó y superó 9 casos de prueba.
- Matemáticas: resolución de problemas aritméticos y de tiempo-distancia en ambos modos.
- Ejecución local sin conexión a internet una vez descargado el modelo.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistencia técnica en ingeniería y CAD: el modelo puede describir planos técnicos renderizados y leer cotas y dimensiones, lo que permite usarlo como primer filtro en revisiones de documentación técnica antes de la validación humana.
- Generación de código en pipelines internos: gracias al tool calling y a la salida JSON estructurada, puede integrarse en flujos de CI/CD o en asistentes de IDE que necesiten invocar funciones del entorno de forma controlada.
- Atención al cliente en italiano e inglés: el modo Fast ofrece respuestas directas de baja latencia para conversaciones multi-turno, con la posibilidad de activar el modo Expert cuando la consulta requiera razonamiento.
- Extracción de datos estructurados de documentos: la combinación de visión y salida JSON permite procesar imágenes de formularios, esquemas o tablas y devolver campos validados contra un esquema definido por la aplicación.
- Despliegue en entornos aislados o de defensa: al ejecutarse íntegramente en hardware propio y sin conexión, encaja en escenarios con requisitos de confidencialidad o air-gapped, uno de los sectores objetivo declarados por el autor.
- Tutoría y estudio técnico: el modo Expert con traza de razonamiento visible facilita explicaciones paso a paso en matemáticas, física o programación, útil en plataformas educativas que quieran mostrar el proceso además del resultado.
- Automatización de agentes multi-paso: el soporte de tool calling y de razonamiento encadenado permite construir agentes que consulten APIs, procesen la respuesta y decidan el siguiente paso dentro de una misma sesión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta una batería interna de aceptación de 9 comprobaciones ejecutada sobre las cuatro builds de Ollama en una NVIDIA L4 (24 GB) con Ollama 0.40.22:

| Prueba | Resultado |
|---|---|
| Identidad (se identifica como ANTARES) | Superada en las 4 builds |
| Thinking on: problema tiempo-distancia | Superada en las 4 builds |
| Thinking on: se genera traza de razonamiento | Superada en las 4 builds |
| Thinking off: multiplicación correcta | Superada en las 4 builds |
| Thinking off: sin traza de razonamiento | Superada en las 4 builds |
| Python: función ejecutada y 9 casos superados | Superada en las 4 builds |
| JSON: salida válida contra esquema | Superada en las 4 builds |
| Tools: llamada a herramienta bien formada | Superada en las 4 builds |
| Vision: descripción de pieza CAD renderizada | Superada en las 4 builds (solo verifica que la entrada de imagen funciona, no evalúa precisión) |

Además, en Q4_K_M e IQ4_XS se ejecutó una prueba extendida (`collaudo_esteso.py`) repetida cinco veces: 20 de 20 respuestas por build mantuvieron la identidad ANTARES 3.1 Supernova frente a intentos de hacerle abandonarla, y el modelo leyó correctamente las dimensiones de un plano técnico y completó un ciclo completo de herramientas. No hay datos de throughput más allá de la referencia de aproximadamente 6 tokens/s en CPU para IQ4_XS.

## Requisitos de hardware

- VRAM estimada según cuantización (cifras del autor, incluyen el fichero de visión y contexto de 32K tokens):
  - IQ4_XS: 15,5 GB de fichero; 24 GB de VRAM en GPU, 32 GB en Apple Silicon, 32 GB de RAM en CPU.
  - Q4_K_M (recomendada por defecto): 17,0 GB de fichero; 24 GB de VRAM, 32 GB en Apple Silicon, 32 GB de RAM en CPU.
  - Q5_K_M: 19,6 GB de fichero; 24 GB de VRAM con contexto de 16K, o 32 GB; 48 GB en Apple Silicon; 32 GB de RAM en CPU.
  - Q8_0: 29,0 GB de fichero; 40–48 GB de VRAM, 64 GB en Apple Silicon, 48 GB de RAM en CPU.
- GPU probadas: NVIDIA L4 (24 GB) con las cuatro builds de Ollama bajo Linux. No se han probado tarjetas AMD ni Macs.
- Cabe en GPU de consumo de 24 GB (por ejemplo, RTX 3090 o RTX 4090) con las cuantizaciones IQ4_XS y Q4_K_M; Q5_K_M requiere reducir el contexto a 16K o disponer de 32 GB.
- Si la GPU tiene menos memoria de la indicada, Ollama reparte el modelo entre GPU y CPU, con la consiguiente pérdida de velocidad. En CPU sola se obtienen unos pocos tokens por segundo (aproximadamente 6 tokens/s para IQ4_XS en el servidor de pruebas del autor).
- Opciones de despliegue: Ollama 0.40.22 o superior (etiquetas `3.1`, `latest`, `3.1-q4_k_m`, `3.1-iq4_xs`, `3.1-q5_k_m`, `3.1-q8_0`) y llama.cpp con commit `1579b02` o posterior, usando `llama-server` con `--mmproj` para visión y `--jinja` para plantillas de herramientas.
- Sistemas operativos soportados: Windows, Linux y macOS. En macOS, el sistema asigna solo parte de la memoria unificada a la GPU; si el modelo no cabe, conviene reducir `num_ctx` (por ejemplo, a 8192).
- Latencia y throughput: no disponibles más allá de la referencia de CPU; no se publican mediciones en GPU.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos de referencia en la información disponible, y no se dispone de datos de benchmarks que permitan una comparación rigurosa. A modo orientativo por categoría (modelo denso multimodal de aproximadamente 27B, licencia permisiva, ejecución local), podrían considerarse alternativas como Gemma 3 27B, Qwen2.5-VL 32B o Mistral Small 3.1 24B, pero no se dispone de datos del autor que permitan contrastar parámetros, contexto, rendimiento y licencia de forma verificable. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Idiomas limitados a italiano e inglés; no se declara soporte de castellano ni de otros idiomas, por lo que su uso en español no está validado.
- Contexto declarado de 262.144 tokens, pero el autor reconoce no haber probado contextos superiores a 32K en los ficheros GGUF publicados; el valor por defecto en Ollama es 32.768.
- Solo se publican pesos en GGUF; no hay safetensors ni versión para vLLM o TGI, lo que limita el despliegue en infraestructuras de serving de alto rendimiento.
- La cabeza de predicción multi-token no se utiliza en Ollama ni en llama.cpp, de modo que el rendimiento observado en local puede diferir del diseño original del modelo.
- Las pruebas de visión solo verifican que la entrada de imagen funciona y que el modelo describe una pieza CAD; no evalúan la precisión de la descripción ni de la lectura de cotas de forma sistemática.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de factualidad ni de tasa de alucinación.
- Sesgos conocidos: no disponibles; no se documenta ningún análisis de sesgo.
- Disponibilidad geográfica restringida inicialmente a Europa, con apertura mundial prevista para el 24 de enero de 2027; conviene verificar las condiciones vigentes antes de un despliegue en producción.
- Aunque la licencia es Apache 2.0, la model card incluye la marca "ANTARES™" y referencias a EMT Aerospace Technologies; el uso del nombre y la marca puede estar sujeto a restricciones ajenas a la licencia del código y los pesos.
- El modelo está orientado a sectores de doble uso y críticos; el despliegue en esos entornos requiere validación adicional propia, dado que las pruebas publicadas son de aceptación funcional y no de seguridad.
- No se han probado Windows, tarjetas AMD ni Macs; el rendimiento en esas plataformas es una estimación del autor.

## Enlaces

- Hugging Face: https://huggingface.co/EMT-Aerospace-Technologies/ANTARES-3.1-Supernova-GGUF
- Repositorio de Ollama (referencia de la build requerida, 0.40.22 o superior): https://github.com/ollama/ollama
- llama.cpp (commit mínimo `1579b02`): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la información disponible enlaces a papers, blogs, demos ni repositorios adicionales del autor.
