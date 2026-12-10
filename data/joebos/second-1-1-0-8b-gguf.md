# joebos/Second-1.1-0.8B-GGUF

## Resumen

Second-1.1-0.8B-GGUF es la distribucion cuantizada en formato GGUF del modelo Second-1.1-0.8B, desarrollado por el usuario joebos. Se trata de un modelo de lenguaje especializado en analisis de partidas de ajedrez, pensado para revisar partidas de Lichess y generar comentarios estructurados sobre jugadas, con integracion directa en Stockfish. El modelo resuelve el problema de disponer de un asistente de revision ajedrecistica que funcione localmente, sin conexion y en hardware modesto, incluyendo su ejecucion en el navegador.

La relevancia de esta version concreta radica en su empaquetado: un unico fichero Q4_K_M de aproximadamente 508 MB que puede ejecutarse mediante wllama (WebAssembly) o llama.cpp, lo que permite desplegarlo en portatiles de baja memoria y en extensiones de navegador. El modelo base cuenta con 752.393.024 parametros (aproximadamente 0,8B) y esta entrenado unicamente en ingles. La licencia es Apache 2.0 y el autor restringe explicitamente su uso a revision posterior a la partida, no a asistencia durante el juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 1024`) |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base en safetensors: joebos/Second-1.1-0.8B) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de tratarse de un transformer de aproximadamente 0,8B parametros. El modelo esta especializado en ajedrez y se integra con Stockfish y Lichess, generando salidas estructuradas (veredictos y comentarios) a partir de un formato de prompt concreto documentado en el repositorio del autor. El autor menciona un "reward v3" y una rubrica "debiased" evaluada con un modelo externo, lo que sugiere un proceso de ajuste orientado a recompensas sobre la calidad de los comentarios ajedrecisticos, aunque no se especifican los detalles del dataset ni el numero de tokens de entrenamiento.

No se dispone de informacion sobre la composicion del dataset de entrenamiento, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card indica un template "non-thinking" y remite a la documentacion del formato de prompt para la entrada estructurada.

## Capacidades

- Generacion de texto especializada en comentarios de ajedrez y revision de partidas.
- Analisis de jugadas con veredictos estructurados (accuracy reportada del 99,48% en el testset del autor).
- Integracion con Stockfish para evaluacion de posiciones.
- Integracion con datos de Lichess para revision de partidas.
- Ejecucion en navegador mediante wllama (WebAssembly) y en local con llama.cpp.
- Generacion de salidas con longitud controlada (100% dentro de la banda objetivo segun el autor).
- Soporte de plantilla de prompt estructurada y modo sin etiquetas think.
- No se documenta soporte de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Revision de partidas de Lichess: el modelo recibe la partida y las evaluaciones de Stockfish y genera comentarios jugada a jugada, adecuado por su especializacion y su formato de salida estructurado.
- Extension de navegador para analisis posterior: se integra como asistente local en Chrome/Edge para revisar partidas una vez finalizadas, sin enviar datos a servidores externos.
- Despliegue en portatiles de baja memoria: el fichero Q4_K_M de ~508 MB permite ejecucion en equipos con poca RAM mediante llama.cpp.
- Demostracion web sin instalacion: el Space del autor permite probar el modelo en el navegador con wllama, util para evaluacion rapida.
- Estudio de aperturas y errores tacticos: el modelo comenta veredictos y desviaciones respecto a la mejor jugada segun Stockfish, sirviendo como material de estudio.
- Entornos sin conectividad o con requisitos de privacidad: al ejecutarse localmente, es apto para escenarios donde no se permite enviar partidas a la nube.
- Educacion ajedrecistica: generar explicaciones en ingles sobre errores y buenas jugadas para estudiantes.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el testset congelado `testset-1.1` (320 items, reward v3):

| Metrica | Resultado |
|---|---|
| Hard-fail rate | 2,81% (9/320) |
| Mean reward | 0,9519 |
| Verdict accuracy | 99,48% |
| Length in target band | 100,0% |
| Debiased rubric (gemini-3.8-flash) | 3,54 / 5,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_K_M ocupa aproximadamente 508 MB; la inferencia requiere un margen adicional para el contexto (el ejemplo usa 1024 tokens).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos ~1-2 GB de VRAM libre; tambien en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU moderna (RTX 3060 en adelante) es mas que suficiente, aunque el modelo esta pensado para CPU y navegador.
- Opciones de despliegue: llama.cpp (`llama-cli`), wllama (WebAssembly), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables especializados en analisis de ajedrez con este formato y tamano en la informacion proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Entrenado unicamente en ingles; no se documenta soporte multilingue.
- Especializado en ajedrez; su uso fuera de ese dominio no esta validado.
- Riesgo de alucinacion en comentarios ajedrecisticos no cubiertos por el testset del autor.
- Restriccion de uso etica: el autor indica que es exclusivamente para revision posterior a la partida; la extension falla de forma cerrada durante partidas en vivo y puzzles.
- La longitud de contexto no esta documentada; el ejemplo usa 1024 tokens, lo que limita partidas largas o contextos extensos.
- Los benchmarks son internos del autor (testset propio y rubrica con modelo externo), no comparables con estandares publicos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias (Stockfish, Lichess).

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/joebos/Second-1.1-0.8B-GGUF
- Modelo base (safetensors): https://huggingface.co/joebos/Second-1.1-0.8B
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension Chrome/Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Landing page: https://kleinebossie.github.io/second
- Codigo fuente y evaluaciones: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Informe de evaluacion: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-0.8B.md
- wllama: https://github.com/ngxson/wllama
