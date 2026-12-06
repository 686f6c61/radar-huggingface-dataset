# Benxelua/SMALL-Baselines

## Resumen

SMALL-Baselines es un repositorio de checkpoints y codigo de inferencia para modelos de mejora de imagenes en condiciones de baja luminosidad (low-light image enhancement). Lo publica el usuario Benxelua en Hugging Face y no se trata de un modelo de lenguaje, sino de un paquete de pesos preentrenados para cuatro arquitecturas de vision: Retinexformer, CPGA-Stable, CIDNet y FusionNet. El objetivo es servir de linea base reproducible sobre el conjunto de datos SMALL, un dataset de imagenes de movil capturadas con multiples dispositivos.

El repositorio incluye 12 checkpoints correspondientes a la mejor validacion de cada combinacion de modelo y tamano de recorte de entrenamiento (256, 512 y 1024 pixeles). El tamano total del repo es de 0,3 GB, lo que es coherente con modelos ligeros de restauracion de imagen. La licencia no esta declarada y el autor remite explicitamente a los terminos de los autores originales de cada arquitectura.

Es relevante para investigadores que trabajen en fotografia computacional y procesamiento de imagen de bajo coste, porque ofrece un punto de partida concreto y verificable (hashes SHA-256 en `checkpoints.csv`) para comparar tecnicas de enhancement sobre el dataset SMALL. No es un modelo generativo de texto ni soporta instrucciones en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro arquitecturas de vision: Retinexformer, CPGA-Stable, CIDNet y FusionNet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen) |
| Tipos de cuantizacion | no disponible; pesos en punto flotante PyTorch (`.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible; se remite a las licencias de los autores originales |
| Formato de pesos | checkpoints PyTorch (`.pt`), cargables con `torch.load` |

## Arquitectura y entrenamiento

El paquete agrupa cuatro familias de modelos de restauracion de imagen. Retinexformer es una red basada en el modelo Retinex que estima iluminacion y reflectancia para corregir la exposicion; CPGA-Stable incorpora modulos de atencion con agregacion de contexto; CIDNet y FusionNet son redes de fusion y mejora de imagen que combinan caracteristicas multi-escala. Todas operan como modelos image-to-image: reciben una imagen de baja luminosidad y devuelven una version mejorada con las mismas dimensiones de entrada.

Los checkpoints se entrenaron sobre el dataset SMALL (Smartphone Multi-Device Dataset for Low-Light Image Enhancement, Mendeley Data v2, DOI 10.17632/vnz4gcw8wk.2) con tres tamanos de recorte: 256, 512 y 1024 pixeles. El repositorio no incluye pipeline de entrenamiento, solo codigo de inferencia y los pesos. El `config.json` reproduce los ajustes declarados en la seccion 5.2 del manuscrito y se ofrece como documentacion, no como registro de ejecucion original. El autor advierte que la carga estricta de los 12 checkpoints se verifico localmente, pero eso no garantiza la reproduccion de todos los resultados de benchmark.

## Capacidades

- Mejora de imagenes con poca luz (low-light image enhancement) mediante mapeo image-to-image.
- Preservacion de las dimensiones originales de la imagen, con padding temporal eliminado tras la inferencia (multiplos de 32 para FusionNet y de 8 para los demas modelos).
- Ejecucion en GPU (`--device cuda`) o CPU (`--device cpu`).
- Cuatro arquitecturas seleccionables mediante el argumento `--model`: `Retinexformer`, `CPGA-Stable`, `CIDNet` y `FusionNet`.
- Doce checkpoints disponibles, uno por combinacion de modelo y recorte (256, 512, 1024).
- Verificacion de integridad mediante hashes SHA-256 listados en `checkpoints.csv`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Fotografia movil nocturna: el modelo se aplica como postproceso sobre capturas de movil con poca luz para aumentar luminosidad y reducir ruido, usando el checkpoint de recorte 512 como compromiso entre calidad y coste.
- Preprocesado para pipelines de vision por computador: mejorar imagenes oscuras antes de pasarlas a detectores o clasificadores, ya que las redes de deteccion pierden precision con baja exposicion.
- Videovigilancia: aplicar enhancement fotograma a fotograma a grabaciones nocturnas para facilitar la inspeccion humana o el analisis automatico.
- Reproduccion de investigacion: servir de linea base verificable para comparar nuevas tecnicas de enhancement sobre el dataset SMALL, con hashes que garantizan la identidad de los pesos.
- Restauracion de patrimonio fotografico digitalizado: mejorar imagenes historicas subexpuestas manteniendo la resolucion original gracias al padding dinamico.
- Evaluacion comparativa de arquitecturas: al incluir cuatro modelos y tres tamanos de recorte, permite medir el efecto del tamano de entrenamiento sobre la calidad final en un mismo dataset.
- Prototipado en CPU: al soportar `--device cpu`, permite validar el pipeline en equipos sin GPU antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona una "lightweight benchmark table" regenerable mediante los drivers de validacion historicos, pero no incluye cifras concretas en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repo pesa 0,3 GB, por lo que los checkpoints individuales son ligeros y caben holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060 o superior es suficiente por el tamano del repo); tambien A100 o H100 si se procesan lotes grandes.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4-8 GB de VRAM, aunque el dato exacto no esta publicado.
- Opciones de despliegue: script de inferencia propio (`source/infer.py`) con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMALL-Baselines (este repo) | Paquete de 4 arquitecturas de enhancement | no disponible | no aplica | no disponible | Hugging Face, 69 descargas |
| Retinexformer (original) | Enhancement basado en Retinex | no disponible | no aplica | segun autores originales | Repo oficial de los autores |
| CIDNet (original) | Enhancement con fusion de caracteristicas | no disponible | no aplica | segun autores originales | Repo oficial de los autores |
| FusionNet (original) | Fusion multi-escala | no disponible | no aplica | segun autores originales | Repo oficial de los autores |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada; el autor remite a los terminos de los autores originales de cada arquitectura, por lo que el uso comercial requiere verificar cada licencia por separado.
- No es un modelo de lenguaje: no procesa texto, instrucciones ni dialogos.
- El repositorio incluye codigo de inferencia, no pipeline de entrenamiento; no es posible reentrenar desde este paquete.
- La verificacion de carga de los checkpoints no garantiza la reproduccion exacta de todos los benchmarks del manuscrito, segun advierte el propio autor.
- El `config.json` es documentacion derivada del manuscrito, no un registro de las ejecuciones originales.
- Riesgo de artefactos o sobrecorreccion en imagenes con fuentes de luz muy dispares o ruido de sensor extremo; no hay evaluacion publicada al respecto.
- El dataset SMALL esta orientado a imagenes de movil; el rendimiento puede degradarse en otros dominios (camaras profesionales, imagenes sinteticas).
- No se documentan sesgos demograficos ni geograficos, pero al ser un dataset de dispositivos concretos puede no generalizar a todas las camaras.
- El padding temporal exige dimensiones compatibles (multiplos de 32 o 8 segun el modelo); imagenes de otros tamanos se rellenan y recortan, lo que puede introducir bordes si el padding no es suficiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Benxelua/SMALL-Baselines
- Dataset SMALL (Mendeley Data v2): https://doi.org/10.17632/vnz4gcw8wk.2
- DOI del repositorio: https://doi.org/10.57967/hf/11898
