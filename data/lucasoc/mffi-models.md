# lucasoc/MFFI-Models

## Resumen

MFFI-Models no es un modelo generativo de lenguaje, sino una coleccion de checkpoints de clasificadores de vision por computador entrenados para la deteccion de deepfakes y manipulaciones faciales. El repositorio, publicado por el usuario lucasoc, acompana al trabajo "Benchmarking Spatial, Spectral, and Self-Supervised Cues for Face Forgery Detection under Realistic Degradation" y su codigo oficial esta disponible en GitHub. Su relevancia radica en que compara de forma sistematica pistas espaciales, espectrales (transformada de Fourier) y auto-supervisadas bajo condiciones de degradacion realista, algo poco habitual en la literatura de deteccion de falsificaciones faciales.

El repositorio agrupa seis familias de arquitecturas: CLIP-ViT-B/16, DINO con ConvNeXt-Base, ViT-B/16, Xception, ResNet-18 y MobileNetV3-Large, ademas de variantes de mezcla de expertos (MoE) estandar y especializadas en frecuencia. Cada familia se evalua con distintos modos de representacion de entrada: RGB espacial, filtros SRM de esteganalisis, magnitud y fase FFT, componentes complejas y concatenaciones multidominio de hasta siete canales.

El interes practico esta en los resultados de ensemble: la combinacion CLIP-SRM + DINO-SRM alcanza 94,17 % de AUC en FaceForensics++ limpio, 88,60 % en la variante dificil test-D, 84,15 % en el benchmark DF-40 con 40 metodos generativos y 75,06 % en Celeb-DF v2. El repositorio pesa 58,7 GB e incluye pesos, metricas, configuraciones y mapas de atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de clasificadores: CLIP-ViT-B/16, DINO (ConvNeXt-Base), ViT-B/16, Xception, ResNet-18, MobileNetV3-Large y variantes MoE |
| Parametros totales | no disponible (depende de cada familia; no se publica el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en precision completa, formato .pth) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (.pth, `best.pth`) |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo, sino un banco de experimentos con varias arquitecturas de vision. Por un lado, backbones convolucionales clasicos (Xception, ResNet-18, MobileNetV3-Large) y transformers de vision (ViT-B/16 preentrenado en ImageNet-21k, CLIP-ViT-B/16 de OpenAI y DINO con ConvNeXt-Base destilado desde DINOv3 LVD-1689M). Por otro, variantes de mezcla de expertos, tanto estandar como especializada en frecuencia, que enrutan las caracteristicas hacia expertos distintos segun su contenido espectral.

La innovacion principal esta en las representaciones de entrada. Ademas del RGB espacial de tres canales, se evaluan filtros SRM (Steganalysis Rich Models) que extraen residuos de alta frecuencia en direcciones horizontal, vertical y diagonal; la magnitud logaritmica FFT, la fase FFT normalizada, las componentes real e imaginaria, y concatenaciones multidominio que combinan RGB con magnitud, fase, paso alto y paso bajo hasta sumar siete canales. El entrenamiento se realiza en modo `finetune_robust` sobre FaceForensics++, con evaluacion cruzada en test limpio, test-D (degradado), Celeb-DF v2 y DF-40. Cada configuracion se repite con cinco semillas estadisticas (42, 123, 2024, 7 y 2025) y el checkpoint se selecciona por ROC-AUC de validacion. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- Clasificacion binaria de imagenes faciales como reales o falsificadas (deteccion de deepfakes).
- Deteccion de falsificaciones generadas por difusion (SD 2.1, PixArt, DiT), GANs (StyleGAN 2/3, VQGAN), face swap, edicion texto-a-imagen e inversion, y avatares comerciales.
- Extraccion de caracteristicas en multiples dominios: espacial RGB, residuales SRM, magnitud y fase FFT, y concatenaciones multidominio.
- Robustez ante degradacion realista, evaluada explicitamente en la variante test-D de FaceForensics++.
- Ensemble de modelos (CLIP-SRM + DINO-SRM) para mejorar la AUC agregada.
- Generacion de mapas de atencion multimodal (attention rollout) para interpretabilidad.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision, no un modelo de lenguaje.

## Casos de uso

- Moderacion de contenido en plataformas: integrado como clasificador previo al publish, el ensemble CLIP-SRM + DINO-SRM puede marcar imagenes faciales sospechosas con una AUC de hasta 94,17 % en datos limpios y 88,60 % en condiciones degradadas.
- Verificacion de identidad en procesos KYC: el modelo puede actuar como filtro adicional antes de la comparacion biometrica, detectando rostros sinteticos o swap generados por difusion (recall del 93,32 % en el paradigma de difusion de DF-40).
- Analisis forense de medios: los modos SRM y FFT permiten inspeccionar artefactos de alta frecuencia y patrones espectrales, utiles para peritajes que requieren justificar la decision con mapas de atencion.
- Investigacion en deteccion de deepfakes: el repositorio sirve como banco de referencia reproducible con cinco semillas, configuraciones y metricas CSV para comparar nuevas propuestas contra las seis familias incluidas.
- Deteccion de avatares y talking heads comerciales: aunque con rendimiento mas bajo (68,53 % de AUC en el grupo de avatares, 33,2 % de recall en HeyGen), puede emplearse como senal complementaria en pipelines de verificacion de video.
- Auditoria de datasets sinteticos: el clasificador puede cribar grandes volumenes de imagenes generadas antes de usarlas en entrenamiento, aprovechando el recall del 97,47 % en el paradigma de edicion.
- Despliegue en dispositivos con recursos limitados: la variante MobileNetV3-Large permite inferencia en CPU o GPUs de gama baja para prefiltering masivo.

