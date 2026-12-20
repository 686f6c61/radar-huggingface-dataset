# HarleyCooper/INTELLECT-4-BF16-GGUF

## Resumen

INTELLECT-4 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Prime Intellect, orientado a tareas agénticas de larga duración. Se entrenó partiendo de DeepSeek-V4-Flash-Base y cuenta con 284.334.567.511 parámetros totales según los metadatos del Hub, de los cuales aproximadamente 13B están activos por token según Prime Intellect. Su arquitectura consta de 43 capas con 256 expertos enrutados por capa, más un experto compartido por capa, seleccionando 6 expertos enrutados por token.

La ficha que nos ocupa no es el modelo original, sino una conversión comunitaria a GGUF en BF16 publicada por HarleyCooper, que preserva las 43 capas del lanzamiento BF16 original de Prime Intellect. El repositorio ocupa 568,8 GB repartidos en 19 shards GGUF v3 (el mayor de 30,08 GB) y está pensado como archivo de referencia para experimentos de enrutamiento de expertos, memoria y cuantización, no como un despliegue práctico de inferencia.

Su relevancia actual radica en que documenta de forma verificable el enrutamiento de expertos del modelo (con hashes SHA-256 que coinciden con el Hub y comprobaciones de layout de los 1.328 tensores) y en que expone detalles poco habituales, como el enrutamiento por tabla en las tres primeras capas, que permite a un motor de almacenamiento precargar los pesos correctos antes de necesitarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer, 43 capas, 256 expertos enrutados por capa mas un experto compartido por capa |
| Parametros totales | 284.334.567.511 (segun metadatos del Hub) |
| Parametros activos | 13B por token segun Prime Intellect; 6 expertos enrutados seleccionados por capa |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (export completo); los tensores de proyeccion de los 129 expertos enrutados conservan precision BF16; la conversion Pi de baja precision es un paso separado |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF v3 dividido en 19 shards; 1.328 tensores (641 BF16, 684 F32, 3 I32) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 43 capas, cada una con 256 expertos enrutados y un experto compartido. Por cada token se activan 6 expertos enrutados. Un detalle tecnico destacable es que las tres primeras capas realizan el enrutamiento mediante una tabla indexada por token, mientras que las 40 capas restantes usan enrutamiento aprendido, de modo que un mismo token puede tomar caminos distintos segun el contexto. La model card ilustra este comportamiento con el token `memory` (ID 67278), que en la capa 0 selecciona los expertos 151, 240, 97, 95, 210 y 171; con un espacio inicial (ID 6464) la seleccion cambia por completo.

Prime Intellect entrenó INTELLECT-4 partiendo de DeepSeek-V4-Flash-Base, con el objetivo de que el modelo trabaje en entornos Python persistentes, use herramientas y gestione su propio contexto. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a GGUF fue auditada: se cubrieron 44 archivos SafeTensors y 34.223 tensores, y el lector nativo de llama.cpp verifico nombres, tipos de datos, tamanos y ubicaciones de los 1.328 registros de tensor frente al original.

## Capacidades

