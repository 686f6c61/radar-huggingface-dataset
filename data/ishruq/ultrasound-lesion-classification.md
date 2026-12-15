# ishruq/ultrasound-lesion-classification

## Resumen

`ishruq/ultrasound-lesion-classification` es un sistema de clasificacion de lesiones mamarias en ecografias B-mode que distingue entre benignas y malignas. Lo desarrollan Hasin Ishruq y Ananya Tabassum (Departamento de CSE, Daffodil International University) como proyecto de fin de carrera, y se publica en Hugging Face bajo el pipeline `image-classification`.

No es un modelo unico, sino un ensemble apilado: una U-Net con encoder ConvNeXt-Tiny localiza y recorta la lesion, tres clasificadores (DINOv3 ViT-Large/16, ConvNeXt-Tiny y DenseNet-121) puntuan el recorte cuadrado, un cuarto ConvNeXt-Tiny puntua la ecografia completa, y una regresion logistica combina los logits con descriptores geometricos de la lesion (area, aspecto, profundidad). El repositorio ocupa 0,8 GB y contiene los pesos en safetensors mas un `config.json` con el apilador.

Su relevancia es doble: por un lado, es un ejemplo reproducible de ensemble medico con validacion externa (AUROC 0,904 en un conjunto de dos hospitales chinos nunca visto durante el desarrollo); por otro, es un caso claro de modelo de investigacion con uso clinico explicitamente prohibido y licencia heredada de DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble apilado: U-Net (encoder ConvNeXt-Tiny) + DINOv3 ViT-Large/16 + ConvNeXt-Tiny (x2) + DenseNet-121 + regresion logistica |
| Parametros totales | no disponible (el repo pesa 0,8 GB; el desglose por miembro no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen: 256 x 256 en el localizador; recortes cuadrados en los clasificadores) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | dinov3-license (heredada de DINOv3, enlazada en la model card) |
| Formato de pesos | safetensors (5 ficheros) + `config.json` para el apilador |

## Arquitectura y entrenamiento

El pipeline tiene dos etapas. Primero, `lesion_finder_unet_convnext_tiny.safetensors` procesa la ecografia completa a 256 x 256 y segmenta la lesion. Segundo, el recorte se pasa a tres miembros (B: DINOv3 ViT-Large/16; C: ConvNeXt-Tiny; D: DenseNet-121), todos con fine-tuning completo, mientras que el miembro G (ConvNeXt-Tiny) evalua la imagen completa. El apilador es una regresion logistica entrenada sobre cinco entradas: la media de los logits de B, C y D, el logit de G, y tres descriptores de la lesion (area, aspecto, profundidad). El umbral de decision (0,430, punto de Youden en validacion) tambien se ajusta sobre predicciones de validacion.

Los datos de entrenamiento son 3.965 imagenes de lesion procedentes de cinco conjuntos publicos de cinco paises: BUS-BRA (Brasil), BrEaST-Lesions_USG (Polonia), BUSI (Egipto), BUSI-WHU (China) y BUS-UCLM (Espana). Se depuraron duplicados exactos y casi duplicados, y las etiquetas provienen de biopsia o del estandar de referencia de cada conjunto. El split es 85 % entrenamiento y 15 % validacion con grupos disjuntos (semilla 42). El apilador y el umbral se ajustaron solo con predicciones de validacion, agregando las tres semillas de entrenamiento del proyecto. No hay datos publicados sobre numero de tokens, aumento de datos, funcion de perdida ni uso de tecnicas como RLHF o DPO, que no aplican a un modelo de vision.

## Capacidades

