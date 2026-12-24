# cyttic/exp42-ctc-b2-p3ft-k3p-seed44

## Resumen

exp42-ctc-b2-p3ft-k3p-seed44 es un modelo de reconocimiento optico de caracteres (OCR) basado en Vision Transformer (ViT) con cabecera CTC, desarrollado por el usuario cyttic dentro de la familia experimental "exp42 / Pinkas pilot". Es un ajuste fino (finetune) del modelo `cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k`, ejecutado con semilla 44 sobre 83 lineas reales del conjunto de datos Pinkas repartidas en 3 paginas de adaptacion.

El proposito del modelo es transcribir texto manuscrito historico del corpus Pinkas, un conjunto de manuscritos de comunicaciones judias antiguas publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). El modelo parece formar parte de una exploracion sistematica de variantes de arquitectura y datos ("b2", "p3", "k3p") mas que de un modelo de proposito general: su nombre codifica la configuracion del experimento y su semilla.

Con 87.279.756 parametros de pesos y un repositorio de unos 0,3 GB, es un modelo de tamano medio pensado para investigacion en OCR historico. Su relevancia actual es limitada fuera de ese nicho: no hay descargas ni "likes", la model card es minima y el rendimiento reportado en desarrollo (CER 0,3557, WER 0,8800) es bajo, lo que lo situa como un artefacto experimental de investigacion mas que como una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC (según nombre "vit CTC reader") |
| Parametros totales | 87.279.756 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (aplica a imagenes, no a texto) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se identifica en la model card como un "vit CTC reader", es decir, un Vision Transformer que procesa imagenes de lineas manuscritas y decodifica secuencias de caracteres mediante una cabecera CTC (Connectionist Temporal Classification). El modelo no es un LLM, pese a que el modelo base del que parte contiene "llmgen" en su identificador: se trata de un pipeline de vision clasico adaptado al reconocimiento de texto.

El entrenamiento es un ajuste fino del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k` (que a su vez alude a 50k datos generados por un LLM) usando la semilla 44 y 83 lineas reales del dataset Pinkas, repartidas en 3 paginas de adaptacion. Se emplea decodificacion greedy para la evaluacion. No se documentan hiperparametros, epocas, tasa de aprendizaje ni composicion del dataset de entrenamiento mas alla de las 83 lineas reales. El dataset Pinkas procede de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019) y esta bajo CC-BY-4.0.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre lineas manuscritas de un corpus historico concreto (Pinkas).
- Transcripcion a nivel de caracter con decodificacion CTC.
- Orientado a lineas segmentadas, no a paginas completas ni a deteccion de texto.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el corpus Pinkas es de contenido historico-judio.
- No se documenta modo "thinking", vision activa mas alla de la propia entrada de imagen, ni audio.

## Casos de uso

- Digitalizacion de archivos Pinkas en proyectos de humanidades digitales: el modelo transcribe lineas manuscritas y puede integrarse en un pipeline de segmentacion de lineas previo; su tamano (87 M de parametros) permite ejecutarlo en local para lotes pequenos.
- Investigacion en OCR historico: sirve como punto de partida para comparar tecnicas de adaptacion con pocas paginas (83 lineas) y medir el efecto de la semilla en un protocolo experimental reproducible.
- Generacion de datos sinteticos supervisada: al venir de un checkpoint entrenado sobre datos generados por LLM ("llmgen-50k"), puede usarse para estudiar el impacto de datos sinteticos en manoescritura historica.
- Fine-tuning adicional: su base y licencia permiten continuar el ajuste con mas paginas del dataset Pinkas para reducir el CER.
- Benchmark interno de variantes: sirve como referencia de configuracion "b2_k3_s44" dentro de un barrido experimental de la familia exp42.
- Prototipos academicos: permite demostrar un flujo ViT+CTC de punta a punta sin infraestructura GPU grande.

## Benchmarks y rendimiento

Datos reportados en la model card (conjunto de desarrollo: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3557 |
| WER (Word Error Rate) | 0,8800 |
| Conjunto | Dev, 3 paginas, 108 lineas |
| Decodificacion | Greedy |

No se han publicado resultados comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB de pesos (87 M de parametros), mas memoria de activaciones para imagen, en torno a 0,5-1 GB en total.
- Cabe en cualquier GPU de consumo, incluso en CPU, por su tamano reducido.
- GPU recomendadas: no se requiere GPU dedicada; RTX 3060 o integradas son suficientes. A100 o H100 no aportan ventaja practica.
- Opciones de despliegue: transformador PyTorch estandar (safetensors); no se documentan integraciones con vLLM, llama.cpp o TGI (no es un LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de OCR historico ViT+CTC en la informacion.

## Limitaciones y advertencias

- El rendimiento en desarrollo es bajo: CER 0,3557 y WER 0,8800 implican mas de un tercio de caracteres erróneos y casi nueve de cada diez palabras mal transcritas; no es apto para transcripcion sin revision humana.
- Entrenado sobre solo 83 lineas reales: alto riesgo de sobreajuste y de mala generalizacion a otras paginas, estilos o condiciones de captura.
- Licencia CC-BY-NC-SA 4.0: prohibido el uso comercial y obliga a compartir-alike en obras derivadas.
- No hay documentacion de sesgos, idiomas ni limitaciones de contexto; se desconoce su comportamiento fuera del corpus Pinkas.
- Es un artefacto experimental sin descargas ni likes: no hay garantia de mantenimiento.
- Al ser un modelo de reconocimiento de caracteres, no debe asumirse razonamiento, tool calling ni comprension semantica.
- Sin cuantizaciones publicadas ni integraciones de despliegue estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k3p-seed44
- Modelo base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/record/3471030 (referencia citada en la model card)
