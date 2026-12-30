# ggufvault/GLM-OCR-GGUF

## Resumen

GLM-OCR-GGUF es la version cuantizada en formato GGUF del modelo multimodal zai-org/GLM-OCR, publicada por el usuario ggufvault el 29 de diciembre de 2026. Se trata de un modelo especializado en reconocimiento optico de caracteres y conversion de imagen a texto (pipeline image-text-to-text), pensado para extraer contenido de imagenes y documentos y generar texto estructurado.

El modelo base cuenta con 1.331 millones de parametros totales (metadatos del Hub: 891.138.048 pesos completos) y arquitectura GlmOcrForConditionalGeneration, con soporte multimodal basado en proyector mmproj para llama.cpp. Esta disponible en cuatro cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que permite ejecutarlo localmente en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia radica en que ofrece una alternativa ligera (repo de 3,5 GB) para tareas de OCR y parsing de documentos en local, con licencia MIT, soporte conversacional y plantilla de chat GLM ChatML compatible con tool calling. Al ser de reciente publicacion no registra descargas ni likes todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GlmOcrForConditionalGeneration (glm_ocr), multimodal con vision y mmproj |
| Parametros totales | 1,33B (metadatos Hub: 891.138.048) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | zh, en, fr, es, ru, de, ja, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (con proyector mmproj) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GlmOcrForConditionalGeneration (identificador glm_ocr), un modelo multimodal con componentes de vision (procesador de imagen) y lenguaje, empaquetado para llama.cpp con el proyector mmproj que permite la entrada de imagenes. La plantilla de chat es GLM ChatML, copiada del modelo base zai-org/GLM-OCR (4.605 caracteres), con tokens especiales de imagen y video (<|begin_of_image|>, <|image|>, <|end_of_image|>, <|begin_of_video|>, <|video|>, <|end_of_video|>) y token EOS <|endoftext|>.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni procesos de RLHF/DPO en la informacion proporcionada. La cuantizacion se realizo con un corpus de calibracion hibrido GGUFVault v6 (bartowski_v6), que combina chat multiturno, tool calling, razonamiento matematico (gsm8k) y codigo (python_code_instructions_18k_alpaca).

## Capacidades

- Reconocimiento de texto en imagenes (OCR) y conversion imagen-texto.
- Comprension multimodal con soporte de entrada de imagen y video segun la plantilla de chat.
- Generacion de texto conversacional multiturno.
- Soporte de tool calling / function calling mediante formato XML <tool_call> definido en la plantilla.
- Modo de razonamiento configurable mediante la variable enable_thinking y directivas de tipo /nothink.
- Capacidad multilingue en 8 idiomas: chino, ingles, frances, espanol, ruso, aleman, japones y coreano.
- Compatible con endpoints y con la libreria transformers (tags del repositorio).

## Casos de uso

- Digitalizacion de documentos en local: clasifica y extrae texto de facturas, recibos y formularios sin depender de servicios en la nube, gracias a su tamano reducido (1,33B) y cuantizacion Q4_K_M.
- Atencion al cliente con imagenes: extrae datos de capturas o fotos enviadas por el usuario y mantiene conversaciones multiturno con tool calling.
- Automatizacion de entrada de datos: integra OCR en pipelines ETL para popular bases de datos desde documentos escaneados.
- Soporte a accesibilidad: convierte imagenes de texto (por ejemplo, carteles o capturas) en texto legible en multiples idiomas.
- Procesamiento de documentos scientificos o tecnicos: extrae tablas y parrafos en ingles o chino, dos de los idiomas nativos del modelo.
- Despliegue embebido o edge: su bajo consumo permite ejecutarlo en miniordenadores o estaciones de trabajo con GPU consumer usando Ollama o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card incluye graficas de referencia de parsing de documentos, escenarios reales y velocidad del modelo base zai-org/GLM-OCR (archivos docparse.png, realworld.png y speed.png), pero sin cifras textuales comparables.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M el repositorio pesa 3,5 GB; se puede inferir con aproximadamente 3-4 GB de VRAM contando el proyector mmproj. En Q8_0 se aproxima a 4-5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente gracias al tamano de 1,33B.
- Cabe en GPU consumer y tambien en CPU con llama.cpp en cuantizaciones bajas (Q4_K_M), usando RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles con llama.cpp; tambien transformers con el proyector mmproj.
- Latencia y throughput: no disponibles en la informacion proporcionada (la grafica speed.png del modelo base podria contener datos, pero no estan textualizados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/GLM-OCR-GGUF | 1,33B | no disponible | Si (imagen/video) | MIT | GGUF + iQuant |
| zai-org/GLM-OCR | 1,33B | no disponible | Si | MIT | Peso base |
| Otros modelos OCR GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparativas con alternativas concretas en la informacion proporcionada; la referencia mas directa es el modelo base zai-org/GLM-OCR, del que esta cuantizacion hereda arquitectura y licencia.

## Limitaciones y advertencias

- Riesgo de alucinacion en texto OCR sobre imagenes de baja calidad o degradadas.
- No se indica la longitud de contexto, por lo que no se garantiza el procesamiento de documentos extensos en una sola pasada.
- El soporte idiomatico se limita a los 8 idiomas enumerados; el rendimiento en otros idiomas no esta documentado.
- Aunque la licencia es MIT, conviene verificar que el modelo base no imponga restricciones adicionales en tareas comerciales concretas.
- Las cuantizaciones K-quant introducen perdida de precision respecto al modelo original; para tareas criticas de OCR conviene preferir Q8_0.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria ni evidencia de uso en produccion.
- La cuantizacion fue calibrada con un corpus generico de chat/codigo/mates, no exclusivamente de imagenes, por lo que su impacto especifico en el rendimiento OCR no esta cuantificado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/GLM-OCR-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Variantes iQuant: https://huggingface.co/ggufvault/GLM-OCR-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Graficas del base (docparse): https://raw.githubusercontent.com/zai-org/GLM-OCR/refs/heads/main/resources/docparse.png
- Graficas del base (realworld): https://raw.githubusercontent.com/zai-org/GLM-OCR/refs/heads/main/resources/realworld.png
- Graficas del base (speed): https://raw.githubusercontent.com/zai-org/GLM-OCR/refs/heads/main/resources/speed.png
