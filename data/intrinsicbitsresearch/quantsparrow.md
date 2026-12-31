# IntrinsicBitsResearch/QuantSparrow

## Resumen

QuantSparrow es una coleccion de pesos GGUF cuantizados a 4 bits y 8 bits de modelos de unos 4000 millones de parametros (Qwen3.5-4B y Dory2.0-4B), publicada por IntrinsicBitsResearch (IBR) el 19 de diciembre de 2026. El objetivo declarado es llevar modelos de 4B a GPU de consumo de 8 GB y 12 GB de VRAM: Qwen3.5-4B en Q4_K_M ocupa 2,74 GB y Dory2.0-4B en Q4_K_M ocupa 2,93 GB (4,54 GB en Q8_0).

El repositorio principal actua como indice de la coleccion y como informe de evaluacion: recoge mediciones de calidad (IFEval, GSM8K), pruebas de contexto largo con 131 072 tokens y resultados de tareas especificas en chino, como respuestas cortas y extraccion de campos de pedidos. La propuesta diferencial no es una arquitectura nueva, sino un perfil de cuantizacion propio y un runtime asociado (QuantAll Runtime) que, segun el autor, iguala a las cuantizaciones publicas del mismo modelo en los benchmarks presentados.

Los pesos estan disponibles en repositorios GGUF separados para cada combinacion de modelo y cuantizacion. La licencia no aparece declarada en la informacion disponible, lo que condiciona cualquier uso comercial hasta que el autor la explicite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B y Dory2.0-4B; no se detalla en la model card) |
| Parametros totales | Aproximadamente 4000 millones (4B) por modelo |
| Parametros activos | No disponible (no se indica que sean modelos MoE) |
| Longitud de contexto | 131 072 tokens (probado en pruebas de escritorio del 29 de diciembre de 2026) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

QuantSparrow no introduce un modelo base nuevo: distribuye cuantizaciones GGUF de Qwen3.5-4B y Dory2.0-4B, ambos de aproximadamente 4000 millones de parametros. La model card no detalla la arquitectura interna (numero de capas, dimensiones, tipo de atencion ni si emplea atencion lineal o decodificacion especulativa), por lo que estos datos quedan como no disponibles.

Tampoco se documenta el proceso de entrenamiento de los modelos base ni el metodo exacto de cuantizacion aplicado (calibracion, algoritmos por capa, etc.). Lo que si se documenta es la evaluacion comparativa frente a cuantizaciones publicas del mismo modelo: Unsloth para Qwen3.5-4B en Q4_K_M y AI Labs para Dory2.0-4B en Q8_0, con seis configuraciones medidas en una unica H100 y 200 elementos por tarea. Los cuatro intervalos de confianza al 95 % de las diferencias emparejadas contra las versiones publicas incluyen cero, es decir, no se demuestra superioridad estadistica sobre ellas en esas pruebas. El runtime recomendado para ejecutar los pesos es QuantAll Runtime, en fase de vista previa.

## Capacidades

- Generacion de texto en chino e ingles, orientada a respuestas cortas de alta precision.
- Extraccion estructurada de informacion: generacion de borradores de pedido con seis campos (numero, estado, cantidad, precio unitario, importe y fecha de entrega).
- Razonamiento matematico de nivel escolar (evaluado con GSM8K).
- Seguimiento de instrucciones con formato y restricciones (evaluado con IFEval en modalidad estricta de prompt).
- Procesamiento de entradas largas de hasta 131 072 tokens, con degradacion documentada en tareas de recuperacion exacta.
- Ejecucion local en GPU de consumo mediante GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; se consideran no disponibles.

## Casos de uso

