# amitkumariitm/DINOv3-Comma2k19-Temporal-V3

## Resumen

DINOv3-Comma2k19-Temporal-V3 es un modelo de prediccion de trayectorias futuras de vehiculos basado en el backbone visual DINOv3 ViT-B/16 de Meta (facebook/dinov3-vitb16-pretrain-lvd1689m). Lo desarrolla el usuario amitkumariitm como modelo de investigacion privado, con un cabezal de forecasting entrenado extremo a extremo sobre datos del dataset Comma2k19 preprocesados en ventanas temporales de ocho fotogramas.

El modelo recibe una secuencia de ocho imagenes RGB (64x192) y un historial de pose de 20 pasos a 10 Hz, y predice ocho posiciones futuras entre 0,5 y 4 segundos. Su relevancia esta en que muestra una mejora cuantificada frente a su version V2 (reduccion de ADE del 19,51% en el holdout V3), aunque con un alcance estrictamente experimental y sin evaluacion en bucle cerrado.

El repositorio pesa 0,3 GB e incluye dos ficheros de pesos: planner.safetensors (red completa con backbone y cabezal) y motion.safetensors (comparativa solo de movimiento). No es un modelo de lenguaje: no genera texto ni soporta tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 (DINOv3) + cabezal de forecasting de trayectorias, entrenado extremo a extremo |
| Parametros totales | no disponible (backbone ViT-B/16 de DINOv3; cifra exacta no publicada en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; usa ventanas de 8 fotogramas y 20 pasos de historial) |
| Tipos de cuantizacion | no disponible; inferencia en FP32 (CPU) y BF16 autocast (GPU) |
| Idiomas soportados | no disponible (modelo de vision y trayectorias, no de texto) |
| Licencia | dinov3-license (other), enlazada al LICENSE.md de dinov3 de facebookresearch |
| Formato de pesos | safetensors (planner.safetensors y motion.safetensors) |

## Arquitectura y entrenamiento

El modelo parte del backbone facebook/dinov3-vitb16-pretrain-lvd1689m, un ViT-B/16 de DINOv3. Sobre ese backbone se anade un cabezal de prediccion de trayectorias y se optimiza todo de forma extremo a extremo en una unica GPU L40S. La entrada visual es un tensor RGB uint8 de forma [batch, 8, 64, 192, 3], tomado en los indices de video -35 a 0 cada cinco fotogramas; la entrada de pose es float32 [batch, 20, 2], muestreada de -1,9 a 0 segundos a 10 Hz, con coordenadas hacia delante e izquierda en metros en el marco de la camara actual. La salida son ocho posiciones entre 0,5 y 4 segundos.

El entrenamiento utilizo 149.691 ventanas procedentes de 76 grabaciones del dataset Comma2k19. Se hicieron dos epochs iniciales sobre los chunks 1-3 y tres epochs adicionales sobre el conjunto ampliado. El checkpoint seleccionado fue el epoch 3 de la etapa final, elegido por ADE de validacion minimo. La ejecucion V3 usa una sola semilla (42) y un unico checkpoint; V2, en cambio, emplea un ensemble de tres semillas. Los detalles de preprocesado, checks y ablaciones estan en el repositorio de codigo del autor.

## Capacidades

- Prediccion de trayectoria futura de un vehiculo: ocho posiciones futuras entre 0,5 y 4 segundos en el marco de camara.
- Procesamiento de secuencias visuales: consume 8 fotogramas RGB de baja resolucion (64x192).
- Integracion de historial de pose: usa 20 pasos a 10 Hz como entrada complementaria.
- Modelo de comparacion aislado: motion.safetensors permite evaluar solo la componente de movimiento frente a la red completa.
- No soporta generacion de texto, tool calling, agentes, razonamiento simbolico ni capacidades multilingues: es un modelo de vision y forecasting.
- No incluye modo thinking, vision generativa, audio ni interaccion conversacional.

## Casos de uso

- Investigacion en prediccion de trayectorias: sirve como punto de partida reproducible para experimentos academicos con el dataset Comma2k19, ya que se publican ventanas, semilla y checkpoint exactos.
- Estudio comparativo de backbones visuales: permite medir el impacto de sustituir un backbone DINOv3 por otro en una tarea de forecasting, evaluando ADE y FDE en el holdout V3.
- Analisis offline de clips de conduccion: el flujo inference.py permite procesar clips .npz reconstruidos con archive.py y extraer trayectorias estimadas para revision posterior por un analista.
- Benchmarking de tecnicas de video de bajo coste: la resolucion 64x192 y el muestreo cada cinco fotogramas lo hacen util para explorar pipelines de bajo gasto computational.
- Base para ablaciones de arquitectura: la separacion entre planner.safetensors y motion.safetensors facilita aislamiento de contribuciones.
- Docencia y formacion en vision aplicada: como ejemplo de dominio de punta (fine-tuning extremo a extremo de un ViT con un cabezal regresivo).
- Advertencia: no debe usarse para control de vehiculo ni como garantia de seguridad vial; no hay evaluacion en bucle cerrado.

