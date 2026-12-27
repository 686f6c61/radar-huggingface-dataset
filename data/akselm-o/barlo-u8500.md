# AkselM-O/barlo-u8500

## Resumen

Barlo u8500 es un modelo de aprendizaje por refuerzo entrenado para jugar a Balatro, un roguelike de construccion de mazos basado en poker. Lo publica el usuario AkselM-O en Hugging Face como una exportacion sin modificaciones del checkpoint u8500, que fue evaluado junto con su manifiesto v5 exacto. El modelo no es un modelo de lenguaje generalista: es una politica entrenada especificamente para tomar decisiones dentro del juego.

El paquete tiene un total de 16.849.393 parametros y se distribuye en dos ficheros, `model.json` (contrato del modelo y manifiesto de tensores) y `model.safetensors` (los pesos probados), con un tamano de repositorio de aproximadamente 0,1 GB. Su relevancia es limitada y muy especifica: sirve como referencia reproducible de un agente de refuerzo capaz de alcanzar tasas de victoria notables en Balatro, siempre que se use con el cliente compatible del fork de `barlo-client`.

Segun la model card, el checkpoint logra un 59,4 % de victorias en un panel emparejado independiente de 9.892 partidas en Gold Stake, y un 60,7 % en un panel de desarrollo separado de 2.980 partidas. Exige el fork prerelease `akmun23/barlo-client` v1.5.0-rc.1 y no puede cargarse con clientes upstream anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de aprendizaje por refuerzo; no se detalla la red) |
| Parametros totales | 16.849.393 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`) + manifiesto `model.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red, el algoritmo de aprendizaje por refuerzo concreto ni los datos de entrenamiento empleados. La unica informacion disponible es que se trata de un checkpoint de refuerzo entrenado para Balatro, exportado sin modificaciones junto con su manifiesto v5 exacto y sus sumas SHA-256 para verificar integridad.

El proceso de evaluacion si esta detallado: un panel emparejado independiente de 9.892 partidas en Gold Stake con un 59,4 % de victorias, y un panel de desarrollo separado de 2.980 partidas con un 60,7 %. Adicionalmente se registraron dos partidas reales con Red Deck en White y Red Stake (ambas ganadas) y una partida real con Black Deck en Gold Stake (perdida en Ante 4). La model card advierte explicitamente que estos paneles son independientes entre si y que el tiempo de ejecucion en Windows aun no estaba verificado en el momento de la publicacion.

## Capacidades

- Control de un agente dentro de Balatro: seleccion de acciones de juego, gestion de mazo y toma de decisiones por partida.
- Evaluacion especifica en modalidad Gold Stake, con tasas de victoria documentadas en dos paneles (59,4 % y 60,7 %).
- Ejecucion verificada en partidas reales con Red Deck (White y Red Stake, ganadas) y Black Deck (Gold Stake, perdida en Ante 4).
- Requiere importacion mediante el mecanismo verificado del cliente fork `akmun23/barlo-client` v1.5.0-rc.1.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes multi-paso ni multilingues.

## Casos de uso

- Investigacion en aprendizaje por refuerzo aplicado a juegos: el modelo sirve como checkpoint de referencia reproducible con manifiesto y hashes SHA-256, util para comparar politicas o reproducir experimentos.
- Evaluacion de agentes en Balatro: se puede usar para medir tasas de victoria en Gold Stake con el panel de evaluacion, dado que la card documenta metricas sobre 9.892 partidas independientes.
- Desarrollo de clientes compatibles: al exigir un manifiesto v5 concreto, el modelo actua como caso de prueba para validar mecanismos de importacion y comprobaciones de compatibilidad en el fork de `barlo-client`.
- Auditoria de integridad de artefactos: los SHA-256 publicados de `model.json` y `model.safetensors` permiten verificar descargas y detectar alteraciones.
- Demostraciones de agentes en juegos de construccion de mazos: las partidas reales registradas (Red Deck y Black Deck) sirven como evidencia cualitativa de comportamiento en partidas completas.
- Base para fine-tuning o continuacion del entrenamiento: el checkpoint y su manifiesto pueden servir como punto de partida para experimentos adicionales, siempre que el cliente lo soporte y respetando las comprobaciones de compatibilidad.

## Benchmarks y rendimiento

| Metrica | Resultado | Detalles |
|---|---|---|
| Victorias en Gold Stake (panel independiente) | 59,4 % | Panel emparejado de 9.892 partidas |
| Victorias en Gold Stake (panel de desarrollo) | 60,7 % | Panel separado de 2.980 partidas |
| Red Deck, White Stake | Victoria | Partida real |
| Red Deck, Red Stake | Victoria | Partida real |
| Black Deck, Gold Stake | Derrota en Ante 4 | Partida real |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 16,85 millones de parametros y pesos safetensors, el consumo de memoria es bajo (el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: no disponible; no se especifica ninguna GPU en la documentacion.
- Cabe en GPU consumer: no disponible como dato explicito, aunque el tamano del artefacto (0,1 GB) sugiere que no requiere hardware de gran escala.
- Opciones de despliegue: importacion mediante el fork `akmun23/barlo-client` v1.5.0-rc.1; no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles. La model card senala ademas que el tiempo de ejecucion real en Windows aun no estaba verificado.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Barlo u8500 | 16.849.393 | no disponible | 59,4 % victorias Gold Stake (9.892 partidas) | no disponible | Hugging Face (AkselM-O/barlo-u8500) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial esta permitido.
- Compatibilidad restringida: requiere el fork prerelease `akmun23/barlo-client` v1.5.0-rc.1; los clientes upstream anteriores no pueden cargarlo.
- No se deben alterar las comprobaciones de compatibilidad ni el manifiesto `model.json`; hacerlo invalida la verificacion del modelo.
- El tiempo de ejecucion en Windows no estaba verificado en la publicacion.
- Los paneles de evaluacion son independientes; la tasa de 59,4 % y la de 60,7 % no deben combinarse ni promediarse.
- La partida real con Black Deck en Gold Stake se perdio en Ante 4, lo que indica variabilidad de rendimiento segun el mazo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma, porque el modelo no es un modelo de lenguaje generativo.
- El modelo solo tiene sentido dentro del dominio de Balatro; fuera de el no ofrece capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/AkselM-O/barlo-u8500
- Cliente compatible (fork): https://github.com/akmun23/barlo-client/releases/tag/v1.5.0-rc.1
