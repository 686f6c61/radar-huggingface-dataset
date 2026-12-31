# joebos/Second-1.3-0.8B-GGUF

## Resumen

Second-1.3-0.8B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M, unos 510 MB) de Second-1.3-0.8B, un modelo de lenguaje de 0,8B parametros desarrollado por joebos como motor local de la extension de navegador Second, orientada al analisis de partidas de ajedrez. Su funcion no es evaluar posiciones, sino redactar en lenguaje natural las notas que generan el codigo de la extension y el motor Stockfish: la parte algoritmica detecta el motivo tactico, el veredicto y la mejor jugada, y el modelo lo convierte en una explicacion legible de una a cinco frases.

La version 1.3 supone un cambio de enfoque respecto a versiones anteriores: el modelo ya no busca por si mismo el motivo de una jugada, sino que se limita a verbalizar notas estructuradas. Despues, el codigo verifica cada casilla, pieza, amenaza y evaluacion mencionada en el texto contra esas notas, con hasta cuatro reintentos antes de recurrir al texto generado directamente por codigo. Segun la evaluacion del autor, esto reduce las afirmaciones falsas del 38% al 7% y eleva la proporcion de textos que dan el motivo real del 41% al 85%.

Es relevante para desarrolladores interesados en inferencia 100% local en el navegador: el modelo se ejecuta con wllama (WebAssembly) o llama.cpp, cabe en 510 MB y se distribuye bajo licencia Apache 2.0, lo que permite integraciones comerciales sin restricciones de peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura concreta no disponible; derivado de Second-1.2-0.8B) |
| Parametros totales | 752.393.024 (segun metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de ejecucion usa `-c 1536` |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base joebos/Second-1.3-0.8B) |

## Arquitectura y entrenamiento

El modelo parte de Second-1.2-0.8B, segun indica la model card. En la version 1.3 se realizo primero un ajuste supervisado con textos generados por Gemma 4 26B (Apache 2.0) y, posteriormente, un entrenamiento por preferencias con DPO sobre textos producidos por el propio modelo, que fueron clasificados como buenos o malos mediante codigo y Gemma. Los detalles completos, scripts y limitaciones del proceso se publican en `docs/TRAINING_1_3.md` del repositorio de GitHub del proyecto.

La innovacion tecnica del sistema no reside en el modelo en si, sino en el flujo que lo rodea: un pipeline determinista (codigo plus Stockfish) produce notas estructuradas con campos como MAIN POINT, BETTER MOVE y EVALUATION, y el modelo actua como capa de verbalizacion. El texto resultante se somete a una validacion automatica contra esas notas; si falla cuatro veces, se muestra el texto generado por codigo. El repositorio GGUF emplea cuantizacion con imatrix (segun las etiquetas del Hub) y esta pensado para ejecucion en WebAssembly con wllama o en llama.cpp con temperatura 0.0 y sin etiquetas think.

## Capacidades

- Generacion de texto conversacional en ingles a partir de notas estructuradas sobre ajedrez.
- Tres tareas especificas: `say_it` (1 a 4 frases sobre una jugada realizada), `say_position` (1 a 3 frases sobre una posicion y su mejor jugada) y `go_on` (2 a 5 frases sobre las jugadas siguientes).
- Etiquetas think soportadas en el formato de prompt, aunque la ejecucion recomendada las desactiva.
- Ejecucion local en navegador mediante wllama (WebAssembly) y en escritorio mediante llama.cpp.
- Integracion con Stockfish y con el codigo de la extension, que aportan todos los hechos ajedrecisticos.
- No dispone de tool calling, function calling ni capacidades de agente autonomo; la orquestacion la realiza el codigo anfitrion.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Explicacion de jugadas en la extension de navegador Second: el codigo y Stockfish generan las notas de una jugada y el modelo las convierte en una explicacion natural de 1 a 4 frases que se muestra al usuario en Chrome o Edge.
- Analisis de partidas terminadas: el modelo verbaliza las notas de cada posicion y mejor jugada, permitiendo estudiar partidas propias con explicaciones legibles en lugar de solo variantes en notacion algebraica.
- Demos web sin instalacion: la cuantizacion Q4_K_M de 510 MB se carga via WebAssembly en la demo de Hugging Face Spaces, mostrando inferencia local en el navegador sin backend.
- Integracion en herramientas de analisis con llama.cpp: mediante el comando `llama-cli -hf joebos/Second-1.3-0.8B-GGUF` en pipelines de escritorio que ya dispongan de Stockfish y generen notas en el formato documentado.
- Prototipado de asistentes de ajedrez con verificacion de hechos: el patron notas deterministas, verbalizacion, comprobacion automatica y fallback es reutilizable para otros dominios donde la exactitud importa mas que la fluidez.
- Educacion ajedrecistica en entornos con poca conectividad: al ejecutarse en local con 510 MB de pesos, puede desplegarse en aulas o entornos sin acceso a APIs en la nube.
- Generacion de comentarios sobre lineas de jugadas (`go_on`) en visores de partidas, aportando 2 a 5 frases sobre las jugadas siguientes.

