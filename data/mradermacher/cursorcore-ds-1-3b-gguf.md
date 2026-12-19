# mradermacher/CursorCore-DS-1.3B-GGUF

## Resumen

CursorCore-DS-1.3B-GGUF es la version cuantizada en formato GGUF del modelo TechxGenus/CursorCore-DS-1.3B, un modelo de lenguaje de 1.345.685.504 parametros (~1,3B) orientado a generacion de codigo y asistencia en edicion de codigo dentro de editores tipo IDE. La cuantizacion ha sido realizada por mradermacher, un conocido publicador de versiones GGUF de modelos open source, y esta pensada para ejecucion local con llama.cpp y derivados (Ollama, LM Studio, etc.).

El modelo base pertenece a la familia CursorCore, cuyo objetivo es emular el comportamiento de un asistente de codigo integrado en el editor: dado un contexto de archivo y una instruccion del usuario, el modelo genera la edicion correspondiente (insercion, reemplazo, explicacion). Con 1,3B de parametros, es un modelo pequeno disenado para inferencia en hardware modesto, lo que lo hace relevante para desarrolladores que quieren un asistente de codigo local sin depender de APIs externas.

La ficha se centra en la version GGUF distribuida por mradermacher, que ofrece 12 variantes de cuantizacion desde Q2_K (0,7 GB) hasta f16 (2,8 GB), lo que permite desplegar el modelo en GPUs de consumo e incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de DeepSeek, segun licencia y nomenclatura "DS") |
| Parametros totales | 1.345.685.504 (~1,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (tambien disponibles variantes i1/imatrix en repo separado) |
| Idiomas soportados | Ingles (en) |
| Licencia | deepseek (etiquetada como "other" en el Hub, con license_name: deepseek) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers/safetensors |
| Tamano del repositorio | 12,3 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base TechxGenus/CursorCore-DS-1.3B es un transformer decoder-only de aproximadamente 1,3B de parametros. La nomenclatura "DS" y la licencia "deepseek" indican que deriva de la arquitectura y los pesos de la familia DeepSeek, probablemente DeepSeek-Coder o un modelo similar de la misma casa, ajustado posteriormente para la tarea de asistencia en edicion de codigo (CursorCore). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La innovacion principal de la familia CursorCore no reside en la arquitectura sino en el formato de interaccion: el modelo esta entrenado para recibir un contexto de codigo (archivo, cursor, instruccion) y producir una edicion concreta, imitando el comportamiento de un copiloto de codigo. La version GGUF de mradermacher es una cuantizacion estatica (quantize_version: 2, output_tensor_quantised: 1) del modelo base, sin cambios en la arquitectura; las cuantizaciones IQ/imatrix, que suelen ofrecer mejor calidad por bit, estan en un repositorio separado (CursorCore-DS-1.3B-i1-GGUF).

## Capacidades

- Generacion de codigo en ingles: el modelo esta orientado a tareas de programacion y edicion de codigo dentro de un contexto de archivo.
- Asistencia a la edicion tipo copiloto: dado un contexto y una instruccion, genera la modificacion de codigo correspondiente (insercion, reemplazo, explicacion).
- Conversacion multi-turno basica: el tag "conversational" indica soporte de formato conversacional, aunque el foco es la edicion de codigo.
- Razonamiento y matematicas: capacidades limitadas por el tamano (1,3B); no hay datos especificos publicados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible; el modelo esta disenado para ediciones puntuales, no para planificacion multi-paso.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: no se declaran modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Autocompletado y edicion de codigo en IDE local: integrar el modelo en un plugin de editor (VS Code, Neovim) que envie el contexto del archivo y la instruccion del usuario y reciba la edicion generada. Al ser un GGUF de 1,3B, puede ejecutarse en la misma maquina del desarrollador sin conexion a internet.
- Asistente de refactorizacion en entornos sin conectividad: en entornos air-gapped o con politicas de privacidad estrictas, el modelo permite sugerir cambios de codigo sin enviar el codigo fuente a servicios externos.
- Generacion de tests unitarios a partir de funciones existentes: el modelo puede recibir una funcion y generar un esqueleto de test; su tamano reducido permite respuestas rapidas en CPU o GPU de gama baja.
- Documentacion de codigo: generar docstrings y comentarios a partir del contexto del archivo, aprovechando el formato conversacional para iterar sobre el resultado.
- Prototipado rapido en portatiles sin GPU dedicada: con cuantizaciones Q4_K_M (1,0 GB) o Q3_K_M (0,8 GB), el modelo cabe en RAM y se ejecuta con llama.cpp en CPU con latencias aceptables para tareas interactivas.
- Educacion y ensenanza de programacion: desplegar el modelo en un entorno controlado para que estudiantes reciban sugerencias de codigo sin depender de servicios en la nube, con la ventaja de que el modelo es pequeno y facil de auditar.
- Evaluacion de pipelines de cuantizacion: como modelo pequeno y bien documentado en cuanto a variantes GGUF, sirve como banco de pruebas para comparar calidad entre cuantizaciones (Q2_K frente a Q4_K_M frente a Q8_0) en tareas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,7 GB (Q2_K) y 2,8 GB (f16) solo para los pesos; anadir ~0,5-1 GB para el contexto KV cache segun longitud de contexto. En la practica, Q4_K_M (1,0 GB) es la opcion recomendada por el autor para equilibrio calidad/velocidad.
- GPU recomendadas: cualquier GPU con >=4 GB de VRAM puede ejecutar las cuantizaciones de 4 bits o superiores; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque para un modelo de 1,3B las GPU de gama media son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6GB en adelante) e incluso en iGPU con memoria compartida usando cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server o vLLM (este ultimo con soporte GGUF limitado). El tag "endpoints_compatible" del Hub indica compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Para un modelo de 1,3B en Q4_K_M, en GPU consumer se esperan decenas de tokens por segundo, pero no hay mediciones publicadas en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CursorCore-DS-1.3B-GGUF | 1,3B | No disponible | Edicion de codigo / copiloto | deepseek | GGUF en HF (mradermacher) |
| Qwen2.5-Coder-1.5B | 1,5B | 32K (segun model card publica) | Codigo general | Apache 2.0 | GGUF, safetensors en HF |
| DeepSeek-Coder-1.3B | 1,3B | 16K (segun model card publica) | Codigo general | deepseek | safetensors y GGUF en HF |
| StarCoder2-3B | 3B | 16K (segun model card publica) | Codigo general | BigCode OpenRAIL-M | safetensors y GGUF en HF |

