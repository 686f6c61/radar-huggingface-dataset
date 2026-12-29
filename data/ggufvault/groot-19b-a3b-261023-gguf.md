# ggufvault/Groot-19B-A3B-261023-GGUF

## Resumen

Groot-19B-A3B-261023-GGUF es la version cuantizada en formato GGUF del modelo multimodal Groot-19B-A3B-261023, desarrollado por GrootTeam y convertida por ggufvault mediante llama.cpp. Se trata de un modelo de arquitectura MoE (qwen3_5_moe, clase `Qwen3_5MoeForConditionalGeneration`) con unos 19,43 mil millones de parametros totales, pensado para tareas de image-text-to-text, conversacion y llamadas a herramientas.

Su relevancia radica en que ofrece una distribucion lista para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) y un proyector multimodal (mmproj) para procesar imagenes y video. Al estar bajo licencia Apache 2.0, resulta atractivo para despliegues comerciales y de investigacion sin restricciones de uso.

El repositorio ocupa 36,7 GB e incluye plantilla de chat ChatML con soporte para etiquetas think, lo que permite activar modos de razonamiento explicito en entornos de conversacion y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen3_5_moe, `Qwen3_5MoeForConditionalGeneration`) |
| Parametros totales | 18.985.723.008 (~19,43 B segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts denominada qwen3_5_moe, implementada en la clase `Qwen3_5MoeForConditionalGeneration`. Es un modelo multimodal con capacidad de vision, como indican los tags `vision`, `mmproj` e `image-text-to-text`, y su plantilla Jinja2 contempla tanto imagenes como video mediante tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`. No se dispone de informacion sobre el numero exacto de expertos, el numero de parametros activos por token ni la longitud de contexto del modelo base.

La informacion de entrenamiento del modelo base no esta disponible en la documentacion proporcionada. Si se describe el proceso de cuantizacion: ggufvault aplico una conversion estatica K-Quant con llama.cpp calibrada sobre el corpus `bartowski_v6`, una mezcla estratificada de chat multi-turno, llamadas a funciones, razonamiento matematico (gsm8k) y codigo Python (instrucciones Alpaca de 18k ejemplos). El repo base incluye una configuracion de muestreo por defecto de temperatura 1.0, top_p 0.95 y top_k 20, y una plantilla de chat ChatML compatible con etiquetas think.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y soporte de rol de sistema.
- Comprension de imagenes y video (pipeline image-text-to-text con proyector mmproj).
- Llamada a herramientas y funciones mediante bloques `<tool_call>` con argumentos en JSON.
- Modo de razonamiento explicito (etiquetas think) integrado en la plantilla de chat.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Uso en agentes y razonamiento multi-paso: compatible con flujos de tool calling, aunque no se detallan capacidades agenticas especificas.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotografias del usuario junto con texto y responder en conversaciones multi-turno con plantilla ChatML, integrandose en backends como Ollama o Open WebUI.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando el proyector de vision con generacion de texto estructurado.
- Asistentes con llamadas a herramientas: los bloques `<tool_call>` permiten conectar el modelo a APIs externas (calendarios, busquedas, bases de datos) en pipelines de agentes ejecutados localmente.
- Asistencia a programadores en local: el corpus de calibracion incluye codigo Python, y el modelo puede integrarse en editores o entornos de desarrollo con LM Studio o llama.cpp sin enviar datos a la nube.
- Clasificacion y etiquetado de contenido visual: descripcion automatica de imagenes o videos para catalogos, moderacion o accesibilidad, aprovechando el soporte de video en la plantilla.
- Razonamiento matematico asistido: las etiquetas think permiten obtener cadenas de razonamiento antes de la respuesta final en tareas de resolucion de problemas y verificacion de calculos.
- Prototipado de investigadores: al ser Apache 2.0 y ejecutable en GGUF, sirve para reproducir experimentos de MoE multimodal en entornos academicos sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

La model card del repositorio GGUF enlaza dos graficas del modelo base (`scatter_19b.png` y `bars_19b.png`) con figuras de referencia previas a la cuantizacion, pero no incluye valores numericos en texto.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 36,7 GB en total con las cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M, por lo que las variantes de menor bit requieren menos memoria que las de mayor bit.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del archivo GGUF elegido y del proyector mmproj.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, que son los runtimes listados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Groot-19B-A3B-261023-GGUF | ~19,43 B (MoE) | no disponible | Apache 2.0 | GGUF | no disponible |
| Modelo base Groot-19B-A3B-261023 | ~19,43 B (MoE) | no disponible | Apache 2.0 | safetensors | no disponible |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la informacion disponible.
- Riesgo de alucinacion: no se ha publicado una evaluacion especifica del modelo ni del proceso de cuantizacion.
- Limitaciones de idioma: la lista de idiomas soportados no esta disponible, por lo que no se puede garantizar calidad fuera del idioma de entrenamiento.
- Limitaciones de contexto: la longitud de contexto del modelo no se indica en la model card del repo GGUF.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene conservar el aviso de licencia y el aviso de cambios en la cuantizacion.
- Caveats para produccion: las cuantizaciones K-Quant introducen perdida de precision respecto al modelo base; el repositorio i1-GGUF con iQuants se distribuye por separado y los pesos de vision requieren cargar tambien el archivo mmproj.
- Los parametros activos de la arquitectura MoE no se han publicado, lo que dificulta estimar el coste real por token en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Groot-19B-A3B-261023-GGUF
- Modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023
- Repositorio iQuants: https://huggingface.co/ggufvault/Groot-19B-A3B-261023-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica de rendimiento del modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023/resolve/main/assets/bars_19b.png
- Grafica de tamano vs capacidad: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023/resolve/main/assets/scatter_19b.png
