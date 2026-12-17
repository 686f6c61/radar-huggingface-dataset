# CBABHI/UrbanGen-AI-Models

## Resumen

UrbanGen AI es un conjunto de checkpoints en PyTorch publicados bajo el identificador CBABHI/UrbanGen-AI-Models, orientados a teledeteccion, imagenes aereas y planificacion urbana. No es un modelo de lenguaje generativo de gran escala, sino una coleccion de seis modelos visuales y un pequeno modelo de politica textual (MiniGPT de 4 capas) entrenados desde cero sobre el Aerial Image Dataset (AID) de 30 clases. El autor lo presenta como un estudio comparativo con presupuesto igualado ("budget-matched") de modelos generativos entrenables en hardware de consumo.

El interes practico reside en su restriccion de entrenamiento: todos los modelos se entrenaron en una unica GPU de portatil NVIDIA GeForce RTX 4050 con 6 GB de VRAM y 50 W de TGP, bajo un protocolo de 100 epocas, batch size 32 y 21.900 pasos, con imagenes RGB de 128x128. Esto lo convierte en una referencia util para quienes necesitan reproducir pipelines de restauracion, sintesis y clasificacion de escenas aereas en equipos modestos, mas que como un modelo listo para produccion a gran escala.

El repositorio ocupa 0,2 GB e incluye pesos de un U-Net denoising autoencoder, un beta-VAE espacial, una sonda ResNet-18 de 30 clases, una cDCGAN con proyeccion, un DDPM/DDIM condicional y un MiniGPT de 4 capas. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: U-Net DAE, beta-VAE espacial, ResNet-18, cDCGAN con proyeccion, DDPM/DDIM condicional y MiniGPT de 4 capas |
| Parametros totales | Variable por checkpoint: 2,80 M (DDPM) a 15,80 M (cDCGAN, G+D); ResNet-18 11,19 M; MiniGPT 3,23 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los modelos de vision operan sobre imagenes de 128x128 RGB; el MiniGPT es un LM de politica sin contexto especificado) |
| Tipos de cuantizacion | No disponible; el DDPM se distribuye en FP32 puro |
| Idiomas soportados | No disponible (los modelos de vision no son linguisticos; el MiniGPT no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth) |

## Arquitectura y entrenamiento

El conjunto agrupa seis arquitecturas distintas entrenadas bajo el mismo protocolo de 100 epocas, batch size 32 y 21.900 pasos sobre el AID de 30 clases, con particiones de 7.000 imagenes de entrenamiento, 1.502 de validacion y 1.498 de test a 128x128 RGB (semilla 42, fichero outputs/splits/aid_seed42.json). El U-Net DAE aplica ruido gaussiano con sigma 0,15 para restauracion; el beta-VAE espacial modela la distribucion latente con penalizacion KL; la cDCGAN emplea proyeccion y media movil exponencial (EMA) del generador; el DDPM condicional usa muestreo DDIM de 50 pasos en FP32 puro; la sonda ResNet-18 clasifica las 30 clases; y el MiniGPT de 4 capas actua como modelo de politica textual.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal. El enfasis del trabajo es la comparacion equitativa de coste computacional y latencia entre familias generativas bajo la misma GPU de 6 GB.

## Capacidades

- Restauracion de imagenes aereas con ruido: el U-Net DAE elimina ruido gaussiano (sigma 0,15) con PSNR de 30,70 dB y SSIM de 0,9160.
- Reconstruccion y compresion latente de escenas aereas mediante el beta-VAE espacial, con PSNR limpio de 33,29 dB y SSIM de 0,9724.
- Clasificacion de escenas aereas en 30 clases con la sonda ResNet-18, con 96,73 % de precision en test y F1 macro de 0,9659.
- Sintesis de imagenes aereas condicionada por clase con la cDCGAN (KID 0,1294, FID 222,82) y con el DDPM/DDIM-50 (KID 0,1002, FID 163,47).
- Generacion de texto de politica urbana con el MiniGPT de 4 capas, con perplejidad de 1,113 y cross-entropy de 0,1071.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision multimodal ni modo de pensamiento.

## Casos de uso

- Restauracion de imagenes satelitales degradadas: el U-Net DAE puede aplicarse a capturas aereas con ruido de sensor para recuperar detalle antes de tareas de analisis, con una latencia de 5,93 ms por imagen a 128x128.
- Etiquetado automatico de escenas aereas: la sonda ResNet-18 clasifica imagenes en 30 categorias con 96,73 % de precision, util para preetiquetar grandes volumenes antes de revision humana.
- Aumento de datos para entrenamiento: la cDCGAN y el DDPM generan imagenes sinteticas condicionadas por clase para ampliar conjuntos pequenos de teledeteccion, aunque con FID alto (163-222) que limita su realismo.
- Prototipado de compresion latente: el beta-VAE espacial permite explorar representaciones latentes de escenas urbanas con reconstruccion de alta fidelidad (SSIM 0,9724) para tareas de recuperacion o clustering.
- Generacion de texto de planificacion urbana: el MiniGPT de 4 capas puede producir descripciones breves de politicas o escenarios a partir de plantillas, con perplejidad de 1,113 en el conjunto de evaluacion.
- Validacion de pipelines en hardware de consumo: el conjunto completo sirve como banco de pruebas reproducible para medir latencia y calidad de modelos generativos en una GPU de 6 GB, comparando familias (AE, VAE, GAN, diffusion) bajo condiciones identicas.
- Investigacion academica sobre presupuesto computacional: los scripts de verificacion sin mocks del repositorio permiten reproducir el protocolo de 100 epocas y comparar metricas entre arquitecturas.

