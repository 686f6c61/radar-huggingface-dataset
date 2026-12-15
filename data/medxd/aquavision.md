# medxd/aquavision

## Resumen

AquaVision es una coleccion de tres variantes de CycleGAN entrenadas desde cero para la mejora de imagenes subacuaticas (underwater image enhancement) sin pares de imagenes emparejadas. Lo desarrolla el usuario medxd y se publica en Hugging Face con el identificador `medxd/aquavision`. El problema que resuelve es la degradacion caracteristica de las imagenes tomadas bajo el agua (perdida de contraste, dominante azul-verdosa, dispersion), actuando como etapa de preprocesado antes de tareas como la deteccion de residuos marinos.

Las tres variantes (A, B y C) comparten arquitectura: un generador ResNet de 6 bloques con normalizacion de instancia (aproximadamente 7,8 millones de parametros por generador) y un discriminador PatchGAN de 70x70 con 3 capas. Se entrenaron sobre el conjunto UIEB (890 pares, con 150 reservados para test) durante 200 epocas con recortes de 128 px. La variante C, la mas completa, anade consistencia de bordes mediante mapas de gradiente Sobel normalizados y una regularizacion debil de color basada en el prior gray-world.

El modelo es relevante porque demuestra que un CycleGAN entrenado con datos no emparejados y a resolucion de recorte baja (128 px) puede superar a metodos clasicos de mejora (gray world, CLAHE y su combinacion) en metricas de referencia sobre UIEB, con un coste de entrenamiento de aproximadamente 1,1 horas por variante en una sola GPU CUDA. Es un modelo pequeno, de codigo abierto en cuanto a pesos, pero con licencia no especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CycleGAN: generador ResNet con 6 bloques (ngf=64, instance norm) y discriminador PatchGAN 70x70 de 3 capas |
| Parametros totales | Aproximadamente 7,8 M por generador (G_AB y G_BA); el checkpoint incluye ambos generadores y ambos discriminadores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a imagen) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`, checkpoints `final.pt` por variante) |

## Arquitectura y entrenamiento

Cada variante es un CycleGAN con dos generadores (`G_AB` para degradado a claro, `G_BA` para claro a degradado) y dos discriminadores PatchGAN (`D_A`, `D_B`). El generador es una ResNet con 6 bloques residuales, `ngf=64` y normalizacion de instancia; el discriminador es un PatchGAN de 70x70 con 3 capas. El entrenamiento se realizo desde cero sobre UIEB con datos no emparejados (los dominios degradado y claro provienen de subconjuntos disjuntos de imagenes), durante 200 epocas: 100 con tasa de aprendizaje constante y 100 con decaimiento lineal. Se uso el optimizador Adam (lr 2e-4, beta=(0.5, 0.999)), batch size 1, recortes de 128 px y semilla 42, con un coste de aproximadamente 1,1 horas por variante en una GPU CUDA.

Las tres variantes se diferencian en la funcion de perdida. La variante A (baseline) usa perdida adversarial LSGAN, consistencia de ciclo y consistencia de identidad. La variante B anade consistencia de bordes mediante mapas de gradiente Sobel normalizados con lambda=1.0. La variante C anade a B una regularizacion debil de color basada en el prior gray-world con lambda=0.5. No se menciona uso de RLHF ni DPO, al no tratarse de un modelo de lenguaje. Tampoco se describen innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Mejora de imagenes subacuaticas no emparejadas: restauracion de contraste y color en imagenes degradadas por el medio acuatico, mapeando el dominio degradado al dominio claro.
- Traduccion imagen a imagen no supervisada (unpaired image-to-image translation) mediante CycleGAN.
- Preprocesado para pipelines de vision por computador, en particular deteccion de residuos marinos.
- Preservacion de estructura mediante consistencia de ciclo e identidad (variante A) y consistencia de bordes con Sobel (variantes B y C).
- Correccion de color debil mediante prior gray-world (variante C).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de imagen.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Preprocesado para deteccion de residuos marinos: las imagenes capturadas por vehiculos submarinos o boyas se pasan por `G_AB` antes de un detector de objetos, de modo que la mejora de contraste y color facilita la deteccion. El modelo se diseno explicitamente para esta tarea segun la model card.
- Monitorizacion de arrecifes de coral: aplicar la variante C a imagenes de camaras subacuaticas fijas para normalizar la dominante de color y permitir comparaciones temporales de salud del arrecife con mayor consistencia cromatica.
- Inspeccion de infraestructura subacuatica: enhancement de imagenes de tuberias, pilotes o cascos de barco antes de un analisis de corrosion o fisuras, aprovechando la consistencia de bordes de las variantes B y C para no perder detalle estructural.
- Investigacion marina con datos UIEB: usar los checkpoints como linea base reproducible (semilla 42, configuracion resuelta en `config_resolue.yaml`) para comparar nuevos metodos de mejora subacuatica frente a las metricas PSNR, SSIM, UIQM y UCIQE publicadas.
- Generacion de datos aumentados: traducir imagenes claras a su version degradada con `G_BA` para aumentar datasets de entrenamiento de detectores robustos a condiciones subacuaticas.
- Prototipado en robotica submarina: integracion del generador (aproximadamente 7,8 M de parametros) en un ROV o AUV con GPU embebida para mejora en tiempo real de la señal de camara antes de la navegacion visual.
- Analisis de calidad de agua por imagen: usar la mejora como etapa previa a la estimacion de turbidez o visibilidad a partir de imagenes de camaras sumergidas.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado de UIEB (150 imagenes, 128 px). Media mas o menos semiancho del intervalo de confianza al 95 %. PSNR y SSIM se miden frente a las imagenes de referencia de UIEB; UIQM y UCIQE son indices sin referencia.

| Metodo | PSNR | SSIM | UIQM | UCIQE |
|---|---|---|---|---|
| Entrada sin procesar | 17,566 ± 0,758 | 0,762 ± 0,022 | 2,926 ± 0,089 | 0,502 ± 0,013 |
| Gray world | 17,288 ± 0,595 | 0,763 ± 0,022 | 2,965 ± 0,081 | 0,548 ± 0,014 |
| CLAHE | 16,045 ± 0,505 | 0,819 ± 0,011 | 3,205 ± 0,049 | 0,530 ± 0,011 |
| Gray world + CLAHE | 16,080 ± 0,478 | 0,802 ± 0,016 | 3,350 ± 0,043 | 0,575 ± 0,011 |
| AquaVision A | 20,340 ± 0,456 | 0,789 ± 0,013 | 3,449 ± 0,041 | 0,594 ± 0,007 |
| AquaVision B | 20,704 ± 0,436 | 0,816 ± 0,013 | 3,469 ± 0,039 | 0,596 ± 0,006 |
| AquaVision C | 20,875 ± 0,419 | 0,819 ± 0,013 | 3,464 ± 0,038 | 0,599 ± 0,006 |

La model card advierte de que las referencias de UIEB son salidas del metodo de mejora preferido por jueces humanos, no verdad de campo fisica, y que UIQM y UCIQE reaccionan a saturacion y contraste, por lo que deben leerse con cautela. La tabla completa, que incluye la linea base de estiramiento de percentiles 1-99, esta en `uieb_test_synthese.md`.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de menos de 1 GB para un generador de aproximadamente 7,8 M de parametros a 128 px o resoluciones moderadas; no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU CUDA; el entrenamiento se realizo en una sola GPU CUDA (modelo no especificado) con un coste de aproximadamente 1,1 horas por variante.
- Cabe en GPU de consumo: si, con margen amplio, al tratarse de un modelo de menos de 10 M de parametros por generador.
- Opciones de despliegue: inferencia directa con PyTorch cargando `final.pt` y las definiciones de red del proyecto (`aquavision.models.networks.define_G`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de la misma categoria en la informacion disponible. La model card solo compara contra metodos clasicos de procesado de imagen (gray world, CLAHE, gray world + CLAHE y estiramiento de percentiles 1-99), no contra otros modelos generativos de mejora subacuatica.

| Metodo | Tipo | PSNR | SSIM | Licencia |
|---|---|---|---|---|
| AquaVision C | CycleGAN (ResNet 6 bloques, ~7,8 M por generador) | 20,875 | 0,819 | No disponible |
| Gray world + CLAHE | Procesado clasico | 16,080 | 0,802 | No aplica |
| CLAHE | Procesado clasico | 16,045 | 0,819 | No aplica |
| Gray world | Procesado clasico | 17,288 | 0,763 | No aplica |

## Limitaciones y advertencias

- Licencia no especificada: no se indica si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Los datos de UIEB estan sujetos a sus propios terminos de uso, que no se detallan en la model card.
- Las referencias de UIEB no son verdad de campo fisica, sino salidas del metodo preferido por jueces humanos; las metricas PSNR y SSIM deben interpretarse en ese contexto.
- UIQM y UCIQE son indices sin referencia sensibles a saturacion y contraste; pueden favorecer imagenes sobre-saturadas que no sean fieles a la escena real.
- El entrenamiento se realizo con recortes de 128 px; el comportamiento a resoluciones mucho mayores no esta documentado.
- Riesgo de artefactos propios de CycleGAN: alucinacion de texturas, cambios de color no fidedignos o perdida de detalle fino en escenas con iluminacion extrema.
- Los checkpoints dependen de las definiciones de red del proyecto (`aquavision.models.networks.define_G`); no son autocontenidos y requieren el codigo del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- No se han documentado sesgos especificos, pero el modelo esta entrenado exclusivamente con UIEB, por lo que su generalizacion a otros entornos acuaticos (agua dulce, gran profundidad, iluminacion artificial) es incierta.

## Enlaces

- Hugging Face: https://huggingface.co/medxd/aquavision
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion proporcionada.
