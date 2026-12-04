# c2p-cmd/Jeveration-MLX-4bit

## Resumen

Jeveration es un modelo multimodal unificado que genera imagenes de 512 x 512 en un unico forward pass y, con la misma arquitectura, resuelve tareas de prediccion densa como segmentacion, estimacion de profundidad y normales de superficie. El modelo original es obra de Yuhe Liu, Qi Li, Shihua Zhang y Xinchao Wang (paper arXiv:2611.24738) y se publica en el repositorio linlinlinlinsdada/Jeveration. La variante descrita aqui, c2p-cmd/Jeveration-MLX-4bit, es una conversion no oficial a MLX cuantizada en 4 bits para Apple silicon, mantenida por el usuario c2p-cmd.

La relevancia de esta ficha concreta esta en la conversion: empaqueta en un unico fichero las cabezas de Jeveration, los dos decodificadores, el modelo de lenguaje y el vision tower de Qwen3.5-4B, el codebook de TA-TiTok y el text tower CLIP ViT-L/14-336, todo cuantizado para ejecutarse en hardware Apple. El resultado son 6.862.917.556 parametros (pesos) con un tamano de repo de 3,8 GB y un pico de memoria medido de 5,0 GB en un M3 Pro de 18 GB.

La licencia es Apache 2.0, heredada de los modelos que la componen. La model card advierte de que estas pesos requieren el codigo de c2p-cmd/jeveration-mlx-port y no se cargan con mlx-lm ni mlx-vlm. Es, por tanto, un artefacto de inferencia especifico, no un checkpoint generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo unificado de generacion de imagen y prediccion densa; backbone Qwen3.5-4B con vision tower, cabezas Jeveration, decodificadores, TA-TiTok y CLIP ViT-L/14-336) |
| Parametros totales | 6.862.917.556 (pesos del repo safetensors) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (modelo de lenguaje y cabezas) e int8 (vision tower, CLIP y decodificadores), group size 64 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original mas alla de su caracter unificado: un unico modelo que devuelve una imagen de 512 x 512 en un solo forward pass y que tambien resuelve prediccion densa (segmentacion, profundidad y normales de superficie). La conversion MLX integra en un solo fichero las cabezas de Jeveration y sus dos decodificadores, el modelo de lenguaje y el vision tower de Qwen3.5-4B, el codebook de TA-TiTok y el text tower CLIP ViT-L/14-336. Los adaptadores LoRA de rango 256 se fusionaron en Qwen3.5-4B antes de renombrar y cuantizar los pesos para MLX; el script de conversion es convert_mlx.py del repositorio del port.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card no describe innovaciones de decodificacion mas alla del esquema de un solo paso (single forward pass) para la generacion de imagen. Cualquier afirmacion sobre el entrenamiento del modelo original queda fuera de la informacion proporcionada y se marca como no disponible.

## Capacidades

- Generacion de imagen texto-a-imagen: produce una imagen de 512 x 512 a partir de un prompt en un unico forward pass.
- Edicion imagen-a-imagen: transforma una imagen de entrada segun la instruccion.
- Prediccion densa: segmentacion (mapas de clase), estimacion de profundidad y estimacion de normales de superficie con el mismo modelo.
- Estilizacion: la model card menciona transferencia de estilo (mapa de bordes, acuarela) entre las tareas evaluadas.
- Procesamiento multimodal de texto e imagen: integra un text tower CLIP ViT-L/14-336 y el vision tower de Qwen3.5-4B.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo en (ingles).
- Capacidades especiales: no se documentan modos de pensamiento, audio ni vision generativa adicional.

## Casos de uso

- Prototipado rapido de generacion de imagen en Mac: con 3,8 GB de pesos y 5,0 GB de pico de memoria, un M3 Pro de 18 GB puede generar imagenes en aproximadamente 0,5 s tras la carga, lo que permite iterar sobre prompts en local sin GPU dedicada.
- Edicion de imagenes asistida en flujos de diseno: la modalidad imagen-a-imagen (aproximadamente 1,1 s por imagen) sirve para aplicar transformaciones controladas a bocetos o fotografias en herramientas de escritorio para Apple silicon.
- Segmentacion y profundidad en pipelines de vision: el modelo devuelve mapas de clase con un 98,5 % de coincidencia respecto a la referencia PyTorch en CPU, util para preprocesar escenas en aplicaciones de robotica ligera o analisis de imagen.
- Estimacion de normales de superficie para renderizado: la diferencia media de 6,5 grados frente a la referencia permite usar el modelo como aproximacion en herramientas de reconstruccion 3D o relighting.
- Transferencia de estilo en lotes pequenos: util para generar variantes estilizadas (bordes, acuarela) en un estudio de diseno, teniendo en cuenta que la coincidencia cae al 33 % en acuarela y que la version de 8 bits es mas fiel.
- Demos y experimentacion docente: al ejecutarse integramente en Apple silicon con un unico comando, es adecuado para talleres sobre modelos generativos sin infraestructura de GPU en la nube.
- Evaluacion comparativa de cuantizacion: sirve para medir el impacto de int4 frente a int8 en tareas de generacion y prediccion densa usando los mismos seeds.