## Benchmarks y rendimiento

La model card incluye una prueba ciega sobre 193 textos cortos comparando las versiones 1.2 y 1.3 del sistema completo (notas, modelo y comprobacion):

| Metrica | 1.2 | 1.3 |
|---|---:|---:|
| Textos con afirmacion falsa | 38% | 7% |
| Textos que dan el motivo real | 41% | 85% |
| Suena como un entrenador humano (1 a 5) | 3.2 | 3.9 |
| Texto preferido (numero de posiciones) | 44 | 145 |

La revision fue realizada por un revisor de IA (Gemini 4 Neon) con motor de ajedrez, sin conocer la version que genero cada texto. El texto generado solo por codigo tiene menos afirmaciones falsas (3%) pero puntua 2.1 en naturalidad. El modelo supera la comprobacion al primer intento en 119 de 129 jugadas y 127 de 129 posiciones, y dentro de cuatro intentos en 122 y 128 respectivamente. No se publican resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1 GB con Q4_K_M (pesos de unos 510 MB mas overhead de contexto de 1536 tokens); cifra no publicada por el autor.
- GPU recomendadas: el modelo esta disenado para CPU via WebAssembly y llama.cpp; puede ejecutarse en cualquier GPU consumer (RTX 3060 o superior) mediante llama.cpp con backend CUDA.
- Cabe en cualquier consumer GPU e incluso en CPUs de portatil o en el propio navegador; no requiere GPU dedicada.
- Opciones de despliegue: wllama (WebAssembly, navegador), llama.cpp (`llama-cli -hf ... --hf-file Second-1.3-0.8B-Q4_K_M.gguf -c 1536 --temp 0.0`); otros runners compatibles con GGUF no estan documentados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables de 0,8B especializados en verbalizacion de analisis de ajedrez. Las referencias citadas en la model card son internas al propio proyecto:

| Sistema | Enfoque | Afirmaciones falsas | Naturalidad (1 a 5) | Licencia |
|---|---|---:|---:|---|
| Second 1.3 (modelo + notas + check) | Verbaliza notas y comprueba | 7% | 3.9 | Apache 2.0 |
| Second 1.2 | Busca el motivo por si mismo | 38% | 3.2 | no disponible |
| Solo codigo (sin modelo) | Plantillas deterministas | 3% | 2.1 | Apache 2.0 |

Comparar con LLMs generalistas de 0,8B o con modelos grandes en la nube no es posible con los datos de la ficha; no obstante, el autor deja claro que el sistema depende de Stockfish y de la comprobacion automatica, por lo que no es equivalente a un asistente de proposito general.

## Limitaciones y advertencias

- El modelo no puede descubrir hechos ajedrecisticos por si mismo: sin las notas previas de codigo y Stockfish, no es util.
- Riesgo de error textual persistente: el 7% de los textos del sistema completo contenia afirmaciones falsas en la prueba ciega; para evaluacion, veredicto y mejor jugada hay que confiar en Stockfish.
- Solo soporta ingles en un dominio muy reducido (comentarios de ajedrez).
- No fue evaluado por jugadores humanos fuertes; la revision fue realizada por un revisor de IA.
- En el contexto de la extension, la proteccion contra trampas (bloqueo de partidas en vivo, puzzles y paginas no verificables) solo cubre el navegador donde esta instalada y no puede ver otros navegadores, telefonos o aplicaciones; el software esta pensado para estudiar partidas terminadas.
- El contexto de ejecucion recomendado es de 1536 tokens con temperatura 0.0; no se documenta comportamiento con entradas mas largas.
- El repositorio publica una unica cuantizacion (Q4_K_M); no hay variantes de menor o mayor precision validadas.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/joebos/Second-1.3-0.8B-GGUF
- Pesos completos: https://huggingface.co/joebos/Second-1.3-0.8B
- Version anterior: https://huggingface.co/joebos/Second-1.2-0.8B
- Demo web en Spaces: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension para Chrome Web Store: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Sitio del proyecto: https://kleinebossie.github.io/second
- Repositorio de codigo y evaluacion: https://github.com/kleinebossie/second
- Informe de evaluacion 1.3: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.3.md
- Documentacion de entrenamiento 1.3: https://github.com/kleinebossie/second/blob/main/docs/TRAINING_1_3.md
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Proyecto wllama: https://github.com/ngxson/wllama
- Modelo de referencia citado (Gemma 4 26B): https://huggingface.co/google/gemma-4-26B-A4B-it
