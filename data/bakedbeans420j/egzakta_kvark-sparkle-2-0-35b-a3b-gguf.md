# bakedbeans420j/Egzakta_Kvark-Sparkle-2.0-35B-A3B-GGUF

## Resumen

Kvark-Sparkle-2.0-35B-A3B es un modelo de razonamiento multimodal (texto e imagen) afinado por Egzakta AI Lab a partir de Qwen4-35B-A3B. Su propuesta central es el "razonamiento eficiente": trazas de pensamiento mas cortas que las de modelos comparables, con el modo de pensamiento activado por defecto y cuatro niveles de esfuerzo configurables. La nomenclatura 35B-A3B indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token, aunque el checkpoint fuente declara 57 mil millones de parametros en safetensors (56.376.690.560).

El repositorio analizado es una cuantizacion GGUF realizada por bartowski con llama.cpp (release b13119), que incluye calibracion imatrix y soporte de decodificacion especulativa mediante MTP (multi-token prediction). Esto lo hace desplegable en hardware de consumo mediante llama.cpp u Ollama, algo poco habitual en modelos de esta categoria.

Es relevante ahora por tres motivos: combina razonamiento con vision en un unico modelo, ofrece un rango amplio de cuantizaciones (desde IQ4_XS de 32,23 GB hasta BF16 de 112,81 GB) y declara resultados competitivos en GPQA Diamond, MMLU-Pro, IFEval, AIME y LiveCodeBench. La licencia Apache 2.0 facilita su adopcion comercial, si bien el autor ha publicado ya una version 2.1 que sustituye a esta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP; derivado de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (~57B en checkpoint fuente; nomenclatura comercial 35B) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q4_K_L, Q4_K_M, Q4_1, IQ4_NL, IQ4_XS, Q4_0 (calibradas con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) y activacion dispersa: el modelo declara ~35B parametros totales con ~3B activos por token, lo que reduce el coste computacional por paso frente a un denso equivalente. Incorpora MTP (multi-token prediction), que habilita decodificacion especulativa y por tanto acelera la generacion en llama.cpp. El pipeline declarado es image-text-to-text, con soporte de entrada de imagen mediante un fichero mmproj separado en el ecosistema llama.cpp.

El modelo base es Egzakta/Kvark-Sparkle-2.0-35B-A3B, afinado desde Qwen4-35B-A3B. La model card indica que fue entrenado para alcanzar sus respuestas con trazas de razonamiento mas cortas, con el modo de pensamiento activado por defecto y cuatro niveles de esfuerzo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La cuantizacion fue realizada por bartowski con llama.cpp b13119 y calibracion imatrix.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) activado por defecto.
- Cuatro niveles de esfuerzo de razonamiento configurables, orientados a reducir la longitud de las trazas.
- Razonamiento matematico y resolucion de problemas tipo competicion (AIME).
- Generacion de codigo, con resultados declarados en LiveCodeBench v6.
- Vision: entrada de imagenes en modo image-text-to-text mediante fichero mmproj.
- Seguimiento de instrucciones estrictas (evaluado con IFEval).
- Decodificacion especulativa via MTP para acelerar la inferencia.
- Conversacional multi-turno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede resolver preguntas de nivel posgrado en fisica, quimica y biologia (81,25 % en la submuestra de GPQA Diamond), util para herramientas de apoyo a investigadores que necesitan justificar respuestas paso a paso.
- Tutoria matematica avanzada: con un 84 % en AIME 2025+2026, sirve para generar soluciones detalladas de problemas de competicion y explicar el razonamiento intermedio.
- Generacion de codigo en pipelines de desarrollo: su rendimiento en LiveCodeBench v6 (50 % pass@1) permite integrarlo en asistentes de programacion y revision de codigo, con la cautela de validar siempre el codigo generado.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, puede extraer informacion de capturas, diagramas o formularios y combinarla con razonamiento textual.
- Agentes de investigacion con presupuesto de computo ajustado: los cuatro niveles de esfuerzo permiten elegir entre razonamiento corto (baja latencia) y profundo (mayor precision) segun la tarea.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (36,13 GB) e IQ4_XS (32,23 GB) permiten ejecutar el modelo en equipos con GPU de 24-48 GB o en configuraciones CPU+GPU mediante llama.cpp.
- Evaluacion comparativa de modelos de razonamiento eficiente: util como referencia en estudios sobre longitud de traza frente a precision.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con pensamiento activado, FP8 y MTP=3, sobre submuestras retenidas de pocos items:

| Benchmark | Metrica | Resultado | Tamano de muestra |
|---|---|---|---|
| GPQA Diamond | Accuracy | 81,25 % | 32 items |
| MMLU-Pro | Accuracy | 81,25 % | 32 items |
| IFEval | Prompt-level strict accuracy | 87,5 % | 32 items |
| AIME 2025 + 2026 | Accuracy | 84 % | 25 items |
| LiveCodeBench v6 | pass@1 | 50 % | 32 items |

Advertencia: las muestras son muy pequenas (25-32 items), por lo que el margen de error es amplio y los resultados no son directamente comparables con evaluaciones completas de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin contar KV cache):
  - BF16: 112,81 GB.
  - Q8_0: 60,00 GB.
  - Q6_K: 53,34 GB.
  - Q5_K_M: 41,46 GB.
  - Q4_K_M: 36,13 GB.
  - IQ4_XS: 32,23 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16/Q8_0; RTX 4090 (24 GB) no permite cargar el modelo completo en una sola GPU, pero si con offloading parcial a RAM o en configuracion multi-GPU.
- Cabe en GPU de consumo: parcialmente; IQ4_XS (32,23 GB) requiere al menos 32 GB de VRAM o reparto entre GPU y RAM del sistema.
- Opciones de despliegue: llama.cpp (release b13119 o superior), Ollama, y cualquier runtime compatible con GGUF; el soporte de MTP acelera la generacion en llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa via MTP deberia mejorar el throughput respecto a generacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, el propio modelo base Qwen4-35B-A3B comparte arquitectura MoE y tamano, y la version 2.1 (Egzakta/Kvark-Sparkle-2.1-35B-A3B) es la sucesora declarada de este modelo. No se han facilitado cifras de terceros que permitan comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Los benchmarks declarados usan submuestras de 25-32 items y estan marcados como no verificados; la varianza estadistica es alta.
- Solo soporta ingles segun la model card; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar casos de uso con documentos largos.
- Riesgo de alucinacion inherente a los modelos de razonamiento; las trazas cortas pueden omitir pasos de verificacion.
- El modelo base es un fine-tune de Qwen4-35B-A3B: hereda los sesgos del modelo original, no documentados aqui.
- Existe una version posterior (2.1) que el autor marca como `new_version`; la 2.0 puede quedar sin mantenimiento.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen4 antes de uso comercial.
- El repo GGUF ocupa 880,3 GB en total; la descarga completa no es practica, hay que seleccionar una unica cuantizacion.
- La model card no documenta el formato de prompt; hay que consultar la pagina del modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bakedbeans420j/Egzakta_Kvark-Sparkle-2.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Version sucesora: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Cuantizaciones originales de bartowski: https://huggingface.co/bartowski/Egzakta_Kvark-Sparkle-2.0-35B-A3B-GGUF
- llama.cpp release b13119: https://github.com/ggml-org/llama.cpp/releases/tag/b13119
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
