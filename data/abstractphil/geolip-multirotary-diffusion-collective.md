# AbstractPhil/geolip-multirotary-diffusion-collective

## Resumen

`geolip-multirotary-diffusion-collective` es un repositorio de investigación publicado por el usuario AbstractPhil en Hugging Face, etiquetado con `diffusers`, `safetensors`, `diffusion`, `flow-matching`, `mixture-of-experts` y `rotary-position-embedding`. No es un modelo entrenado y listo para producción, sino un registro experimental de prototipos de denoisers de difusión construidos como un "colectivo": un tronco compartido, un ancla espectral en forma cerrada y varios miembros (expertos) con dirección y propósito declarados. El propio autor indica explícitamente que "no es un modelo publicado".

La model card documenta hallazgos empíricos sobre mecanismos de arquitectura: dónde debe ubicarse la profundidad (tronco compartido frente a miembros paralelos), si las tablas rotatorias bastan para repartir el trabajo entre miembros (concluye que no, que hace falta filtrar la salida por banda), cuándo ayuda el ancla espectral y cómo añadir expansiones en el tronco. El entrenamiento emplea flow matching en todo el sistema, con el objetivo `picture - noise` y `t = 0` como ruido puro.

El repositorio ocupa 81,0 GB y su model card incluye además un aviso del autor sobre una deriva del proyecto atribuida a asistentes de código, indicando que la línea de investigación está en pausa. No hay licencia declarada, ni idiomas, ni pipeline asignado, ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser de difusión con flow matching; tronco compartido (body) + ancla espectral en forma cerrada + miembros/ expertos con dirección (bandas de frecuencia, ventanas de ruido, grupos de clase) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la model card describe miembros con gate por dirección, pero no cuantifica parámetros) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (etiqueta del repositorio); tamaño del repo 81,0 GB |

Otros metadatos del repositorio: ID `AbstractPhil/geolip-multirotary-diffusion-collective`, librería `diffusers`, creado el 2026-11-21, actualizado el 2026-11-28, 0 descargas y 0 likes.

## Arquitectura y entrenamiento

La formulación descrita en la model card es:

- `a = anchor(z_t, t)`: ancla espectral en forma cerrada, sin ningún parámetro entrenado, calculada a partir del espectro de potencia medido.
- `h = body(embed([z_t, a]), t, class)`: el tronco lee tanto los tokens ruidosos como la respuesta del ancla.
- `v_hat = a + body_out(h) + Σ_m gate_m(t, class) * keep_band_m[ member_m(h, t, class) ]`: la salida suma el ancla, la salida del tronco y la contribución de cada miembro filtrada a su banda y ponderada por un gate calculado a partir de la dirección.

El entrenamiento usa flow matching con interpolación `z_t = (1 - t) * noise + t * picture`, objetivo `picture - noise` y `t = 0` como ruido puro. Los miembros se clasifican por dirección: miembros de frecuencia (una banda de longitudes de onda, con atención que porta un peldaño de una escalera rotatoria y salida filtrada a su banda), miembros de ruido (activos dentro de su ventana de `t`, exactamente cero fuera) y miembros de contenido (un grupo de clase). Las expansiones se añaden a un colectivo ya entrenado y se entrenan en solitario sobre una celda (banda x etapa).

Hallazgos reportados por el autor: la profundidad rinde mejor en un tronco compartido (0,3605 en fila, 0,3632 como tronco profundo con miembros de banda como última capa fina, 0,3712 como tronco superficial con miembros paralelos de dos bloques, que pierde incluso frente a cuatro bloques simples); el tronco profundo colectivo se queda un 0,8 % por detrás del modelo simple tras cuadruplicar el entrenamiento. Las tablas rotatorias por sí solas no reparten el trabajo: hace falta filtrar la salida por banda, y con ese filtrado apagar todos los miembros cuesta exactamente la suma de apagar cada uno (1,0000000), con un 0,7 % de pérdida en un tronco profundo. El ancla en forma cerrada aporta el 81,5 % de la ganancia de un modelo entrenado frente a no predecir nada, pero solo ayuda si el modelo la lee; añadida a la salida sin ser vista perjudicó al colectivo. Una expansión de tres bloques en el tronco, silenciosa al nacer, gana 1,7 veces lo que nueve miembros de banda añadidos en paralelo, y puede retirarse exactamente. La incertidumbre se estima con seis semillas de la base y una desviación estándar de 0,0014; el autor califica varias diferencias pequeñas (0,001 a 0,003) como sugerentes y no concluyentes.

