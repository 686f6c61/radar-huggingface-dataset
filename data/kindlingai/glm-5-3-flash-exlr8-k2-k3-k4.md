# kindlingai/glm-5.3-flash-exlr8-k2-k3-k4

## Resumen

GLM-5.3-Flash es un modelo de lenguaje y vision con arquitectura Mixture-of-Experts desarrollado por Z.ai (zai-org). La ficha que nos ocupa, kindlingai/glm-5.3-flash-exlr8-k2-k3-k4, no es el modelo original sino una cuantizacion del mismo en el formato propietario exlr8 v2, publicada por KindlingAI sobre los pesos BF16 de zai-org/GLM-5.3-Flash-BF16. El objetivo de esta version cuantizada es permitir servir el modelo en dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), desde una hasta cuatro cajas en tensor-parallel.

La particularidad tecnica del release es que cada experto enrutado y compartido se almacena a tres anchos de trellis (K2, K3 y K4), y el ancho de servicio se elige en tiempo de carga. Esto permite desde un despliegue en TP=1 que cabe en una unica maquina de 128 GB (86,3 GB de modelo) hasta un despliegue en TP=3 o TP=4 con el ancho K4 validado por defecto (164,5 GB). El repositorio ocupa 790,4 GB porque contiene las tres codificaciones y los slices de indice para cada combinacion de TP y ancho.

