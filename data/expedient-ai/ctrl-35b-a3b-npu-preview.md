# expedient-ai/CTRL-35B-A3B-NPU-Preview

## Resumen

CTRL-35B-A3B es un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por expedient-ai. Se trata de un post-entrenamiento de Qwen4-35B-A3B orientado a responder preguntas sobre historia documentada a partir de registros fechados. El modelo cuenta con 35.000 millones de parametros totales, de los cuales activa aproximadamente 3.000 millones por token, y ofrece una ventana de contexto de hasta 1 millon de tokens. La variante aqui descrita es una cuantizacion GGUF especifica para la NPU Hexagon de Qualcomm, pensada para ejecutarse en dispositivos Snapdragon X.

La ficha corresponde a la version NPU-Preview, una compilacion en formato GGUF optimizada para el backend `ggml-hexagon` de llama.cpp. Emplea un layout mixto de cuantizacion (Q4_0 para la mayor parte de los pesos y Q8_0 para tensores sensibles como atencion y expertos compartidos), ademas de una tabla de n-gramas de 20.000 millones de parametros (denominada "engram") cuantizada en IQ4_NL que se ejecuta en CPU. El archivo principal pesa 36,2 GB y requiere un sistema Snapdragon X con al menos 48 GB de memoria.

Este modelo es relevante porque ejemplifica la tendencia de llevar modelos MoE de gran tamano a hardware de consumo con NPU integrada, manteniendo una fidelidad razonable respecto a los pesos BF16 originales. No obstante, se trata de una preview de la epoca 1 y, segun la propia model card, aun no se ha ejecutado en hardware Snapdragon real, por lo que las cifras de rendimiento y consumo energetico no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, vision-lenguaje, con tabla de n-gramas ("engram") |
| Parametros totales | 56.376.690.560 (incluye la tabla engram de 20B); 35B en el modelo base |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Q4_0 (mayoria de pesos), Q8_0 (tensores sensibles), IQ4_NL (engram), F16 (mmproj para vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo principal `CTRL-35B-A3B-Q4_0.gguf` de 36,2 GB + `mmproj-CTRL-35B-A3B-F16.gguf`) |

## Arquitectura y entrenamiento

CTRL-35B-A3B parte de Qwen4-35B-A3B, un modelo MoE vision-lenguaje con 35.000 millones de parametros totales y unos 3.000 millones activos por token. Sobre esa base, expedient-ai realizo un post-entrenamiento orientado a responder preguntas sobre historia documentada a partir de registros fechados. La model card menciona el uso de datos de Arete y Propaganda_Eval de Nous Research, aunque no se detalla el volumen total de tokens de entrenamiento ni la composicion exacta del dataset. Tampoco se especifica si se emplearon tecnicas de RLHF o DPO.

Una innovacion destacable es la incorporacion de una "engram": una tabla de n-gramas de 20.000 millones de parametros que actua como busqueda de tabla en lugar de multiplicacion de matrices. Esta tabla se cuantiza en IQ4_NL y se ejecuta en CPU con independencia del backend, con filas de 128 valores de ancho que solo encajan en formatos de bloque de 32 valores. La cuantizacion GGUF de esta variante usa Q4_0 para la mayor parte de los pesos y Q8_0 para los tensores que Unsloth mantiene a 6 bits o mas en su layout Q4_K_XL (atencion, expertos compartidos y otros tensores sensibles). Un archivo todo-Q4_0 se descarto por perdida excesiva (divergencia KL de 0,40 frente a BF16 en texto mixto). La fidelidad de esta version mixta frente a los pesos BF16 del modelo es de divergencia KL 0,095 en texto mixto y 0,013 en WikiText, con una coincidencia del token mas probable del 95,0% y 94,9% respectivamente.

## Capacidades

