# devkvt2304/localnpc-11m-onnx

## Resumen

LocalNPC 11M (INT8 ONNX) es un modelo de generacion de texto de tipo GPT-2, decoder-only, con aproximadamente 11 millones de parametros, entrenado desde cero en PyTorch por devkvt2304 y cuantizado a INT8 en formato ONNX (`QUInt8`). Su proposito es generar texto de ambientacion procedural para videojuegos de rol (RPG): frases de personajes no jugables (NPC), descripciones de objetos y entradas de lore, funcionando de forma 100 % offline y solo en CPU, tanto en navegadores web mediante WebAssembly como en motores de juego.

El modelo emplea una arquitectura transformer estandar de 6 capas, 6 cabezas de atencion, `d_model=384` y una longitud de contexto de 256 tokens, con un vocabulario de 4096 tokens basado en BPE a nivel de bytes y tokens de control atomicos. Tras la cuantizacion dinamica a INT8, el peso ocupa 13,45 MB (14 107 815 bytes), lo que permite cargarlo en entornos con recursos muy limitados.

Su relevancia radica en el nicho: no compite con modelos generalistas, sino que resuelve la generacion de texto de ambientacion en tiempo real sin conexion a red, con una latencia de 1,5-1,8 ms por token en CPU nativa con `onnxruntime` y alrededor de 15,9 ms por token en navegador via `onnxruntime-web`, con una tasa de parada del 100 % en el token `<|end|>` y 0,0 % de repeticion de 4-gramas con los parametros de muestreo recomendados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 |
| Parametros totales | ~11M (6 capas, 6 cabezas, `d_model=384`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | INT8 dinamica (`QUInt8`) en ONNX |
| Idiomas soportados | No disponible (el modelo card no declara idiomas; el vocabulario BPE a nivel de bytes permite codificar cualquier texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (cuantizado INT8); tamano 13,45 MB |

## Arquitectura y entrenamiento

LocalNPC 11M es un transformer decoder-only de 6 capas con 6 cabezas de atencion y dimension de modelo 384, con una ventana de contexto de 256 tokens. El vocabulario tiene 4096 entradas y combina BPE a nivel de bytes con tokens de control atomicos (por ejemplo, etiquetas de tipo y estado de animo, y el token de parada `<|end|>`). El modelo se entreno desde cero en PyTorch y posteriormente se convirtio a ONNX con cuantizacion dinamica a INT8 (`QUInt8`), lo que reduce el peso a 13,45 MB y permite la ejecucion en CPU y en entornos WebAssembly.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste como RLHF o DPO, ni sobre innovaciones tecnicas adicionales. El sistema de condicionamiento se realiza mediante etiquetas de control estructuradas: los tipos soportados son `npc`, `item` y `lore`, y los estados de animo soportados son `grumpy`, `friendly`, `mysterious`, `cursed` y `heroic`. Los parametros de muestreo recomendados son `temperature=0.65`, `top_k=30`, `max_new_tokens=64` y parada en el token `<|end|>`.

## Capacidades

- Generacion de texto corto de ambientacion RPG en 1-2 frases: frases de NPC, tooltips de objetos e inscripciones de lore.
- Condicionamiento mediante etiquetas de control de tipo (`npc`, `item`, `lore`) y de estado de animo (`grumpy`, `friendly`, `mysterious`, `cursed`, `heroic`).
- Ejecucion 100 % offline y solo en CPU, compatible con entornos de navegador via WebAssembly y con motores de juego.
- Inferencia de baja latencia en CPU nativa (1,5-1,8 ms/token con `onnxruntime`).
- Parada fiable en el token `<|end|>` (tasa de parada del 100 % segun el autor).
- Baja repeticion de 4-gramas (0,0 % segun el autor con los parametros recomendados).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento extendido ni de capacidades de vision o audio.
- No es un modelo de conocimiento general ni de chat abierto: su alcance esta limitado a texto de ambientacion procedural.

## Casos de uso

- Frases de NPC en juegos RPG procedurales: el modelo genera dialogos breves de 1-2 frases condicionados por tipo `npc` y estado de animo, adecuados para mostrar en pantallas de dialogo o bocadillos sin requerir red ni GPU.
- Descripciones de objetos en inventarios: con la etiqueta `item`, genera tooltips breves para objetos generados proceduralmente, manteniendo el texto dentro de los 64 tokens recomendados.
- Inscripciones y textos de lore: con la etiqueta `lore`, produce entradas breves de ambientacion para libros, carteles o murales dentro del juego.
- Integracion en navegador via WebAssembly: la version ONNX INT8 se ejecuta con `onnxruntime-web` a unos 15,9 ms/token y carga en 112-239 ms, lo que permite juegos web con texto generado en el cliente sin servidor.
- Integracion en motores de juego nativos: la latencia de 1,5-1,8 ms/token en CPU permite generar texto durante el propio bucle del juego sin bloquearlo ni ocupar VRAM.
- Sistemas de juego sin conexion: al no requerir red ni GPU, el modelo es adecuado para juegos distribuidos en dispositivos con CPU modesta o en entornos de bajo consumo.
- Prototipado de contenido: el modelo puede generar lotes de frases para prellenar bancos de texto y revision humana posterior, dado su tamano reducido y su coste de inferencia minimo.

## Benchmarks y rendimiento

El autor publica metricas de velocidad y fiabilidad, pero no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| Velocidad en CPU nativa (`onnxruntime`) | 1,5-1,8 ms/token |
| Velocidad en navegador WASM (`onnxruntime-web@1.20.1`) | ~15,9 ms/token |
| Carga en frio en navegador | 112-239 ms |
| Tasa de parada en `<|end|>` | 100 % (`temp=0.65`, `top_k=30`) |
| Repeticion de 4-gramas | 0,0 % (`temp=0.65`, `top_k=30`) |
| Tamano cuantizado | 13,45 MB (14 107 815 bytes) |

No se han publicado resultados de benchmarks de calidad estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para ejecucion en CPU. El peso cuantizado ocupa 13,45 MB, por lo que el consumo de memoria es minimo.
- GPU recomendadas: no se requiere GPU; el modelo no declara requisitos de aceleracion.
- Compatibilidad con GPU de consumo: no aplica, al estar orientado a CPU y WebAssembly.
- Opciones de despliegue: `onnxruntime` en CPU nativa y `onnxruntime-web` (version 1.20.1) en navegador via WebAssembly.
- Latencia estimada: 1,5-1,8 ms/token en CPU nativa y ~15,9 ms/token en navegador WASM, con carga en frio de 112-239 ms en navegador.
- Throughput: no disponible (no se publican tokens por segundo agregados).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia de la misma categoria de modelos diminutos orientados a generacion de texto en CPU, se podria considerar el uso de modelos GPT-2 pequenos o modelos de menos de 50M de parametros, pero no se dispone de cifras de rendimiento ni de licencias verificadas para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LocalNPC 11M (INT8 ONNX) | ~11M | 256 | MIT | ONNX INT8, 13,45 MB | Orientado a texto de ambientacion RPG en CPU/WASM |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados |

## Limitaciones y advertencias

- Modelo especializado: solo genera texto corto de ambientacion RPG (1-2 frases); no es adecuado para conocimiento general ni para chat abierto.
- Ventana de contexto muy limitada (256 tokens), lo que restringe conversaciones multi-turno o contextos largos.
- Vocabulario reducido (4096 tokens), lo que limita la cobertura lexica y la calidad en temas ajenos al dominio de entrenamiento.
- No se declaran idiomas soportados; el BPE a nivel de bytes permite codificar texto en varios idiomas, pero la calidad fuera del dominio de entrenamiento no esta garantizada.
- Riesgo de alucinacion y de texto incoherente fuera del ambito de tipos y estados de animo previstos; el condicionamiento depende de respetar las etiquetas de control.
- Las metricas de fiabilidad (100 % de parada en `<|end|>`, 0,0 % de repeticion de 4-gramas) son las declaradas por el autor con una configuracion de muestreo concreta y no se han verificado de forma independiente.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar los terminos completos del repositorio y del espacio de demostracion.
- No se proporciona informacion sobre sesgos, datos de entrenamiento ni procedencia del corpus, lo que dificulta evaluar riesgos de contenido.
- El repositorio no tiene descargas ni likes en el momento de la consulta, y el tamano declarado del repo es de 0,0 GB; conviene verificar la disponibilidad real de los archivos antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devkvt2304/localnpc-11m-onnx
- Demo en navegador: https://huggingface.co/spaces/devkvt2304/localnpc-demo
- Codigo fuente y pipeline de entrenamiento: https://github.com/dev-kvt/LocalNPC
