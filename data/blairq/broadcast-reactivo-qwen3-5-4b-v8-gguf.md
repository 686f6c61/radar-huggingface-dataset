# BlairQ/broadcast-reactivo-qwen3.5-4b-v8-GGUF

## Resumen

`broadcast-reactivo-qwen3.5-4b-v8-GGUF` es un ajuste fino (fine-tune) del modelo Qwen3.5-4B de 4.326 millones de parametros, publicado por el usuario BlairQ en formato GGUF y disenado especificamente para actuar como cerebro local de "Broadcast Appliance", un aparato de emision de television en vivo construido sobre GStreamer, WebRTC y un servidor MCP. El modelo recibe el estado del aparato y la orden dictada por el operador en cabina, y responde con una llamada de herramienta completa (herramienta y argumentos) en el formato nativo de tool calling de Qwen3.5, o bien deriva la peticion a un asistente remoto mayor, solicita un dato faltante o contesta charla en texto.

Su relevancia reside en la latencia: combinando reutilizacion de cache de prefijo, lectura anticipada del estado y una cabeza MTP entrenada, consigue un primer token en 332 ms y la llamada completa en 780 ms sobre una Mac M1 Pro con MLX, frente a los 1.412 ms sin optimizaciones. Cubre 108 herramientas del servidor MCP del aparato y conserva la torre de vision de Qwen3.5-4B, por lo que tambien procesa imagenes de la salida o del multiview.

