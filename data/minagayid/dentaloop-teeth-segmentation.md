# minagayid/dentaloop-teeth-segmentation

## Resumen

DentaLoop teeth segmentation es un modelo de segmentacion semantica de dientes en radiografias panoramicas dentales, desarrollado por el usuario minagayid para la pagina Denta Lab de DentaLoop. Recibe una radiografia panoramica en escala de grises y devuelve una mascara binaria que marca los pixeles correspondientes a dientes. El modelo no numera las piezas dentales ni realiza diagnosticos: su unica tarea es la segmentacion binaria.

Tecnicamente se trata de un DeepLabV3 con backbone MobileNetV3-Large, inicializado con pesos de ImageNet y ajustado durante 3 epocas sobre 518 imagenes de entrenamiento con AdamW a 3e-4. La entrada es de 512x256 pixeles en escala de grises. El resultado publicado en el conjunto de validacion de 80 imagenes es un IoU medio de 0,718 y una precision por pixel de 0,944.

Su relevancia es limitada pero concreta: cubre un caso de uso acotado (deteccion de dientes en panoramicas) con datos y codigo publicos bajo licencia CC0, y sirve como punto de partida reproducible para tareas de segmentacion dental. El propio autor advierte que el entrenamiento es minimo (3 epocas, 42 segundos) y que las metricas no deben interpretarse como convergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3 con backbone MobileNetV3-Large |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 512x256 en escala de grises) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | CC0-1.0 |
| Formato de pesos | PyTorch state dict (`teeth_seg.pt`, salida de 2 clases) |

## Arquitectura y entrenamiento

El modelo es un segmentador semantico DeepLabV3 con backbone MobileNetV3-Large, preentrenado en ImageNet y ajustado sobre el conjunto de datos `humansintheloop/teeth-segmentation-on-dental-x-ray-images` de Kaggle (licencia CC0). Ese conjunto contiene 598 radiografias panoramicas con 15.318 poligonos anotados a mano. El reparto usado fue de 518 imagenes para entrenamiento y 80 para validacion.

El entrenamiento se realizo con los dientes tratados como una unica clase, entrada de 512x256 en escala de grises, 3 epocas, optimizador AdamW con tasa de aprendizaje 3e-4 y una duracion total de 42 segundos. El autor indica explicitamente que este entrenamiento constituye un suelo y no un techo, y que mas epocas y mayor resolucion de entrada son los siguientes pasos obvios. No se menciona uso de RLHF, DPO ni tecnicas de aumento de datos o decodificacion especulativa.

## Capacidades

- Segmentacion binaria de dientes en radiografias panoramicas dentales: devuelve una mascara que distingue pixeles de diente frente a fondo.
- Entrada restringida a radiografias panoramicas en escala de grises a 512x256.
- No numera las piezas dentales: aunque las etiquetas originales contienen numeros FDI, el modelo no predice esa numeracion.
- No realiza diagnosticos, mediciones clinicas ni planes de tratamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Preprocesado en pipelines de analisis dental: el modelo genera una mascara de dientes que puede alimentar etapas posteriores (recorte de regiones, medicion de area dentaria o clasificacion por pieza) en un flujo de investigacion o prototipado.
- Etiquetado asistido en proyectos de anotacion: la mascara binaria puede servir como propuesta inicial para anotadores humanos que despues refinen los contornos y asignen numeros FDI.
- Demostracion educativa de segmentacion semantica: al ser un modelo pequeno con codigo de entrenamiento publico en un kernel de Kaggle, resulta util para ensenar el flujo completo de fine-tuning de DeepLabV3 sobre datos medicos.
- Prototipo de funcionalidad en la pagina Denta Lab de DentaLoop: el autor lo construye para cubrir la carencia declarada de lectura de radiografias en esa pagina, siempre que se sirva y valide en la pagina en vivo.
- Filtrado y control de calidad de imagenes: detectar si una panoramica contiene dientes segmentables antes de pasarla a otras herramientas o revisiones.
- Base para una segunda fase de numeracion dental: como las etiquetas del conjunto original incluyen numeros FDI, la mascara generada por este modelo puede combinarse con un clasificador posterior que asigne la numeracion por pieza.

## Benchmarks y rendimiento

| Metrica | Conjunto de validacion (80 imagenes) |
|---|---|
| IoU medio (dientes) | 0,718 |
| Precision por pixel | 0,944 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del backbone (MobileNetV3-Large) y la entrada de 512x256, es previsible que quepa en GPU de consumo, aunque no se aportan cifras.
- GPU recomendadas: no disponibles; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: previsible por la arquitectura ligera, sin datos confirmados en la informacion proporcionada.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama, TGI ni similares; el artefacto es un state dict de PyTorch (`teeth_seg.pt`) y el script de entrenamiento `train.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de segmentacion dental ni datos de alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenamiento minimo: 3 epocas y 42 segundos; el autor lo describe como un suelo y advierte que ninguna metrica debe leerse como convergida.
- Una sola clase: todos los dientes se etiquetan como "tooth"; no se predice la numeracion FDI aunque este presente en las etiquetas originales.
- Dominio restringido: solo radiografias panoramicas; no cubre bitewings, escaneos intraorales ni CBCT.
- No es una medicion clinica: una mascara sobre una radiografia no constituye diagnostico, plan de tratamiento ni comprobacion de ajuste.
- Riesgo de degradacion fuera del dominio de entrenamiento: entrenado con un unico conjunto publico de un unico equipo de anotacion; se espera peor rendimiento con otras maquinas y ajustes de exposicion.
- Restricciones de licencia: CC0-1.0, sin restricciones conocidas para uso comercial.
- Caveat de despliegue: el autor indica que ninguna pagina debe anunciar esta capacidad hasta que el modelo este servido y comprobado en la pagina en vivo.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y negativos en la mascara, especialmente con imagenes fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/minagayid/dentaloop-teeth-segmentation
- Kernel de entrenamiento en Kaggle: https://www.kaggle.com/code/minagayid/dentaloop-teeth-seg-v4
- Conjunto de datos: `humansintheloop/teeth-segmentation-on-dental-x-ray-images` en Kaggle (CC0)
- Pagina de Denta Lab: https://atlasworkbench.pages.dev (mencionada en la model card)
