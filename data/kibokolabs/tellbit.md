# kibokolabs/tellbit

## Resumen

Tellbit (identificador interno `tellbit-v1`, k = 5) es un modelo de clasificación tabular basado en árboles de decisión con boosting de gradiente (LightGBM, 300 árboles, 67 características numéricas, aproximadamente 1 MB en fichero de texto) desarrollado por Kiboko Labs. Su tarea es predecir si una sesión HTTP corresponde a un escáner de vulnerabilidades o a un bot de fuerza bruta, utilizando únicamente las primeras 5 peticiones de la sesión. No es un modelo de lenguaje: no genera texto ni razona, sino que emite una puntuación de riesgo por sesión.

La relevancia práctica del modelo reside en su formato de despliegue: se distribuye como biblioteca en C (`libtinybot`) y demonio (`tinybotd`) que leen los registros de acceso de nginx, calculan las características en tiempo real y escriben una línea JSON por sesión puntuada, sin necesidad de Python ni GPU. Está pensado para operar en modo sombra (shadow mode), registrando decisiones sin tocar el tráfico real, como evidencia para listas de bloqueo o limitación de tasa.

El modelo se entrenó sobre un único servidor con 53 sitios mayoritariamente WordPress/PHP sobre nginx, con 5.122.436 peticiones y 997.996 sesiones a lo largo de 30 días. Su alcance está deliberadamente acotado: no está validado en servidores no-nginx, detrás de CDN que enmascare IPs, ni en APIs o aplicaciones SPA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Árboles de decisión con boosting de gradiente (LightGBM), 300 árboles, 67 características numéricas |
| Parámetros totales | No disponible (modelo de árboles; no aplica el recuento de parámetros neuronales) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; la ventana de decisión es k = 5 peticiones por sesión |
| Tipos de cuantización | No aplica (modelo de árboles serializado en texto, ~1 MB) |
| Idiomas soportados | Inglés (metadatos del modelo); el modelo no procesa lenguaje natural |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero de texto LightGBM; biblioteca en C (`libtinybot`) y demonio (`tinybotd`) |

## Arquitectura y entrenamiento

Tellbit es un conjunto de 300 árboles LightGBM que opera sobre 67 características numéricas derivadas de las primeras 5 peticiones de una sesión HTTP. Las características se agrupan en: 43 de prefijo de petición (proporción de códigos de estado, métodos HTTP, clases de ruta, recuentos de bytes, tiempos), 11 `lpm_*` en las que los estados 444 y 429 se enmascaran como política local, 5 de comportamiento, 3 contadores locales por host (`h_*`, que cuentan cuántas otras sesiones del mismo host solicitaron las mismas rutas usando solo tráfico pasado en una ventana de 30 días) y 5 estadísticas globales de ruta (`g_*`) calculadas únicamente a partir de las etiquetas de entrenamiento. Quedan explícitamente excluidas de las características la clase de User-Agent, la clase de IP, el ASN, la familia de navegador y el indicador de rastreador verificado; estos campos se emplean solo para el etiquetado.

El entrenamiento se realizó sobre un servidor compartido (Servidor A) con 53 sitios, 5.122.436 peticiones y 997.996 sesiones en 30 días, de las cuales 90.106 tenían al menos 5 peticiones. Las etiquetas son retrospectivas (v6), generadas por reglas aplicadas a la sesión completa: rutas sensibles, avalanchas de POST de inicio de sesión, proporciones de 404 y PHP-404, User-Agents de escáneres conocidos, redes de centro de datos, etc. La clase "buena" incluye humanos y rastreadores verificados; los bots declarados y las sesiones `ex_human` nunca se usan para entrenamiento ni como negativos. Las sesiones que no activan ninguna regla quedan sin etiquetar y se excluyen. La validación en el Servidor A es fuera de pliegue (out-of-fold) agrupada por host en 5 pliegues, de modo que ningún sitio se puntúa con un modelo entrenado sobre su propio tráfico. Una consecuencia relevante es que el modelo aprende en parte las reglas subyacentes del etiquetado, no una verdad humana directa.