El modelo base es un MoE de 45 capas (0-2 densas, 3-44 MoE), con 288 expertos enrutados y top-8 routing mas un experto compartido por capa MoE, una capa MTP (multi-token prediction) en la posicion 45 y una torre de vision. La cuantizacion cubre los expertos de las capas 3-45 y los pesos densos de todas las capas, y mantiene la torre de vision intacta en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion lineal y MLA, capa MTP y torre de vision; 45 capas (0-2 densas, 3-44 MoE) |
| Parametros totales | no disponible (no se declara el recuento total; el repo cuantizado ocupa 790,4 GB e incluye tres anchos) |
| Parametros activos | 288 expertos enrutados con top-8 routing mas 1 experto compartido por capa MoE (recuento de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis exlr8 v2 a tres anchos: K2 (2,0 bpw), K3 (3,0 bpw), K4 (4,0 bpw); codebook E4M3 con redondeo obligatorio; pesos densos en trellis K4, MXFP8 y FP8 128x128 segun matriz; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (trellis exlr8 v2), con manifiestos JSON, slices de indice por TP y sidecars SHA-256 |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer MoE de 45 capas en el que las tres primeras (0-2) son densas y las 42 restantes (3-44) son MoE. Cada capa MoE contiene 288 expertos enrutados con enrutamiento top-8 y un experto compartido adicional. Se anade una capa MTP en la posicion 45, orientada a decodificacion especulativa, y una torre de vision que en esta cuantizacion se conserva integra en BF16. La atencion combina proyecciones de atencion lineal (q/k/v, b, f_a/f_b, g_a/g_b) con proyecciones MLA (q_a, kv_a), lo que sugiere una arquitectura hibrida de atencion lineal y multi-head latent attention.

La cuantizacion exlr8 v2 codifica cada experto (enrutado y compartido) en formato trellis con tres anchos independientes. Cada ancho es una codificacion Hessian-aware independiente: los codigos no anidan entre anchos y los tres usan un codebook E4M3, de modo que el prefill se ejecuta sobre tensor cores FP8. El redondeo a FP8 E4M3 (round to nearest even, saturante) es parte obligatoria del formato: el codificador busco unicamente sobre valores redondeados a E4M3, por lo que un decodificador EXL3 estandar o cualquier decodificador que omita ese redondeo leera pesos mediblemente peores de los mismos bytes. Los pesos densos se reparten por tipo de matriz: atencion de salida, q_b_proj y MLP denso de las capas 0-2 en trellis K4; proyecciones de entrada de atencion, indexer wq_b y wk, y MTP eh_proj en MXFP8; kv_b_proj en FP8 con bloques de 128x128.

El release v0.2 introduce el codebook pmcgx en las capas 3, 20, 43 y 44 (todas las anchuras, expertos enrutados y compartidos), codificado con refinamiento a partir de las mismas matrices de Hessian. El resto de capas usa el codebook mcg de la v0.1. Un cargador debe decodificar pmcgx en los ficheros de ancho de esas cuatro capas; el motor gr8 lo hace y acepta un codebook por capa, por lo que todos los manifiestos cargan tal cual. La receta de vLLM, en cambio, solo decodifica mcg y requiere la etiqueta v0.1. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat propia (chat_template.jinja).
- Entrada de imagen y texto (pipeline image-text-to-text), con torre de vision en BF16 y entrada de imagen disponible en todos los niveles de tensor-parallel en la receta de vLLM.
- Razonamiento y matematicas: el release reporta puntuacion GSM8K del 98 por ciento, igual que la build NVFP4.
- Decodificacion especulativa mediante capa MTP con un borrador (soportada en el motor gr8 y en la receta vLLM con DFlash2).
- Servicio en tensor-parallel de 1 a 4 ranks sobre dispositivos GB10.
- Capacidades multilingues: no disponible (no se declara lista de idiomas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en un unico DGX Spark o ASUS GX10: con el ancho K2 (86,3 GB de modelo, 2,0 bpw) el modelo cabe en una maquina de 128 GB de memoria unificada en TP=1, lo que permite tener un modelo MoE de gran tamano en un nodo de escritorio de clase GB10.
- Servicio en dos cajas con equilibrio calidad/memoria: el ancho K3 (125,4 GB, 3,0 bpw) se sirve en TP=2, adecuado para equipos que quieren mejor fidelidad que K2 sin llegar al coste de almacenamiento de K4.
- Produccion con la configuracion validada: el ancho K4 (164,5 GB, 4,0 bpw) en TP=3 o TP=4 es el valor por defecto validado por el autor, apropiado para despliegues de mayor calidad donde se dispone de tres o cuatro nodos GB10.
- Inferencia multimodal con imagenes: al conservar la torre de vision en BF16 y admitir entrada de imagen en todos los TP de la receta vLLM, el modelo sirve para tareas de image-text-to-text como descripcion de imagenes o respuesta a preguntas visuales.
- Aplicaciones matematicas y de razonamiento: con GSM8K al 98 por ciento, es adecuado para resolucion de problemas aritmeticos y tareas de razonamiento estructurado donde se necesita alta precision.
- Servicio conversacional de baja concurrencia en hardware de borde: el motor gr8 soporta una sesion a la vez con MTP de un borrador y solo texto, lo que encaja en asistentes internos o demos sobre GB10 donde no se requiere alta concurrencia.
- Ahorro de memoria para cache KV: al usar expertos mas pequenos que la build NVFP4 (K4 lee aproximadamente un 6 por ciento menos de bytes de experto por token), el pool de KV resulta un 15 por ciento mayor a la misma memoria, lo que favorece contextos largos en despliegues con memoria ajustada.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible comparan esta cuantizacion con la build NVFP4 de GLM-5.3-Flash y con BF16:

| Metrica | Resultado |
|---|---|
| NLL frente a BF16 (tres conjuntos held-out) | +0,0034, +0,0017 y +0,0020 (igual o ligeramente inferior a NVFP4) |
| GSM8K | 98 por ciento (igual que NVFP4) |
| Bytes de experto por token (K4 frente a NVFP4) | aproximadamente un 6 por ciento menos |
| Pool de KV a igual memoria | aproximadamente un 15 por ciento mayor |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada por ancho (tamano de modelo cargado, una copia): K2 86,3 GB; K3 125,4 GB; K4 164,5 GB.
- Hardware objetivo: dispositivos de memoria unificada de clase NVIDIA GB10, como DGX Spark y ASUS GX10, servidos en una a cuatro cajas.
- Configuracion por ancho: K2 en TP=1 (cabe en una caja de 128 GB); K3 en TP=2; K4 en TP=3 o TP=4 (valor por defecto validado).
- GPU consumer: no disponible; el release esta disenado para GB10 y no se documenta compatibilidad con RTX 4090 u otras GPU de consumo.
- Motores de despliegue: kindlingai/gr8 (motor nativo de exlr8 para DGX Spark, TP=2 o TP=4, una sesion a la vez, MTP de un borrador, solo texto) y la receta vLLM de kindlingai/glm-5.3-flash-exlr8-gx10 (TP=1 a 4, kernel MoE exlr8, decodificacion especulativa DFlash2, plano de control mentat, entrada de imagen en todos los TP); esta ultima solo decodifica mcg y requiere la etiqueta v0.1.
- Almacenamiento: el repositorio completo ocupa 790,4 GB porque incluye las tres anchuras y los slices de indice; puede descargarse una revision concreta (por ejemplo, v0.1) para reducir el espacio necesario.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| kindlingai/glm-5.3-flash-exlr8-k2-k3-k4 | no disponible (MoE, 288 expertos top-8) | no disponible | Trellis exlr8 v2 K2/K3/K4 | MIT | Objeto de esta ficha; tres anchos, orientado a GB10 |
| zai-org/GLM-5.3-Flash-BF16 | no disponible (mismo modelo base) | no disponible | BF16 | no disponible | Modelo base sin cuantizar; referencia de calidad |
| Build NVFP4 de GLM-5.3-Flash | no disponible | no disponible | NVFP4 (4,25 bpw en expertos) | no disponible | Calidad equivalente segun el autor; K4 lee aproximadamente un 6 por ciento menos de bytes por token |
| kindlingai/glm-5.3-exlr8-k2-k3-k4 | no disponible | no disponible | Trellis exlr8 v2 K2/K3/K4 | no disponible | Variante no Flash; comparte formato y descripcion a nivel de byte |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no son utilizables sin redondeo E4M3: un decodificador EXL3 estandar o cualquier decodificador que omita el redondeo a FP8 E4M3 (round to nearest even, saturante) leera pesos mediblemente peores de los mismos bytes.
- La receta vLLM solo decodifica el codebook mcg y no soporta la v0.2; para usarla hay que descargar la etiqueta v0.1, que es la cuantizacion integramente mcg.
- El codebook pmcgx de las capas 3, 20, 43 y 44 exige un cargador que lo decodifique en los ficheros de ancho de esas capas; gr8 lo hace, pero otros motores pueden no hacerlo.
- El motor gr8 soporta una sola sesion a la vez, MTP con un unico borrador y solo texto; la entrada de imagen solo esta disponible en la receta vLLM.
- Los codigos no anidan entre anchos: no se puede cambiar de ancho sin recargar el fichero correspondiente.
- El repositorio ocupa 790,4 GB, lo que exige planificar el almacenamiento o descargar una revision concreta.
- No se declaran los idiomas soportados ni el contexto maximo, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia es MIT, lo que en principio permite uso comercial, pero conviene verificar las condiciones del modelo base zai-org/GLM-5.3-Flash-BF16, cuya licencia no se detalla en la informacion disponible.
- La cuantizacion introduce una degradacion pequena pero no nula frente a BF16 (NLL +0,0017 a +0,0034 en tres conjuntos held-out); en tareas sensibles a la fidelidad numerica conviene validar con el ancho K4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Motor gr8: https://github.com/kindlingai/gr8
- Documentacion de gr8 para Flash: https://github.com/kindlingai/gr8/blob/main/docs/FLASH.md
- Receta vLLM para GB10: https://github.com/kindlingai/glm-5.3-flash-exlr8-gx10
- Plano de control mentat: https://github.com/kindlingai/mentat
- Variante no Flash con el mismo formato: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
