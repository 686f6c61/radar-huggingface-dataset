# derekthorp/rv-latent-isa-embeddings

## Resumen

rv-latent-isa-embeddings es un codificador contrastivo de pequeno tamano desarrollado por el usuario derekthorp que proyecta ventanas cortas de instrucciones RISC-V (de 2 a 4 instrucciones RV32IMC) a vectores unitarios de 64 dimensiones. Su proposito es agrupar semanticamente ventanas que realizan el mismo computo (misma clave de flujo de datos) y acercar aquellas que solo difieren en la familia de opcode, con el objetivo de encontrar candidatos a extensiones del instruction set y a macro-op fusion que el minado de patrones exactos no detecta.

El modelo es un transformer encoder de 3 capas con dimension 128, 4 cabezas de atencion y feed-forward de 512, con pre-norm, mean pooling y una proyeccion de 2 capas a 64 dimensiones L2-normalizadas. Con aproximadamente 0,65 M de parametros (646.592 exactos segun safetensors), es un artefacto de investigacion muy ligero, no un modelo de lenguaje de proposito general.

Es relevante ahora porque documenta un resultado negativo honesto: el encoder organiza bien las ventanas que ha visto, pero no generaliza de forma fiable a formas nuevas. En la evaluacion hardware sobre el nucleo Ibex, sus clusters elevaron la cobertura de instrucciones del 21,1% al 25,6%, pero no aportaron ninguna instruccion construible que los programas de validacion usaran. El conteo simple encontro todas las instrucciones que merecia la pena construir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 3 capas, d = 128, 4 cabezas, feed-forward 512, pre-norm; mean pooling; proyeccion de 2 capas a 64 dimensiones; L2-normalizado |
| Parametros totales | 646.592 (aprox. 0,65 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 48 tokens por ventana |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico; opera sobre mnemonicos RISC-V) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), con vocab.json, config.json y modeling.py |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de 3 capas con dimension oculta 128, 4 cabezas de atencion y capa feed-forward de 512, con normalizacion previa (pre-norm). Sobre las representaciones del encoder se aplica mean pooling y una proyeccion de 2 capas que reduce a 64 dimensiones, con normalizacion L2 final. El vocabulario consta de 163 tokens: uno por mnemonico, rol de registro y campo de inmediato, mas separadores, con hasta 48 tokens por ventana. Los tokens fuera del vocabulario se mapean a `<unk>`.

El entrenamiento uso 488.632 ventanas abstractas distintas procedentes de 330 compilaciones de diez bases de codigo abierto (zlib, SQLite, Lua, Mbed TLS, littlefs, FreeRTOS, Zephyr, picolibc, MiBench y TACLeBench), compiladas para `rv32imc` con `-Os` y `-O2` con GCC 16.1 y ejecutadas en Spike. Las ventanas se muestrearon en proporcion a la raiz cuadrada de su peso de ejecucion y estatico. El objetivo fue una perdida contrastiva supervisada (InfoNCE) con temperatura 0,1: las ventanas con la misma clave canonica de flujo de datos son positivos, las que comparten clave tras mapear opcodes a familias son positivos debiles con peso 0,3, y las claves de un solo miembro reciben una aumentacion que preserva la clave (perturbacion de un inmediato dentro de su clase o intercambio de operandos conmutativos). Se optimizo con AdamW (learning rate 3e-4, weight decay 0,01), batch 512, 10 epocas y semilla 0. Embench-IoT y CoreMark se reservaron como conjunto de validacion.

## Capacidades

- Proyeccion de ventanas de 2 a 4 instrucciones RV32IMC a vectores unitarios de 64 dimensiones.
- Agrupacion semantica: ventanas que computan lo mismo caen en la misma direccion (similitud coseno cercana a 1).
- Proximidad por familia de opcode: ventanas que solo difieren en la familia de opcode quedan cerca.
- Deteccion de candidatos a macro-op fusion y extensiones del instruction set.
- Entrada basada en patrones abstractos: instrucciones separadas por ` ; `, comprimidas expandidas, registros renombrados por primera aparicion (con `x0`, `ra`, `sp`, `gp` y `tp` conservados) e inmediatos grandes convertidos a clase de anchura con signo.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: no es un modelo de lenguaje.