## Benchmarks y rendimiento

| Modelo | Parametros | Metrica principal | Latencia |
|---|---|---|---|
| U-Net DAE (sigma=0,15) | 3,87 M | PSNR 30,70 ± 0,06 dB (+8,13 dB), SSIM 0,9160 ± 0,0006 | 5,93 (0,95) ms |
| beta-VAE espacial | 3,75 M | PSNR limpio 33,29 ± 0,85 dB, SSIM 0,9724 ± 0,0026, KL 45,44 ± 1,95 | 7,01 (1,43) ms |
| ResNet-18 (30 clases) | 11,19 M | Test Acc 96,73 % (1.449/1.498), Val Acc 96,14 %, Macro F1 0,9659 | No disponible |
| cDCGAN (EMA) | 15,80 M (G+D) | KID 0,1294 ± 0,0132, FID 222,82 ± 5,61, Probe 15,91 ± 4,35 % | 3,71 (1,40) ms |
| DDPM / DDIM-50 (FP32) | 2,80 M | KID 0,1002 ± 0,0005, FID 163,47 ± 1,09, Probe 18,60 ± 0,52 % | 656,24 (75,00) ms |
| MiniGPT Policy LM (4L) | 3,23 M | Cross-Entropy 0,1071 ± 0,0013, Perplejidad 1,113 ± 0,001, BPC 0,1546 ± 0,0019 | No disponible |

Las metricas corresponden a medias de 3 semillas con desviacion estandar (ddof=1). No se han publicado resultados de benchmarks comparativos frente a modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por checkpoint individual, dado que el mayor pesa 15,80 M de parametros (cDCGAN) y el mayor consumo documentado durante el entrenamiento fue de 6 GB en una RTX 4050.
- GPU recomendadas: cualquier GPU con 6 GB o mas permite entrenar e inferir; el autor uso una NVIDIA GeForce RTX 4050 de 6 GB y 50 W de TGP.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3050, RTX 4050, RTX 4060 o superiores; tambien en GPUs integradas con suficiente memoria compartida para inferencia a 128x128.
- Opciones de despliegue: PyTorch nativo (los pesos son .pth); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no son modelos de lenguaje estandar.
- Latencia y throughput estimados: 3,71 ms para la cDCGAN, 5,93 ms para el U-Net DAE, 7,01 ms para el beta-VAE y 656,24 ms para el DDPM con 50 pasos DDIM, todos medidos en la RTX 4050 a 128x128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UrbanGen AI (U-Net DAE) | 3,87 M | 128x128 RGB | PSNR 30,70 dB, SSIM 0,9160 | MIT | Hugging Face, GitHub |
| UrbanGen AI (beta-VAE) | 3,75 M | 128x128 RGB | PSNR 33,29 dB, SSIM 0,9724 | MIT | Hugging Face, GitHub |
| UrbanGen AI (DDPM) | 2,80 M | 128x128 RGB | KID 0,1002, FID 163,47 | MIT | Hugging Face, GitHub |
| Alternativas de teledeteccion | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables externos en la informacion proporcionada; la comparativa interna entre los propios checkpoints es la unica referencia disponible.

## Limitaciones y advertencias

- Resolucion fija de 128x128 RGB: no se documenta soporte para imagenes de mayor resolucion, lo que limita su uso directo en aplicaciones de teledeteccion de alta resolucion.
- FID elevado en los modelos generativos (163,47 en DDPM y 222,82 en cDCGAN): las imagenes sinteticas pueden presentar artefactos y no son aptas para publicacion sin revision.
- Probe de clasificacion bajo en las muestras generadas (15,91 % en cDCGAN y 18,60 % en DDPM): indica que las imagenes sinteticas no conservan bien la semantica de clase.
- El MiniGPT de 4 capas y 3,23 M de parametros tiene capacidad linguistica muy limitada; no es un modelo de lenguaje general y no se documentan idiomas soportados.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, pero al ser modelos entrenados solo sobre AID, su generalizacion a otras fuentes de imagenes aereas no esta verificada.
- La licencia MIT permite uso comercial, pero no se documentan garantias de rendimiento en produccion ni procesos de validacion externos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion comunitaria ni mantenimiento continuado.
- No se documenta soporte de cuantizacion, tool calling ni integracion con frameworks de despliegue estandar.

## Enlaces

- Hugging Face: https://huggingface.co/CBABHI/UrbanGen-AI-Models
- Repositorio GitHub: https://github.com/AbhayBhise/Urban-GenAI
