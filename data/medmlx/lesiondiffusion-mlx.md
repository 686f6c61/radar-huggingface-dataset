# MedMLX/lesiondiffusion-mlx

## Resumen

LesionDiffusion es un modelo de difusion para sintesis de lesiones en imagenes de tomografia computarizada (TC). Lo desarrollan Wenhui Lei y coautores (publicado en MICCAI 2025) y esta orientado a la generacion controlada por texto de lesiones realistas sobre organos segmentados. El repositorio MedMLX/lesiondiffusion-mlx es un reempaquetado de los pesos originales para su ejecucion nativa en Apple Silicon mediante el framework MLX, manteniendo la logica de inferencia (LMNet, LINet y componentes VQ) descrita por los autores.

El modelo resuelve un problema concreto en imagen medica: la escasez de datos anotados con lesiones. Permite generar pares sinteticos de imagen TC y mascara de lesion condicionados por una mascara de organo alineada, un tipo de lesion y una posicion, lo que facilita el aumento de datos para entrenamiento de modelos de segmentacion o deteccion. Con 416.464.259 parametros (unos 416 M) y un repositorio de 1,7 GB, es un modelo de tamano medio que cabe en memoria unificada de equipos Apple modernos.

La relevancia actual reside en dos factores: por un lado, la sintesis controlada de lesiones con difusion se ha consolidado como alternativa al aumento de datos clasico en imagen medica; por otro, este repositorio demuestra la viabilidad de ejecutar pipelines de difusion medica en hardware de consumo Apple (Metal) sin depender de CUDA, lo que abre el uso en portatiles y estaciones de trabajo locales para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (componentes LMNet, LINet y VQ) para sintesis condicionada de imagenes |
| Parametros totales | 416.464.259 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, presumiblemente fp32/fp16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (ingles; el control textual de lesiones esta en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, tokenizer.json, conversion.json) |

## Arquitectura y entrenamiento

LesionDiffusion se basa en un esquema de difusion para generar lesiones sinteticas en TC condicionadas por texto y por una mascara binaria de organo alineada. El pipeline incluye tres componentes segun la model card: LMNet (probablemente el modulo de lesion/mascara), LINet (modulo de imagen) y componentes VQ (cuantizacion vectorial), que en conjunto permiten controlar el tipo de lesion, su localizacion (por ejemplo, dentro del parenquima) y su tamano en milimetros. La inferencia se ejecuta en modo condicionado con un numero configurable de pasos de difusion (200 en el ejemplo de la model card).

El entrenamiento original corresponde a los autores de LesionDiffusion (Lei et al., MICCAI 2025); este repositorio no aporta detalles adicionales sobre el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO, por lo que esos datos deben consultarse en el paper original (arXiv:2503.00741). La innovacion tecnica destacable es el control textual de la sintesis de lesiones y la portabilidad del pipeline a MLX sobre Apple Silicon, con conversion de los pesos originales (checkpoints en Google Drive) a safetensors para MLX.

## Capacidades

- Sintesis image-to-image de lesiones en TC: recibe una TC y una mascara binaria de organo alineada y devuelve una TC sintetica con lesion y su mascara correspondiente.
- Control textual de la lesion: tipo de lesion (por ejemplo, tumor) y localizacion (por ejemplo, inside_parenchyma).
- Control geometrico: tamano de la caja delimitadora en milimetros (bbox_size_mm) y pasos de difusion configurables con semilla reproducible.
- Soporte de multiples organos segun la model card: higado, rinon, pulmon y vejiga (ejemplos de showcase).
- Ejecucion nativa en Apple Silicon con Metal a traves de MLX y Python 3.13.
- Integracion con CLI y servidor MCP de MedMLX (medmlx run lesiondiffusion ...).
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo thinking; es un modelo especializado de imagen medica.

## Casos de uso

