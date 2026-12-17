# ggufvault/VoxCPM2-GGUF

## Resumen

VoxCPM2-GGUF es la version cuantizada en formato GGUF del modelo openbmb/VoxCPM2, una arquitectura orientada a síntesis de voz (text-to-speech) con capacidades de clonación y diseño de voz, publicada por el usuario ggufvault. El modelo base tiene 2,29B de parámetros y está pensado para generación de audio multilingüe, con soporte para ocho idiomas (chino, inglés, árabe, birmano, danés, neerlandés, finés y francés). La cuantización estática en K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo TTS multilingüe con clonación de voz en local, reduciendo el peso de 4,9 GB del repositorio completo a archivos de entre 0,95 GB (Q4_K_M) y 1,57 GB (Q8_0). El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales. No obstante, conviene señalar que la model card está orientada a cuantización genérica de un modelo de texto (ChatML, benchmarks de chat/código) y no detalla el pipeline de audio ni los parámetros específicos del motor TTS, por lo que parte de las especificaciones técnicas no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base se etiqueta como diffusion para audio; la model card de la cuantización no describe la arquitectura interna) |
| Parametros totales | 2,29B (según model card); 1.471.744.128 según metadatos del Hub |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los ejemplos de uso emplean `-c 8192`, pero no se confirma como contexto nativo del modelo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quants); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | zh, en, ar, my, da, nl, fi, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también disponible el modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

La model card de la cuantización no describe la arquitectura interna del modelo base. Las etiquetas del repositorio indican que VoxCPM2 emplea un enfoque de difusión para generación de audio (tag `diffusion`, `audio`, `text-to-speech`), pero no se proporcionan detalles sobre el número de capas, tipo de atención, mecanismo de condicionamiento de voz ni proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). El pipeline declarado en el Hub es `text-generation` y la librería `transformers`, lo que sugiere que la cuantización se ha generado con las herramientas estándar de llama.cpp sobre los pesos del modelo base.

El proceso de cuantización sí está documentado: se empleó el corpus de calibración `bartowski_v6` (mezcla de chat multi-turno, tool calling, chain-of-thought matemático y código), con 40 chunks de 512 tokens (~20.480 tokens de calibración). Se aplicó conversión estática K-Quant mediante llama.cpp. La plantilla de chat embebida es ChatML, con tokens de parada `<|im_end|>` y `<|im_start|>`, y soporte para `--jinja`.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en ocho idiomas: chino, inglés, árabe, birmano, danés, neerlandés, finés y francés.
- Clonación de voz (tag `voice-cloning`): el modelo puede replicar características de una voz de referencia.
- Diseño de voz (tag `voice-design`): generación de voces sintéticas con atributos configurables.
- Generación de audio mediante difusión (tag `diffusion`).
- Conversacional: el repositorio incluye plantilla ChatML y tag `conversational`, aunque no se detalla el comportamiento conversacional en audio.
- Compatibilidad con tool calling y function calling a nivel de plantilla (ChatML con `--jinja`), si bien no se confirma que el modelo base tenga entrenamiento específico para ello.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- No se documentan capacidades de visión, razonamiento multi-paso ni modo de pensamiento (thinking mode).

## Casos de uso

- Audiolibros y narración multilingüe: el modelo puede generar voz en ocho idiomas a partir de texto, lo que permite producir versiones localizadas de un mismo contenido sin depender de servicios en la nube y con control sobre la voz mediante clonación o diseño.
- Asistentes de voz embebidos en aplicaciones de escritorio: al ejecutarse en GGUF con llama.cpp u Ollama, puede integrarse en aplicaciones locales que necesiten TTS sin conexión, con huella de memoria de ~1,5 GB en Q4_K_M.
- Clonación de voz para accesibilidad: usuarios con dificultades del habla pueden generar una voz personalizada a partir de muestras de referencia y utilizarla en comunicaciones sintéticas.
- Doblaje y localización de contenido: combinando los idiomas soportados (zh, en, ar, my, da, nl, fi, fr) se pueden generar pistas de audio para vídeos o podcasts en distintos mercados.
- Prototipado de interfaces conversacionales: la plantilla ChatML y el soporte de `--jinja` permiten integrar el modelo en pipelines de agentes conversacionales que requieran salida de voz, aunque conviene validar el comportamiento real del modelo base en ese escenario.
- Generación de voces para videojuegos y experiencias interactivas: el diseño de voz permite crear personajes con timbres diferenciados sin grabar actores, ejecutando el modelo en una GPU de consumo.
- Investigación en síntesis de voz: el formato GGUF facilita experimentar con cuantizaciones (Q4_K_M a Q8_0) y medir el impacto en calidad de audio y latencia en entornos académicos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantización no incluye métricas de calidad de audio (MOS, WER, similitud de voz) ni comparativas con el modelo base en BF16.

## Requisitos de hardware

- VRAM/RAM mínima estimada según la model card: ~1,5 GB para Q4_K_M, ~1,7 GB para Q5_K_M, ~1,9 GB para Q6_K y ~2,2 GB para Q8_0.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño, cualquier GPU con ≥4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100) puede ejecutar el modelo con offload completo (`-ngl 99`).
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM, incluso en Q8_0.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/VoxCPM2-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput: no disponibles. La model card no proporciona tiempos de generación ni métricas de rendimiento en tiempo real, que además dependen del pipeline de audio del modelo base.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. El repositorio no incluye benchmarks frente a otros modelos TTS (por ejemplo, XTTS, Bark, Coqui o modelos de la familia VoxCPM anteriores), ni se han encontrado en la model card métricas que permitan una comparación rigurosa. Los únicos puntos de referencia objetivos son el tamaño (2,29B parámetros), el número de idiomas (8) y la licencia Apache 2.0, que sí son comparables en abstracto con otros modelos TTS open source, pero sin datos de calidad no es posible establecer una comparativa fundamentada.

## Limitaciones y advertencias

- La model card está redactada como si se tratara de un modelo de texto genérico (ChatML, benchmarks de chat/código, tool calling), lo que sugiere que el proceso de cuantización no se ha adaptado específicamente al pipeline de audio. Esto puede afectar a la fidelidad de la síntesis de voz y debe validarse antes de usar en producción.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación en el contenido de texto generado: no se han publicado evaluaciones al respecto.
- La longitud de contexto nativa no está confirmada; los ejemplos usan 8192 tokens, pero no se garantiza que el modelo base soporte ese contexto en su tarea de audio.
- El soporte de clonación y diseño de voz se anuncia mediante etiquetas, pero no se detalla el formato de las muestras de referencia ni los parámetros de control, lo que limita su uso reproducible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base openbmb/VoxCPM2, ya que la cuantización hereda la licencia del original.
- La cuantización Q4_K_M (la más descargada) introduce pérdida de precisión; para aplicaciones sensibles a la calidad de audio se recomienda Q8_0 o el modelo base en BF16.
- El repositorio tiene 0 likes y 1165 descargas en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VoxCPM2-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Repositorio de cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
