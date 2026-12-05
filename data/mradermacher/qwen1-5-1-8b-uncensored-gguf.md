# mradermacher/Qwen1.5-1.8B-Uncensored-GGUF

## Resumen

Qwen1.5-1.8B-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo KhanhLinh1160/Qwen1.5-1.8B-Uncensored, un fine-tune del Qwen1.5-1.8B de Alibaba. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, que ofrece aqui tanto cuantizaciones estaticas (Q2_K a Q8_0 y f16) como, en un repositorio paralelo, cuantizaciones con imatrix (i1). El modelo base es un transformer decoder-only denso de 1.836.828.672 parametros (aproximadamente 1,8 mil millones).

El proposito del fine-tune es eliminar o reducir los mecanismos de rechazo y alineacion del Qwen1.5 original, de ahi la etiqueta "Uncensored". Esto lo orienta a generacion de texto conversacional sin filtros tematicos fuertes, aunque a costa de las garantias de seguridad del modelo original. La cuantizacion en GGUF permite ejecutarlo en CPU y en GPU de gama baja, con tamanos que van desde 0,9 GB en Q2_K hasta 3,8 GB en f16.

Es relevante ahora por su perfil de consumo: un modelo de 1,8B en Q4_K_M ocupa unos 1,3 GB y puede correr en practicamente cualquier equipo con llama.cpp u Ollama. No obstante, conviene tener presente que se trata de un fine-tune comunitario sin model card tecnica detallada, sin benchmarks publicados y sin licencia declarada en el repositorio, lo que limita su uso en produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (derivado de Qwen1.5-1.8B) |
| Parametros totales | 1.836.828.672 (1,8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Qwen1.5-1.8B original soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; versiones i1 (imatrix) en repositorio aparte |
| Idiomas soportados | en (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen1.5-1.8B: un transformer decoder-only denso con atencion multi-cabeza, normalizacion RMSNorm y activacion SwiGLU, con sesgos de atencion (QKV bias) que Qwen introdujo en la familia 1.5. El modelo base Qwen1.5-1.8B fue preentrenado por Alibaba con un corpus multilingue de varios billones de tokens y posteriormente ajustado con SFT y preferencias; el fine-tune Uncensored parte de ese checkpoint y aplica un ajuste adicional orientado a reducir negativas y respuestas de rechazo.

No se dispone de informacion sobre el dataset de entrenamiento del fine-tune, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO especificas. La model card del repositorio GGUF no documenta el proceso de entrenamiento: solo indica que se trata de cuantizaciones estaticas del modelo KhanhLinh1160/Qwen1.5-1.8B-Uncensored, generadas con una version 2 del pipeline de cuantizacion de mradermacher y conversion desde formato Hugging Face. Las cuantizaciones IQ (IQ4_XS) usan imatrix en el repositorio i1, no en este.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con el estilo instructivo heredado de Qwen1.5.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 1,8B parametros.
- Generacion de codigo sencillo y explicaciones tecnicas basicas.
- Operaciones aritmeticas simples y resolucion de problemas matematicos de baja complejidad.
- Generacion creativa sin los filtros de rechazo del modelo original (cuentos, guiones, contenido para adultos, temas sensibles).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta modo thinking ni capacidades de vision o audio.
- Capacidad multilingue limitada: la model card declara unicamente ingles, aunque el Qwen1.5 base tiene cobertura multilingue parcial que puede persistir de forma residual.

## Casos de uso

- Generacion creativa sin restricciones tematicas: el fine-tune elimina en gran medida los rechazos del Qwen1.5 original, lo que lo hace util para escritura de ficcion con violencia, temas adultos o narrativa oscura donde el modelo base se negaria.
- Prototipado local en equipos sin GPU: con Q4_K_M (1,3 GB) corre en CPU con llama.cpp a velocidades aceptables para pruebas de concepto y demos.
- Asistente personal offline en dispositivos de gama baja: cabe en moviles, Raspberry Pi 5 o mini-PC con 4-8 GB de RAM, permitiendo un chatbot privado sin conexion.
- Generacion de dialogos para videojuegos o simulaciones: su bajo coste de inferencia permite generar lineas de dialogo en lote para NPCs o escenarios narrativos.
- Filtrado y clasificacion de texto en pipelines: tareas de etiquetado, resumen corto o extraccion de entidades donde no se requiere maxima precision y prima el coste por token.
- Experimentacion en investigacion sobre alineacion y seguridad: sirve como contraste controlado frente al Qwen1.5-1.8B original para estudiar el efecto del fine-tuning sin censura en las respuestas.
- Educacion y ensenanza de tecnicas de cuantizacion: el repositorio ofrece una escalera completa de cuantizaciones (Q2 a f16) util para comparar calidad frente a tamano en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q2_K ~0,9 GB, Q4_K_M ~1,3 GB, Q5_K_M ~1,5 GB, Q6_K ~1,7 GB, Q8_0 ~2,1 GB, f16 ~3,8 GB (mas overhead de contexto, tipicamente 0,5-2 GB adicionales segun longitud).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RX 6600) para cuantizaciones Q4-Q8; A100/H100 no aportan ventaja practica a este tamano y quedan sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui; vLLM y TGI son compatibles con el modelo base en safetensors pero no con los ficheros GGUF de este repositorio.
- Latencia y throughput estimados: no disponibles de forma oficial; en una RTX 4090 con Q4_K_M cabe esperar cientos de tokens por segundo, y en CPU moderna decenas de tokens por segundo, pero son estimaciones orientativas no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen1.5-1.8B-Uncensored (este, GGUF) | 1,8B | no disponible | no disponible | GGUF | Fine-tune sin censura, solo ingles declarado |
| Qwen1.5-1.8B (original) | 1,8B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alineado, multilingue, con benchmarks publicados |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Mas pequeno, contexto corto, buen soporte comunitario |
| Phi-2 | 2,7B | 2.048 tokens | MIT | safetensors | Mayor calidad de razonamiento, sin version GGUF oficial |

## Limitaciones y advertencias

- Ausencia de licencia declarada en el repositorio: no se puede asumir uso comercial permitido; hay que verificar la licencia del modelo base Qwen1.5 (Apache 2.0) y del fine-tune de KhanhLinh1160 antes de cualquier despliegue productivo.
- El fine-tune "Uncensored" elimina filtros de seguridad: puede generar contenido ofensivo, ilegal o danino sin aviso, lo que exige moderacion externa en cualquier aplicacion publica.
- Riesgo elevado de alucinacion: con 1,8B parametros, la fidelidad factual es baja y las respuestas pueden ser plausibles pero incorrectas.
- Capacidad multilingue limitada: la model card declara solo ingles; el rendimiento en castellano sera notablemente inferior al de modelos mayores o especificamente multilingues.
- Contexto no documentado: no se confirma la ventana de 32.768 tokens del Qwen1.5 original en este fine-tune; conviene validarla empiricamente.
- Fine-tune comunitario sin evaluacion publicada: no hay benchmarks que permitan comparar su calidad frente al modelo base ni frente a otras alternativas.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para uso real se recomienda Q4_K_M o superior.
- Sin soporte documentado de tool calling ni function calling, lo que descarta su uso en pipelines de agentes que dependan de esas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen1.5-1.8B-Uncensored-GGUF
- Modelo base del fine-tune: https://huggingface.co/KhanhLinh1160/Qwen1.5-1.8B-Uncensored
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Qwen1.5-1.8B-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen1.5-1.8B-Uncensored-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Modelo Qwen1.5-1.8B original (Alibaba): https://huggingface.co/Qwen/Qwen1.5-1.8B
