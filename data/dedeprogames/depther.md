# DedeProGames/Depther

## Resumen

Depther es una red neuronal convolucional de tipo U-Net desarrollada por DedeProGames que genera mapas PBR (height, normales, rugosidad, oclusion ambiental y metal, ademas de glow a partir de la version 1.1) a partir unicamente de la textura de color de un bloque de Minecraft. El objetivo es alimentar el shader pack Alvorada para Iris, que ejecuta la misma red directamente en la GPU a medida que cada textura de bloque aparece en pantalla, sin necesidad de preprocesar el resource pack.

El modelo completo tiene aproximadamente 2,06 millones de parametros y una variante Mini de 2.823 parametros, disenada para reducir el coste de inferencia en shader de 6,6 ms a unos 0,6 ms por textura en una RTX 3090. Se distribuye en ocho checkpoints con versiones 1.0 Preview, 1.1, 1.2 y 1.3 (mas sus variantes Mini) y un modelo experimental HD 4x de reescalado. La licencia es MIT y el repositorio ocupa 0,1 GB.

Es relevante porque demuestra un caso practico de inferencia neuronal en tiempo real dentro de un shader de videojuego, con requisitos de computo extremadamente bajos y sin dependencia de servicios externos: todo ocurre en la GPU del usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net convolucional (4 escalas: 64, 32, 16 y 8 px; 32-192 canales; convoluciones 3x3 y 1x1 con padding circular; activacion leaky ReLU; upsampling nearest) |
| Parametros totales | 2.060.134 (1.0 Preview), 2.060.167 (1.1, 1.2, 1.3), 2.823 (variantes Mini), 2.106.537 (HD 4x) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje; entrada fija de 64x64 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica como modelo de lenguaje; etiquetas en y pt |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La red es una U-Net de cuatro niveles de resolucion con anchos entre 32 y 192 canales y convoluciones 3x3 y 1x1 con padding circular, de modo que una textura de bloque tilea correctamente en los bordes. La entrada es un tensor float de forma (1, 5, 64, 64): tres canales RGB normalizados entre 0 y 1, un canal de cobertura fijado a 1 y un canal de nivel calculado como log2(lado en texels / 64) acotado a [-2, 1]. Las texturas menores de 64 texels se amplian por repeticion (nearest neighbour); las mayores se reducen a 64. La salida de las versiones 1.1 a 1.3 tiene 7 canales (height, normales, rugosidad, oclusion ambiental, metal y glow); la 1.0 Preview emite 6 y la HD 4x emite 9. En el shader las estadisticas de batch normalisation se pliegan dentro de los pesos convolucionales; los archivos del repositorio las conservan y `infer.py` ejecuta la red en modo evaluacion.

Los checkpoints almacenados son los pesos EMA del entrenamiento. La 1.0 Preview proviene del paso 12.000 (height relativo, estandarizado por imagen); la 1.1 del paso 24.000 con height absoluto (1 = cara del bloque, 0 = 16 cm de profundidad); la 1.2 y la 1.3 se inicializaron desde la version anterior y entrenaron 12.000 pasos adicionales cada una. Las Mini (2.823 parametros) se destilaron progresivamente de 1.1, 1.2 y 1.3 con 6.000, 6.000 y 8.000 pasos respectivamente, con 1.200 pasos finales contra la version terminada. La HD 4x se entreno sobre materiales fotograficos CC0 y bloques dibujados (10 y 6 por lote de 16): 25.000 pasos con perdidas simples y 15.000 con una segunda red discriminadora que juzga el resultado. `config.json` almacena el SHA-256 de cada archivo y de su checkpoint de origen. No se detalla el numero total de tokens ni el pipeline de RLHF/DPO, dado que es un modelo de vision supervisado.

## Capacidades

- Generacion de mapas PBR desde color: height, normales, rugosidad, oclusion ambiental y metal (6 canales en 1.0 Preview); glow anadido como septimo canal desde 1.1.
- Height absoluto en 1.1, 1.2, 1.3 y sus Mini (0 = 16 cm de profundidad, 1 = cara del bloque); height relativo en 1.0 Preview y HD 4x.
- Inferencia en shader sobre GPU del usuario final: ejecucion dentro del shader pack Alvorada para Iris, con seleccion de modelo A (red completa) o modelo B (Mini) desde el menu del shader.
- Destilacion: las Mini 1.1, 1.2 y 1.3 heredan el comportamiento de sus versiones completas con solo 2.823 parametros.
- HD 4x experimental: reescalado 64x64 a 256x256 con 9 canales de salida (color, height, normales, rugosidad, oclusion y metal) para su uso como generador de texturas fuera del shader.
- Entrada con tiling sin costuras gracias al padding circular en todas las convoluciones.
- No soporta tool calling, agentes, capacidades conversacionales ni procesamiento de lenguaje natural.

## Casos de uso

- Shader packs de Minecraft con Iris: integrar la red dentro de un pipeline de shaders para generar mapas PBR de cualquier bloque en tiempo de render, sin precomputar texturas ni reempaquetar resource packs. Es el caso de uso principal del modelo y el que motiva su diseno.
- Optimizacion para GPU integradas o de gamas bajas: usar la Mini 1.1 (0,6 ms por textura en RTX 3090 frente a 6,6 ms de la 1.1 completa) en hardware donde la red completa excede el presupuesto de fotograma, aceptando perdida de detalle en las normales (1-4% de la inclinacion real).
- Auditoria de resource packs PBR: comparar los mapas generados por el modelo con los mapas hechos a mano de un pack como Chunilla sobre los conjuntos de hojas de prueba incluidos en `testes/`, para detectar bloques con depth o shape atipicos.
- Estudio de compresion de redes para graficos en tiempo real: la progresion 1.1 -> 1.2 -> 1.3 Mini, con destilacion en 8.000 pasos y 2.823 parametros, sirve como referencia reproducible de conocimiento destilado aplicado a shaders.
- Escalado artistico de texturas pixel-art: usar la HD 4x para suavizar el aspecto pixelado y anadir relieve a texturas de 64x64, con la advertencia de que no anade detalle real y que su canal metal permanece a cero.
- Investigacion sobre estimacion de mapas materiales a partir de color: usar el modelo como linea base de 2 millones de parametros entrenable en un repositorio pequeno (0,1 GB) para experimentos de image-to-image sobre texturas tileables.
- Analisis de patrimonio de bloques: ejecutar la red sobre texturas de bloques no vistas (53 bloques held-out en `testes/`) para obtener una estimacion de profundidad y normales cuando no existe mapa hecho a mano.