- Atencion al cliente automatizada en chino: el modelo puede responder preguntas cortas con una ventana de 131 072 tokens; en la prueba del autor obtuvo 59/100 respuestas correctas en Q4_K_M sobre una RTX 3070 de 8 GB, adecuado para FAQ y consultas de baja complejidad.
- Extraccion de campos de pedidos desde texto libre: con Dory2.0-4B en Q8_0 logro 72/100 borradores completamente correctos en los seis campos sobre una RTX 4070 de 12 GB, un perfil util para prellenado asistido de formularios con revision humana obligatoria.
- Despliegue en estaciones de trabajo sin acelerador dedicado de gama alta: los 2,74-2,93 GB de peso permiten inferencia en tarjetas de 8 GB junto con el resto del sistema, lo que reduce el coste de infraestructura frente a modelos de mayor tamano.
- Procesamiento de documentos largos en local: admite entradas de 131 072 tokens, aunque para busquedas exactas dentro del documento la propia model card recomienda usar la clave completa con un buscador determinista, dado que el modelo solo acerto 1/30 registros en Q4 (S4) y 11/30 en Q8 (D8).
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia replicable para medir la perdida de calidad al pasar de BF16 a Q4_K_M o Q8_0 en tareas de formato y matematicas.
- Generacion asistida de codigo y formulas sencillas en entornos con GPU de 8 GB: el modelo base Qwen3.5-4B mantiene 172/200 en GSM8K tras Q4_K_M, lo que permite tareas de aritmetica y razonamiento acotado sin conexion a la nube.
- Prototipado offline en entornos con restricciones de conectividad: el formato GGUF y el runtime local permiten ejecutar el modelo sin depende de servicios externos, siempre que se obtenga la licencia adecuada.

## Benchmarks y rendimiento

Resultados publicados por el autor (200 elementos por tarea, H100, IFEval con limite de 1024 tokens y puntuacion estricta por prompt; GSM8K con limite de 512 tokens y comprobacion numerica exacta):

| Configuracion | IFEval | GSM8K |
|---|---:|---:|
| Qwen3.5-4B · BF16 | 165/200 | 174/200 |
| QuantSparrow · Qwen3.5-4B · Q4_K_M | 160/200 | 172/200 |
| Unsloth · Qwen3.5-4B · Q4_K_M | 165/200 | 174/200 |
| Dory2.0-4B · BF16 | 152/200 | 183/200 |
| QuantSparrow · Dory2.0-4B · Q8_0 | 155/200 | 186/200 |
| AI Labs · Dory2.0-4B · Q8_0 | 152/200 | 186/200 |

Resultados de tareas propias (pruebas de escritorio):

| Tarea | Configuracion | GPU | Resultado |
|---|---|---|---:|
| Respuestas cortas en chino | Qwen3.5-4B · Q4_K_M | RTX 3070 8 GB | 59/100 |
| Borradores de pedido | Dory2.0-4B · Q4_K_M | RTX 3070 8 GB | 65/100 |
| Borradores de pedido | Dory2.0-4B · Q8_0 | RTX 4070 12 GB | 72/100 |
| Recuperacion en registro de 128K | Qwen3.5-4B · Q4_K_M (S4) | RTX 3070 | 1/30 |
| Recuperacion en registro de 128K | Dory2.0-4B · Q8_0 (D8) | RTX 4070 | 11/30 |

Rendimiento medido con 131 072 tokens de entrada:

| Perfil | GPU | Primer token (mediana) | Decodificacion |
|---|---|---:|---:|
| Qwen S4 | RTX 4060 8 GB | 85,31 s | 32,32 tok/s |
| Dory D8 | RTX 4060 Ti 16 GB | 126,26 s | 16,61 tok/s |

Cada ajuste se cronometro cinco veces con 256 tokens de salida. En 120 peticiones con parada natural, 19 alcanzaron el limite y no hubo errores de memoria ni respuestas vacias.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 2,74 GB (Qwen3.5-4B Q4_K_M), 2,93 GB (Dory2.0-4B Q4_K_M) y 4,54 GB (Dory2.0-4B Q8_0); a esto hay que sumar la memoria del runtime, que no se cuantifica en la model card.
- GPU validadas por el autor: RTX 3070 de 8 GB, RTX 4060 de 8 GB, RTX 4070 de 12 GB y RTX 4060 Ti de 16 GB.
- Cabe en GPU de consumo de 8 GB con los perfiles Q4_K_M; el perfil Q8_0 de Dory se probo en 12 GB.
- Despliegue: el autor recomienda QuantAll Runtime (vista previa) con mapeo S4 para Qwen Q4_K_M y D8 para Dory Q8_0; el kit y el backend se obtienen por separado. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia: 85,31 s hasta el primer token y 32,32 tok/s de decodificacion (Qwen S4 en RTX 4060 8 GB con 131 072 tokens de entrada); 126,26 s y 16,61 tok/s (Dory D8 en RTX 4060 Ti 16 GB).

