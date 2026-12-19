# GCSA-AiLab/LFM3-VL-2B-Uncensored

## Resumen

LFM3-VL-2B-Uncensored es una variante comunitaria del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. Se trata de un modelo de vision-lenguaje (image-text-to-text) de aproximadamente 1.920 millones de parametros totales, orientado a inferencia en dispositivo (edge) y con una ventana de contexto de 128.000 tokens compartida entre imagen, video, texto y salida generada.

La modificacion respecto al modelo original consiste en la aplicacion de Abliterix sobre las proyecciones de atencion, una tecnica de "abliteracion" que elimina direcciones asociadas al rechazo en los pesos del modelo. El resultado es un derivado que, segun el autor, puede alterar el comportamiento de rechazo y las salvaguardas del modelo base, por lo que debe validarse en la tarea concreta antes de usarlo en produccion.

Su relevancia actual radica en que combina un modelo multimodal compacto (1,73B de lenguaje + 164M de encoder visual + 25M de proyector) con un contexto muy amplio para su tamano, lo que permite ejecutarlo en hardware de consumo o en dispositivos edge, y ofrece variantes cuantizadas (INT4, INT8, NVFP4, FP8, BF16) en un repositorio de archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (modelo de lenguaje LFM3 + encoder visual + proyector); familia `lfm3_vl` |
| Parametros totales | 1.918.181.888 (aprox. 1,92B): 1,73B lenguaje + 164M encoder visual + 25M proyector |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens compartidos por imagenes, frames de video, texto y salida |
| Tipos de cuantizacion | INT4, INT8, NVFP4, FP8 y BF16 (variantes publicadas en el archivo) |
| Idiomas soportados | en, zh (el modelo base declara 16 idiomas; la ficha de este derivado lista en y zh) |
| Licencia | lfm1.0 (LFM Open License v1.0, marcada como `other`) |
| Formato de pesos | safetensors (BF16 / compressed-tensors) |
| Modelo base | LiquidAI/LFM3-VL-2B |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 13,1 GB |
| Fecha de creacion / actualizacion | 2026-11-05 / 2026-12-16 |
| Descargas / likes | 213 / 2 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LFM3-VL de Liquid AI: un modelo de lenguaje LFM3 de 1,73B de parametros acoplado a un encoder visual propio de 164M y un proyector de 25M que alinea las representaciones visuales con el espacio del modelo de lenguaje. El contexto total de 128.000 tokens es compartido entre las imagenes, los frames de video, el texto de entrada y el texto generado. El procesador de video del modelo original muestrea por defecto dos frames por segundo, y cada frame consume parte de la ventana de contexto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card disponible no lo detalla. La innovacion especifica de este derivado es la modificacion Abliterix sobre las proyecciones de atencion, que busca reducir las direcciones de rechazo aprendidas por el modelo original. No se documentan cambios en el encoder visual ni en el proyector.

## Capacidades

- Generacion de texto a partir de texto e imagenes (image-text-to-text).
- Comprension de video: el modelo base admite entrada de video mediante un procesador compatible, con muestreo de dos frames por segundo por defecto.
- Lectura de documentos, graficos y capturas de pantalla de aplicaciones.
- Localizacion de objetos y descripcion de sus posiciones relativas en la imagen.
- Conversacion multi-turno con contexto largo (hasta 128.000 tokens compartidos).
- Capacidades multilingues segun el modelo base (16 idiomas); este derivado declara en y zh.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Analisis de documentos escaneados: el modelo puede extraer texto y estructura de facturas, formularios o informes en imagen, aprovechando su encoder visual y el contexto de 128.000 tokens para procesar documentos extensos en una sola pasada.
- Revision de capturas de interfaz: util para generar descripciones o localizar elementos en capturas de aplicaciones moviles o de escritorio, un escenario habitual en QA de software y en automatizacion de pruebas.
- Descripcion de graficos y tablas: el modelo base esta disenado para leer graficos, por lo que puede resumir tendencias o extraer valores de figuras en informes tecnicos.
- Procesamiento de video de vigilancia o grabaciones: con el muestreo de dos frames por segundo del procesador original, puede resumir eventos en clips cortos, siempre que el runtime soporte entrada de video.
- Asistente visual en dispositivo edge: al ser un modelo de 1,92B con variantes INT4 e INT8, puede desplegarse en portatiles o dispositivos con poca VRAM para tareas de descripcion de imagen sin conexion.
- Investigacion sobre alineacion y rechazo: al ser una variante abliterada, es util para estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo en tareas sensibles, comparandolo con el modelo base.
- Generacion de descripciones accesibles: puede producir texto alternativo para imagenes en aplicaciones de accesibilidad, con la ventaja de ejecutarse localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 3,8 GB solo para pesos (1,92B x 2 bytes), mas overhead de activaciones y cache KV; en INT8, alrededor de 1,9 GB; en INT4, alrededor de 1 GB.
- GPU recomendadas: el modelo esta orientado a edge, por lo que es adecuado para GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria; en servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, en la mayoria de GPU con 4 GB o mas de VRAM usando cuantizacion INT4 o INT8; en BF16 requiere al menos 6-8 GB para margen de contexto.
- Opciones de despliegue: Transformers (variantes BF16, INT8, INT4, FP8, NVFP4 publicadas); no se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota: la entrada de video requiere un procesador y runtime compatibles, y el consumo de contexto de los frames reduce la ventana disponible para texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B-Uncensored (este) | 1,92B | 128.000 tokens | lfm1.0 | Hugging Face, variantes cuantizadas |
| LiquidAI/LFM3-VL-2B (base) | 1,92B | 128.000 tokens | lfm1.0 | Hugging Face |
| Alternativas multimodales de ~2B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- La modificacion Abliterix puede alterar el comportamiento de rechazo y las salvaguardas del modelo original; el autor recomienda validar el formato exacto en la tarea antes de usarlo.
- Riesgo de alucinacion inherente a modelos de lenguaje de 1,73B, especialmente en tareas de razonamiento complejo o lectura de documentos densos.
- La ventana de 128.000 tokens es compartida entre imagenes, frames de video, texto y salida; el video consume contexto rapidamente (dos frames por segundo por defecto).
- Idiomas declarados en esta ficha: en y zh; aunque el modelo base soporta 16 idiomas, no se garantiza el rendimiento en castellano.
- La licencia lfm1.0 (LFM Open License v1.0) es una licencia "other" con posibles restricciones de uso comercial; debe revisarse el archivo LICENSE antes de desplegar en produccion.
- El repositorio es un archivo de 13,1 GB con multiples variantes; descargar el conjunto completo es innecesario y debe seleccionarse la variante concreta.
- No se documenta soporte de tool calling ni de modo de razonamiento, lo que limita su uso en pipelines de agentes.
- El modelo base no documenta datos de entrenamiento ni evaluaciones de sesgo; no hay informacion sobre sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Variante INT4: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT4
- Variante INT8: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT8
- Variante NVFP4: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4
- Variante FP8: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8
- Variante BF16: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16
- Documentacion tecnica (ingles): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md
- Documentacion tecnica (chino): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-zh-CN.md
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/LICENSE