- Clasificacion binaria benigno/maligno de lesiones mamarias en ecografias B-mode.
- Localizacion y segmentacion automatica de la lesion mediante U-Net antes de clasificar.
- Extraccion de descriptores geometricos de la lesion (area, aspecto, profundidad) integrados en el apilador.
- Deteccion de entradas fuera de dominio: el codigo `lesionstack` rechaza imagenes que no parezcan ecografias B-mode de mama (textura demasiado lejana a las de entrenamiento, imagenes claramente coloreadas o mayoritariamente brillantes). En pruebas rechazo el 0,2 % de las ecografias del test externo y el 100 % de 574 fotos, figuras e imagenes sinteticas.
- Salida con probabilidad de malignidad, prediccion y umbral, mas motivos de rechazo cuando la imagen no se acepta.
- No soporta elastografia, entrada 3D ni video.
- No detecta si existe lesion: en una imagen sin lesion puntua igualmente la region mas parecida a una lesion.
- No dispone de tool calling, modo de razonamiento, capacidades multilingues ni procesamiento de texto.

## Casos de uso

- Reproduccion academica del proyecto: el codigo de `lesionstack`, el preprocesado y los pesos permiten replicar los resultados del TFG y del test externo, algo util para asignaturas de deep learning medico y para validar la metodologia de ensemble apilado.
- Investigacion sobre generalizacion entre paises: con cinco conjuntos de cinco paises y un test externo de dos hospitales chinos, el modelo sirve como linea base para estudiar sesgo de dominio y validacion cruzada leave-one-country-out.
- Docencia en imagen medica: el pipeline completo (segmentacion, recorte, clasificacion, apilado con features geometricas) es un ejemplo didactico de como combinar redes heterogeneas y metadatos en un clasificador final.
- Desarrollo de prototipos de investigacion: un equipo puede cargar `Pipeline.from_pretrained('ishruq/ultrasound-lesion-classification')` y obtener probabilidad de malignidad para analizar cohortes retrospectivas, siempre fuera de decisiones clinicas.
- Filtrado de imagenes en pipelines de investigacion: el comprobador de dominio de `lesionstack` rechaza fotos, figuras y sinteticas, lo que ayuda a limpiar conjuntos de datos antes de anotarlos.
- Comparacion de backbones en imagen medica: al incluir DINOv3 ViT-Large/16, ConvNeXt-Tiny y DenseNet-121 en el mismo ensemble, sirve para estudiar que arquitectura aporta mas en ecografia mamaria con datos limitados.
- Evaluacion de calibracion y umbrales: el umbral 0,430 y las probabilidades permiten analizar curvas ROC y trade-offs sensibilidad/especificidad (0,813 / 0,838 en test externo) en trabajos de metodologia.

## Benchmarks y rendimiento

Test externo GDPH&SYSUCC (Mo et al., IEEE TMI 2023): 2.301 imagenes de dos hospitales chinos, nunca usadas para entrenamiento ni seleccion de modelo, una imagen por grupo de bytes identicos. Intervalos de confianza del 95 % por bootstrap agrupado sobre casi-duplicados.

| Sistema | AUROC (IC 95 %) |
|---|---|
| Esta release build (semilla 42, miembros B, C, D, G) | 0,904 (0,890 a 0,919) |
| Sistema final F de la tesis (tres semillas por miembro, mas miembro A) | 0,910 (0,896 a 0,925) |
| Radiologo 1, categoria BI-RADS | 0,891 |
| Radiologo 2, categoria BI-RADS | 0,880 |