## Benchmarks y rendimiento

Resultados del ensemble CLIP-SRM + DINO-SRM sobre cinco semillas:

| Benchmark | Mega 10x (AUC) | Ensemble 2x (AUC) |
|---|---|---|
| FF++ test limpio | 94,17 % | 93,07 % ± 0,61 % |
| FF++ test-D (dificil) | 88,60 % | 87,24 % ± 0,49 % |
| DF-40 (40 metodos) | 84,15 % | 83,53 % ± 1,74 % |
| Celeb-DF v2 | 75,06 % | 74,11 % ± 3,14 % |

Desglose de DF-40 por paradigma (recall):

| Paradigma | Recall |
|---|---|
| Edicion (T2I e inversion) | 97,47 % |
| Face swap | 93,30 % |
| Difusion (SD 2.1, PixArt, DiT) | 93,32 % |
| GANs (StyleGAN 2/3, VQGAN) | 90,96 % |
| Avatares comerciales y talking heads | 68,53 % AUC (HeyGen: 33,2 % recall) |

No se han publicado en la informacion disponible resultados por familia individual (CLIP, DINO, ViT, Xception, ResNet, MobileNet) ni comparaciones directas con modelos externos.

## Requisitos de hardware

- El repositorio completo ocupa 58,7 GB, pero cada checkpoint individual es mucho menor; los backbones van desde ResNet-18 y MobileNetV3-Large (decenas de millones de parametros) hasta ViT-B/16 y ConvNeXt-Base (alrededor de 86-89 millones).
- VRAM estimada: ResNet-18 y MobileNetV3-Large caben en menos de 2 GB en FP32 para inferencia; ViT-B/16 y ConvNeXt-Base requieren del orden de 1-2 GB en FP16; un ensemble de dos modelos necesita el doble.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente para los backbones individuales; para procesar lotes grandes o el ensemble a alta velocidad se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, practicamente todas las variantes.
- Opciones de despliegue: PyTorch nativo con `torch.load` y `hf_hub_download`; exportacion a TorchScript u ONNX para servir con Triton o TorchServe. No se documenta soporte para vLLM, llama.cpp ni Ollama, que no aplican a modelos de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | AUC FF++ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MFFI-Models (ensemble CLIP-SRM + DINO-SRM) | Ensemble de clasificadores de vision | no disponible | no aplica | 94,17 % (limpio) | MIT | Hugging Face |
| Xception (FaceForensics++) | CNN | ~21 M | no aplica | no disponible | no disponible | Referencia academica |
| EfficientNet-B4 (deteccion de deepfakes) | CNN | ~19 M | no aplica | no disponible | no disponible | Multiples repos |
| CLIP-ViT-B/16 (zero-shot) | ViT multimodal | ~86 M | 77 tokens | no disponible | MIT (pesos OpenAI) | Hugging Face |

No se dispone en la informacion proporcionada de cifras comparativas homogeneas con otros detectores publicos; la tabla recoge solo referencias de categoria.

## Limitaciones y advertencias

- Rendimiento notablemente inferior en Celeb-DF v2 (75,06 % de AUC) y en avatares comerciales (68,53 % de AUC, 33,2 % de recall en HeyGen), por lo que no es fiable como unico filtro en esos dominios.
- Riesgo de falsos positivos y negativos en imagenes con degradacion severa, compresion agresiva o baja resolucion; la caida de AUC en test-D es de unos 5,5 puntos respecto al test limpio.
- Sesgos no evaluados: no se documenta el equilibrio demografico del dataset de entrenamiento (FaceForensics++), lo que puede producir disparidades por genero, etnia o edad.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe presentarse como tal en documentacion de producto.
- Uso forense: una prediccion del modelo no constituye prueba concluyente; debe acompanarse de analisis humano y de otros indicios.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; los pesos de CLIP y DINO derivan de modelos con sus propias condiciones de uso.
- El repositorio es muy reciente y no tiene descargas ni validacion externa (0 descargas, 0 likes), lo que reduce la confianza en la reproducibilidad fuera del entorno del autor.
- No se publican recuentos de parametros ni curvas de latencia, lo que dificulta el dimensionamiento preciso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lucasoc/MFFI-Models
- Codigo oficial: https://github.com/lucasdocunha/tcc
- Paper asociado: no disponible en la informacion proporcionada
- Demo: no disponible
- Blog del autor: no disponible
