# kibokolabs/tellbit

## Resumen

Tellbit (`tellbit-v1`, k = 5) es un modelo de clasificación tabular basado en árboles de decisión con boosting de gradiente (LightGBM, 300 árboles, 67 características numéricas) desarrollado por kibokolabs. Predice si una sesión HTTP corresponde a un escáner de vulnerabilidades o a un bot de fuerza bruta a partir de sus **primeras 5 peticiones**, y está pensado para funcionar sin Python ni GPU: una biblioteca en C (`libtinybot`) y un demonio (`tinybotd`) leen los logs de acceso de nginx, calculan las características al vuelo y escriben una línea JSON con una puntuación por sesión.

El modelo no es un LLM ni una red neuronal: es un clasificador tabular ligero (aproximadamente 1 MB en texto) orientado a seguridad web. Su relevancia radica en que permite triaje temprano de tráfico sospechoso con un coste computacional mínimo, ejecutándose en el propio servidor web y en modo sombra (shadow mode), donde el demonio solo registra decisiones y nunca modifica el tráfico en producción.

La evaluación se realizó sobre un servidor de entrenamiento (out-of-fold, agrupado por sitio) y dos servidores de retención sin reentrenamiento. Los puntos de operación publicados para k = 5 son `flag` (puntuación >= 0,9579, con 0,1 % de falsos positivos en datos de calibración) y `watch` (puntuación >= 0,3754, con 1 % de falsos positivos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Árboles de decisión con boosting de gradiente (LightGBM), 300 árboles |
| Parametros totales | No aplica en el sentido habitual; 300 árboles, 67 características numéricas, ~1 MB en fichero de texto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre sesiones de 5 o más peticiones; ventana k = 5 por defecto) |
| Tipos de cuantizacion | No aplica (modelo tabular de árboles; no se publican formatos cuantizados) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero de texto de LightGBM (~1 MB); distribución como biblioteca C (`libtinybot`) y demonio (`tinybotd`) |

## Arquitectura y entrenamiento

Tellbit emplea un modelo de árboles de decisión con boosting de gradiente implementado en LightGBM, con 300 árboles y 67 características numéricas derivadas de los logs de acceso de nginx. Las características se dividen en 43 de prefijo de petición (proporciones de códigos de estado, métodos HTTP, clases de ruta, recuentos de bytes, tiempos, etc.), 11 características `lpm_*` donde los estados 444 y 429 se enmascaran como política local, 5 características de comportamiento, 3 contadores locales por host (`h_*`, calculados con tráfico pasado en una ventana de 30 días) y 5 estadísticas globales de rutas (`g_*`, calculadas solo con etiquetas de entrenamiento). Quedan excluidas de las características el User-Agent, la clase de IP, el ASN, la familia de navegador y el indicador de crawler verificado, que se usan únicamente para etiquetado.

El conjunto de entrenamiento principal (Servidor A) procede de un servidor compartido con 53 sitios mayoritariamente WordPress/PHP sobre nginx, con 30 días de datos: 5.122.436 peticiones y 997.996 sesiones, de las cuales 90.106 tienen al menos 5 peticiones. Las etiquetas son etiquetas retrospectivas (v6) generadas por reglas aplicadas a la sesión completa (rutas sensibles, inundaciones de POST de login, proporciones de 404 y PHP-404, User-Agents de escáner conocidos, redes de centro de datos, etc.). La clase "buena" la forman humanos y crawlers verificados; los bots declarados y las sesiones `ex_human` nunca se usan para entrenamiento ni como negativos. Las sesiones que no activan ninguna regla quedan sin etiquetar y se excluyen. La validación cruzada es out-of-fold agrupada por host (5 pliegues entre sitios), de modo que ningún sitio se puntúa con un modelo entrenado con su propio tráfico.

## Capacidades

- Clasificación binaria de sesiones HTTP como bot (escáner de vulnerabilidades o fuerza bruta) o tráfico legítimo a partir de las primeras 5 peticiones.
- Extracción de características al vuelo desde logs de acceso de nginx, sin Python ni GPU.
- Dos puntos de operación calibrados (`flag` y `watch`) con tasas de falsos positivos controladas (0,1 % y 1 % en datos de calibración).
- Ejecución en modo sombra: registro de decisiones sin intervenir el tráfico en vivo.
- Salida en JSON por línea (`decisions.jsonl`) con hash salado de origen (`actor`), `declared_bot`, `score` y `level`, sin IP ni User-Agent en bruto.
- Registro opcional de acciones (`--action-log`, desactivado por defecto) que sí puede incluir IPs.
- Contadores locales por host (`h_*`) con ventana de 30 días y límite por defecto de 3.000 rutas rastreadas por host.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: es exclusivamente un clasificador tabular.
- Soporte multilingüe no aplicable; el modelo está etiquetado solo para inglés.

## Casos de uso