En el umbral almacenado (0,430, punto de Youden en validacion), la release build alcanza sensibilidad 0,813 y especificidad 0,838 en este test. En el desarrollo leave-one-country-out de la tesis, el sistema F obtuvo un AUROC medio de 0,902 en los cinco paises. No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo pesa 0,8 GB, de los cuales DINOv3 ViT-Large/16 es el componente dominante (del orden de 300 M de parametros); en fp32 el conjunto completo cabe holgadamente en 4-6 GB de VRAM, y en fp16 en torno a 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM es suficiente para inferencia en fp32. Una RTX 3060, RTX 4070 o RTX 4090 lo ejecuta sin problemas; A100 o H100 no son necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas.
- Opciones de despliegue: el paquete `lesionstack` del repositorio de GitHub (PyTorch) y el Space de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay una comparativa directa publicada en la model card frente a otros modelos de clasificacion de lesiones mamarias en ecografia. La unica comparacion disponible es frente a dos radiologos (AUROC 0,891 y 0,880) y frente al sistema final de la tesis (0,910). Como referencias externas, existen modelos como los basados en BUSI o en el reto BUSI de clasificacion benigno/maligno, pero no se dispone de datos verificables para comparar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | AUROC externo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ishruq/ultrasound-lesion-classification | no disponible (0,8 GB en pesos) | no aplica | 0,904 | dinov3-license | Hugging Face + GitHub + Space |
| Sistema final F de la tesis (no publicado como pesos) | no disponible | no aplica | 0,910 | no disponible | no disponible |
| Radiologo 1 (BI-RADS) | no aplica | no aplica | 0,891 | no aplica | no aplica |
| Radiologo 2 (BI-RADS) | no aplica | no aplica | 0,880 | no aplica | no aplica |

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion, docencia y reproduccion de resultados. La model card prohibe explicitamente diagnostico, cribado, triaje, decisiones de tratamiento o cualquier decision sobre una persona.
- No es un dispositivo medico: no ha sido validado prospectivamente ni en flujos clinicos, ni comprobado para todos los escaneres, poblaciones o tipos de imagen.
- Solo analiza ecografia B-mode de mama. No soporta elastografia, 3D ni video, y no ha sido probado en rayos X ni en TC.
- No detecta si existe lesion: ante una imagen sin lesion puntua igualmente la region mas parecida a una lesion.
- El comprobador de dominio rechaza entradas que no parezcan ecografias B-mode de mama; en el test externo rechazo el 0,2 % de las imagenes, que no reciben prediccion.
- La release build no equivale al sistema final de la tesis: solo se guardaron los checkpoints de la semilla 42 y falta el miembro A, por lo que el AUROC externo (0,904) es ligeramente inferior al del sistema F (0,910). Ese resultado externo se calculo despues de desenmascarar el test, a partir de predicciones guardadas, y no formo parte del analisis preregistrado.
- Licencia `dinov3-license` heredada de DINOv3: conviene revisar sus terminos antes de cualquier uso comercial o redistribucion, ya que no es una licencia permisiva tipo MIT o Apache.
- Riesgo de alucinacion entendido como falsos positivos y falsos negativos: con sensibilidad 0,813 y especificidad 0,838 en test externo, una fraccion notable de casos se clasifica incorrectamente.
- Sesgos de dominio: el entrenamiento usa cinco conjuntos de cinco paises con distintos estandares de referencia y equipos; el rendimiento puede degradarse en poblaciones, escaneres o protocolos no representados.
- La licencia de BUSI no esta declarada por sus autores, lo que anade incertidumbre sobre la redistribucion de datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishruq/ultrasound-lesion-classification
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ashik1236/ultrasound-lesion-classification
- Web del proyecto: https://ultrasound-lesion-classification.vercel.app
- Codigo, preprocesado y pipeline completo: https://github.com/ishruq1317/Ultrasound_Lesion_Classification
- Seccion "Ultrasound check" del repositorio: https://github.com/ishruq1317/Ultrasound_Lesion_Classification#ultrasound-check
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- BUS-BRA (Gomez-Flores et al., Med Phys 2024): doi:10.1002/mp.16812
- BrEaST-Lesions_USG (Pawlowska et al., Sci Data 2024): doi:10.7937/9WKK-Q141
- BUSI (Al-Dhabyani et al., Data in Brief 2020): doi:10.1016/j.dib.2019.104863
- BUSI-WHU (Mendeley Data): doi:10.17632/k6cpmwybk3.3
- BUS-UCLM (Mendeley Data): doi:10.17632/7fvgj4jsp7.3
