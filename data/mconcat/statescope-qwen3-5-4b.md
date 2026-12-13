# mconcat/statescope-qwen3.5-4b

## Resumen

Statescope Qwen3.5-4B es un conjunto de diccionarios de interpretabilidad por capa (per-layer dictionaries) construido sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo generativo nuevo, sino un artefacto de analisis que descompone el flujo residual y la salida de la capa MLP de cada una de las 32 capas del transformer en unidades interpretables: grupos de direcciones aprendidas (frames) y transformaciones lineales de bajo rango con puertas (gates). Lo desarrolla el autor mconcat y se publica bajo licencia MIT.

El conjunto permite reconstruir activaciones internas a partir de codigos compactos, inspeccionar que grupos y transformaciones se activan ante un token concreto y editar esos codigos o puertas para decodificar de vuelta a vectores. De este modo habilita experimentos de interpretabilidad mecanistica y de control de comportamiento mediante edicion de estados internos, sin reentrenar el modelo.

Es relevante ahora porque demuestra intervenciones dirigidas sobre el flujo residual con efectos medibles en tareas concretas (validacion de entradas en Python, finalizacion de reglas, comparacion de digitos, reglas ABA/ABB), y porque publica el codigo de lectura junto con los pesos, lo que facilita reproducir y extender el analisis a otras capas o modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diccionarios de interpretabilidad sobre transformer Qwen3.5-4B (32 capas); frame de 4 direcciones por grupo en el flujo residual y transformaciones lineales de bajo rango con puerta en la MLP |
| Parametros totales | no disponible (el modelo base es de 4B; los diccionarios no se expresan en parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y ficheros de configuracion (192 ficheros de pesos y config para 32 capas, mas MANIFEST.json) |

## Arquitectura y entrenamiento

El artefacto se compone de dos diccionarios por capa. El diccionario de estado reconstruye el flujo residual mediante unos pocos grupos activos; cada grupo es un conjunto de cuatro direcciones aprendidas seleccionadas conjuntamente que forman su frame, y las cuatro coordenadas de un token en ese frame constituyen su codigo. El diccionario de MLP reconstruye la salida de la capa como suma de transformaciones, operaciones lineales de bajo rango sobre la entrada; cada transformacion tiene una puerta que se abre cuando una lectura a lo largo de una direccion de entrada supera un umbral aprendido, y esa puerta escala la escritura de la transformacion.

El paquete cubre las 32 capas del modelo base e incluye un lector en Python (StateVocab, PublicMolt, capture) que captura resid_mid, mlp_out y resid_post y permite reconstruir activaciones, inspeccionar puertas y decodificar ediciones. La model card no detalla el procedimiento de entrenamiento de los diccionarios ni el volumen de datos utilizado; solo referencia tres articulos (arXiv 2505.21364, 2502.20332 y 2611.13270) y un estudio de conteo de lineas sobre el conjunto de Qwen3.5-0.8B. No se documenta RLHF ni DPO, ya que no se trata de un modelo entrenado por preferencias.

## Capacidades

- Inspeccion de grupos activos sobre un token y reconstruccion de su activacion interna en resid_mid, resid_post y mlp_out.
- Inspeccion de que transformaciones de la MLP se disparan y que aporta cada una a la salida de la capa.
- Edicion del codigo de un grupo (sus coordenadas) o de la puerta de una transformacion, con decodificacion de vuelta a vectores.
- Intervencion sobre el flujo residual en posiciones y capas concretas para modular el comportamiento generado del modelo base.
- Analisis de circuitos: identificacion de direcciones que codifican reglas (ABA/ABB), comparaciones de digitos y relaciones semanticas entre palabras.
- Reconstruccion fiel de la contribucion de la MLP (0,89 de la contribucion propia de la MLP en una comparacion de JavaScript trazada a mano, en la capa 7).
- No incluye capacidades generativas propias: hereda las del modelo base Qwen3.5-4B cuando se usa junto con el.

## Casos de uso

- Validacion de entradas en codigo generado: proyectar la diferencia media de estado entre prompts de validacion y neutrales en el frame del grupo 2879 en resid_post.10 eleva la presencia de `raise` o `isinstance` del 31,9 % al 48,6 % con dosis media y al 72,7 % con dosis doble, y la rejection de entradas de tipo incorrecto del 5,3 % al 51,0 % con dosis doble.
- Investigacion de reglas abstractas: dos direcciones del grupo 12487 en la capa 15 rastrean si una palabra se repite y cual se repite en tareas ABA/ABB; mover el estado hacia la otra regla reproduce entre 0,24 y 0,39 de la diferencia media no editada dentro de cuatro frames.
- Estudio de comparaciones numericas: el grupo 9719 en resid_mid.7 separa digitos menor, igual y mayor en la misma posicion de lineas sucesivas, con transformaciones 357 y 472 cuyas lecturas tienen coseno -0,90 dentro del frame del grupo.
- Analisis de sesgo semantico: mover una coordenada del grupo 15417 en resid_post.27 de "vital" hacia "fatal", "deadly", "lethal" o "mortal" desplaza el log ratio hacia el conjunto asociado a palabras de muerte en los 24 pares, con +1,41 nats de media.
- Mejora de finalizacion de reglas en Python: desplazar el estado dentro del frame del grupo 9167 en resid_mid.27 eleva la tasa de regla correcta de 0,516 a 0,773 en 24 familias de reglas no vistas.
- Auditoria de mecanismos internos: reconstruir la salida de la MLP capa a capa para verificar que transformaciones explican una decision concreta, como en la comparacion de JavaScript donde la reconstruccion captura 0,89 de la contribucion de la MLP.
- Docencia y divulgacion de interpretabilidad: el lector en Python y la descarga por capas (1,25 GiB de estado y 4,0 GiB de MLP por capa) permiten montar practicas reproducibles sobre una sola capa sin descargar el conjunto completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de intervenciones concretas, recogidas en la tabla siguiente.

| Medida (validacion de entradas, grupo 2879, resid_post.10) | Sin edicion | Dosis media | Dosis doble |
|---|---:|---:|---:|
| El codigo contiene `raise` o `isinstance` | 31,9 % [21,8; 42,6] | 48,6 % [37,5; 59,3] | 72,7 % [63,9; 81,0] |
| Entradas de tipo incorrecto rechazadas | 5,3 % | 12,4 % | 51,0 % |
| Entradas de valor incorrecto rechazadas | 56,9 % | 84,6 % | 94,0 % |
| Funciones que pasan todos los casos validos | 94,4 % | 90,7 % | 88,9 % |

Con la instruccion escrita en el prompt, el 67,1 % de las funciones pasaron todos los casos validos. En otras dos frases neutrales, la misma edicion aumento la fraccion con `raise` o `isinstance` en +4,2 y +6,5 puntos porcentuales con dosis media y en +28,7 y +14,8 puntos con dosis doble.

## Requisitos de hardware

- VRAM estimada: el modelo base en bfloat16 junto con los dos diccionarios de una capa necesito mas de 14 GiB de memoria de GPU en las pruebas del autor.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU con al menos 14 GiB libres para el ejemplo de una capa con el modelo base en bfloat16.
- Cabe en GPU de consumo: si, siempre que dispongan de mas de 14 GiB (por ejemplo, gamas altas con 16 GiB o mas); no se confirma para tarjetas de 8 o 12 GiB.
- Despliegue: el lector se usa desde Python con transformers y el paquete statescope (`pip install -e '.[model]'`); la descarga se hace con `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: descarga completa de unos 168 GiB (180 GB); una sola capa ocupa 1,25 GiB de estado y 4,0 GiB de MLP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye conjuntos de diccionarios comparables de otros autores ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: sin el modelo base Qwen3.5-4B no produce texto; su utilidad es el analisis y la edicion de estados internos.
- Los resultados de intervencion son especificos de capa, posicion, grupo y frase; la propia model card muestra variacion entre frases neutrales (+4,2 a +28,7 puntos porcentuales), por lo que no deben extrapolarse sin replicacion.
- La edicion a dosis doble mejora el rechazo de entradas invalidas pero reduce las funciones que pasan todos los casos validos (de 94,4 % a 88,9 %), lo que indica un compromiso entre robustez y correccion.
- La model card no documenta sesgos del modelo base, riesgos de alucinacion, cobertura de idiomas ni limitaciones de contexto; esos aspectos deben evaluarse sobre Qwen3.5-4B.
- Solo se publican diccionarios para Qwen3.5-4B; los conjuntos para otros modelos estan planificados pero no disponibles.
- El volumen del repositorio (180,5 GB) y la necesidad de mas de 14 GiB de VRAM limitan su uso a entornos con recursos suficientes; la descarga por capas mitiga parcialmente este coste.
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrece ninguna garantia sobre la idoneidad de las intervenciones en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mconcat/statescope-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Codigo del lector: https://github.com/mconcat/statescope
- Estudio de conteo de lineas en el conjunto de Qwen3.5-0.8B: https://statescope.ai/#example
- Articulo arXiv 2505.21364: https://arxiv.org/abs/2505.21364
- Articulo arXiv 2502.20332: https://arxiv.org/abs/2502.20332
- Articulo arXiv 2611.13270: https://arxiv.org/abs/2611.13270
