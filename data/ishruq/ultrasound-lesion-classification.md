# ishruq/ultrasound-lesion-classification

## Resumen

Ultrasound-lesion-classification es un sistema de clasificación binaria (benigno frente a maligno) de lesiones en ecografías mamarias en modo B. Lo desarrollan Hasin Ishruq y Ananya Tabassum en el marco de su proyecto de fin de carrera en el Department of CSE de la Daffodil International University (2026). No es un modelo único, sino un ensamblado apilado de cinco redes: un localizador de lesiones basado en U-Net con encoder ConvNeXt-Tiny, tres clasificadores sobre el recorte cuadrado de la lesión (DINOv3 ViT-Large/16, ConvNeXt-Tiny y DenseNet-121) y un cuarto clasificador ConvNeXt-Tiny sobre la imagen completa; una regresión logística combina los logits con tres descriptores geométricos de la lesión (área, relación de aspecto y profundidad).

El sistema resuelve el problema de la generalización entre poblaciones y equipos distintos: se entrena con 3.965 imágenes de cinco conjuntos públicos de cinco países (Brasil, Polonia, Egipto, China y España) y se evalúa externamente sobre 2.301 imágenes de dos hospitales chinos (GDPH&SYSUCC) nunca vistas durante el desarrollo. En esa prueba externa alcanza un AUROC de 0,904 (IC 95 %: 0,890-0,919), ligeramente por encima de dos radiólogos que puntúan con BI-RADS (0,891 y 0,880).

Es relevante ahora por dos motivos: demuestra que un ensamblado con un backbone DINOv3 afinado y diversidad de arquitecturas puede competir con lectura humana en datos externos, y publica los pesos reales del sistema (los checkpoints de la semilla 42 que se conservaron), no solo resultados. El repositorio ocupa 0,8 GB y se distribuye bajo licencia DINOv3 de Meta, con uso previsto exclusivamente de investigación y docencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado apilado: U-Net (encoder ConvNeXt-Tiny) + DINOv3 ViT-Large/16 + ConvNeXt-Tiny + DenseNet-121 + ConvNeXt-Tiny, con regresion logistica final |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 256 x 256 y recortes cuadrados de lesion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagen; sin componente de texto) |
| Licencia | dinov3-license (Meta); uso previsto de investigacion y docencia, no dispositivo medico |
| Formato de pesos | safetensors (un fichero por miembro) + config.json para el stacker |

## Arquitectura y entrenamiento

El pipeline tiene dos etapas. Primero, un U-Net con encoder ConvNeXt-Tiny procesa la ecografía completa a 256 x 256 y produce una máscara de la lesión; el sistema recorta un cuadrado alrededor de ella. Después, cuatro clasificadores puntúan la imagen: el miembro B (DINOv3 ViT-Large/16, afinado completamente) sobre el recorte cuadrado, el miembro C (ConvNeXt-Tiny) sobre el recorte, el miembro D (DenseNet-121) sobre el recorte y el miembro G (ConvNeXt-Tiny) sobre la ecografía completa. La diversidad de backbones (ViT grande, ConvNeXt y DenseNet) aporta señales complementarias.

El apilador es una regresión logística entrenada sobre las predicciones de validación, no sobre el entrenamiento: recibe la media de los logits de B, C y D, el logit de G y tres características geométricas de la lesión (área, relación de aspecto y profundidad). El umbral de decisión (0,430, punto de Youden en validación) se fija también con predicciones de validación agrupadas de las tres semillas del proyecto. Los datos de entrenamiento son 3.965 imágenes con etiquetas de biopsia o del estándar de referencia del conjunto, depuradas de duplicados exactos y casi duplicados; la partición es 85 % entrenamiento y 15 % validación disjunta por grupos (semilla 42). No se menciona RLHF ni ajuste por preferencias, algo esperable en un modelo de clasificación de imagen.

## Capacidades

- Clasificación binaria de lesiones mamarias en ecografía modo B: devuelve predicción, probabilidad de malignidad y umbral aplicado.
- Localización automática de la lesión dentro de la ecografía completa mediante segmentación U-Net.
- Extracción de características geométricas de la lesión (área, relación de aspecto, profundidad) e integración en la decisión final.
- Inferencia sobre CPU con reproducibilidad de las predicciones guardadas (desviación inferior a 0,004 logits).
- Interfaz de pipeline en Python (`Pipeline.from_pretrained` y `predict`) y ejecución por línea de comandos con guardado de figura.
- Demo pública en Hugging Face Spaces y sitio web del proyecto.
- No soporta elastografía, imagen 3D ni vídeo.
- No detecta presencia de lesión: ante una imagen sin lesión, puntúa igualmente la región más parecida a una lesión.
- No ofrece tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no hay componente de texto).

## Casos de uso

- Reproducción de resultados académicos: el pipeline completo, el preprocesado y los scripts están publicados en GitHub, de modo que un grupo de investigación puede replicar el AUROC externo de 0,904 sobre GDPH&SYSUCC y verificar la coherencia de los pesos.
- Docencia en imagen médica: sirve para ilustrar un ensamblado apilado con validación disjunta por grupos, control de duplicados y evaluación externa con intervalos de confianza por bootstrap agrupado.
- Estudio de generalización entre países: al entrenar con cinco conjuntos de cinco países y evaluar en dos hospitales chinos, permite analizar el efecto del dominio (equipo, población, protocolo) en clasificadores de ecografía.
- Comparación de backbones en imágenes médicas: los cuatro miembros permiten medir de forma controlada el rendimiento de un ViT grande (DINOv3 ViT-L/16) frente a ConvNeXt-Tiny y DenseNet-121 sobre el mismo recorte.
- Análisis de sesgos por tamaño de lesión: la model card señala que las lesiones malignas pequeñas se detectan con menos fiabilidad y que parte de la discriminación externa proviene del tamaño; el sistema sirve para cuantificar ese atajo.
- Prototipado de herramientas de apoyo a la lectura en investigación: con la salvedad de que no es un dispositivo médico, puede integrarse en entornos de laboratorio para generar puntuaciones y mapas Grad-CAM cualitativos que se discutan con radiólogos.
- Estudio de explicabilidad: los mapas Grad-CAM, aunque gruesos y cualitativos, permiten comparar la atención del modelo con las regiones que marca un especialista.

