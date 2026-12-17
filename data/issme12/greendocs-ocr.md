# Issme12/GreenDocs-OCR

## Resumen

GreenDocs-OCR es un adaptador LoRA experimental sobre el modelo fundacional GLM-OCR (zai-org/GLM-OCR), desarrollado por el usuario Issme12, orientado a la transcripcion de documentos empresariales y financieros de Kenia. El modelo cubre facturas de proveedores, facturas sinteticas con formato eTIMS, recibos de comercio impresos y extractos de dinero movil, con soporte para ingles, kiswahili y texto mixto entre ambos idiomas.

La adaptacion se realizo mediante LoRA con 1.572.864 parametros entrenables en precision FP16 con adaptadores FP32, y el objetivo de entrenamiento es la transcripcion de texto visible. Se trata de un proyecto en fase v0.1: el dataset sintetico esta completado, el fine-tuning inicial finalizado y la evaluacion del checkpoint en curso, con los pesos pendientes de publicacion tras dicha evaluacion.

Su relevancia actual es limitada pero ilustrativa: muestra un caso de especializacion regional (documentos financieros kenianos, incluido el sistema fiscal eTIMS) sobre un VLM de OCR, un nicho poco cubierto por los modelos generalistas. Al ser un adaptador sobre GLM-OCR, hereda la arquitectura y capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (GLM-OCR) con adaptacion LoRA |
| Parametros totales | no disponible (adaptador LoRA: 1.572.864 parametros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), kiswahili (sw), mixto en/sw |
| Licencia | no disponible |
| Formato de pesos | Adaptador PEFT/LoRA (libreria `peft`); pesos pendientes de evaluacion |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango montado sobre el modelo fundacional GLM-OCR de zai-org, un modelo vision-language para OCR y comprension de documentos. La adaptacion entrena 1.572.864 parametros en FP16 con adaptadores en FP32, con el objetivo de transcripcion de texto visible. No se especifica el rango del LoRA, las capas adaptadas ni hiperparametros de entrenamiento.

El entrenamiento inicial se realizo sobre 81 paginas sinteticas procedentes de 63 documentos fuente y 31 familias de plantillas. No se utilizaron registros financieros reales de clientes. El autor indica que la evaluacion comparativa frente al modelo fundacional esta en curso y que los resultados se publicaran tras la seleccion del checkpoint. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Transcripcion de texto visible en imagenes de documentos (image-to-text).
- Procesamiento de facturas de proveedores, facturas sinteticas estilo eTIMS, recibos de comercio impresos y extractos de dinero movil.
- Reconocimiento multilingue en ingles, kiswahili y texto mixto entre ambos.
- Comprension de documentos financieros como dominio especifico de especializacion.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think), vision adicional, audio ni otras capacidades especiales.
- La extraccion estructurada de informacion y el reconocimiento de tablas figuran en el roadmap, no como capacidades actuales.

## Casos de uso

- Digitalizacion de facturas de proveedores: el adaptador transcribe facturas empresariales kenianas a texto plano, util para alimentar sistemas de contabilidad a partir de documentos escaneados o fotografiados.
- Procesamiento de recibos de comercio: transcripcion de recibos impresos para registrar gastos operativos en pequenas y medianas empresas.
- Investigacion sobre documentos financieros: generacion de corpus de texto a partir de extractos de dinero movil para analisis academico o de producto.
- Flujos de captura documental para ERP: integracion como paso previo de OCR en pipelines de captura que alimentan un ERP, siempre con verificacion humana posterior.
- Investigacion sobre facturacion eTIMS: transcripcion de facturas sinteticas con el formato del sistema fiscal electronico keniano para estudiar su estructura y validar pipelines.
- Prototipado de inteligencia documental multilingue: evaluacion de un VLM especializado en entornos con mezcla de ingles y kiswahili, un caso poco cubierto por modelos generalistas.
- Apoyo a la digitalizacion de PYMEs: uso como base experimental para reducir el trabajo manual de introduccion de datos en negocios con documentacion en kiswahili.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion comparativa frente al modelo fundacional GLM-OCR esta en curso y que los resultados se publicaran tras la seleccion del checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base GLM-OCR y de la cuantizacion elegida, datos no especificados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador usa la libreria `peft`, por lo que requiere cargar el modelo base GLM-OCR y aplicar el adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- El roadmap menciona "despliegue local eficiente" como objetivo futuro, no como capacidad actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| GreenDocs-OCR (este) | Adaptador LoRA de 1,57 M sobre GLM-OCR | no disponible | OCR de documentos financieros kenianos (en/sw) | no disponible | v0.1 experimental, pesos pendientes |
| zai-org/GLM-OCR | no disponible | no disponible | OCR y comprension documental general | no disponible | Modelo fundacional |
| Otros VLM de OCR generalistas | no disponible | no disponible | OCR multilingue general | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento, contexto o licencia con alternativas concretas.

## Limitaciones y advertencias

- Modelo experimental entrenado sobre un dataset sintetico muy limitado (81 paginas, 63 documentos fuente, 31 plantillas).
- No se ha establecido la precision en documentos del mundo real.
- No se ha validado la asociacion de campos financieros (importes, fechas, identificadores fiscales) ni la correccion regulatoria.
- No existe preparacion comercial demostrada; los pesos estan pendientes de evaluacion.
- Riesgo de alucinacion en la transcripcion no cuantificado; se requiere verificacion humana para cualquier informacion financiera.
- El modelo no debe usarse para contabilizacion financiera autonoma ni para decisiones de cumplimiento fiscal.
- Cobertura linguistica limitada a ingles y kiswahili; no se documenta soporte de otros idiomas.
- Licencia no disponible, lo que impide confirmar si se permite uso comercial.
- Al ser un adaptador PEFT, su despliegue depende del modelo base GLM-OCR y de sus propios requisitos y licencia.
- No se documentan sesgos conocidos; el entrenamiento solo con datos sinteticos puede no reflejar la variabilidad de documentos reales.

## Enlaces

- Hugging Face: https://huggingface.co/Issme12/GreenDocs-OCR
- Modelo fundacional: https://huggingface.co/zai-org/GLM-OCR
