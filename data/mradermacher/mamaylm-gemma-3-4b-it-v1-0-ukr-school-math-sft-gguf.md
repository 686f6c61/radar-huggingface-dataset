# mradermacher/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-GGUF

## Resumen

MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft es un ajuste fino (SFT) del modelo Gemma 3 4B Instruct de Google, desarrollado por el usuario luftboud y cuantizado a GGUF por mradermacher. El modelo está especializado en matematicas escolares en ucraniano, con el objetivo de servir como asistente educativo para estudiantes de primaria y secundaria en ese idioma.

La ficha corresponde a la version cuantizada en GGUF del modelo original, lo que permite su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles. El ajuste se realizo mediante tecnicas de LoRA y SFT, probablemente con datos de destilacion, segun indican las etiquetas del repositorio.

Su relevancia actual radica en la escasez de modelos especializados en matematicas escolares en ucraniano y en la disponibilidad de cuantizaciones GGUF que facilitan su uso en entornos con recursos limitados, como aulas o dispositivos personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3 4B) |
| Parametros totales | No disponible (el nombre indica 4B, pero no se ha verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 4B Instruct, un transformer denso de Google con 4.000 millones de parametros aproximados. Sobre esta base, luftboud aplico un ajuste fino supervisado (SFT) mediante LoRA, orientado a matematicas escolares en ucraniano. Las etiquetas del repositorio indican tambien el uso de destilacion, aunque no se especifican los detalles del proceso.

La cuantizacion GGUF la realiza mradermacher, que genera versiones estaticas en multiples niveles de precision, desde Q2_K (1,8 GB) hasta f16 (7,9 GB). Se incluyen tambien ficheros mmproj para el componente multimodal (vision) del modelo base, lo que sugiere que el modelo conserva capacidades de procesamiento de imagen, aunque no se detalla su funcionamiento en el ajuste.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos de nivel escolar en ucraniano.
- Razonamiento matematico paso a paso, orientado a explicaciones educativas.
- Capacidad conversacional (el modelo base es Instruct y el ajuste es de tipo SFT).
- Posible soporte multimodal (vision) heredado de Gemma 3, evidenciado por los ficheros mmproj incluidos, aunque no se documenta su alcance tras el ajuste.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ucraniano; el modelo base Gemma 3 soporta multiples idiomas, pero no se confirma que el ajuste los preserve.

## Casos de uso

- Tutoria matematica escolar en ucraniano: el modelo puede responder preguntas de aritmetica, algebra o geometria de nivel escolar con explicaciones paso a paso, gracias a su ajuste especifico en este dominio.
- Generacion de ejercicios y problemas: util para profesores que necesitan crear bancos de ejercicios adaptados al curriculo ucraniano, con el modelo generando enunciados y soluciones.
- Correccion asistida de deberes: el modelo puede revisar respuestas de estudiantes y explicar errores, integrado en una aplicacion educativa.
- Despliegue en aulas con hardware modesto: las cuantizaciones Q4_K_M (2,6 GB) permiten ejecutar el modelo en portatiles con GPU integrada o CPU, facilitando su uso en entornos escolares sin infraestructura cloud.
- Chatbot de apoyo educativo offline: al ser un GGUF ejecutable con llama.cpp u Ollama, puede funcionar sin conexion en dispositivos locales, util en zonas con conectividad limitada.
- Prototipado de asistentes educativos: desarrolladores que quieran construir una aplicacion de tutoria matematica en ucraniano pueden usar este modelo como base y evaluar su rendimiento antes de invertir en modelos mayores.
- Investigacion sobre ajuste fino en idiomas de bajos recursos: el modelo sirve como caso de estudio de SFT con LoRA sobre un modelo base multilingue para un dominio e idioma especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2 GB (Q2_K) y 8 GB (f16), segun la cuantizacion elegida. La Q4_K_M, recomendada por el autor, ocupa 2,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; para f16 se recomienda una GPU con 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base (safetensors) puede desplegarse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft | ~4B (no verificado) | No disponible | Matematicas escolares en ucraniano | gemma | GGUF, safetensors |
| Gemma 3 4B Instruct (base) | ~4B | No disponible | Proposito general, multilingue | gemma | safetensors, GGUF |
| Modelos matematicos en otros idiomas | No disponible | No disponible | Matematicas | Variable | Variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado con datos de matematicas escolares en ucraniano, puede tener un sesgo hacia el curriculo ucraniano y no generalizar bien a otros sistemas educativos.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar soluciones matematicas incorrectas con apariencia de correccion; se recomienda verificacion en contextos educativos.
- Limitaciones de contexto o idioma: solo se declara soporte de ucraniano; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia gemma impone condiciones de uso, incluida la prohibicion de uso comercial en ciertos supuestos y requisitos de atribucion; es necesario revisar los terminos completos antes de uso en produccion.
- Caveat para produccion: el modelo es un ajuste fino de un modelo base de 4B, por lo que su capacidad de razonamiento complejo es limitada en comparacion con modelos mayores. La cuantizacion Q2_K puede degradar significativamente la calidad; se recomienda Q4_K_M o superior.
- El modelo no ha sido verificado en benchmarks publicos, por lo que su rendimiento real en tareas matematicas no esta cuantificado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-GGUF
- Modelo base (SFT): https://huggingface.co/luftboud/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-GGUF
- FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
