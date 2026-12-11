# aashishkumar-tech/donut-bank-model

## Resumen

Donut-bank-model es un adaptador LoRA publicado por el usuario aashishkumar-tech sobre el modelo base naver-clova-ix/donut-base, un encoder-decoder vision-language especializado en comprension de documentos (Document Understanding Transformer). El adaptador se distribuye como repositorio PEFT con pesos en safetensors y esta etiquetado para la tarea image-text-to-text, lo que sugiere un ajuste orientado a la extraccion de informacion estructurada de imagenes de documentos, presumiblemente en el ambito bancario por el nombre del modelo.

El modelo base Donut combina un encoder visual tipo Swin Transformer con un decoder autoregresivo basado en BART, y se entrena de extremo a extremo para mapear una imagen de documento directamente a una secuencia JSON sin necesidad de OCR externo ni de un pipeline de deteccion de layout. Esta aproximacion elimina la dependencia de motores OCR y simplifica el despliegue en produccion.

La relevancia de esta ficha es limitada: el autor no ha completado la model card (todos los campos aparecen como "More Information Needed"), no declara licencia ni idiomas, y el repositorio acumula solo 2 descargas y 0 likes. El interes tecnico reside en el modelo base y en el patron de adaptacion PEFT, no en un artefacto validado. Cualquier uso en produccion exige una evaluacion propia del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder-decoder (Swin Transformer + decoder tipo BART) sobre el modelo base Donut |
| Parametros totales | 202.074.552 (pesos del repositorio safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio PEFT) |
| Modelo base | naver-clova-ix/donut-base |
| Metodo de ajuste | LoRA (PEFT 0.19.1) |
| Tamano del repositorio | 3.9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Donut sigue una arquitectura encoder-decoder: un encoder visual Swin Transformer procesa la imagen del documento y un decoder autoregresivo, inicializado desde BART, genera la secuencia de salida token a token. El entrenamiento del modelo original es de extremo a extremo, sin componentes de OCR ni de analisis de layout separados, y la salida se estructura mediante un esquema JSON con etiquetas de tarea. Esta combinacion permite resolver tareas como clasificacion de documentos, extraccion de campos y respuesta a preguntas visuales sobre documentos con un unico modelo.

Sobre el adaptador publicado no hay informacion de entrenamiento: la model card no especifica dataset, numero de tokens, hiperparametros, regimen de precision ni si hubo RLHF o DPO. La unica evidencia tecnica es la metadata del repositorio: se trata de un adaptador LoRA sobre donut-base, gestionado con PEFT 0.19.1 y compatible con transformers. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Comprension de documentos: el modelo base esta disenado para mapear imagenes de documentos a texto estructurado (JSON) sin OCR externo.
- Extraccion de informacion: por el nombre del adaptador, se orienta a la extraccion de campos en documentos bancarios (formularios, extractos, justificantes), aunque no hay documentacion que lo confirme.
- Generacion image-text-to-text: el pipeline declarado admite entrada de imagen y texto y salida de texto.
- Clasificacion de documentos: el modelo base soporta tareas de clasificacion y parsing de documentos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.
- Capacidades especiales (thinking mode, vision, audio): vision si (hereda del modelo base); thinking mode y audio no disponibles.

## Casos de uso