## Benchmarks y rendimiento

Se publican metricas de correlacion de forma y error de profundidad sobre ejemplos held-out (la correlacion se cuenta solo en las regiones no planas):

| Modelo | Bloques dibujados: forma, error de profundidad | Texturas de pack (mapas hechos a mano): forma, error de profundidad |
|---|---|---|
| Depther 1.1 | 0,79; 0,46 cm | 0,59; 1,09 cm |
| Depther 1.1 Mini | 0,58; 0,90 cm | 0,42; 1,52 cm |

Rendimiento de inferencia en RTX 3090 por textura: 0,6 ms con `mini16` frente a 6,6 ms con Depther 1.1. Las Mini 1.2 y 1.3 generan entre el 5% y el 20% de la inclinacion real en las normales, frente al 1-4% de la Mini 1.1.

Depther HD 4x sobre materiales fotograficos no vistos: error medio de color 0,0304, identico al de un simple reescalado; correlacion de forma del height 0,23 en fotos y 0,51 en bloques dibujados.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano (0,1 GB de repositorio y 2,06 millones de parametros) cabe en cualquier GPU con mas de unos pocos cientos de MB libres.
- GPUs recomendadas: RTX 3090 como referencia de las mediciones (0,6 ms con Mini, 6,6 ms con 1.1 por textura); diseno pensado para ejecutarse en shader, por lo que funciona en GPU de gama baja sin problemas de memoria.
- Cabe en GPU de consumo: si, con cualquier GPU moderna dado el tamano del modelo.
- Opciones de despliegue: inferencia dentro del shader pack Alvorada para Iris (prediccion por textura al aparecer en pantalla); script `infer.py` del propio repositorio en modo evaluacion de PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican al caso.
- Latencia y throughput: 0,6 ms/textura con `mini16` y 6,6 ms/textura con 1.1 en RTX 3090; las Mini de mayor anchura no mejoran la velocidad porque exceden los registros y resultan igual o mas lentas que la 1.1 completa.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Como referencia interna se comparan entre si las variantes del propio autor:

| Modelo | Parametros | Salidas | Height | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depther 1.3 | 2.060.167 | 7 | absoluto | MIT | safetensors en HF |
| Depther 1.3 Mini | 2.823 | 7 | absoluto | MIT | safetensors en HF |
| Depther 1.0 Preview | 2.060.134 | 6 | relativo | MIT | safetensors en HF |
| Depther HD 4x | 2.106.537 | 9 | relativo | MIT | safetensors en HF (experimental) |

## Limitaciones y advertencias

- Experimental: las salidas son estimaciones derivadas de una unica imagen de color, no mediciones reales del bloque.
- Alucinacion estructural: la red inventa relieves y normales plausibles aunque el bloque real no los tenga; no hay garantia de correspondencia con el material autentico.
- Transparencia no aprendida: el canal alfa de la textura no se alimenta a la red (la cobertura se fija a 1), por lo que los bloques con transparencia parcial o corte no se modelan correctamente.
- Resolucion fija de 64x64: texturas mayores se reducen y las menores se amplian por repeticion, con la perdida de detalle correspondiente.
- Mini 1.1: practicamente no genera normales propias (1-4% de la inclinacion real), de modo que el detalle de superficie depende casi por completo del mapa de height.
- Mini 1.2 y 1.3: generan solo entre el 5% y el 20% de la inclinacion real en las normales.
- HD 4x: no anade detalle real (mismo error medio de color que un reescalado simple), sus normales salen casi planas y el canal metal permanece en cero incluso en bloques metalicos; una ejecucion posterior con grano y rejilla de puntos no esta publicada. El shader Alvorada no lo utiliza.
- Sesgos de entrenamiento: los datos proceden de bloques dibujados y materiales fotograficos CC0, con conjuntos de test montados sobre el pack Chunilla; el rendimiento degrada en texturas fuera de esa distribucion (correlacion 0,59 en pack frente a 0,79 en bloques dibujados para la 1.1).
- Licencia MIT: sin restricciones conocidas para uso comercial, pero la naturaleza experimental y la ausencia de garantias de exactitud desaconsejan depender de los mapas generados como verdad de referencia en produccion.
- Los pesos almacenados conservan las estadisticas de batch normalisation; el despliegue en shader exige plegarlas en la convolucion y ejecutar en modo evaluacion.
- No apto para tareas de lenguaje: el etiquetado multilingue (en, pt) corresponde a la documentacion, no a capacidades linguisticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DedeProGames/Depther
- Hojas de prueba (`testes/`): https://huggingface.co/DedeProGames/Depther/tree/main/testes
- Pack Chunilla (Chunbae, MIT): https://modrinth.com/resourcepack/chunillapbr
- Shader pack Alvorada para Iris: no disponible (no se enlaza en la informacion proporcionada)
- Repositorio de codigo (`infer.py`, `config.json`): no disponible como enlace externo; se distribuye dentro del repositorio de Hugging Face