## Benchmarks y rendimiento

Prueba externa: GDPH&SYSUCC (Mo et al., IEEE TMI 2023), 2.301 imágenes de dos hospitales chinos, nunca usadas para entrenamiento ni selección de modelo, una imagen por grupo de bytes idénticos. Intervalos de confianza del 95 % por bootstrap agrupado sobre casi duplicados.

| Sistema | AUROC (IC 95 %) |
|---|---|
| Esta release build (semilla 42, miembros B, C, D y G) | 0,904 (0,890-0,919) |
| Sistema final de la tesis F (tres semillas por miembro, más miembro A) | 0,910 (0,896-0,925) |
| Radiólogo 1, categoría BI-RADS | 0,891 |
| Radiólogo 2, categoría BI-RADS | 0,880 |

En el umbral almacenado (0,430), la release build alcanza sensibilidad 0,813 y especificidad 0,838 sobre esta prueba. En el desarrollo leave-one-country-out de la tesis, el sistema F obtuvo un AUROC medio de 0,902 sobre los cinco países. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,8 GB en safetensors, lo que sugiere que la inferencia en FP32 cabe holgadamente en GPU de consumo, aunque el autor no publica cifras de memoria.
- GPU recomendadas: no disponibles en la documentación; por el tamaño de los backbones (ViT-L/16, ConvNeXt-Tiny, DenseNet-121, U-Net), una GPU con 8-16 GB de VRAM debería ser suficiente, pero es una estimación, no un dato del autor.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio; el autor confirma que las predicciones se reproducen en CPU con desviación inferior a 0,004 logits.
- Opciones de despliegue: el paquete `lesionstack` instalado desde el repositorio de GitHub (`pip install -r requirements.txt`), con API Python y línea de comandos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Evaluación externa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultrasound-lesion-classification (este) | Ensamblado apilado con DINOv3 ViT-L/16, ConvNeXt-Tiny y DenseNet-121 | 3.965 imágenes, 5 países | AUROC 0,904 en 2.301 imágenes de 2 hospitales chinos | dinov3-license | Pesos en Hugging Face, código en GitHub |
| Sistema F de la tesis (no publicado como pesos) | Igual que el anterior más miembro A y tres semillas | 3.965 imágenes, 5 países | AUROC 0,910 en el mismo conjunto externo | no disponible | Solo resultados en la tesis |
| Lectura de radiólogos con BI-RADS (referencia humana) | Juicio clínico | no aplica | AUROC 0,891 y 0,880 en el mismo conjunto | no aplica | no aplica |

No se dispone de información sobre otros modelos públicos comparables de clasificación de lesiones en ecografía mamaria en la documentación proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: no debe usarse para diagnóstico, cribado, triaje, decisiones de tratamiento ni ninguna decisión sobre una persona. No ha sido validado de forma prospectiva ni en flujos clínicos reales.
- Solo datos públicos retrospectivos; la prueba externa proviene de un único país (China), lo que limita la generalización a otras poblaciones y equipos.
- Las lesiones malignas pequeñas se detectan con menos fiabilidad que las grandes, y parte de la discriminación externa procede del tamaño de la lesión, un posible atajo.
- El miembro que usa la imagen completa puntuó por sí solo tan alto como el sistema completo en la prueba externa (hallazgo de la tesis sin explicación).
- Los mapas Grad-CAM son gruesos y cualitativos; no demuestran que el modelo use los mismos rasgos que un radiólogo.
- El apilador se ajustó sobre un conjunto de validación pequeño; en BUS-UCLM resultó peor que una media simple de los miembros.
- La release build no forma parte del análisis pre-registrado: su resultado externo se calculó tras desvelar el conjunto de prueba, a partir de las predicciones guardadas de la semilla 42.
- Espera una única imagen de ecografía modo B con una lesión; no detecta ausencia de lesión y no admite elastografía, 3D ni vídeo.
- La licencia DINOv3 de Meta restringe el uso; debe revisarse antes de cualquier aplicación comercial. El conjunto BUSI no declara licencia por parte de sus autores.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí el de falsos positivos y negativos en la clasificación; el umbral está fijado para un punto de Youden concreto y no debe trasladarse sin recalibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishruq/ultrasound-lesion-classification
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ashik1236/ultrasound-lesion-classification
- Sitio web del proyecto: https://ultrasound-lesion-classification.vercel.app
- Código, preprocesado y pipeline completo: https://github.com/ishruq1317/Ultrasound_Lesion_Classification
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- BUS-BRA (Gómez-Flores et al., Med Phys 2024): https://doi.org/10.1002/mp.16812
- BrEaST-Lesions_USG (Pawłowska et al., Sci Data 2024): https://doi.org/10.7937/9WKK-Q141
- BUSI (Al-Dhabyani et al., Data in Brief 2020): https://doi.org/10.1016/j.dib.2019.104863
- BUSI-WHU (Mendeley Data): https://doi.org/10.17632/k6cpmwybk3.3
- BUS-UCLM (Mendeley Data): https://doi.org/10.17632/7fvgj4jsp7.3
