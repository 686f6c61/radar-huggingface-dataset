# eschatialabs/Deixis-4B-GGUF

## Resumen

Deixis-4B es un modelo vision-lenguaje especializado en *GUI grounding*: recibe una captura de pantalla y una descripcion textual de un elemento de interfaz, y devuelve una accion concreta (una coordenada de clic, una caja delimitadora, un arrastre o una respuesta de "no encontrado"). Lo desarrolla Eschatia Labs y esta pensado para automatizacion de interfaces y agentes de tipo *computer-use*, no como un modelo conversacional generalista.

El modelo base tiene 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y se distribuye aqui en formato GGUF para llama.cpp, lo que permite ejecutarlo en hardware de consumo. Soporta seis idiomas: ingles, turco, aleman, japones, coreano y chino simplificado. La licencia es Apache-2.0.

Su relevancia practica esta en el tamano: un modelo de 4B con cuantizacion Q4_K_M ocupa 2,74 GB de pesos de texto, de modo que puede desplegarse en *edge* y en GPU de consumo manteniendo una precision de localizacion cercana a la del modelo en bf16. La model card reporta que la version F16 en llama.cpp queda a menos de un punto del baseline bf16 en todas las metricas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-lenguaje, pipeline image-text-to-text) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M (Q2_K descartada); proyector de vision en F16 y Q8_0 |
| Idiomas soportados | en, tr, de, ja, ko, zh (chino simplificado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base se distribuye aparte |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna (tipo de transformer, composicion del dataset, numero de tokens de entrenamiento ni si hubo RLHF o DPO). Lo que si se documenta es el diseno funcional: el modelo consume una imagen de pantalla mas una instruccion de objetivo y produce una salida estructurada en JSON, con un esquema que admite `{x, y}` para clic, una caja delimitadora, parametros de arrastre o `{"not_found": true}` cuando el elemento no esta visible.

La innovacion destacable es el *refusal prompt*: el modelo se evalua con un prompt especifico que le exige rechazar objetivos ausentes, y la model card reporta tanto la tasa de rechazo correcto en objetivos ausentes como la tasa de falsos rechazos, lo que indica que el entrenamiento o el ajuste se oriento explicitamente a calibrar la abstención. El repositorio incluye ademas un proyector de vision separado (`mmproj-*.gguf`) obligatorio para cada cuantizacion.

## Capacidades

- Localizacion de elementos de interfaz a partir de capturas de pantalla: devuelve coordenadas de clic.
- Prediccion de cajas delimitadoras para elementos de UI (evaluado con IoU50).
- Generacion de acciones de arrastre (*drag*) con puntos de inicio y fin.
- Deteccion de objetivos ausentes con respuesta explicita de "no encontrado".
- Salida estructurada en JSON conforme a un esquema `anyOf` (clic o `not_found`).
- Soporte multilingue de instrucciones en ingles, turco, aleman, japones, coreano y chino simplificado.
- Orientado a agentes de automatizacion de GUI y web (*computer-use*, *gui-agent*).
- No se documentan capacidades de tool calling generico, razonamiento multi-paso ni modo *thinking*.

## Casos de uso

- Automatizacion de pruebas de interfaz: dado un identificador de elemento ("boton Guardar"), el modelo devuelve la coordenada sobre la que hacer clic, lo que permite escribir tests de UI robustos frente a cambios de layout.
- Agentes de navegador web: integrado en un bucle de agente, traduce instrucciones en lenguaje natural a clics y arrastres sobre la captura de la pagina, con rechazo explicito cuando el elemento no existe.
- RPA en escritorio: sustitucion de selectores fragiles por localizacion visual, ejecutando el modelo en local sobre la maquina del usuario gracias a su tamano reducido.
- Asistencia de accesibilidad: localizacion de controles en pantalla para usuarios que operan por voz o por instruccion textual.
- Soporte multilingue de automatizacion: despliegue en entornos con interfaces en japones, coreano o chino simplificado sin necesidad de un modelo distinto por idioma.
- Despliegue en *edge* y dispositivos con recursos limitados: la cuantizacion Q4_K_M (2,74 GB) permite ejecucion en portatiles y equipos sin GPU dedicada de gran capacidad.
- Verificacion de presencia de elementos: uso del modo "no encontrado" para validar que un control aparece o no en una pantalla concreta.

## Benchmarks y rendimiento

Resultados sobre el subconjunto fijo de 280 elementos de DeixisBench (100 clic, 100 caja, 40 objetivo ausente, 40 arrastre). Valores en porcentaje salvo el tamano.

| Cuantizacion | Tamano texto | Parse | Click | Box IoU50 | Drag | Ausente rechazado | Falsos rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|
| bf16 (Transformers) | no disponible | 100,0 | 65,0 | 52,0 | 37,5 | 75,0 | 6,0 |
| F16 | 8,42 GB | 100,0 | 64,0 | 52,0 | 37,5 | 75,0 | 7,0 |
| Q8_0 | 4,48 GB | 100,0 | 64,0 | 51,0 | 40,0 | 75,0 | 8,0 |
| Q6_K | 3,46 GB | 100,0 | 62,0 | 52,0 | 37,5 | 75,0 | 8,0 |
| Q5_K_M | 3,09 GB | 100,0 | 64,0 | 51,0 | 40,0 | 80,0 | 7,0 |
| Q4_K_M | 2,74 GB | 100,0 | 62,0 | 49,0 | 32,5 | 77,5 | 9,0 |
| IQ4_XS | 2,57 GB | 100,0 | 61,0 | 49,0 | 37,5 | 77,5 | 10,0 |
| Q3_K_M | 2,30 GB | 100,0 | 58,0 | 48,0 | 27,5 | 67,5 | 5,0 |
| Q2_K | 1,97 GB | 2,5 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 |

La cuantizacion Q2_K queda descartada por el autor: el parse cae al 2,5 % y todas las metricas de localizacion se anulan. Las puntuaciones se obtuvieron con el proyector F16; el proyector Q8_0, mas pequeno, no se evaluo por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6-3,0 GB con Q4_K_M o IQ4_XS (pesos de texto) mas el proyector de vision F16, que anade su propio consumo no cuantificado en la tabla.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; A100 o H100 no son necesarias y solo aportarian throughput.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares; con Q3_K_M o IQ4_XS es viable incluso en equipos con poca VRAM.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` (CLI) y `llama-server` (servidor HTTP en localhost), con el fichero `mmproj` correspondiente obligatorio. No se documentan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-4B (GGUF) | 4,2B | no disponible | GUI grounding multilingue | Apache-2.0 | Hugging Face, llama.cpp |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precision de localizacion moderada: incluso en bf16, el acierto de clic es del 65 % y el IoU50 de caja del 52 %, insuficiente para automatizacion sin supervision en tareas criticas.
- El arrastre es la tarea mas debil: entre 27,5 % y 40 % segun cuantizacion.
- Tasa de falsos rechazos de hasta el 10 % en IQ4_XS: el modelo puede declarar "no encontrado" un elemento que si esta presente.
- Q2_K es inutilizable (parse del 2,5 %); no debe desplegarse.
- Requiere el fichero `mmproj` de vision junto al modelo de texto; un despliegue sin el falla.
- Idiomas limitados a los seis declarados; no se garantiza comportamiento en castellano ni en otras lenguas.
- No se documentan sesgos conocidos, riesgo de alucinacion en texto libre ni limitaciones de contexto; el modelo esta disenado para salida estructurada, no para generacion abierta.
- Licencia Apache-2.0 en el modelo de texto, permisiva para uso comercial; conviene verificar los terminos del modelo base y del proyector de vision por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/eschatialabs/Deixis-4B-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-4B
- Sitio del proyecto: https://deixisai.com
- Codigo: https://github.com/EschatiaLabs/Deixis
- Benchmark DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Coleccion de modelos: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