No es un modelo de proposito general: espera el prompt, el estado y el catalogo de herramientas propios de Broadcast Appliance, y fuera de ese entorno no funciona como chat ni como tool calling generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (arquitectura `qwen35` en llama.cpp), con cabeza MTP (multi-token prediction) y torre de vision acoplada |
| Parametros totales | 4.326.350.848 (~4,33 mil millones) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de uso fija `-c 16384` (16.384 tokens), con una cabeza fija de ~8.200 tokens reutilizable |
| Tipos de cuantizacion | GGUF Q4_K_M (imatrix); variante MLX q4 publicada aparte; `mmproj` de vision en F16 |
| Idiomas soportados | Espanol (castellano rioplatense de cabina) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp b11255 o posterior), mas `mmproj-F16.gguf` para vision; variante MLX en repo separado |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` y hereda su arquitectura transformer, su torre de vision y el formato nativo de tool calling. El ajuste fino se aplico unicamente sobre la parte de texto: la torre de vision no se entreno y se verifico que describe imagenes igual que el modelo base. Se anadio una cabeza MTP entrenada para este modelo concreto, que permite escribir hasta 3 tokens por paso durante la decodificacion especulativa (`--spec-type draft-mtp --spec-draft-n-max 3`).

El entrenamiento esta orientado a una tarea muy acotada: mapear una orden dictada en castellano rioplatense, junto con el estado del aparato y el catalogo de 108 herramientas MCP, a una llamada de herramienta valida, a una derivacion al asistente grande, a una peticion de dato faltante o a una respuesta textual. El autor no detalla el numero de tokens de entrenamiento ni la composicion del dataset; indica que el codigo, el prompt y todo el entrenamiento estan en el repositorio `github.com/blairq/broadcast-appliance`. La validacion se midio contra material no visto: plantillas apartadas con estados nuevos y un banco de orientacion de 1.423 frases escritas aparte.

## Capacidades

- Generacion de llamadas de herramienta completas (herramienta y argumentos) en el formato nativo de tool calling de Qwen3.5, en una sola respuesta.
- Seleccion entre 108 herramientas del servidor MCP del aparato: oradores, sala, camaras, escenas, audio, graficos, fuentes, salidas, YouTube y prompter, entre otras.
- Gestion de casos limite: derivacion al asistente grande cuando el pedido no le corresponde, peticion de dato faltante (`falta_dato`) y respuesta conversacional en texto cuando se trata de charla.
- Capacidad de vision heredada de Qwen3.5-4B: describe capturas de la salida, de una fuente o del multiview.
- Comprension de castellano rioplatense de cabina.
- Decodificacion especulativa mediante cabeza MTP entrenada (hasta 3 tokens por paso).
- Reutilizacion de cache de prefijo para una cabeza fija de ~8.200 tokens identica byte a byte entre peticiones.
- No soporta razonamiento multi-paso generico ni agentes autonomos fuera del flujo del aparato.

## Casos de uso

- Control de audio en directo: el operador dicta "bajale 4 a la musica" o "esta acoplando" y el modelo emite la llamada MCP con la herramienta y el argumento relativo correspondientes; el aparato valida el rango y suma el cambio sobre el valor real antes de ejecutarlo.
- Conmutacion de camaras y escenas: ordenes como "poné la camara 2" se traducen a la herramienta de escena o camara adecuada copiando los nombres exactos del estado del aparato, con respuesta en menos de un segundo.
- Gestion de invitados por WebRTC y sala: el modelo selecciona entre las herramientas de oradores y sala del servidor MCP para silenciar, admitir o expulsar participantes segun la orden dictada.
- Control de graficos y fuentes (prompter, titulos, lower thirds): las peticiones de cabina se mapean a las herramientas de graficos y fuentes del catalogo, con validacion de enums y claves requeridas por parte del aparato.
- Asistencia a la emision en YouTube y salidas: las ordenes relacionadas con emision o salidas se resuelven localmente sin esperar al asistente remoto, que tarda segundos.
- Inspeccion visual de la salida: el modelo recibe capturas de la salida, de una fuente o del multiview y las describe, aprovechando la torre de vision de Qwen3.5-4B.
- Enrutado de peticiones complejas: cuando la orden excede el ambito del aparato, el modelo emite `derivar` y pasa el control al asistente grande, evitando ejecuciones erroneas.
- Despliegue en hardware de cabina: al ser un GGUF Q4_K_M de ~3,5 GB, cabe en equipos modestos y se sirve con llama.cpp en Linux y Windows, o con MLX en Mac.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos contra material no visto (plantillas apartadas con estados nuevos y banco de orientacion de 1.423 frases):

| Metrica | bf16 | MLX q4 |
|---|---:|---:|
| Argumentos exactos (plantillas nunca vistas) | 89,0 % | 90,2 % |
| Herramienta correcta (idem) | 92,0 % | 91,5 % |
| Formato valido | 100,0 % | 100,0 % |
| `falta_dato` cuando corresponde | 83,3 % | 75,0 % |
| Banco · precision al elegir | 76,5 % | 78,2 % |
| Banco · cobertura | 89,5 % | 89,4 % |
| Banco · derivado | 90,1 % | 90,2 % |
| Examen (105 casos) | 77,1 % | 76,2 % |

Latencia medida en una Mac M1 Pro con MLX sobre 92 pedidos reales (6 estados del aparato x 23 frases), con el formato de tool calling de la v5: primer token en 332 ms y llamada completa en 780 ms, frente a 1.412 ms sin las optimizaciones (cabeza fija cacheada, lectura anticipada del estado, respuesta unica y cabeza MTP). Charla general: perdida de 0,42 por token sobre respuestas del modelo base no entrenadas; contesta charla con una llamada de herramienta en el 0 % de los casos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 3,5 GB en Q4_K_M; con la torre de vision en F16 (`mmproj-F16.gguf`) aparte, el consumo total ronda los 4-5 GB en funcion del contexto configurado.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecutarse en la misma maquina del aparato de emision, no en GPU de datacenter.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en Q4_K_M; tambien en Mac Apple Silicon via MLX (medido en M1 Pro).
- Opciones de despliegue: llama.cpp b11255 o posterior con `llama-server` y `--mmproj` para vision; MLX en Mac mediante el repo `broadcast-reactivo-qwen3.5-4b-v8-mlx-q4`; el aparato lo descarga desde su propio catalogo (`datos/modelos-catalogo.json`).
- Comando de referencia: `llama-server -m broadcast-reactivo-qwen3.5-4b-v8-Q4_K_M.gguf --mmproj mmproj-F16.gguf -c 16384 --cache-reuse 256 --spec-type draft-mtp --spec-draft-n-max 3`. Sin `--cache-reuse` se pierde la reutilizacion de la cabeza fija y con ella la latencia sub-segundo.
- Latencia y throughput: primer token 332 ms y llamada completa 780 ms en M1 Pro con MLX; decodificacion especulativa de hasta 3 tokens por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| broadcast-reactivo-qwen3.5-4b-v8-GGUF | 4,33 B | 16.384 (configuracion de ejemplo) | Tool calling especializado en MCP de Broadcast Appliance | Apache-2.0 | Hugging Face (GGUF y MLX) |
| Qwen/Qwen3.5-4B (base) | 4,33 B | No disponible en la informacion | Modelo general multimodal con tool calling generico | Apache-2.0 | Hugging Face |
| broadcast-reactivo-qwen3.5-4b-v8-mlx-q4 | 4,33 B | No disponible en la informacion | Mismo ajuste en formato MLX q4 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de tool calling de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: espera el prompt, el estado y el catalogo de herramientas de Broadcast Appliance (`prompt.json`). Fuera del aparato no sirve como chat ni como tool calling generico.
- Depende de la huella del esquema de cada herramienta (`modelo.json`): si el servidor MCP cambia una herramienta, el modelo puede no conocerla; el aparato compara huellas antes de usarlo.
- El ajuste solo cubre la parte de texto; la vision es la de Qwen3.5-4B sin modificar y su comportamiento en imagenes fuera del dominio del aparato no esta documentado.
- Riesgo de alucinacion en nombres de herramientas o argumentos: el aparato mitiga validando claves, rangos, enums y requeridos, y bloqueando lo que no puede validar.
- `falta_dato` cuando corresponde cae al 75,0 % en MLX q4 y 83,3 % en bf16, por debajo del resto de metricas.
- Idioma restringido a espanol rioplatense de cabina; no hay datos sobre otros idiomas o variantes.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B impone sus propios terminos que deben revisarse.
- La latencia sub-segundo depende de la reutilizacion de cache de prefijo (`--cache-reuse`) y de la cabeza MTP; sin esas opciones la llamada completa sube a ~1,4 s.
- Requiere llama.cpp b11255 o posterior con soporte de la arquitectura `qwen35`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlairQ/broadcast-reactivo-qwen3.5-4b-v8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante MLX: https://huggingface.co/BlairQ/broadcast-reactivo-qwen3.5-4b-v8-mlx-q4
- Repositorio Broadcast Appliance: https://github.com/blairq/broadcast-appliance
- Documentacion MCP del aparato: https://github.com/blairq/broadcast-appliance/blob/master/docs/funciones/MCP.md
- Documentacion del modelo local: https://github.com/blairq/broadcast-appliance/blob/master/docs/modelos/voz-modelo-local.md
- Catalogo de modelos del aparato: https://github.com/blairq/broadcast-appliance/blob/master/datos/modelos-catalogo.json
