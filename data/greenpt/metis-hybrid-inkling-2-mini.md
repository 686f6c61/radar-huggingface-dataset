# GreenPT/metis-hybrid-inkling-2-mini

## Resumen

Metis Hybrid Inkling 2 Mini es un adaptador LoRA (PEFT) desarrollado por GreenPT sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mixture-of-experts con 26,4B parametros almacenados y aproximadamente 3,4B activos por token. El adaptador convierte el backbone congelado en un "decision model" de una sola pregunta: responde peticiones de tipo `/v1/systemone` del servicio TypeSafe Jev devolviendo probabilidades calibradas, y mantiene ademas su funcionamiento como modelo de chat. La vision y el audio del backbone no se cargan.

La relevancia del modelo reside en su enfoque de calibracion: incorpora una cabeza de decision con puntero ("pointer decision head") y un calibrador por entrada (`calibrator.pt`) que ajustan la confianza declarada a la precision real. En la evaluacion publica de JevBench alcanza 203 aciertos sobre 231 items (frente a 195 de Qwen 4B y 205 de Qwen 27B) y un ECE de 0,096 en la tier dificil cuando se aplica el calibrador sin el suelo de verdadero/falso, cumpliendo el umbral de 0,10 del proyecto; con el suelo activo (configuracion por defecto) el ECE sube a 0,138 y no lo cumple.

El adaptador es ligero (61 MB entre adaptador, cabeza y calibrador; el repositorio completo ocupa 0,1 GB), pero exige el backbone completo: el checkpoint descarga 20,2 GB y transformers lo expande a aproximadamente 53 GB en bf16 al convertir los pesos de expertos NVFP4/MXFP8, por lo que requiere una GPU de 80 GB o mas. Se entreno con la misma receta, datos e hiperparametros que Metis Hybrid 4B (ronda 2), salvo que las respuestas de replay de chat las genero el propio Inkling 2 Mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Inkling 2 Mini, `Inkling2LoopForCausalLM`) con adaptador LoRA y cabeza de decision con puntero |
| Parametros totales | 26,4B en el backbone; adaptador LoRA de rango 16 con 15,2M pesos entrenados (incluida la cabeza) |
| Parametros activos | Aproximadamente 3,4B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos de expertos del checkpoint en NVFP4 / MXFP8; carga en bf16 (aproximadamente 53 GB). No se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | `other` / `mixed-see-card` (licencia mixta; consultar la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), mas `calibrator.pt` y `decision_config.json` |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer con mezcla de expertos (MoE) de 26,4B parametros almacenados y unos 3,4B activos por token; el adaptador solo modifica las proyecciones de atencion y las compuertas de mensajes ("message gates"), dejando intactos los pesos de los expertos enrutados. Sobre el backbone congelado se anaden tres componentes: un adaptador LoRA de rango 16 (15,2M pesos entrenados con la cabeza), las filas entrenadas de tokens especiales y una cabeza de decision con puntero que emite la respuesta de tipo systemone. Un calibrador por entrada (`calibrator.pt`) ajusta la probabilidad declarada; existe ademas un ajuste de temperatura fijado en T = 1,15 en `decision_config.json`.

El entrenamiento sigue la receta de la ronda 2 de Metis Hybrid 4B: mismos datos e hiperparametros, con la diferencia de que las respuestas de replay de chat fueron generadas por el propio Inkling 2 Mini. Los prompts usan la plantilla de chat del Hub con el razonamiento desactivado (`reasoning_effort="none"`) y las respuestas se delimitan con los tokens `<|message_model|><|content_text|>` y `<|end_message|>`. El codigo de carga separa la busqueda de embeddings de la normalizacion interna para poder aplicar las filas de tokens especiales entrenadas. La evaluacion se realizo con una build de transformers no publicada (PR 51050, "Add Inkling2 Mini") fijada a un commit concreto y `peft==0.19.1`.

## Capacidades

