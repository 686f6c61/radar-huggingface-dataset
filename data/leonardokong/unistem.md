# LeonardoKong/UniSTEM

## Resumen

UniSTEM es un modelo multimodal de lenguaje y vision especializado en microscopia electronica de barrido y transmision (SEM/TEM), desarrollado por LeonardoKong. Se trata de un ajuste fino del backbone BAGEL-7B-MoT de ByteDance-Seed, un modelo de tipo Mixture-of-Transformers con doble torre que combina un LLM basado en Qwen2 con una torre de vision SigLIP y un autoencoder VAE. El modelo resuelve tareas tanto de comprension (prediccion estructurada de texto) como de generacion (imagen a imagen) sobre micrografias electronicas.

El checkpoint publicado contiene 14.607.260.128 parametros en fp32, con un tamano de repositorio de 58,8 GB repartido en dos shards de safetensors. La propuesta de valor es unificar en un unico modelo seis tareas cientificas (G1, G2, U1, U2, U3, U4) que normalmente requieren pipelines separados: reconstruccion de campos DPC, denoising de imagenes degradadas por ruido Poisson, deteccion de defectos puntuales, identificacion de estructura cristalina, deteccion de dislocaciones y prediccion de parametros escalares.

Es relevante por su enfoque de destilacion multi-profesor on-policy (MOPD) y por la verificacion de que cada tensor es bit-exacto con el maestro de entrenamiento en fp32, lo que facilita la reproducibilidad. La licencia es de investigacion y no comercial, lo que restringe su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) de doble torre: LLM Qwen2 + torre de vision SigLIP + VAE |
| Parametros totales | 14.607.260.128 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | unistem-research (investigacion, no comercial) |
| Formato de pesos | safetensors (fp32, dos shards) + ae.safetensors (VAE) |
| Modelo base | ByteDance-Seed/BAGEL-7B-MoT (Apache-2.0) |
| Libreria | bagel-mot |
| Tamano del repositorio | 58,8 GB |

## Arquitectura y entrenamiento

UniSTEM hereda la arquitectura MoT de BAGEL-7B-MoT: una torre de lenguaje basada en Qwen2 y una torre de vision SigLIP, acopladas mediante un VAE que permite tanto la comprension de imagenes como su generacion. El modelo es de doble salida: una misma pasada forward puede emitir simultaneamente el campo DPC reconstruido (imagen) y el JSON de parametros escalares (texto), lo que corresponde a las tareas G1 y U4.

El entrenamiento se organiza en siete etapas segun la model card. Primero se entrenan expertos por tarea; despues se aplica destilacion multi-profesor on-policy (MOPD) para la torre de comprension y destilacion supervisada mas on-policy para la torre de generacion. Finalmente, las mejores torres se fusionan en un unico modelo dual (identificado como `merged_v2s3_opd_v1`). No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Comprension de micrografias electronicas SEM/TEM con prediccion de texto estructurado.
- Generacion de imagenes: reconstruccion de campos de direccion DPC normalizados (tarea G1).
- Denoising de imagenes degradadas por ruido Poisson (tarea G2).
- Deteccion de defectos puntuales tipo vacante (tarea U1).
- Identificacion de estructura cristalina y quimica: red, formula y orientacion (tarea U2).
- Deteccion de dislocaciones y cajas de coordenadas (tarea U3).
- Prediccion de parametros escalares (`sigma_p`, `sigma_n`, `DPC_Mmax`, `iDPC_Max`, `dDPC_Cmax`) en JSON (tarea U4).
- Salida dual acoplada: una sola pasada genera imagen y JSON de forma simultanea.
- Cadena acoplada `noisy -> denoise -> task` para procesar micrografias degradadas.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Reconstruccion de campos DPC en laboratorio: dado un micrografico STEM, el modelo genera el campo de direccion DPC normalizado en una sola pasada, sustituyendo pipelines de procesado por etapas.
- Denoising de micrografias de baja dosis: el modelo limpia imagenes degradadas por ruido Poisson antes de tareas posteriores, integrable en la cadena `noisy -> denoise -> task`.
- Caracterizacion automatica de materiales: extraccion de red cristalina, formula quimica y orientacion a partir de una micrografia, util para catalogar muestras en series experimentales.
- Deteccion de defectos puntuales: localizacion de vacantes en muestras, adecuada para control de calidad de materiales y estudios de defectos.
- Analisis de dislocaciones: deteccion y delimitacion de dislocaciones con cajas de coordenadas para estudios de plasticidad y mecanica de materiales.
- Prediccion de parametros de adquisicion: estimacion conjunta de parametros escalares de imagen (sigmas y maximos DPC) en formato JSON, consumible por software de analisis.
- Investigacion en microscopia electronica: banco de pruebas para evaluar modelos multimodales en tareas cientificas con validadores por tarea y metricas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper arXiv:2611.40639 y al repositorio de evaluacion en GitHub para los resultados completos y el benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: con 14,6 mil millones de parametros en fp32, el peso completo ocupa aproximadamente 58 GB, por lo que se requiere al menos una GPU de 80 GB (A100 80 GB o H100 80 GB) para cargar el checkpoint sin cuantizar.
- GPU recomendadas: A100 80 GB o H100 80 GB para fp32; no se documentan opciones de cuantizacion en la informacion disponible.
- Cabe en GPU de consumo: no con los pesos publicados en fp32; no se dispone de variantes GGUF ni cuantizadas.
- Opciones de despliegue: la model card indica clonar el repositorio de BAGEL (`BAGEL_ROOT`) y usar los scripts `scripts/probe_runtime.sh` y `scripts/submit_rjob.sh` del repositorio de evaluacion; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniSTEM | 14.607.260.128 | no disponible | Microscopia SEM/TEM multimodal | unistem-research (no comercial) | Hugging Face |
| BAGEL-7B-MoT (base) | ~7B (segun nombre) | no disponible | Multimodal general imagen-texto | Apache-2.0 | Hugging Face |
| Alternativas especializadas en microscopia | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con otros modelos especializados en microscopia electronica no esta disponible en la informacion proporcionada. El referente directo es BAGEL-7B-MoT, del que UniSTEM hereda configuraciones y tokenizer, y sobre el que anade las seis tareas cientificas.

## Limitaciones y advertencias

- Licencia de investigacion y no comercial (`unistem-research`): no permite uso comercial sin autorizacion; el modelo base BAGEL-7B-MoT es Apache-2.0, pero el ajuste cambia los terminos.
- Dominio muy restringido: disenado exclusivamente para micrografias electronicas SEM/TEM; no es un modelo de proposito general.
- Pesos en fp32 de 58,8 GB: elevado coste de almacenamiento y de VRAM, sin variantes cuantizadas publicadas.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones o entradas largas.
- Riesgo de alucinacion en las salidas estructuradas (JSON de parametros y detecciones) no cuantificado en la informacion disponible; se recomienda validar con los validadores por tarea del repositorio.
- Sesgos conocidos: no disponible.
- El codigo de evaluacion y el benchmark se publican por separado en GitHub, por lo que la reproducibilidad depende de ese repositorio externo.
- Solo 26 descargas y 0 likes en el momento de la consulta: ecosistema pequeno y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LeonardoKong/UniSTEM
- Paper: https://arxiv.org/abs/2611.40639
- Codigo de evaluacion (GitHub): https://github.com/leonardokong486/UniSTEM
- Modelo base BAGEL-7B-MoT: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Repositorio BAGEL (GitHub): https://github.com/ByteDance-Seed/BAGEL
- Contacto: leonardokong486@gmail.com