Nota: los datos de contexto y licencia de los modelos comparables provienen de sus model cards publicas y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa. CursorCore-DS-1.3B se diferencia de los anteriores por su enfoque especifico en edicion de codigo tipo copiloto (formato de interaccion con contexto de archivo y cursor) en lugar de generacion de codigo generica.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion publicada sobre sesgos especificos; al derivar de DeepSeek y entrenarse principalmente en ingles, es probable que tenga sesgos hacia codigo y convenciones del mundo anglosajon.
- Riesgo de alucinacion: como todo modelo de 1,3B, puede generar APIs, funciones o imports inexistentes; en tareas de edicion de codigo conviene validar siempre el resultado con compilacion o tests.
- Limitaciones de contexto o idioma: solo ingles declarado; el contexto maximo no esta documentado en la ficha, lo que supone un riesgo para integrarlo en archivos grandes sin verificar el limite real.
- Restricciones de licencia: la licencia es "deepseek" (etiquetada como "other" en el Hub). Es imprescindible revisar el archivo LICENSE del modelo base TechxGenus/CursorCore-DS-1.3B antes de uso comercial, ya que la licencia DeepSeek tiene condiciones especificas (uso comercial permitido con atribucion, restricciones en algunos casos).
- Caveats para produccion: el modelo es una cuantizacion estatica realizada por un tercero (mradermacher), no por el autor original; para produccion se recomienda comparar con las variantes i1/imatrix y con el modelo base en f16. El repositorio ocupa 12,3 GB por incluir todas las cuantizaciones, pero solo es necesario descargar el archivo GGUF concreto. Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad en tareas de codigo.
- El modelo no declara soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines agenticos sin validacion adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CursorCore-DS-1.3B-GGUF
- Modelo base: https://huggingface.co/TechxGenus/CursorCore-DS-1.3B
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/CursorCore-DS-1.3B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#CursorCore-DS-1.3B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
