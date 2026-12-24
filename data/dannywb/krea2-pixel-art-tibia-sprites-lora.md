# dannywb/krea2-pixel-art-tibia-sprites-lora

## Resumen

`krea2-pixel-art-tibia-sprites-lora` es una suite de 11 adaptadores LoRA desarrollada por el usuario `dannywb` sobre el modelo base `krea/Krea-2-Turbo`, orientada a la generación de spritesheets de pixel art animado con proyección oblicua de 45 grados (estilo del MMORPG Tibia). Cada hoja produce 36 fotogramas: 4 direcciones (`South`, `West`, `East`, `North`) combinando 1 fotograma de reposo y un ciclo de caminado de 8 fotogramas, con fondo RGBA transparente y contornos oscuros de 1 píxel.

El paquete cubre familias de personajes y criaturas: bípedos jugador, héroes grandes, monstruos bípedos, cuadrúpedos, arácnidos e insectos, dragones y exóticos (experimental) y criaturas pequeñas en 32×32 (experimental). A diferencia de un LoRA aislado, el repositorio incluye un estudio web y una CLI (`studio/tibia_sprites_studio.py`, `inference.py`) que ejecutan un pipeline en dos etapas: extracción de rejilla de píxeles 8× sobre transparencia, transposición diagonal exacta `x ↔ y` para derivar las vistas `East` y `West`, y conmutación en caliente del adaptador de animación en menos de 50 ms.

Su relevancia actual es acotada pero específica: el autor declara los adaptadores como experimentales y advierte de que no todos los prompts o semillas producen buenos resultados, especialmente en `dragons_exotics` y `small_critters32`. El repositorio ocupa 4,7 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre el modelo de difusion base `krea/Krea-2-Turbo` (text-to-image) |
| Parametros totales | No disponible (el repositorio no desglosa el numero de parametros de los LoRA) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `krea-2-community-license` (licencia comunitaria de Krea-2, con enlace al PDF en la model card) |
| Formato de pesos | `safetensors` (adaptadores LoRA individuales en el directorio `weights/`) |

Otros datos del repositorio: tamano de 4,7 GB, libreria `diffusers`, pipeline `text-to-image`, relacion respecto al modelo base `adapter`, creado y actualizado el 16 de diciembre de 2026.

## Arquitectura y entrenamiento

El componente entrenable son adaptadores LoRA (Low-Rank Adaptation) que se aplican sobre `krea/Krea-2-Turbo`, un modelo de difusion para generacion de imagenes a partir de texto. El autor distribuye 11 adaptadores repartidos en siete familias de preset, cada una dividida en dos etapas: un LoRA de "turnaround" de 2 direcciones (etapa 1) y un LoRA de ciclo de caminado de 8 fotogramas (etapa 2). La familia `big_hero` usa una mezcla de dos LoRA (0,40 x `tibia64_player_bipeds_2dir` + 0,70 x `tibia64_biped_monsters_2dir_v2`) y `small_critters32` genera los 36 fotogramas de una sola pasada sin etapa 2.

No se publican detalles de entrenamiento en la informacion disponible: ni numero de imagenes, ni composicion del dataset, ni hiperparametros, ni si hubo ajuste por refuerzo. La innovacion tecnica destacada es el pipeline de inferencia del propio repositorio, que combina tres mecanismos: decodificacion a traves de `Krea-2-Turbo` con extraccion de bloques de 1:1 pixeles sobre RGBA transparente (conservando plateados metalicos, blancos y huecos encerrados), sintesis de las vistas `South` y `North` con derivacion exacta de `East = transpose(South)` y `West = transpose(North)` mediante transposicion diagonal `x ↔ y`, y conmutacion en caliente del adaptador de la etapa 2 en menos de 50 ms sin recargar el modelo base. Las salidas se presentan con una paleta fijada a 32 colores.

## Capacidades