- Decision model calibrado: responde peticiones `/v1/systemone` de TypeSafe Jev con probabilidades calibradas por un calibrador por entrada.
- Modo chat: funciona como modelo de lenguaje conversacional ademas del modo decision.
- Tres modos de salida: `systemone` (solo respuestas Jev calibradas), `both` (respuestas mas explicacion por respuesta) y `text` (solo modelo de lenguaje).
- Generacion de explicaciones: produce una explicacion textual por cada respuesta en el modo `both`.
- Razonamiento desactivable: la plantilla de chat admite `reasoning_effort="none"` para suprimir el razonamiento extendido.
- Calibracion configurable: permite elegir entre sin calibracion, solo temperatura, calibrador sin suelo o calibrador con suelo de verdadero/falso, o pasar una temperatura explicita para omitir ambos.
- Capacidades multimodales del backbone (vision y audio) no estan disponibles en este adaptador: no se cargan.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Respuesta a preguntas de decision binaria o multiple con confianza calibrada: el modelo emite probabilidades que reflejan su precision real (ECE de 0,096 en tier dificil sin el suelo), lo que permite umbrales de confianza fiables en pipelines automatizados de clasificacion o triaje.
- Servicio de decision como API: `scripts/serve.py` expone `POST /v1/systemone` en el puerto 8000, de modo que puede desplegarse como microservicio compatible con Jev para integrarse en sistemas existentes de TypeSafe.
- Sistemas de moderacion o filtrado con explicacion: el modo `both` devuelve la decision calibrada junto a una explicacion textual por respuesta, util para auditoria y para mostrar justificaciones a revisores humanos.
- Evaluacion de tareas de razonamiento tipo benchmark: con 91,2% en dominio (13 tareas publicas) y 77,8% en held-out (PIQA, ANLI, WinoGrande), sirve para comparar calibracion entre modelos de distintos tamanos en tareas de eleccion.
- Chat asistencial con control de confianza: al conservar el modo texto, puede usarse como modelo conversacional donde cada respuesta critica se acompaña de una probabilidad calibrada para derivar a revision humana cuando la confianza es baja.
- Investigacion en calibracion de modelos: el repositorio incluye `report.json`, `eval/inkling-2-mini-r2c_academic.json` y `samples.json`, lo que facilita reproducir el ajuste del calibrador y comparar configuraciones (temperatura, suelo, calibrador) sobre el mismo backbone.
- Despliegue en un solo nodo con GPU de 80 GB: con 52,3 GB de memoria pico y 0,25 s por decision (mediana en H200), es adecuado para servicios de decision de baja latencia en infraestructura propia.

## Benchmarks y rendimiento

JevBench publico (items nunca vistos en entrenamiento; aciertos sobre 231):

| Modelo | Total (231) | Original 72 / Easy 48 / Hard 111 | ECE hard tal como se sirve | ECE hard sin suelo | Dev generado (code-built) |
|---|---|---|---|---|---|
| Qwen 4B | 195 | 69 / 48 / 78 | 0,099 | no medido | 81,6% |
| Qwen 27B | 205 | 70 / 48 / 87 | 0,093 | no medido | 88,9% |
| Ministral 3 8B | 196 | 72 / 48 / 76 | 0,099 | 0,103 | 82,4% |
| Apertus 1.5 8B | 183 | 67 / 48 / 68 | 0,113 | 0,081 | 76,9% |
| Olala mini | 169 | 59 / 48 / 62 | 0,142 | 0,112 | 72,1% |
| **Metis Hybrid Inkling 2 Mini** | **203** | **70 / 48 / 85** | **0,138** | **0,096** | **81,3%** |

ECE por configuracion de calibracion (tier dificil):

| Calibracion | ECE hard |
|---|---|
| Ninguna | 0,143 |
| Solo temperatura ajustada (T = 1,15) | 0,127 |
| `calibrator.pt` sin suelo verdadero/falso | 0,096 |
| `calibrator.pt` con suelo (por defecto al cargar) | 0,138 |

