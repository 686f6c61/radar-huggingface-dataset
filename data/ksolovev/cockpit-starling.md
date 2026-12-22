# ksolovev/cockpit-starling

## Resumen

Starling es un modelo de lenguaje causal extremadamente pequeno (120.000 parametros) desarrollado por ksolovev para jugar a Cockpit, una simulacion de ragdoll basada en MuJoCo. No es un modelo de proposito general: lee una observacion cruda de version 2 del juego y el arbitro decodifica exactamente 26 tokens de forma voraz, restringiendo cada token a un digito del 1 al 4. Su interes radica en que demuestra que una arquitectura GPT-2 minima (dos capas, cuatro cabezas de atencion, hidden size de 64 y vocabulario de 55 tokens) puede aprender una politica de juego competitiva contra las politicas base del simulador con solo 386 observaciones de entrenamiento.

El modelo se entrena desde pesos aleatorios, sin checkpoint preentrenado ni adaptadores, y se distribuye con pesos float32 completos en formato safetensors. Su relevancia es fundamentalmente como caso de estudio de entrenamiento de politicas de juego con modelos de lenguaje de escala minima y como ejemplo de un pipeline completo de evaluacion local en CPU con bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 causal (2 capas, 4 cabezas de atencion, hidden size 64) |
| Parametros totales | 120.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el arbitro decodifica 26 tokens por turno) |
| Tipos de cuantizacion | float32 (pesos completos); evaluacion local en bfloat16 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; tokens restringidos a digitos 1-4) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Starling es un transformer causal estilo GPT-2 con dos capas, cuatro cabezas de atencion por capa, tamano oculto de 64 y un vocabulario de 55 tokens. El modelo parte de pesos aleatorios y no requiere checkpoint preentrenado, adaptador ni codigo personalizado. La tarea es de generacion de texto restringida: dado un turno de observacion, el arbitro decodifica 26 tokens de forma voraz, cada uno limitado a un digito entre 1 y 4.

El entrenamiento combina busqueda en CPU sobre MuJoCo 4.1.0 para producir una jugada de apertura por distancia inicial y una jugada de seguimiento compartida, con datos generados en el simulador: 6 observaciones de apertura y 380 observaciones posteriores. Se optimizo la entropia cruzada next-token sobre los digitos de respuesta con AdamW durante 250 pasos. Las jugadas de repeticiones publicas de Cockpit se usaron como oponentes, no como objetivos de entrenamiento.

## Capacidades

- Generacion de jugadas en Cockpit: lee una observacion cruda de version 2 y emite 26 tokens restringidos a digitos del 1 al 4.
- Politica de juego aprendida: una apertura por distancia inicial y una jugada de seguimiento compartida.
- Decodificacion voraz restringida por el arbitro del juego.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de lenguaje natural: el vocabulario esta limitado a 55 tokens y las salidas son digitos.
- No dispone de modo thinking, vision ni audio.
- No tiene memoria entre turnos.

## Casos de uso

- Evaluacion de politicas de juego en Cockpit: el modelo puede enfrentarse a las politicas base del simulador (Standing y Random) en las tres distancias iniciales y ambas esquinas, sirviendo como referencia minima de rendimiento.
- Investigacion sobre entrenamiento de politicas con modelos de lenguaje de escala minima: permite estudiar como un GPT-2 de 120.000 parametros aprende una politica discreta a partir de 386 observaciones generadas en simulador.
- Benchmark de pipelines de evaluacion local en CPU: el comando oficial `cockpit eval` se ejecuta en CPU con bfloat16 y dos hilos, lo que lo convierte en un caso de prueba rapido para validar infraestructura de evaluacion.
- Generacion de datos sinteticos de repeticiones: las jugadas del modelo pueden registrarse como repeticiones para analizar cobertura de aperturas y seguimientos.
- Pruebas de integracion de transformers y text-generation-inference: al ser un modelo GPT-2 estandar con safetensors y sin codigo personalizado, sirve para validar endpoints compatibles y despliegues minimos.
- Docencia y divulgacion: ejemplo compacto de un ciclo completo de entrenamiento (busqueda en simulador, generacion de dataset, optimizacion con AdamW y evaluacion local) reproducible en hardware modesto.

## Benchmarks y rendimiento

Resultados de la evaluacion local oficial con `cockpit eval` en CPU, bfloat16 y dos hilos, sobre las tres distancias iniciales y ambas esquinas:

| Oponente | Victorias | Empates | Derrotas | Turnos lentos |
|---|---:|---:|---:|---:|
| Standing | 6 | 0 | 0 | 0 |
| Random (semillas 100-109) | 56 | 0 | 4 | 0 |

Ademas, la prueba local con ocho hilos en bfloat16 paso: las 50 observaciones produjeron jugadas legales y las 6 repeticiones de sparring coincidieron. Estos son resultados locales contra las politicas base, no una calificacion de ladder.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en float32 (120.000 parametros); practicamente despreciable en cualquier GPU o CPU.
- GPU recomendadas: no se requiere GPU; la evaluacion oficial se ejecuta en CPU con bfloat16 y dos hilos.
- Cabe en cualquier GPU consumer y en CPU sin aceleracion dedicada.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles; no se mencionan soportes de llama.cpp, Ollama ni TGI mas alla de la compatibilidad de endpoints.
- Latencia y throughput estimados: no disponibles; el coste dominante es la decodificacion de 26 tokens voraces por turno.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada. Starling es una politica de juego especifica de Cockpit con vocabulario de 55 tokens y 120.000 parametros, por lo que no es directamente comparable con modelos de lenguaje de proposito general.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Starling | 120.000 | no disponible | 6-0 vs Standing; 56-4 vs Random | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La politica aprendio un conjunto pequeno de jugadas; no tiene memoria y tiene poco margen para recuperarse tras una apertura fallida.
- El tokenizador mapea muchas posiciones y puntuaciones no vistas al mismo token desconocido, lo que limita la generalizacion fuera de la distribucion de entrenamiento.
- El modelo es para Cockpit, no para generacion de texto general; su vocabulario de 55 tokens y sus salidas restringidas a digitos 1-4 lo invalidan para cualquier otra tarea.
- Los resultados de evaluacion son locales contra las politicas base y no constituyen una calificacion de ladder ni una medida de rendimiento contra jugadores humanos.
- Riesgo de alucinacion en el sentido de jugadas ilegales o suboptimas fuera de las posiciones vistas; la evaluacion local reporta 50 de 50 jugadas legales, pero solo sobre las observaciones probadas.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveat para produccion: el modelo depende del arbitro de Cockpit para restringir y decodificar tokens; no debe desplegarse como generador de texto sin ese entorno.

## Enlaces

- Hugging Face: https://huggingface.co/ksolovev/cockpit-starling
- Repositorio Cockpit Gym (commit referenciado en la model card): https://github.com/ruggsea/cockpit-gym/tree/834735d55a1c9400cb0ebc852e52d8eb0ef96240
- Propietario de Cockpit: ksolovev.com
