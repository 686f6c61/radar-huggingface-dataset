# braindecode/biocodec-pretrained

## Resumen

BioCodec es un checkpoint preentrenado de un tokenizador de biosenales basado en codecs neuronales, desarrollado en el contexto del proyecto Braindecode y publicado por el autor klean2050 bajo licencia MIT. El modelo convierte senales biomedicas, principalmente EEG, en representaciones discretas (tokens) reutilizables por modelos posteriores de clasificacion, prediccion o generacion sobre senales neuronales.

El checkpoint (`biocodec_ckpt.pt`, 36,48 MB) se distribuye como espejo del repositorio upstream `klean2050/BioCodec-release` y esta preparado para integrarse en Braindecode mediante la clase `braindecode.models.BioCodec` y el conversor `neuraltrain` (148 de 148 tensores emparejados, sin claves faltantes ni inesperadas). No es un modelo de lenguaje: no genera texto ni tiene ventana de contexto en tokens de texto, sino que actua como codificador/decodificador de senales EEG.

Su relevancia radica en que la tokenizacion de biosenales permite aplicar tecnicas de la IA generativa (modelado secuencial, prediccion autorregresiva, transferencia entre tareas) a senales fisiologicas, un area donde la falta de representaciones preentrenadas reutilizables ha limitado historicamente el desarrollo. El trabajo asociado es "Neural Codecs as Biosignal Tokenizers" (arXiv:2510.09095, 2025).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neuronal (tokenizador de biosenales) para EEG; detalles internos no disponibles |
| Parametros totales | No disponible (checkpoint de 36,48 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; uso sobre ventanas de senal (ejemplo de la model card: `n_times=1000`, `sfreq=250` Hz, `n_chans=22`) |
| Tipos de cuantizacion | No disponible (checkpoint en precision nativa PyTorch, `.pt`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`biocodec_ckpt.pt`) |
| Libreria | braindecode |
| SHA256 del checkpoint | `b8b5c864bd92242a2aa70c414ab1abe23231772dc2f2e39a8f509fdded728af1` |

## Arquitectura y entrenamiento

La model card describe BioCodec como un "neural codec" que actua como tokenizador de biosenales: codifica senales EEG en tokens discretos y los reconstruye, siguiendo el paradigma de los codecs neuronales empleados en audio y habla. No se detallan en la informacion disponible el numero de capas, la dimension latente, el tamano del vocabulario de tokens ni la estructura exacta del encoder/decoder.

Respecto al entrenamiento, no se especifican en la model card el numero de tokens de senal procesados, la composicion de los datasets EEG utilizados, el esquema de preentrenamiento (reconstruccion, enmascaramiento, etc.) ni si se empleo ajuste fino supervisado posterior. La verificacion del conversor indica 148 claves de modelo coincidentes sobre 166 claves del checkpoint, sin cabezas de tarea ni buffers sin preentrenar, lo que sugiere un checkpoint de proposito general sin cabeza de clasificacion especifica.

## Capacidades

- Tokenizacion y reconstruccion de senales EEG: codifica ventanas de senal multicanal (por ejemplo, 22 canales a 250 Hz) en tokens discretos y las decodifica de vuelta.
- Representaciones reutilizables para tareas posteriores: al ser un encoder preentrenado, sus tokens sirven como entrada a cabezas de clasificacion, deteccion de eventos o modelos generativos secuenciales.
- Integracion con Braindecode: se carga directamente con `braindecode.models.BioCodec` y `neuraltrain.models.pretrained_converters.load_pretrained_with_converter`.
- Sin capacidades de lenguaje: no realiza generacion de texto, razonamiento, codigo ni matematicas.
- Sin tool calling ni soporte de agentes.
- Sin capacidades multilingues (no aplica).
- Configuracion parametrizable por numero de canales, muestras y frecuencia de muestreo (`n_chans`, `n_times`, `sfreq`, `n_outputs`).

## Casos de uso

- Clasificacion de estados mentales o patologias EEG: usar los tokens de BioCodec como features de entrada para una cabeza supervisada entrenada con datos etiquetados (epilepsia, sueno, fatiga), aprovechando el preentrenamiento para reducir la cantidad de datos necesarios.
- Deteccion de eventos en tiempo real: codificar ventanas cortas (1000 muestras a 250 Hz, es decir, 4 segundos) y aplicar un clasificador ligero para alertas de crisis epileptica o artefactos.
- Interfaces cerebro-computador (BCI): tokenizar senales de EEG para alimentar modelos de decodificacion de intencion motora o de seleccion de comandos en sistemas asistivos.
- Modelado generativo de senales: emplear los tokens discretos como secuencias para modelos autorregresivos que sinteticen EEG realista, util en aumentacion de datos cuando hay pocos registros etiquetados.
- Compresion de registros EEG: la naturaleza de codec permite almacenar representaciones tokenizadas en lugar de senales crudas, reduciendo coste de almacenamiento en estudios longitudinales.
- Investigacion en transferencia entre sujetos: reutilizar el encoder preentrenado como base en pipelines de adaptacion de dominio entre pacientes y dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; un checkpoint de 36,48 MB en `float32` ocupa aproximadamente 0,04 GB en memoria, por lo que la inferencia cabe con holgura en cualquier GPU con al menos 1 GB de VRAM libre.
- GPU recomendadas: cualquier GPU CUDA (RTX 3060 o superior, A100, H100); la carga es tan pequena que el cuello de botella sera el procesamiento de datos EEG, no el modelo.
- Cabe en GPU de consumo: si, en cualquier RTX o incluso en CPU para lotes pequenos.
- Opciones de despliegue: carga nativa en PyTorch mediante Braindecode y `neuraltrain`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la model card no proporciona comparaciones con otros tokenizadores de biosenales y no se identifican modelos equivalentes en la informacion suministrada.

## Limitaciones y advertencias

- El modelo es un tokenizador de biosenales, no un modelo de lenguaje: no genera texto ni responde preguntas.
- No se han publicado detalles de arquitectura, entrenamiento ni evaluacion en la model card, lo que dificulta predecir su rendimiento en tareas concretas.
- No se conocen los datasets utilizados, por lo que se desconocen sesgos potenciales derivados de la poblacion, dispositivos o protocolos de adquisicion.
- La ventana de uso sugerida en la documentacion (`n_times=1000`, `sfreq=250`) limita el analisis a segmentos cortos; ventanas mas largas requeriran troceado y agregacion.
- El checkpoint se distribuye como espejo de un repositorio externo; conviene verificar la integridad con el SHA256 publicado antes de usarlo en produccion.
- Licencia MIT: permite uso comercial y modificacion siempre que se conserve el aviso de copyright; no impone restricciones adicionales.
- Es un modelo de investigacion: no se ha validado como dispositivo medico ni debe usarse para diagnostico clinico sin evaluacion regulatoria.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/biocodec-pretrained
- Repositorio upstream: https://github.com/klean2050/BioCodec-release
- Checkpoint upstream: https://github.com/klean2050/BioCodec-release/raw/main/biocodec_ckpt.pt
- PR de Braindecode: `braindecode/braindecode#2075`
- Articulo: Avramidis, K., Feng, T., Jeong, W., Lee, J., Cui, W., Leahy, R. M., Narayanan, S. "Neural Codecs as Biosignal Tokenizers", arXiv:2510.09095 (2025), https://arxiv.org/abs/2510.09095