- Generacion de texto y razonamiento sobre dominios historicos documentados.
- Procesamiento de imagenes (pipeline image-text-to-text) mediante el proyector multimodal `mmproj-CTRL-35B-A3B-F16.gguf`.
- Comprension de contexto largo: ventana de hasta 1M tokens en el modelo base, aunque la configuracion de ejemplo limita a 32.768 tokens.
- Conversacion multi-turno (tag `conversational`).
- Ejecucion en NPU Hexagon de Qualcomm mediante el backend `ggml-hexagon` de llama.cpp, con fallback automatico a CPU para operaciones no implementadas.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Consulta historica asistida en dispositivo: el modelo puede responder preguntas sobre hechos historicos documentados y fechados ejecutandose localmente en un portatil Snapdragon X, sin necesidad de conexion a la nube, gracias a su post-entrenamiento especifico y a su ventana de contexto amplia.
- Analisis de documentos historicos con imagenes: al aceptar entrada de imagen y texto, permite procesar facsimiles, fotografias de archivo o mapas junto a preguntas textuales, usando el proyector multimodal F16.
- Asistente de investigacion con contexto largo: con hasta 1M tokens de contexto en el modelo base, puede ingerir corpus documentales extensos (transcripciones, articulos, registros) y responder preguntas que requieran cruzar informacion de multiples fuentes.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en hardware local (Snapdragon X con 48 GB o mas), es adecuado para organizaciones que no pueden enviar datos a servicios externos.
- Prototipado de aplicaciones de vision-lenguaje en NPU: util para desarrolladores que quieran evaluar el rendimiento del backend Hexagon de llama.cpp con un modelo MoE grande antes de comprometerse con hardware especifico.
- Chat conversacional multi-turno en dispositivo: el tag `conversational` y los parametros de muestreo recomendados (temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5) sugieren su uso en asistentes de conversacion locales.
- Evaluacion de tecnicas de cuantizacion mixta: el layout Q4_0/Q8_0 con engram IQ4_NL sirve como referencia para investigadores que estudien el equilibrio entre tamano, fidelidad y compatibilidad con kernels de NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente proporciona metricas de fidelidad de la cuantizacion frente a BF16:

| Metrica | Texto mixto | WikiText |
|---|---|---|
| Divergencia KL frente a BF16 | 0,095 | 0,013 |
| Coincidencia del token mas probable | 95,0% | 94,9% |

Ademas, se indica que un archivo todo-Q4_0 presento una divergencia KL de 0,40 en texto mixto, motivo por el que se descarto. No hay datos de MMLU, HumanEval, GSM8K ni de velocidad o consumo energetico, ya que el build no se ha ejecutado aun en hardware Snapdragon.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo principal pesa 36,2 GB; se requiere un sistema Snapdragon X con 48 GB de memoria o mas, y 64 GB para dejar espacio a contexto largo.
- GPU/NPU recomendadas: NPU Hexagon de Qualcomm en plataformas Snapdragon X; el backend `ggml-hexagon` de llama.cpp usa el dispositivo HTP0.
- Cabe en GPU de consumo: no aplica directamente, ya que el objetivo es NPU integrada; no se dispone de datos para GPUs convencionales.
- Opciones de despliegue: llama.cpp con backend Hexagon (`llama-server`); el engram debe mantenerse en memoria de sistema con `-ot per_layer_token_embd=CPU` y el resto se descarga a la NPU con `-ngl 99`.
- Latencia y throughput: no disponibles; la model card indica que las cifras de velocidad y consumo se anadiran tras ejecutarlo en hardware real.
- Configuracion de ejemplo: `-c 32768`, `--temp 0.7 --top-p 0.8 --top-k 20 --presence-penalty 1.5`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| CTRL-35B-A3B-NPU-Preview | 56,4B (incl. engram 20B) / ~3B | 1M | Apache-2.0 | GGUF para NPU Hexagon |
| Qwen4-35B-A3B (modelo base) | 35B / ~3B | 1M | Apache-2.0 | Pesos originales (BF16, etc.) |
| CTRL-35B-A3B (version de release) | 35B / ~3B | 1M | Apache-2.0 | Multiples formatos (BF16, GGUF, MLX) |
| CTRL-35B-A3B-GGUF-Preview | 35B / ~3B | 1M | Apache-2.0 | GGUF de BF16 a 1-bit |

La comparativa se limita a variantes del mismo modelo y a su base, ya que no se dispone de datos de rendimiento que permitan contrastarlo con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Es una preview de la epoca 1; la version de release se publica por separado como `expedient-ai/CTRL-35B-A3B`.
- El build no se ha ejecutado aun en hardware Snapdragon real, por lo que no hay garantias de velocidad, estabilidad ni consumo energetico.
- Las operaciones no implementadas por el backend Hexagon caen automaticamente a CPU, lo que puede degradar el rendimiento.
- La cuantizacion introduce perdida respecto a BF16: divergencia KL de 0,095 en texto mixto y coincidencia del token mas probable del 95,0%.
- El modelo esta especializado en historia documentada y fechada; su rendimiento en otros dominios puede ser limitado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en dominios historicos donde la precision factual es critica.
- Idiomas soportados no disponibles; no se puede confirmar el soporte multilingue.
- Requiere hardware especifico (Snapdragon X con 48 GB o mas), lo que restringe su despliegue.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- La tabla engram de 20B debe residir en memoria de sistema, lo que incrementa los requisitos de RAM total.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- Modelo base (BF16): https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Version de release: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- GGUF (BF16 a 1-bit): https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- MLX 4-bit mix: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- Coleccion CTRL: https://huggingface.co/expedient-ai
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
