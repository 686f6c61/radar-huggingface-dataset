# Mattimax/AtomChess

## Resumen

AtomChess es un modelo de lenguaje experimental de tamano ultrarreducido desarrollado por M.INC. Research (bajo el identificador de Hugging Face `Mattimax/AtomChess`), disenado especificamente para generar jugadas de ajedrez en notacion algebraica estandar (SAN) dentro de entornos de decodificacion restringida mediante gramaticas o expresiones regulares. Con tan solo 1.530.841 parametros, el modelo se apoya en una configuracion minima de GPT-J (2 capas, dimension oculta de 64, 4 cabezas de atencion) y una ventana de contexto de 32 tokens.

Su innovacion principal es un tokenizador de nivel de palabra con 1.797 tokens en el que cada jugada legal de ajedrez en SAN corresponde exactamente a un unico token atomico. Esto reduce la generacion de cada jugada a un unico paso forward, eliminando la necesidad de multiples pasos autorregresivos y acelerando la compilacion de mascaras gramaticales en motores como `outlines`. El modelo esta pensado para torneos automatizados, arenas de alta frecuencia y escenarios con presupuestos de latencia muy estrictos.

La relevancia de AtomChess reside en su caracter exploratorio: busca determinar el limite inferior de parametros y latencia necesarios para resolver un dominio formal cerrado como el ajedrez, sin recurrir a LLM de proposito general con decenas o cientos de millones de parametros. Los pesos se distribuyen abiertamente bajo una licencia propietaria de pesos abiertos, mientras que el pipeline de optimizacion y destilacion estrategica permanece confidencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-J (`GPTJForCausalLM`) con configuracion personalizada |
| Parametros totales | 1.530.841 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | no disponible (pesos nativos en float32) |
| Idiomas soportados | no disponible (dominio especifico: notacion SAN de ajedrez) |
| Licencia | m-inc-open-weights-1.0 (pesos abiertos, pipeline propietario) |
| Formato de pesos | safetensors (float32) |

Otros parametros arquitectonicos: 2 capas, dimension oculta (`n_embd`) de 64, 4 cabezas de atencion, `rotary_dim` de 16, vocabulario de 1.797 tokens.

## Arquitectura y entrenamiento

AtomChess emplea un backbone GPT-J truncado a 2 capas con dimension oculta de 64 y 4 cabezas de atencion con embeddings rotatorios de dimension 16. La pieza diferenciadora es el tokenizador (`PreTrainedTokenizerFast`) de nivel de palabra: cada jugada legal en SAN (avances de peon, capturas, promociones, enroques corto y largo, y desambiguaciones de columna, fila y casilla) se mapea a un unico token, junto con tokens de control como `<unk>`, `<eos>` y `1.`. Esta representacion atomica permite que una jugada se genere en un unico paso forward y que la mascara de decodificacion restringida se compile de forma casi instantanea.

El entrenamiento se realizo, segun la model card, mediante un bucle iterativo de aprendizaje por refuerzo sobre millones de semi-jugadas simuladas contra un conjunto diverso de oponentes y politicas de referencia. Posteriormente se aplico una fase de calibracion de la nitidez de la distribucion de probabilidad y una validacion directa en un entorno de arena con decodificacion restringida. Los logits del `lm_head` estan calibrados para operar junto con el muestreo restringido a las jugadas legales de la posicion actual, maximizando la efectividad tactica y posicional incluso en configuraciones de visibilidad reducida (blind-policy). No se especifican el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de jugadas de ajedrez en notacion algebraica estandar (SAN) con mapeo 1:1 entre jugada y token.
- Inferencia en un unico paso forward por jugada, con latencia declarada por debajo del milisegundo.
- Integracion nativa con decodificacion restringida mediante gramaticas o regex (por ejemplo, `outlines`), garantizando el 100% de legalidad de las jugadas.
- Calibracion de logits para muestreo restringido al conjunto de jugadas legales de la posicion actual.
- Capacidad de operar en regimen blind-policy (visibilidad reducida) segun la model card.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues de proposito general; su alcance es el dominio cerrado del ajedrez.