- Digitalizacion de formularios bancarios: el adaptador puede procesar imagenes de solicitudes y devolver un JSON con los campos, aprovechando el entrenamiento end-to-end de Donut sin pipeline OCR. Requiere validacion previa porque el autor no documenta el dataset de ajuste.
- Extraccion de datos de extractos y justificantes: el modelo base esta pensado para convertir documentos financieros en estructuras de datos; el adaptador LoRA reduciria el coste de ajuste frente a reentrenar el modelo completo.
- Clasificacion automatica de documentacion de cliente: en un flujo de onboarding, el modelo puede etiquetar el tipo de documento recibido antes de derivarlo al proceso correspondiente.
- Procesamiento por lotes en back office: con 202 millones de parametros, el modelo cabe en GPU de consumo y permite procesar lotes de imagenes en infraestructura modesta, siempre que se mida el throughput real.
- Base para ajustes especificos: al ser un adaptador PEFT, sirve como punto de partida para experimentar con LoRA sobre Donut en dominios concretos, combinando varios adaptadores sobre el mismo modelo base.
- Prototipado de VQA sobre documentos: el modelo base admite preguntas sobre imagenes de documentos, util para demos internas de consulta de contratos o polizas.
- Investigacion sobre PEFT en vision-language: el repositorio es un ejemplo de adaptacion LoRA de un modelo encoder-decoder visual, util para reproducir el flujo con PEFT 0.19.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 202 millones de parametros, en fp16 el modelo ocupa aproximadamente 0,4 GB de pesos; sumando el encoder visual y los estados intermedios, el consumo realista se situa en torno a 2-4 GB de VRAM para imagenes de resolucion estandar, aunque no hay mediciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente en la practica; A100 o H100 no aportan ventaja significativa por el tamano del modelo.
- GPU de consumo: si, cabe en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre donut-base); vLLM y TGI no soportan de forma nativa este tipo de encoder-decoder visual con adaptadores, por lo que la via recomendada es transformers. llama.cpp y Ollama no ofrecen soporte documentado para Donut.
- Latencia y throughput: no disponibles; dependen del hardware y de la resolucion de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| donut-bank-model (este) | 202 M (adaptador) | no disponible | Extraccion de documentos | no disponible | Hugging Face, 2 descargas |
| naver-clova-ix/donut-base | ~200 M | no disponible | Document understanding | MIT (modelo base) | Hugging Face, ampliamente usado |
| LayoutLMv3 | ~130 M (base) | 512 tokens | Document understanding con layout | CC BY-NC-SA 4.0 (restringida) | Hugging Face |
| Pix2Struct | ~282 M (base) | no disponible | Screenshot/document parsing | Apache 2.0 (segun variante) | Hugging Face |

La comparativa se limita al modelo base y a alternativas de la misma categoria, ya que el adaptador no publica metricas propias. Donut-base destaca por su enfoque OCR-free y su licencia permisiva; LayoutLMv3 depende de OCR y tiene licencia no comercial en su version base; Pix2Struct ofrece un enfoque de pretraining distinto orientado a capturas de pantalla.

## Limitaciones y advertencias

- Model card incompleta: el autor no documenta desarrollador, licencia, idiomas, datos de entrenamiento ni evaluacion; todos los campos aparecen como pendientes.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que verificar la licencia del modelo base (MIT) y la del adaptador antes de desplegarlo.
- Riesgo de alucinacion: como modelo generativo sobre documentos, puede producir campos inexistentes o valores incorrectos en el JSON de salida, especialmente con documentos fuera de distribucion.
- Sesgos desconocidos: al no documentarse el dataset de ajuste, no es posible evaluar sesgos por idioma, formato o tipo de documento.
- Idiomas no declarados: no hay garantia de soporte para castellano ni para documentos con caracteres no latinos.
- Madurez: 2 descargas y 0 likes indican un artefacto sin validacion comunitaria; no debe usarse en produccion sin evaluacion propia.
- Dependencia del modelo base: las limitaciones de Donut (resolucion de imagen, longitud de secuencia de salida, sensibilidad a la calidad del escaneo) se heredan integramente.
- Sin soporte documentado en runtimes de alto rendimiento (vLLM, TGI, llama.cpp), lo que limita el escalado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aashishkumar-tech/donut-bank-model
- Modelo base Donut: https://huggingface.co/naver-clova-ix/donut-base
- Paper de Donut (OCR-free Document Understanding Transformer): https://arxiv.org/abs/2111.15664
- Repositorio oficial de Donut (clovaai): https://github.com/clovaai/donut
- Paper de PEFT/LoRA: https://arxiv.org/abs/2106.09685
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