Evaluacion interna del job de entrenamiento: 91,2% en dominio (13 tareas publicas) y 77,8% en held-out (PIQA, ANLI, WinoGrande). El umbral del proyecto es 0,10: el modelo lo cumple sin el suelo (0,096) y no lo cumple tal como se sirve (0,138). Con el suelo, el 74% de los items dificiles de verdadero/falso se cuentan como correctos, frente al 58% sin el.

## Requisitos de hardware

- VRAM estimada: aproximadamente 53 GB en bf16 al cargar (los pesos NVFP4/MXFP8 del checkpoint se convierten a punto flotante); memoria pico medida de 52,3 GB en una H200.
- GPU recomendadas: una GPU con 80 GB o mas; la medicion se realizo en una NVIDIA H200.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.) por el tamano del backbone en bf16.
- Almacenamiento: descarga de 20,2 GB para el checkpoint; el repositorio del adaptador ocupa 0,1 GB y el adaptador, cabeza y calibrador suman 61 MB.
- Opciones de despliegue: el repositorio incluye `scripts/serve.py` (FastAPI/uvicorn, `POST /v1/systemone` en el puerto 8000) y `integrated_decisions_v2/` con soporte de Inkling; requiere una build concreta de transformers (PR 51050) y `peft==0.19.1`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en una H200: 0,25 s por item de decision (mediana); generacion de texto de aproximadamente 40 s por explicacion en modo de un solo prompt; generacion por lotes de 110 a 150 tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench publico (231) | ECE hard tal como se sirve | Licencia |
|---|---|---|---|---|---|
| Metis Hybrid Inkling 2 Mini | 26,4B totales / ~3,4B activos | No disponible | 203 | 0,138 | Mixta (`other`) |
| Qwen 27B | 27B | No disponible | 205 | 0,093 | No disponible |
| Ministral 3 8B | 8B | No disponible | 196 | 0,099 | No disponible |
| Qwen 4B | 4B | No disponible | 195 | 0,099 | No disponible |

Los datos de contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada. El modelo destaca en aciertos brutos (203) y en ECE sin suelo (0,096), pero pierde frente a Qwen 27B, Ministral 3 8B y Qwen 4B en ECE tal como se sirve por efecto del suelo de verdadero/falso.

## Limitaciones y advertencias

- El ECE en la configuracion por defecto (con suelo verdadero/falso) es 0,138, por encima del umbral de 0,10 del proyecto; solo se cumple si se omite el suelo.
- El suelo desplaza las respuestas "noul" con inclinacion a 0,8 o 0,2 para que JevBench v1.6 las cuente, lo que infla la cobertura pero degrada la calibracion.
- Requiere una build no publicada de transformers (PR 51050 fijada a un commit) y `peft==0.19.1`; no funciona con versiones estandar publicadas.
- Requiere una GPU de 80 GB o mas: no es desplegable en hardware de consumo.
- La generacion de texto en modo de un solo prompt es lenta (aproximadamente 40 s por explicacion); el uso interactivo depende de generacion por lotes.
- Vision y audio del backbone no se cargan: no hay capacidades multimodales.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Licencia mixta (`mixed-see-card`): es necesario revisar la model card antes de cualquier uso comercial.
- El modelo es un trabajo independiente no afiliado ni respaldado por Thinking Machines Lab ni por TypeSafe; "Inkling" es una marca de Thinking Machines Lab.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion proporcionada.
- Los resultados de JevBench se limitan a 231 items publicos y a las tareas evaluadas; no hay datos de contexto largo ni de dominios fuera de los medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenPT/metis-hybrid-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coleccion Metis Hybrid de GreenPT: https://huggingface.co/collections/GreenPT/metis-hybrid-6acf66def8a6bb807622455d
- GreenPT (sitio principal): https://greenpt.com/
- GreenPT (version en frances): https://greenpt.com/fr
- GreenPT Search: https://search.greenpt.ai/fr
- GreenPT Apps: https://apps.greenpt.ai/
- Pull request de transformers con soporte de Inkling 2 Mini: https://github.com/huggingface/transformers/pull/51050