## Casos de uso

- Arenas de ajedrez con decodificacion restringida: el modelo se combina con una regex dinamica generada a partir de las jugadas legales de `python-chess`, garantizando legalidad total y latencia minima en cada turno.
- Torneos automatizados de alta frecuencia: la generacion en un unico paso forward y la compilacion casi instantanea de la FSM permiten disputar partidas con controles de tiempo muy estrictos.
- Evaluacion comparativa de politicas de ajedrez: sirve como baseline ultraligero para medir la relacion entre numero de parametros y calidad de juego en dominios formales cerrados.
- Investigacion en decodificacion restringida: util para estudiar como interactuan los logits calibrados con mascaras gramaticales y como afecta la representacion atomica a la eficiencia de la compilacion.
- Despliegue en hardware muy limitado: al tener 1,5 millones de parametros y pesos en float32, puede ejecutarse en CPU o en GPU de gama baja sin practicamente consumo de memoria.
- Educacion y divulgacion: ejemplo didactico de como un tokenizador especifico de dominio y una arquitectura minima pueden resolver una tarea formal concreta sin recurrir a LLM de proposito general.
- Pruebas de integracion en pipelines de generacion estructurada: validacion de motores como `outlines` con vocabularios atomicos y modelos de muy bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas como MMLU, HumanEval, GSM8K ni ratios de victoria o Elo en partidas, y unicamente menciona de forma cualitativa latencia sub-milisegundo y efectividad tactica en entornos de decodificacion restringida.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en float32 (1,53 M de parametros), por lo que cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100, H100 ni RTX 4090. Una GPU integrada o una CPU convencional bastan para la inferencia.
- Cabe en GPU de consumo: si, en cualquier modelo, incluidos los de gama de entrada y las integradas.
- Opciones de despliegue: `transformers` (referencia en la model card), `outlines` para decodificacion restringida; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: la model card declara latencia sub-milisegundo por jugada en entornos de decodificacion restringida; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomChess (Mattimax) | 1.530.841 | 32 tokens | Ajedrez SAN atomico, decodificacion restringida | m-inc-open-weights-1.0 | Hugging Face |
| Modelos de ajedrez basados en LLM de proposito general | Decenas a cientos de millones | Miles de tokens | Ajedrez via prompting y gramaticas | Variable | Variable |
| Motores de ajedrez clasicos (Stockfish, etc.) | no aplica (motor determinista) | no aplica | Busqueda con evaluacion heuristica | GPL u otras | Amplia |

No se dispone de datos de rendimiento comparativo entre AtomChess y estas alternativas en la informacion proporcionada; la comparativa se limita a parametros, contexto, enfoque y licencia.

## Limitaciones y advertencias

- Modelo experimental: no esta pensado para uso en produccion general ni para tareas fuera del ajedrez en SAN.
- Ventana de contexto de solo 32 tokens, insuficiente para historiales de partida largos o prompts complejos.
- Requiere decodificacion restringida para garantizar legalidad; sin mascara gramatical puede emitir jugadas ilegales.
- El pipeline de optimizacion y destilacion es propietario y no se documenta en detalle, lo que limita la reproducibilidad.
- Licencia `m-inc-open-weights-1.0`: pesos abiertos para inferencia y evaluacion, pero conviene revisar las condiciones exactas antes de un uso comercial, ya que la model card no detalla restricciones adicionales.
- Riesgo de alucinacion en el sentido de jugadas no optimas o no legales si se usa fuera del entorno restringido previsto.
- No se documentan sesgos, idiomas soportados ni evaluaciones de robustez; la ausencia de benchmarks impide valorar su calidad de juego de forma objetiva.
- Fecha de creacion del repositorio (2026-12-07) y ausencia de descargas o likes: modelo muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Mattimax/AtomChess
- Buy Me a Coffee (soporte al autor): https://www.buymeacoffee.com/marzomattye
- `outlines` (decodificacion restringida): no disponible en la informacion proporcionada
- `python-chess`: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