- Aumento de datos para segmentacion de lesiones: generar pares TC/mascara sinteticos sobre organos segmentados para ampliar datasets de entrenamiento en tareas de deteccion y segmentacion, controlando tipo y tamano de lesion.
- Validacion de robustez de modelos de deteccion: inyectar lesiones sinteticas con localizacion y tamano conocidos para medir la sensibilidad de un detector ante variaciones controladas.
- Prototipado en equipos Apple: investigacion y docencia en portatiles Mac con memoria unificada, sin necesidad de GPU CUDA, gracias a la implementacion MLX.
- Generacion de casos de estudio anonimizados: crear ejemplos sinteticos de lesiones hepaticas, renales, pulmonares o vesicales para material didactico y demostraciones, sin exponer datos de pacientes.
- Pruebas de pipelines de procesamiento de imagen medica: generar entradas sinteticas con mascaras alineadas en rejilla RAS de 1 mm para validar preprocesado, registro y herramientas de visualizacion.
- Experimentacion con control textual de sintesis: evaluar como distintos prompts de tipo de lesion y colocacion afectan a la salida, como linea de investigacion en generacion condicionada.
- Automatizacion via MCP: integrar la generacion en flujos asistidos por agentes mediante el servidor MCP de MedMLX para tareas repetitivas de sintesis por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, Dice, SSIM u otras) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM/memoria estimada: con 416 M parametros, los pesos en fp32 ocupan aproximadamente 1,7 GB (coincide con el tamano del repo); en fp16 serian unos 0,85 GB. A ello hay que sumar el coste de activaciones del proceso de difusion (200 pasos en el ejemplo), que depende de la resolucion del volumen de TC.
- GPU recomendadas: el repositorio esta disenado especificamente para Apple Silicon (Metal/MLX); no se documenta soporte para A100, H100 ni RTX 4090 en esta implementacion.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (los Mac con 16 GB o mas deberian manejar el modelo, aunque el volumen de TC y el numero de pasos condicionan el pico de memoria). No se documenta compatibilidad con GPUs NVIDIA consumer en esta version.
- Opciones de despliegue: paquete lesiondiffusion-mlx (Python 3.13, via uv), CLI medmlx y servidor MCP de MedMLX. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo de difusion).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple, del tamano del volumen y de los pasos de difusion configurados.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LesionDiffusion (este repo, MLX) | 416 M | Difusion image-to-image para TC | TC + mascara de organo | MIT | Hugging Face (MLX) |
| LesionDiffusion original (HengruiTianSJTU) | 416 M (mismos pesos) | Difusion image-to-image para TC | TC + mascara de organo | MIT | GitHub + Google Drive |
| Alternativas de sintesis medica (p. ej. modelos GAN/difusion de aumento de datos) | no disponible | Generativa de imagen medica | no disponible | variable | no disponible |

No se dispone de datos comparativos de rendimiento entre LesionDiffusion y otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion y educacion; no validado para uso clinico. La salida sintetica no es ground truth.
- Requiere TC y mascara de organo alineadas en rejilla RAS de 1 mm; entradas mal alineadas o con otra geometria pueden producir resultados incorrectos.
- Solo soporta ingles como idioma de control textual.
- No se documentan sesgos especificos, pero al ser un modelo entrenado con datos medicos puede heredar sesgos de poblacion, equipamiento y protocolos de adquisicion del dataset original.
- Riesgo de generar lesiones poco realistas o anatomicamente improbables; deben revisarse cualitativamente antes de usarse en experimentos.
- La licencia MIT permite uso comercial de los pesos, pero la model card restringe el uso previsto a investigacion y educacion y advierte de la falta de validacion clinica; conviene revisar el aviso NOTICE del repositorio.
- Esta implementacion depende de MLX y Apple Silicon; no es portable directamente a CUDA sin trabajo adicional.
- No se documentan cuantizaciones oficiales; el despliegue en hardware con poca memoria unificada puede requerir ajustes manuales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/lesiondiffusion-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/lesiondiffusion-mlx/
- GitHub del reempaquetado MLX: https://github.com/MedMLX/lesiondiffusion-mlx
- Documentacion de ejecucion: https://github.com/MedMLX/lesiondiffusion-mlx/blob/main/README.md#run
- CLI y servidor MCP de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio original: https://github.com/HengruiTianSJTU/LesionDiffusion
- Paper original (arXiv): https://arxiv.org/abs/2503.00741
- DOI del paper (MICCAI 2025): https://doi.org/10.1007/978-3-032-04971-1_31
- Pesos originales (Google Drive): https://drive.google.com/drive/folders/1n6_eAWhsHBFBYtDxPtp_FXp_tNHhOCHi
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Aviso legal del repositorio: https://huggingface.co/MedMLX/lesiondiffusion-mlx/blob/main/NOTICE
