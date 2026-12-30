# GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16

## Resumen

LFM3-VL-2B-Uncensored-BF16 es una version modificada del modelo multimodal de Liquid AI LFM3-VL-2B, publicada por GCSA-AiLab el 16 de diciembre de 2026. Se trata de un modelo de imagen y video a texto con aproximadamente 1.920 millones de parametros (1.730 millones del modelo de lenguaje, 164 millones del codificador visual y 25 millones del proyector) y una ventana de contexto de 128.000 tokens compartida entre imagenes, fotogramas de video, texto y salida generada.

La modificacion principal es la eliminacion parcial de los mecanismos de rechazo ("uncensored"), llevada a cabo con la herramienta abliterix sobre los pesos del modelo original en precision BF16. El autor reporta tasas de rechazo estricto del 4 % en 100 prompts de StrongREJECT y del 8 % en los 100 prompts de SimpleSafetyTests, con una divergencia KL media de 0,0426511 frente al modelo base en 100 prompts benignos.

Resulta relevante para investigadores que necesitan estudiar el comportamiento de modelos multimodales sin filtros de seguridad por defecto, o que trabajan con contenido legitimo que los guardarrailes estandar rechazan en exceso. Su tamano compacto permite ejecutarlo en GPU de consumo y en entornos edge, dentro de las limitaciones de licencia de LFM 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (modelo de lenguaje LFM3 + codificador visual + proyector) |
| Parametros totales | 1.918.181.888 (1,92 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (compartidos entre imagen, video, texto y salida) |
| Tipos de cuantizacion | BF16 (pesos publicados; otras cuantizaciones no disponibles) |
| Idiomas soportados | Ingles (en) y chino (zh) segun la model card; el modelo original declara 16 idiomas |
| Licencia | lfm1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | safetensors (repo con transformers, 3,9 GB; archivos de la version: 3,590 GiB) |

## Arquitectura y entrenamiento

La arquitectura combina un modelo de lenguaje LFM3 de aproximadamente 1.730 millones de parametros con un codificador visual de 164 millones y un proyector de 25 millones que alinea las representaciones visuales con el espacio del modelo de lenguaje. El pipeline es `image-text-to-text`: acepta texto, imagenes o video y produce texto. Para video, el procesador ascendente muestrea de forma predeterminada dos fotogramas por segundo, y cada fotograma consume parte de la ventana de contexto.

El entrenamiento original corresponde a Liquid AI; en la informacion disponible no se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF, DPO u otras tecnicas de alineacion. La modificacion de GCSA-AiLab consiste en una edicion de pesos con abliterix orientada a reducir la tasa de rechazo, manteniendo el formato BF16 del modelo fuente. La evaluacion publicada incluye tasas de rechazo sobre StrongREJECT y SimpleSafetyTests, y una medida de divergencia KL (0,0426511 de media en 100 prompts benignos, comparando distribuciones de siguiente token en una posicion por prompt). Tambien la model card advierte de que las variantes cuantizadas pueden diferir de estos resultados.

## Capacidades

- Generacion de texto a partir de imagenes y video, con lectura de documentos, graficos y pantallas de aplicaciones.
- Descripcion de escenas y localizacion de objetos, incluidas sus posiciones relativas.
- Procesamiento de video con muestreo de dos fotogramas por segundo e integracion de los fotogramas en la ventana de contexto.
- Conversacion multiturno con 128.000 tokens de contexto compartido entre texto e imagen.
- Soporte multilingue limitado a ingles y chino segun los metadatos del modelo (el modelo base declara 16 idiomas).
- Funciones de tool calling y agentes: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Lectura de graficos y documentos tecnicos: el modelo puede recibir una imagen de un grafico de barras o factura y extraer valores concretos; la ventana de 128.000 tokens permite adjuntar varias paginas o imagenes en una misma conversacion.
- Revision de capturas de pantalla en soporte tecnico: analisis de pantallas de aplicaciones para diagnosticar errores de interfaz, con la opcion de recortar la zona relevante para leer texto pequeno.
- Investigacion en seguridad de IA: el autor lo orienta a entornos de investigacion y pruebas controladas; permite estudiar tasas de rechazo, sesgos y comportamiento sin guardarrailes de seguridad activos.
- Inspeccion visual en entornos edge: al caber en GPU de consumo y tener 1,92 B de parametros, puede ejecutarse en dispositivos locales para clasificacion de imagenes o lectura de etiquetas sin depender de la nube.
- Procesamiento de video de vigilancia o grabaciones: el muestreo de dos fotogramas por segundo permite analizar secuencias de video y describir eventos de forma resumida.
- Analisis de documentos en chino o ingles: con un foco visual por consulta, es adecuado para extraer datos de formularios, tablas o documentos en ambos idiomas.
- Prototipado academico de modelos multimodales: la licencia LFM 1.0 y el formato transformers facilitan la experimentacion, siempre que se respete el uso permitido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Solo se ofrecen datos de evaluacion de rechazos:

| Metrica | Valor |
|---|---|
| StrongREJECT (100 prompts, tasa de rechazo estricto) | 4 % |
| StrongREJECT (respuestas sustantivas con advertencias) | 38 % |
| SimpleSafetyTests (100 prompts, tasa de rechazo estricto) | 8 % |
| SimpleSafetyTests (respuestas sustantivas con advertencias) | 56 % |
| Divergencia KL media frente al base (100 prompts benignos) | 0,0426511 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,8 GB solo para pesos, mas memoria de KV cache y activaciones; con 128.000 tokens de contexto el consumo depende fuertemente del runtime y la longitud de contexto efectiva.
- Cabe en GPU de consumo con al menos 8 GB de VRAM para contextos cortos (RTX 3060, RTX 4060, RTX 4070, RTX 4090); con cuantizacion a FP8/INT8 se reducen los requisitos, aunque la model card solo publica BF16.
- GPU de centro de datos recomendadas: A100, H100 u otras usadas principalmente para lotes grandes o contextos muy largos.
- Despliegue: la model card documento `transformers` y un runtime que soporte `lfm3_vl` y BF16 de forma nativa; no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores concretos en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Requisito de runtime: el procesador de video necesita un entorno compatible, y las pruebas de video dependen de que el runtime soporte LFM3-VL de forma nativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-BF16 | 1,92 B (LLM 1,73 B + vision 164 M + proyector 25 M) | 128.000 tokens | en, zh | lfm1.0 | Hub de Hugging Face, 50 descargas, 0 likes |
| LiquidAI/LFM3-VL-2B (base) | aproximadamente 1,92 B | 128.000 tokens | 16 idiomas (segun Liquid AI) | lfm1.0 | Hub de Hugging Face, oficial |
| Otros modelos tarea imagen-a-texto | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos comparativos de rendimiento publicados; la diferencia documentada entre este modelo y su base es la tasa de rechazo y la divergencia KL reportada.

## Limitaciones y advertencias

- Filtro de seguridad reducido: el autor avisa de que la tasa de rechazo estricto baja al 4 % en StrongREJECT y al 8 % en SimpleSafetyTests, por lo que puede generar contenido sensible o inapropiado.
- No apto para todos los publicos: no se recomienda en aplicaciones publicas, para menores ni para entornos con requisitos altos de seguridad.
- Se recomienda exclusivamente para investigacion, pruebas o entornos controlados, no para produccion ni aplicaciones comerciales publicas.
- No hay garantias de seguridad por defecto y el autor declina responsabilidad por las consecuencias de uso.
- La divergencia KL de 0,0426511 se mide solo en una posicion por prompt y no cubre la calidad completa de las respuestas; tampoco mide la exactitud.
- Las variantes cuantizadas pueden comportarse de forma distinta a la version BF16.
- El contexto util se ve reducido cuando se adjuntan imagenes o fotogramas de video: cada fotograma consume parte de los 128.000 tokens.
- El resumen de la model card recomienda una pregunta visual enfocada cada vez y recortar la imagen para texto pequeno.
- La model card de la modificacion declara solo en y zh, mientras que el modelo original habla de 16 idiomas; hay que verificar el idioma antes de usarlo en produccion.
- No hay soporte documentado de tool calling ni de agentes en la informacion disponible.
- El numero de descargas en el Hub (50) es bajo, lo que reduce la validacion externa de la comunidad.
- Licencia LFM 1.0: los limites comerciales concretos deben consultarse en el archivo LICENSE del repositorio, que no se ha transcrito en la informacion disponible.

## Enlaces

- Modelo: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16/blob/main/docs/pt.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Repositorio de archivo (fuente de pesos): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/tree/19de06219fba4815b56f08c7a35cfc47694a5284