## Comparativa con modelos similares

| Modelo / perfil | Parametros | Contexto | IFEval | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QuantSparrow · Qwen3.5-4B · Q4_K_M | ~4B | 131 072 tokens | 160/200 | 172/200 | No disponible | GGUF en HF |
| Unsloth · Qwen3.5-4B · Q4_K_M | ~4B | No disponible | 165/200 | 174/200 | No disponible | Cuantizacion publica |
| QuantSparrow · Dory2.0-4B · Q8_0 | ~4B | 131 072 tokens | 155/200 | 186/200 | No disponible | GGUF en HF |
| AI Labs · Dory2.0-4B · Q8_0 | ~4B | No disponible | 152/200 | 186/200 | No disponible | Cuantizacion publica |
| Qwen3.5-4B · BF16 | ~4B | 131 072 tokens | 165/200 | 174/200 | No disponible | Pesos originales |
| Dory2.0-4B · BF16 | ~4B | 131 072 tokens | 152/200 | 183/200 | No disponible | Pesos originales |

Las diferencias emparejadas frente a las cuantizaciones publicas de la misma precision tienen intervalos de confianza al 95 % que incluyen cero en las cuatro comparaciones, segun el informe del autor.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial hasta que el autor la publique explicitamente.
- La evaluacion se limita a 200 elementos por tarea; el propio autor senala que los resultados cubren solo los elementos seleccionados y no demuestran una ventaja estadistica sobre las cuantizaciones publicas.
- Recuperacion deficiente en contexto largo: 1/30 registros en S4 y 11/30 en D8 sobre 131 072 tokens; para consultas exactas hay que usar busqueda determinista con la clave completa.
- Sesgos: heredados de los modelos base (Qwen3.5-4B y Dory2.0-4B); la model card no aporta analisis de sesgos ni de seguridad.
- Riesgo de alucinacion: la model card advierte de revisar manualmente cada borrador de pedido, especialmente cuando se retira un cambio de cantidad.
- Cobertura linguistica limitada a chino e ingles; el rendimiento en castellano no esta documentado.
- Latencia alta en entradas muy largas: 85-126 s hasta el primer token con 131 072 tokens de entrada.
- El runtime recomendado (QuantAll Runtime) es una vista previa y el kit de ejecucion se distribuia por separado de los pesos.
- No hay informacion sobre arquitectura interna, datos de entrenamiento ni proceso de cuantizacion, lo que dificulta auditar el origen de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow
- Cuantizacion Qwen3.5-4B Q4_K_M: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Qwen3.5-4B-GGUF
- Cuantizacion Dory2.0-4B Q4_K_M y Q8_0: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Dory2.0-4B-GGUF
- Coleccion QuantSparrow 4B GGUF Releases: https://huggingface.co/collections/IntrinsicBitsResearch/quantsparrow-4b-gguf-releases
- Coleccion QuantFirefly (lanzamientos en una sola GPU): https://huggingface.co/collections/IntrinsicBitsResearch/quantfirefly-single-gpu-releases
- Sitio del autor (IBR): https://kelvinfkr.github.io/IntrinsicBitsResearch/
- Sitio web de QuantSparrow (ingles): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/?lang=en
- Sitio web de QuantSparrow (chino): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/?lang=zh
- Informe tecnico (PDF): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/QuantSparrow-Report.pdf?v=20261229
- Informe tecnico, benchmarks por pagina: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/QuantSparrow-Report.pdf?v=20261229#page=10
- Informe tecnico, pruebas de contexto largo: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/QuantSparrow-Report.pdf?v=20261229#page=13
- QuantAll Runtime: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=en#sparrow
- Informe de backend del runtime: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/QuantAll-Runtime-Report.pdf?v=20261229#page=12
- Video bilingue de 60 segundos: https://kelvinfkr.github.io/IntrinsicBitsResearch/?cut=bi#quantall