- Generacion de texto a imagen (pipeline `text-to-image`) orientada a pixel art con proyeccion oblicua de 45 grados.
- Produccion de spritesheets animados de 36 fotogramas: 4 direcciones (`South`, `West`, `East`, `North`) x 1 fotograma de reposo + ciclo de caminado de 8 fotogramas.
- Celdas de 64×64 px con hoja de 576×256 px (9×4) en seis familias, y celdas de 32×32 px con hoja de 288×128 px en `small_critters32`.
- Fondos RGBA transparentes con contornos exteriores oscuros de 1 px y clusters de pixeles limpios.
- Cobertura de generos: fantasia medieval, mechs de ciencia ficcion, cyberpunk, terror, steampunk, naturaleza y conceptos cruzados.
- Familia especifica de aranas, arácnidos, cangrejos e insectos, y familia experimental de dragones, voladores, serpientes y elementales.
- Tipos de rig: bipedos, cuadrupedos, artropodos y criaturas exoticas.
- Modo de borrador rapido de 4 direcciones (`--draft-4dir`) para previsualizar 2-3 semillas en unos 2 s antes de la pasada completa de 36 fotogramas.
- Uso por CLI (`inference.py`) y por estudio web (`studio/tibia_sprites_studio.py`).
- No se declaran capacidades de vision entrada/salida, audio, tool calling, agentes ni razonamiento multi-paso: es un modelo de generacion de imagen. Idioma de prompts: ingles.

## Casos de uso

- Prototipado de personajes para videojuegos RPG 2D: cada preset genera en una sola ejecucion una hoja completa de 36 fotogramas con las cuatro direcciones, lo que permite evaluar rapidamente la direccion visual de un personaje antes de encargar arte final.
- Produccion de assets para motores 2D isometricos: las hojas de 576×256 con celdas de 64×64 y fondo RGBA transparente se pueden trocear directamente en un spritesheet atlas para motores como Godot, Unity o PIXI.
- Generacion de enemigos y criaturas por genero: las familias `biped_monsters`, `quadrupeds`, `spiders_insects` y `dragons_exotics` permiten poblar de bestias un juego con coherencia de perspectiva y de estilo de contorno.
- Iteracion rapida con borrador: el modo `--draft-4dir` previsualiza 2-3 semillas en aproximadamente 2 s, adecuado para hacer pruebas A/B de prompts en sesiones de direccion de arte sin agotar presupuesto de computo.
- Mascotas y criaturas pequenas en 32×32: `small_critters32` genera los 36 fotogramas en una sola pasada sobre 288×128, util para juegos con presupuesto de pixeles reducido o viewports pequenos.
- Pipelines de previsualizacion en CI: el script `inference.py` puede invocarse desde una pipeline automatica para regenerar hojas de sprites cuando cambie un prompt o un preset, con resultados deterministas por semilla.
- Aplicaciones de fan art y assets para servidores privados de juegos de rol por turnos en perspectiva oblicua, donde el estilo "Tibia" es el requisito visual dominante.
- Generacion de retratos de reposo (turnarounds de 4 direcciones sin animacion) documentados como previews de 18 personajes cruzando generos, utiles para fichas de personaje o selection screens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta valoraciones cualitativas del autor: `dragons_exotics` es mas propenso a anomalias anatomicas, recorte de alas y ciclos de caminado o aleteo ruidosos, y `small_critters32` tiene menor precision de detalle fino y menor consistencia del ciclo de caminado que los rigs de 64×64 en dos etapas. Tambien se indica que prompts complejos pueden producir ruido de color entre fotogramas o recortes menores en los bordes y requerir re-tiradas de semilla o retoques manuales.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada. No se especifican requisitos de memoria para `Krea-2-Turbo` ni para los adaptadores LoRA (solo el tamano del repositorio, 4,7 GB).
- GPU recomendadas: no disponibles. No se menciona ninguna GPU (A100, H100, RTX 4090 u otras).
- Compatibilidad con GPU de consumo: no disponible; no se confirma si cabe en GPU consumer.
- Opciones de despliegue: la model card documenta despliegue mediante la libreria `diffusers`, con `inference.py` (CLI) y `studio/tibia_sprites_studio.py` (estudio web), cargando el base `krea/Krea-2-Turbo` y conmutando adaptadores en caliente. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: el unico dato temporal es que la conmutacion del adaptador de la etapa 2 tarda menos de 50 ms y que el borrador de 4 direcciones con 2-3 semillas tarda unos 2 s. No hay cifras de latencia por hoja completa de 36 fotogramas.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento ni referencias a modelos comparables en la informacion disponible. Se resumen a continuacion las diferencias estructurales conocidas dentro del propio repositorio:

| Familia | Celda | Hoja completa | Etapas | Estado |
|---|---|---|---|---|
| `player_bipeds` | 64×64 | 576×256 | 2 (turnaround + walk) | Estable segun el autor |
| `big_hero` | 64×64 | 576×256 | 2 (mezcla dual de LoRA) | Estable segun el autor |
| `biped_monsters` | 64×64 | 576×256 | 2 | Estable segun el autor |
| `quadrupeds` | 64×64 | 576×256 | 2 | Estable segun el autor |
| `spiders_insects` | 64×64 | 576×256 | 2 | Estable segun el autor |
| `dragons_exotics` | 64×64 | 576×256 | 2 | Experimental |
| `small_critters32` | 32×32 | 288×128 | 1 (36f en una pasada) | Experimental |

Frente a alternativas externas (otros LoRA de pixel art o modelos dedicados a sprites), no hay datos comparativos de parametros, contexto, rendimiento ni disponibilidad en la informacion proporcionada; por tanto, la comparativa externa se considera no disponible.

## Limitaciones y advertencias

- El propio autor califica los LoRA como experimentales: no todos los prompts ni todas las semillas producen buenos resultados.
- `dragons_exotics` es la familia mas fragil: alas grandes, colas largas y cuerpos no estandar dentro de una celda de 64×64 provocan anomalias anatomicas, recorte de alas y ciclos de 8 fotogramas ruidosos.
- `small_critters32` pierde precision de detalle fino y consistencia del ciclo de caminado frente a los rigs de 64×64 en dos etapas, aunque la ventaja sea generar los 36 fotogramas en una sola pasada.
- En todas las familias pueden aparecer ruido de color entre fotogramas y recortes menores en los bordes con prompts complejos, lo que exige re-tiradas de semilla o retoques manuales de pixeles.
- Riesgo de alucinacion: como modelo de difusion condicionado por texto, puede inventar detalles anatomicos o de atuendo no pedidos; no hay datos cuantitativos de evaluacion.
- Idioma: la etiqueta de idioma es solo `en`; el comportamiento con prompts en castellano no esta documentado.
- Licencia: `krea-2-community-license`, con enlace a un PDF en la model card; no se detallan en la informacion proporcionada las restricciones concretas de uso comercial. Hay que revisar el PDF antes de usar los assets en produccion.
- El modelo base esta sujeto a su propia licencia; los adaptadores heredan las restricciones del modelo subyacente `krea/Krea-2-Turbo`.
- Popularidad y soporte comunitario: 0 descargas y 0 "likes" en el momento de la consulta, sin historial de mantenimiento posterior al 16 de diciembre de 2026.
- Uso como assets de produccion final requiere revision manual de las hojas generadas, dado que no hay garantias de coherencia pixel a pixel ni de animacion limpia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dannywb/krea2-pixel-art-tibia-sprites-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia comunitaria Krea-2 (PDF): https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Contador de visitas de la model card: https://hits.sh/huggingface.co/dannywb/krea2-pixel-art-tibia-sprites-lora/
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios de codigo o demos adicionales.
