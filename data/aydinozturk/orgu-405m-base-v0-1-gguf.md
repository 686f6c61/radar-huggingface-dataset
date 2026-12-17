# aydinozturk/Orgu-405M-Base-v0.1-GGUF

## Resumen

Örgü-405M Base v0.1 GGUF es la version cuantizada en F16 para llama.cpp de Örgü-405M Base v0.1, un modelo de lenguaje causal de 405 millones de parametros desarrollado por Aydin Öztürk y orientado exclusivamente al turco. Se trata de un checkpoint de preentrenamiento temprano, sin ajuste por instrucciones, distribuido bajo licencia MIT.

El repositorio incluye, ademas de los pesos en formato GGUF (813 MB), el tokenizador propietario Örgü-88K v2 en Python (`orgu.py` y `models/`), un script de conversion desde safetensors y un servidor compatible con la API de OpenAI (`serve_llama.py`). La particularidad tecnica mas relevante es que el tokenizador no es compatible con el tokenizador nativo de llama.cpp: el modelo debe recibir IDs de token generados por `orgu.py`, no texto en bruto, porque de lo contrario la tokenizacion se corrompe (por ejemplo, una frase de prueba se divide en 4 tokens con `orgu.py` frente a 34 con el tokenizador de llama.cpp).

Su relevancia radica en ser un modelo pequeno, de licencia permisiva y ejecutable en hardware muy modesto (el autor reporta unos 146 tokens/s y 915 MiB de VRAM en una GeForce GTX 1060 de 3 GB), lo que lo hace util como banco de pruebas para investigacion en turco o para despliegues en entornos con recursos limitados, siempre asumiendo que no es un modelo conversacional listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm); detalles internos no disponibles |
| Parametros totales | 405.387.520 (aproximadamente 405 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en `llama-server`; la API limita BOS + prompt + max_tokens a 2048 tokens |
| Tipos de cuantizacion | F16 (unica cuantizacion publicada en este repo); el modelo base esta en BF16 |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT (codigo y pesos); `models/lemmas.json` bajo CC BY-SA 4.0; otras condiciones en NOTICE.md |
| Formato de pesos | GGUF (F16, 813 MB); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de lenguaje causal de tipo transformer con 405 millones de parametros, derivado de Örgü-405M Base v0.1. No se han publicado en la informacion proporcionada detalles sobre el numero de capas, dimensiones de atencion, numero de cabezas, funcion de activacion ni si emplea tecnicas como atencion lineal o decodificacion especulativa. Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; de hecho, la model card confirma explicitamente que el modelo no ha recibido instruction tuning.

La innovacion tecnica destacable es el tokenizador Örgü-88K v2, con un vocabulario de aproximadamente 88.000 piezas (87.835 fragmentos UTF-8 validos segun la verificacion del autor), distribuido como codigo Python en lugar de integrarse en el GGUF. El archivo GGUF solo contiene el diccionario necesario para convertir IDs de token a texto, no para tokenizar. El autor verifico la conversion comparando la salida GGUF con un calculo independiente en NumPy float32 sobre los pesos BF16 originales: en 5 prompts y 240 tokens de generacion greedy, 239 elecciones coincidieron y la restante tenia una diferencia de 0,0012 nat; la diferencia media de log-probabilidad fue de 0,0003 y la maxima de 0,0010. Los tests se realizaron con llama.cpp build 13219 y backend Vulkan.

## Capacidades

- Generacion de texto en turco en modo completado (continuacion de prompt), no en modo conversacional.
- Razonamiento y conocimiento general limitados por el tamano (405 M) y por tratarse de un checkpoint base sin instruction tuning.
- Generacion de codigo y matematicas: no disponible como capacidad verificada; no hay evidencia en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible; no se menciona en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no esta ajustado para seguir instrucciones.
- Capacidades multilingues: solo turco (etiqueta de idioma `tr`).
- Capacidades especiales: no se documentan modo thinking, vision ni audio.
- API compatible con OpenAI (`/v1/completions` y `/v1/chat/completions`, con soporte de `stream=true`) mediante `serve_llama.py`, que actua como puente entre el tokenizador Python y `llama-server`.

## Casos de uso

- Investigacion y experimentacion con modelos pequenos en turco: el modelo sirve como punto de partida para estudiar tokenizacion, escalado y comportamiento de checkpoints base de 405 M en un idioma con menos recursos, gracias a su licencia MIT y a su bajo coste de ejecucion.
- Fine-tuning posterior en tareas concretas: al ser un checkpoint base sin instruction tuning, es adecuado como inicializacion para ajuste supervisado en clasificacion de texto, generacion de titulares o resumen en turco, partiendo de los pesos safetensors del modelo base.
- Despliegue en entornos con GPU muy limitada: con 915 MiB de VRAM y unos 146 tokens/s en una GTX 1060 de 3 GB, puede ejecutarse en portatiles, mini-PC con GPU integrada o instancias pequenas para tareas de generacion por lotes no interactivas.
- Banco de pruebas de pipelines llama.cpp: el repositorio incluye scripts de conversion (`convert_gguf.py`), verificacion (`sha256.txt`) y servidor (`serve_llama.py`), lo que lo convierte en un caso practico para validar integraciones de tokenizadores externos con llama.cpp.
- Generacion de texto offline en aplicaciones locales: mediante `llama-server` en `127.0.0.1` y la API en el puerto 8765, puede integrarse en herramientas de escritorio que necesiten completar texto en turco sin conexion a Internet.
- Evaluacion comparativa de tokenizadores: el contraste documentado entre `orgu.py` (4 tokens) y el tokenizador de llama.cpp (34 tokens) para una misma frase permite usar el modelo como referencia para medir el impacto de la tokenizacion en la calidad de la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados por el autor son de inferencia: aproximadamente 146 tokens/s y 915 MiB de VRAM en una GeForce GTX 1060 de 3 GB con backend Vulkan y llama.cpp build 13219, y la verificacion numerica frente a la implementacion de referencia en NumPy (239 de 240 elecciones greedy identicas, diferencia media de log-probabilidad de 0,0003).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 915 MiB con el archivo F16 de 813 MB, segun la medicion del autor en una GTX 1060 de 3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor lo probo con una GeForce GTX 1060 3 GB usando Vulkan. No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas de gama baja como la GTX 1060 3 GB; tambien es viable en CPU por el tamano reducido del modelo.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli` solo con IDs de token), y `serve_llama.py` para exponer una API compatible con OpenAI. No se recomienda abrir el GGUF directamente con Ollama, LM Studio ni `llama-cli` usando texto, porque el tokenizador nativo de llama.cpp no es compatible con Örgü-88K v2 y la salida se corrompe.
- Latencia y throughput estimados: aproximadamente 146 tokens/s en GTX 1060 3 GB con Vulkan; no hay datos para otras configuraciones.
- Nota de configuracion: `llama-server -m orgu-405m-f16.gguf -ngl 99 -c 4096 -np 2 --host 127.0.0.1 --port 8766`, con la API en el puerto 8765 y limite de BOS + prompt + max_tokens de 2048 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada. Como referencia estructural, se puede senalar lo siguiente:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Örgü-405M Base v0.1 GGUF | 405 M | 4096 (API limita a 2048) | Turco | MIT | GGUF F16 | Checkpoint base sin instruction tuning; tokenizador externo obligatorio |
| Örgü-405M Base v0.1 | 405 M | No disponible | Turco | MIT | Safetensors (BF16) | Modelo original del que deriva esta cuantizacion |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible | No se han identificado modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento temprano sin instruction tuning: las respuestas de chat pueden desviarse del tema o entrar en repeticiones.
- Riesgo de alucinacion: el autor advierte explicitamente de que el modelo puede inventar informacion.
- Tokenizador incompatible con llama.cpp: abrir el GGUF con Ollama, LM Studio o `llama-cli` usando texto produce tokenizacion incorrecta y salida corrupta; es obligatorio tokenizar con `orgu.py` y pasar IDs de token a `llama-server`.
- Limite de contexto en la API: BOS + prompt + max_tokens no puede superar 2048 tokens, aunque `llama-server` se arranque con `-c 4096`.
- Cobertura linguistica: solo turco; no hay soporte documentado para otros idiomas.
- Licencia: los pesos y el codigo estan bajo MIT, pero `models/lemmas.json` esta bajo CC BY-SA 4.0 y hay condiciones adicionales de terceros en NOTICE.md que deben revisarse antes de uso comercial.
- Seguridad de la API: si `ORGU_HOST` se cambia del valor por defecto `127.0.0.1`, `ORGU_API_KEY` (minimo 32 caracteres) pasa a ser obligatorio.
- Sin datos de benchmarks publicados: no es posible evaluar su calidad frente a alternativas sin realizar evaluaciones propias.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/aydinozturk/Orgu-405M-Base-v0.1-GGUF
- Modelo base: https://huggingface.co/aydinozturk/Orgu-405M-Base-v0.1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia MIT del repositorio: https://huggingface.co/aydinozturk/Orgu-405M-Base-v0.1-GGUF/blob/main/LICENSE
- Licencia CC BY-SA 4.0 de `models/lemmas.json`: https://huggingface.co/aydinozturk/Orgu-405M-Base-v0.1-GGUF/blob/main/licenses/CC-BY-SA-4.0.txt
- Aviso de terceros: https://huggingface.co/aydinozturk/Orgu-405M-Base-v0.1-GGUF/blob/main/NOTICE.md