- Generacion de texto conversacional en ingles.
- Trabajo agéntico de larga duracion con entorno Python persistente.
- Uso de herramientas (tool calling) y gestion del propio contexto.
- Razonamiento multi-paso orientado a tareas encadenadas.
- Enrutamiento de expertos inspeccionable por capa y token (utilidad para analisis e investigacion).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion sobre enrutamiento de expertos: el archivo permite inspeccionar las tablas de enrutamiento de las capas 0, 1 y 2 sin ejecutar un forward pass, gracias al script `route.py` que solicita 6 valores I32 de 24 bytes al shard 1. Es adecuado porque expone el enrutamiento determinista por token de forma verificable.
- Estudio de cuantizacion de modelos MoE: al conservar los 129 tensores de proyeccion de expertos enrutados en BF16, sirve como referencia para comparar conversiones de baja precision (como la conversion Pi) contra el original sin perdida de precision en los expertos.
- Desarrollo de motores de precarga de pesos: las tres primeras capas con enrutamiento por tabla permiten a un motor de almacenamiento precargar los pesos necesarios antes de usarlos; el archivo documenta este patron y su estructura de datos.
- Verificacion de integridad de conversiones: los manifiestos, checksums SHA-256 y scripts `restore.py --verify-only` permiten auditar que una reconstruccion reproduce exactamente el GGUF original (568.840.827.296 bytes), util en pipelines de validacion de artefactos.
- Evaluacion de despliegue en hardware limitado: aunque el archivo completo requiere una estacion de trabajo, los experimentos Substrate Pi 5 documentados usan un formato empaquetado separado derivado de este modelo, lo que lo convierte en punto de partida para estudiar inferencia en dispositivos de baja capacidad.
- Integracion en flujos agénticos de produccion: el modelo base fue entrenado para usar herramientas y gestionar contexto en entornos Python persistentes, por lo que puede emplearse con el harness Prime Agent y los renderers oficiales de Prime Intellect para tareas de automatizacion multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El archivo BF16 completo ocupa 568,84 GB (529,77 GiB antes de dividir), lo que excede cualquier GPU consumer y la mayoria de configuraciones multi-GPU convencionales.
- GPU recomendadas: no disponible en la informacion proporcionada. El propio autor indica que este archivo de 569 GB esta destinado a estaciones de trabajo de conversion, no a inferencia.
- Cabe en GPU consumer: no con el formato BF16 completo. La model card menciona experimentos separados en Raspberry Pi 5 con un formato empaquetado distinto, pero no detalla requisitos.
- Opciones de despliegue: llama.cpp (el lector nativo valido los 1.328 tensores), software compatible con `deepseek4` y GGUF dividido, con punto de entrada `INTELLECT-4-BF16-00001-of-00019.gguf`. Para el modelo original, Prime Intellect remite a su quickstart oficial, Prime Agent y renderers.
- Latencia y throughput: no disponibles. La model card senala explicitamente que la paridad de inferencia a modelo completo, el comportamiento en contexto largo y el despliegue en Raspberry Pi requieren pruebas separadas.
- Espacio en disco: al menos 570 GB libres para descargar; aproximadamente 1,14 TB en un solo volumen si se reconstruye el archivo unico con `restore.py --output`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| INTELLECT-4 (esta conversion GGUF BF16) | 284B totales, ~13B activos | No disponible | MIT | GGUF dividido en 19 shards, 568,8 GB |
| PrimeIntellect/INTELLECT-4-BF16 | 284B totales, ~13B activos | No disponible | MIT | SafeTensors en el Hub (modelo base de esta conversion) |
| DeepSeek-V4-Flash-Base | No disponible | No disponible | No disponible | Punto de partida del entrenamiento de INTELLECT-4 |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- El repositorio es una conversion comunitaria, no el lanzamiento oficial; para uso en produccion conviene partir del modelo base de Prime Intellect.
- El tokenizer no incluye plantilla de chat Jinja, segun se indica en la model card; el formateo de prompts debe hacerse con los renderers oficiales.
- Solo soporta ingles.
- La longitud de contexto no esta documentada en la informacion disponible.
- El archivo completo de 569 GB no es viable para inferencia en hardware convencional; esta pensado para estaciones de conversion.
- La paridad de inferencia a modelo completo y el comportamiento en contexto largo no han sido verificados segun el propio autor.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del modelo del que deriva (DeepSeek-V4-Flash-Base).
- Al ser un modelo MoE de gran tamano, existe riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo en la informacion disponible.
- La fecha de creacion del repositorio (diciembre de 2026) y el bajo numero de descargas (0) indican que es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HarleyCooper/INTELLECT-4-BF16-GGUF
- Modelo original: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Modelo base BF16: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- Informe tecnico: https://www.primeintellect.ai/papers/intellect-4.pdf
- Repositorio Substrate: https://github.com/HarleyCoops/Substrate
- Experimentos Substrate Pi 5: https://github.com/HarleyCoops/Substrate/tree/main/08-intellect4-pi5
- Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- Renderers: https://github.com/PrimeIntellect-ai/renderers
- DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