## Benchmarks y rendimiento

Metricas en bucle abierto (ADE y FDE en metros, cuanto menor mejor; reduccion positiva favorece a V3):

| Evaluacion | Ventanas | Grabaciones | V2 ADE | V3 ADE | V2 FDE | V3 FDE | Reduccion ADE |
|---|---:|---:|---:|---:|---:|---:|---:|
| Validacion | 182 | 3 | 0,9663 | 0,9682 | 2,5867 | 2,5921 | -0,19% |
| Test V1 | 182 | 4 | 1,0811 | 1,0475 | 2,9249 | 2,8309 | +3,10% |
| Holdout V2 | 1.512 | 4 | 0,8199 | 0,6945 | 2,1875 | 1,8337 | +15,30% |
| Holdout V3 | 9.674 | 4 | 0,7496 | 0,6034 | 2,0124 | 1,6024 | +19,51% |

Solo el holdout V3 es nuevo en este proyecto. Ambas versiones usaron las mismas timestamps ancla y objetivos; V2 conserva su muestreo y resolucion originales. Las diferencias entre V2 y V3 incluyen cambios en datos, caracteristicas de historial, muestreo de camara, resolucion, arquitectura y tamano de ensemble.

## Requisitos de hardware

- Entrenamiento: una unica GPU NVIDIA L40S (según el autor).
- Inferencia CPU: la comprobacion de ejemplo usa FP32 en CPU.
- Inferencia GPU: soporta autocast BF16.
- VRAM estimada: no disponible en la informacion proporcionada; el repositorio pesa 0,3 GB.
- GPUs recomendadas: no disponible; la L40S es la referencia de entrenamiento. Por tamano de backbone, encajaría en consumer GPUs modernas con holgura (24 GB o mas), pero no se confirma en la ficha.
- Opciones de despliegue: no soportado por vLLM, llama.cpp, Ollama ni TGI (no es un LLM). Ejecucion con Python, PyTorch 2.6.0 y torchvision 0.21.0 mas requirements.txt.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Entrada | Metrica ADE (holdout) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3-Comma2k19-Temporal-V3 | DINOv3 ViT-B/16 + cabezal | 8 fotogramas RGB 64x192 + 20 poses | 0,6034 (holdout V3) | dinov3-license | HF (repo del autor) |
| DINOv3-Comma2k19-Temporal-V2 | DINOv3, configuracion previa | no disponible en detalle | 0,7496 (holdout V3) | dinov3-license | Version previa del mismo proyecto |
| facebook/dinov3-vitb16-pretrain-lvd1689m | DINOv3 ViT-B/16 de Meta | imagenes individuales | No aplica (backbone generalista) | dinov3-license | HF (oficial) |

No se dispone de comparativas frente a otros trabajos de prediccion de trayectoria en la informacion proporcionada; el unico punto de comparacion documentado es la version V2 del mismo proyecto.

## Limitaciones y advertencias

- Dominio limitado: entrenado unicamente con conduccion en autopista del dataset Comma2k19; la generalizacion a otros entornos no esta establecida.
- Numero reducido de grabaciones (76 en entrenamiento y 3-4 en cada evaluacion): riesgo alto de sobreajuste a esos recorridos.
- Correcion no significativa en validacion (-0,19% de ADE): las mejoras se concentran en los holdouts.
- Datos de pose: las pose de referencia pueden usar estimacion offline, lo que no representa la disponibilidad en vehiculo real.
- Sin evaluacion en bucle cerrado; el autor advierte explicitamente que el experimento no establece seguridad vial y que no debe usarse para control de vehiculo.
- Licencia "dinov3-license": hay que revisar el LICENSE.md de dinov3 de facebookresearch para conocer restricciones de uso comercial.
- Single seed (42) y single checkpoint: la varianza entre ejecuciones no esta cuantificada.
- No es un modelo generativo de texto: no responde a capacidades de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amitkumariitm/DINOv3-Comma2k19-Temporal-V3
- Dataset: https://huggingface.co/datasets/amitkumariitm/DINOv3-Comma2k19-Temporal-V3-data
- Codigo (carpeta v3): https://github.com/amitkumariitmadras/dinov3-comma2k19/tree/main/v3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Modelo base: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