- Triaje temprano de tráfico en servidores nginx: el demonio lee los logs de acceso y puntúa cada sesión a partir de sus primeras 5 peticiones, permitiendo priorizar sesiones sospechosas antes de que completen un ataque de fuerza bruta o un escaneo de rutas sensibles.
- Evidencia en modo sombra para listas de bloqueo: al ejecutarse en shadow mode, el modelo registra decisiones sin tocar el tráfico, de modo que el equipo de seguridad puede revisar los casos marcados (`flag`) y construir listas de bloqueo o reglas de limitación de tasa con datos reales.
- Detección de inundaciones de POST de login: las características de prefijo capturan proporciones de métodos HTTP y códigos de estado, lo que permite identificar sesiones que concentran peticiones POST a rutas de login en sus primeros 5 accesos.
- Monitorización de escaneos de rutas sensibles: las estadísticas globales de rutas (`g_*`) y los contadores locales por host (`h_*`) ayudan a detectar sesiones que solicitan rutas poco frecuentes o sensibles en un sitio WordPress/PHP concreto.
- Despliegue en servidores con recursos limitados: al ser una biblioteca C de ~1 MB sin dependencia de Python ni GPU, puede integrarse en servidores web modestos donde no es viable ejecutar modelos de aprendizaje profundo.
- Investigación en detección de bots: el modelo y su metodología (etiquetas retrospectivas por reglas, validación agrupada por host, evaluación en servidores de retención) sirven como referencia reproducible para estudiar clasificación temprana de sesiones HTTP.
- Filtrado previo en pipelines de seguridad: las puntuaciones `watch` y `flag` pueden alimentar sistemas de limitación de tasa o de revisión manual, dejando la decisión final de bloqueo a un humano o a una regla posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación interna; nombres de sitios de clientes omitidos):

Servidor A (servidor de entrenamiento, k = 5, out-of-fold):

| Punto de operación | FPR | Recall (todas las sesiones malas) | IC 95 % |
|---|---|---|---|
| @1 % | 0,999 % (273 FP) | 98,6 % | - |
| @0,1 % | 0,099 % (27 FP) | 94,0 % | [89,4 %, 97,5 %] |

Servidor B (servidor de retención, sin reentrenamiento, umbrales fijados en Servidor A):

| Punto de operación | FPR | Recall | IC 95 % (recall) | Bots declarados marcados | Sesiones ex-human marcadas |
|---|---|---|---|---|---|
| @1 % | 0,296 % (31 FP de 10.484 buenas) | 95,4 % | [94,1 %, 96,5 %] | 16,9 % | 1,99 % |
| @0,1 % | 0,019 % (2 FP) | 90,3 % | [88,5 %, 92,0 %] | 1,2 % | 0,59 % |

Comparación con línea base y tamaño de ventana:

| Configuración | Servidor A | Servidor B |
|---|---|---|
| Línea base solo reglas, k = 5, @0,1 % FPR | 75,0 % recall | 79,8 % recall |
| Tellbit, k = 3, @0,1 % FPR | No disponible | 67,2 % recall |
| Tellbit, k = 10, @0,1 % FPR | No disponible | 94,2 % recall |

Advertencia de tamaño de muestra: el Servidor B tiene relativamente pocas sesiones buenas, por lo que un FPR del 0,1 % corresponde a solo 2 sesiones y produce un intervalo de incertidumbre más amplio.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es un fichero de texto LightGBM de ~1 MB y se ejecuta en CPU.
- GPU recomendadas: no aplica (no se necesita GPU).
- Cabe en cualquier CPU de servidor web; el consumo de memoria está dominado por el límite por defecto de 3.000 rutas rastreadas por host y por los contadores locales con ventana de 30 días.
- Opciones de despliegue: biblioteca C (`libtinybot`) y demonio (`tinybotd`) que leen logs de acceso de nginx; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo tabular de LightGBM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. La model card solo incluye una línea base de reglas (sin modelo) como referencia: a k = 5 y @0,1 % FPR, la línea base de reglas alcanza 75,0 % de recall en el Servidor A y 79,8 % en el Servidor B, frente al 94,0 % y 90,3 % de Tellbit respectivamente.

## Limitaciones y advertencias

- No está pensado para bloqueo automático sin revisión de los casos marcados.
- No puntúa peticiones individuales ni sesiones de menos de 5 peticiones (no emite decisión).
- No está validado en servidores que no sean nginx, en servidores detrás de CDN que enmascara IPs de cliente, en APIs o SPAs, ni en sitios que no sean mayoritariamente WordPress/PHP.
- Las etiquetas de entrenamiento son retrospectivas y derivadas de reglas, no verdad humana; el modelo aprende en parte las reglas subyacentes de etiquetado.
- Las sesiones `ex_human` (que parecen visitantes normales pero fueron sacadas de la clase humana por reglas como red de centro de datos, relay de privacidad con navegador no Safari, versión de navegador antigua, perfilador de metadatos o petición de ruta de dominio externo) se marcan ocasionalmente: 1,99 % a @1 % FPR y 0,59 % a @0,1 % FPR en el Servidor B.
- En el Servidor B, el FPR del 0,1 % se apoya en solo 2 sesiones buenas, con intervalo de confianza amplio.
- El rendimiento cae a 67,2 % de recall con k = 3 en el Servidor B; no se recomienda reducir la ventana por debajo de 5 peticiones.
- El modelo está etiquetado solo para inglés; no se documenta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni condiciones adicionales específicas del proyecto.
- El fichero `decisions.jsonl` no contiene IPs, User-Agent ni rutas en bruto; las IPs solo se escriben en el registro opcional de acciones (`--action-log`, desactivado por defecto), lo que debe tenerse en cuenta por privacidad y cumplimiento.
- No está destinado a identificar individuos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kibokolabs/tellbit
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