## Casos de uso

- Busqueda de candidatos a macro-op fusion: el encoder agrupa secuencias que realizan el mismo computo, de modo que el ingeniero puede revisar clusters con potencial de fusionar en una sola instruccion.
- Exploracion de extensiones del ISA: al acercar ventanas que solo difieren en la familia de opcode, ayuda a identificar familias de operaciones que podrian unificarse o extenderse.
- Analisis de similitud entre rutinas compiladas: comparar ventanas de distintos binarios para detectar patrones de codigo equivalentes tras la compilacion.
- Clasificacion y agrupacion de trazas de ejecucion: procesar trazas de Spike para organizar ventanas por comportamiento en lugar de por sintaxis.
- Filtrado previo de candidatos para herramientas de minado: usar la similitud del embedding como paso de reduccion antes de un analisis exacto mas costoso.
- Investigacion reproducible en arquitectura de computadores: el modelo y su evaluacion sirven como referencia metodologica (incluido su resultado negativo) para quien disene experimentos similares con aprendizaje contrastivo sobre codigo maquina.
- Estudio de generalizacion en representaciones de codigo: util como caso de estudio sobre los limites de los embeddings aprendidos frente a baselines de n-gramas de caracteres.

## Benchmarks y rendimiento

La evaluacion se realizo mediante una puerta de validacion: para cada forma de ventana no vista en entrenamiento se busca su ventana de entrenamiento mas cercana en el embedding y se comprueba si comparten clave de flujo de datos (18.877 formas en total).

| Acuerdo con la ventana de entrenamiento mas cercana | Clave exacta | Familia de opcode |
|---|---|---|
| Formas de validacion cuya clave o familia aparece en entrenamiento | 0,73 | 0,84 |
| Todas las formas de validacion nunca vistas en entrenamiento | 0,31 | 0,54 |
| Familia conocida, clave exacta nueva | no disponible | 0,72 (umbral: 0,80) |

Un baseline de n-gramas de caracteres obtiene aproximadamente 0,25. En la evaluacion hardware sobre Ibex, los clusters del modelo elevaron la proporcion de instrucciones cubiertas por patrones encontrados del 21,1% al 25,6%, pero no aportaron ninguna instruccion construible que usaran los programas de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precision completa (0,65 M de parametros); cabe holgadamente en cualquier GPU, CPU o incluso en memoria de un microcontrolador.
- GPU recomendadas: ninguna en particular; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente. Tambien funciona en CPU.
- Cabe en cualquier GPU consumer y en la mayoria de dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo mediante `modeling.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de embeddings de instrucciones RISC-V con aprendizaje contrastivo. El unico baseline citado es un modelo de n-gramas de caracteres (acuerdo aproximado de 0,25), que no es un modelo neuronal comparable en arquitectura.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: el encoder organiza las ventanas vistas pero no generaliza de forma fiable a formas nuevas (0,31 de clave exacta en formas nunca vistas).
- El caso de mayor interes (familia conocida, clave exacta nueva) queda en 0,72, por debajo del umbral de 0,80 fijado como puerta.
- En la evaluacion hardware sobre Ibex no aporto ninguna instruccion construible usada por los programas de validacion.
- Esta ligado a la abstraccion del proyecto y a RV32IMC; no es trasladable directamente a otros ISA o variantes sin reentrenamiento.
- Entrenado sobre codigo embebido y de librerias; puede no representar bien otro tipo de cargas de trabajo.
- Es un artefacto de investigacion, no un modelo de proposito general ni un modelo de lenguaje.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero las similitudes pueden sugerir equivalencias semanticas que no se sostienen al validarlas con analisis exacto.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/derekthorp/rv-latent-isa-embeddings
- Repositorio GitHub del proyecto: https://github.com/derekthorp/rv-latent-isa-embeddings
- Encoder (`learned/encoder.py`): https://github.com/derekthorp/rv-latent-isa-embeddings/blob/main/learned/encoder.py
- Resultados (`docs/findings.md`, F14, F30 y F31): https://github.com/derekthorp/rv-latent-isa-embeddings/blob/main/docs/findings.md