## Benchmarks y rendimiento

La model card no incluye los benchmarks del paper. Las unicas mediciones publicadas son de la conversion, realizadas en un M3 Pro de 18 GB comparando con el codigo PyTorch en CPU (backbone en bfloat16) sobre ejemplos individuales y con las mismas semillas.

| Metrica | Resultado |
|---|---|
| Cuantizacion | int4 (LM y cabezas); int8 (vision tower, CLIP y decodificadores), group size 64 |
| Pesos / pico de memoria | 3,8 GB / 5,0 GB |
| Texto-a-imagen / imagen-a-imagen | aproximadamente 0,5 s / 1,1 s por imagen tras la carga |
| Mismos codigos de imagen: texto-a-imagen / mapa de bordes / acuarela | 74 % / 67 % / 33 % |
| Prediccion densa: misma clase / diferencia de profundidad / diferencia de normales | 98,5 % / 2,2 % / 6,5 grados |

No se han publicado resultados de benchmarks del paper (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/pico de memoria: 5,0 GB medidos en la conversion int4; el repo ocupa 3,8 GB en disco.
- GPU recomendadas: Apple silicon con al menos 18 GB de memoria unificada (medido en M3 Pro); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: exclusivamente el codigo de c2p-cmd/jeveration-mlx-port; mlx-lm y mlx-vlm no cargan estos pesos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,5 s por imagen texto-a-imagen y 1,1 s por imagen imagen-a-imagen en M3 Pro de 18 GB tras la carga; no se publica throughput agregado.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con la variante de 8 bits del mismo autor y con el modelo original.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeveration-MLX-4bit | 6.862.917.556 (pesos) | no disponible | int4/int8 | apache-2.0 | MLX, Apple silicon |
| Jeveration-MLX-8bit | no disponible | no disponible | int8 | apache-2.0 | MLX, Apple silicon |
| Jeveration (original) | no disponible | no disponible | bfloat16 (referencia) | apache-2.0 | repositorio linlinlinlinsdada/Jeveration |

Segun la model card, la version de 8 bits se aproxima mas al original, sobre todo en transferencia de estilo. No se dispone de datos para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Conversion no oficial: el autor del repo no es el autor del modelo original; los pesos y el paper pertenecen a sus autores.
- Requiere codigo especifico: no funciona con mlx-lm ni mlx-vlm; hay que usar el repositorio jeveration-mlx-port.
- Solo ingles: la model card declara unicamente el idioma en.
- Perdida de fidelidad por cuantizacion: la coincidencia con la referencia PyTorch cae al 33 % en transferencia de estilo a acuarela y al 67 % en mapas de bordes; para mayor fidelidad se recomienda la version de 8 bits.
- Mediciones limitadas: los datos de rendimiento provienen de ejemplos individuales en un unico M3 Pro, no de los benchmarks del paper.
- Riesgo de alucinacion: no se documenta de forma especifica; al ser un modelo generativo de imagen, puede producir contenido no fiel al prompt.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse los avisos de terceros (LICENSE, NOTICE y THIRD_PARTY_NOTICES.md) de Jeveration, Qwen3.5-4B, TA-TiTok y CLIP ViT-L/14-336.
- Contexto: la longitud de contexto no esta disponible, lo que impide garantizar prompts largos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/c2p-cmd/Jeveration-MLX-4bit
- Version de 8 bits: https://huggingface.co/c2p-cmd/Jeveration-MLX-8bit
- Modelo original: https://huggingface.co/linlinlinlinsdada/Jeveration
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del port MLX: https://github.com/c2p-cmd/jeveration-mlx-port
- Paper: https://arxiv.org/abs/2611.24738
- TA-TiTok: https://huggingface.co/turkeyju/tokenizer_tatitok_bl128_vq
- CLIP ViT-L/14-336: https://huggingface.co/timm/vit_large_patch14_clip_336.openai