## Capacidades

- Generación de imágenes mediante difusión con flow matching (denoising de un campo ruidoso condicionado por clase y nivel de ruido).
- Condicionamiento por clase y por nivel de ruido `t`, con miembros de contenido y miembros de ruido direccionables.
- Descomposición espectral por bandas de frecuencia mediante miembros de frecuencia con atención rotatoria y filtrado de salida por banda.
- Gates deterministas calculados a partir de la dirección, con apagado exacto fuera de la dirección asignada.
- Ancla espectral en forma cerrada sin parámetros entrenados, que actúa como línea base física del colectivo.
- Expansión modular: añadir bloques al tronco o miembros nuevos y entrenarlos de forma aislada, con posibilidad de retirarlos exactamente.
- No se documentan capacidades de texto, código, matemáticas, tool calling, agentes, multilingüismo, visión ni audio.

## Casos de uso

- Investigación sobre arquitecturas de difusión: el repositorio sirve como banco de pruebas reproducible para comparar dónde ubicar la profundidad (tronco compartido frente a miembros paralelos) antes de escalar un modelo de generación de imágenes.
- Estudio de mezclas de expertos con dirección: los miembros de banda, ruido y contenido permiten medir la contribución marginal de cada experto apagándolo y comparando la pérdida, útil para diseñar sistemas MoE interpretables.
- Análisis de atención rotatoria: los experimentos con escaleras rotatorias y filtrado por banda sirven para evaluar si las tablas rotatorias reparten el trabajo entre cabezas o si hace falta filtrar la salida.
- Línea base física para denoising: el ancla espectral en forma cerrada puede usarse como referencia cuantitativa (81,5 % de la ganancia de un modelo entrenado) al evaluar nuevos denoisers.
- Crecimiento modular de modelos: la técnica de expansión en el tronco (tres bloques silenciosos al nacer, retirables exactamente) es aplicable a experimentos de crecimiento de capacidad sin reentrenar desde cero.
- Reproducción de resultados experimentales: los ficheros de resultados, logs de entrenamiento y hojas de muestras del repositorio permiten replicar los hallazgos sobre forma del tronco, ancla y expansiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de pérdida de los experimentos (por ejemplo, 0,3605 / 0,3632 / 0,3712 según la forma del tronco, y una desviación estándar de 0,0014 sobre seis semillas), sin comparación con modelos públicos de difusión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 81,0 GB, lo que sugiere pesos de gran tamaño, pero no se detalla el desglose por checkpoint ni el tamaño de cada experimento.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio está etiquetado con la librería `diffusers` y formato `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un denoiser de difusión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no compara el sistema con modelos públicos de difusión ni con arquitecturas MoE de referencia; las únicas comparaciones son internas (tronco profundo frente a tronco superficial, miembros de banda frente a bloques simples, ancla sola frente a modelo entrenado).

## Limitaciones y advertencias

- No es un modelo publicado: el autor lo describe como un registro de investigación con prototipos pequeños y rápidos, no apto para uso en producción.
- Licencia no declarada: sin licencia explícita no hay autorización clara para uso comercial ni para redistribución.
- Sin idiomas ni pipeline declarados: no hay información sobre entradas, salidas o modalidades soportadas más allá de la descripción de difusión.
- El proyecto está en pausa según la model card, y el autor advierte de una deriva de la línea de investigación atribuida a asistentes de código, con partes del sistema multirotatorio y de direccionamiento eliminadas en redirecciones sucesivas.
- Varios hallazgos son de magnitud pequeña (diferencias de 0,001 a 0,003) y el propio autor los califica como sugerentes y no concluyentes; las igualdades de exactitud son igualdades hasta redondeo, no estadística.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de sobreinterpretar resultados experimentales preliminares.
- No hay datos de sesgos, cobertura lingüística ni evaluación externa.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/geolip-multirotary-diffusion-collective
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