## Capacidades

- Clasificación binaria de sesiones HTTP como bot malicioso (escáner o fuerza bruta) o tráfico legítimo, con una puntuación continua.
- Decisión temprana con solo 5 peticiones por sesión; las sesiones de menos de 5 peticiones no reciben decisión.
- Dos puntos de operación calibrados: `flag` (puntuación ≥ 0,9579, tasa de falsos positivos del 0,1 %) y `watch` (puntuación ≥ 0,3754, tasa de falsos positivos del 1 %).
- Cálculo de características en tiempo real a partir de líneas de registro de acceso de nginx con los campos `$host`, `$remote_addr`, `$time_local`, `$request`, `$status`, `$body_bytes_sent`, `$http_referer`, `$http_user_agent` y, opcionalmente, `$request_time` / `$upstream_response_time`.
- Definición de sesión como tupla `(host, IP de cliente, User-Agent)` con un tiempo de inactividad de 1.800 segundos.
- Salida en JSON por sesión con host, marcas de tiempo de la primera y k-ésima petición, desplazamiento de bytes de la k-ésima línea, hash salado del actor, indicador `declared_bot`, `score` y `level`.
- Minimización de datos: `decisions.jsonl` no contiene IPs, User-Agents ni rutas URL; las IPs solo se escriben en el registro de acciones opcional (`--action-log`, desactivado por defecto).
- No requiere Python ni GPU; funciona como biblioteca C y demonio.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio; no es un modelo generativo.

## Casos de uso

- Triaje temprano de tráfico web en servidores nginx: el demonio puntúa cada sesión tras 5 peticiones y permite priorizar la revisión manual de las sesiones marcadas como `flag` antes de aplicar bloqueos.
- Evidencia en modo sombra para listas de bloqueo y limitación de tasa: durante un periodo de observación, el demonio solo registra decisiones en `decisions.jsonl`, lo que permite medir falsos positivos sobre tráfico real antes de activar cualquier acción.
- Detección de avalanchas de fuerza bruta en formularios de inicio de sesión: las características de proporción de POST y rutas sensibles capturan los patrones de fuerza bruta en las primeras peticiones, adecuado para sitios WordPress/PHP.
- Detección de escáneres de vulnerabilidades: los códigos de estado, las clases de ruta y las proporciones de 404 y PHP-404 identifican el reconocimiento típico de escáneres en pocas peticiones.
- Investigación en seguridad web: el modelo y sus 67 características documentadas sirven como base reproducible para estudiar detección temprana de bots en registros de acceso reales.
- Integración en pipelines de respuesta automatizada con supervisión humana: la salida JSON con nivel `flag`/`watch`/`none` puede alimentar sistemas de alerta o de limitación de tasa, siempre con revisión de los casos marcados.
- Análisis forense posterior a un incidente: el desplazamiento de bytes de la k-ésima línea de registro permite localizar exactamente el punto de decisión en el fichero de acceso.

## Benchmarks y rendimiento

Resultados en el Servidor A (servidor de entrenamiento, k = 5, fuera de pliegue, contadores locales por host simulados en línea con solo tráfico pasado):

| Punto de operación | Tasa de falsos positivos | Recall (todas las sesiones malas) | IC 95 % |
|---|---|---|---|
| @1 % | 0,999 % (273 FP) | 98,6 % | No disponible |
| @0,1 % | 0,099 % (27 FP) | 94,0 % | [89,4 %, 97,5 %] |

Resultados en el Servidor B (servidor de retención, sin reentrenamiento, umbrales fijados en el Servidor A):

| Punto de operación | Tasa de falsos positivos | Recall | IC 95 % (recall) | Proporción de bots declarados marcados | Proporción de sesiones ex-human marcadas |
|---|---|---|---|---|---|
| @1 % | 0,296 % (31 FP de 10.484 buenas) | 95,4 % | [94,1 %, 96,5 %] | 16,9 % | 1,99 % |
| @0,1 % | 0,019 % (2 FP) | 90,3 % | [88,5 %, 92,0 %] | 1,2 % | 0,59 % |

Comparación con la línea base de solo reglas, a k = 5 y 0,1 % de falsos positivos: 75,0 % de recall en el Servidor A y 79,8 % en el Servidor B. En el Servidor B, con 0,1 % de falsos positivos, el recall baja al 67,2 % con k = 3 y sube al 94,2 % con k = 10. El Servidor B contiene pocas sesiones buenas, por lo que el 0,1 % de falsos positivos corresponde solo a 2 sesiones y el intervalo de incertidumbre es amplio. El límite por defecto de 3.000 rutas rastreadas por host acota el impacto en memoria.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es un fichero de texto de aproximadamente 1 MB y se ejecuta en CPU.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier GPU de consumo: sí, pero es irrelevante porque no usa aceleración gráfica.
- CPU: cualquier procesador capaz de ejecutar la biblioteca C `libtinybot` y el demonio `tinybotd`; no se especifican requisitos mínimos en la información disponible.
- Opciones de despliegue: biblioteca C `libtinybot` y demonio `tinybotd` integrados con los registros de acceso de nginx; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Memoria: el límite por defecto de 3.000 rutas rastreadas por host acota el consumo, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tellbit | LightGBM, 300 árboles, 67 características | Primeras 5 peticiones HTTP | Apache 2.0 | Hugging Face (kibokolabs/tellbit) |
| Línea base de solo reglas (referencia interna del autor) | Reglas heurísticas | Sesión completa o parcial | No aplica | No distribuida públicamente |
| Alternativas de detección de bots basadas en aprendizaje automático | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar con la línea base de reglas del propio autor, que obtiene 75,0 % y 79,8 % de recall a 0,1 % de falsos positivos en los servidores A y B respectivamente, frente al 94,0 % y 90,3 % de Tellbit. No se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- No apto para bloqueo automático sin revisión de los casos marcados; el uso previsto es el triaje y la evidencia en modo sombra.
- No puntúa peticiones individuales ni sesiones de menos de 5 peticiones; en esos casos no se toma decisión.
- No validado en servidores que no sean nginx, detrás de CDN que enmascaren IPs de cliente, en APIs o SPA, ni en sitios que no sean mayoritariamente WordPress/PHP.
- Las etiquetas de entrenamiento son retrospectivas y derivadas de reglas, no verdad humana; el modelo aprende en parte esas reglas y puede heredar sus sesgos y puntos ciegos.
- Riesgo de falsos positivos sobre sesiones `ex_human` (visitantes que parecen navegadores normales pero que las reglas de etiquetado sacaron de la clase humana): 1,99 % marcadas a 1 % de falsos positivos y 0,59 % a 0,1 % en el Servidor B.
- El punto de 0,1 % de falsos positivos en el Servidor B se apoya en solo 2 sesiones, con intervalo de confianza amplio; las cifras de ese punto deben interpretarse con cautela.
- El recall depende de la ventana k: cae al 67,2 % con k = 3 y sube al 94,2 % con k = 10 en el Servidor B a 0,1 % de falsos positivos.
- El modelo está entrenado sobre un único servidor; la generalización a otros entornos no está garantizada más allá de los dos servidores de retención evaluados.
- El límite de 3.000 rutas rastreadas por host puede afectar a la precisión de las características `h_*` en hosts con gran diversidad de rutas.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantía ni soporte; el autor no documenta compromisos de mantenimiento.
- El modelo no identifica individuos y su salida evita IPs, User-Agents y rutas, pero el registro de acciones opcional sí escribe IPs si se activa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kibokolabs/tellbit
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
