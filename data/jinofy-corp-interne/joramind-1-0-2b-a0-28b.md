# Jinofy-corp-interne/joraMind-1.0-2B-A0.28B

## Resumen

joraMind 1.0 2B-A0.28B es un modelo en desarrollo por JINOVAE Labs (Madagascar), publicado en Hugging Face como una coleccion de checkpoints intermedios de investigacion bajo el identificador Jinofy-corp-interne/joraMind-1.0-2B-A0.28B. El nombre sugiere una arquitectura de mezcla de expertos (MoE) con 2.000 millones de parametros totales y 280 millones de parametros activos por token, aunque la model card no proporciona detalles tecnicos que confirmen esta interpretacion.

El repositorio se describe explicitamente como un trabajo en progreso (work in progress): los pesos no constituyen una release, no han sido evaluados, no estan alineados y el propio autor los declara no aptos para ningun uso. La licencia jinova-ai-research-restricted y el prompt de acceso restringido indican que el acceso requiere un acuerdo escrito previo con JINOVAE Labs.

Su relevancia actual es limitada para desarrolladores e investigadores externos: se trata de un artefacto interno de infraestructura de entrenamiento con visibilidad publica pero sin concesion de licencia. No obstante, su nombre y estructura permiten inferir que se enmarca en la tendencia de modelos MoE de baja activacion orientados a eficiencia computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE) |
| Parametros totales | 2B (segun el nombre del modelo) |
| Parametros activos | A0.28B, 280M (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | jinova-ai-research-restricted (todos los derechos reservados) |
| Formato de pesos | safetensors (etiqueta del repositorio) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, los datos de entrenamiento, el numero de tokens procesados ni si se ha aplicado RLHF, DPO u otra tecnica de alineacion. El autor indica de forma explicita que los checkpoints son intermedios, incompletos y no evaluados.

El unico dato estructural deducible proviene del nombre: 2B-A0.28B, un patron habitual para designar modelos de mezcla de expertos con 2.000 millones de parametros totales y aproximadamente 280 millones activos por token. El repositorio ocupa 1.907,2 GB e incluye, segun la licencia, pesos del modelo, estados del optimizador, caches de compilacion y manifiestos, lo que es coherente con un snapshot de infraestructura de entrenamiento mas que con una distribucion de inferencia.

## Capacidades

- No se ha documentado ninguna capacidad funcional del modelo.
- No hay informacion sobre generacion de texto, razonamiento, codigo, matematicas o vision.
- No hay informacion sobre soporte de tool calling o function calling.
- No hay informacion sobre capacidades de agentes o razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues.
- El autor declara que los pesos no estan alineados ni evaluados, por lo que no se debe asumir ninguna capacidad util en su estado actual.

## Casos de uso

- Investigacion interna de JINOVAE Labs: el repositorio esta pensado para las necesidades internas de su infraestructura de entrenamiento, segun la propia licencia.
- Evaluacion supervisada: un acceso concedido por escrito podria servir para inspeccionar el estado intermedio del entrenamiento de un MoE de baja activacion.
- Estudio de artefactos de entrenamiento: analisis de estados del optimizador, caches de compilacion y manifiestos asociados a un pipeline MoE.
- Referencia para equipos que disenen su propia distribucion de checkpoints: el repo ilustra el problema de publicar snapshots intermedios con acceso restringido.
- Analisis de gobernanza y licencias: caso practico de repositorio publico sin concesion de derechos de uso.
- Formacion sobre licenciamiento de modelos: ejemplo de clausula de acuerdo escrito previo en un repositorio de Hugging Face.
- No es adecuado para despliegue en produccion, prototipado, fine-tuning ni evaluacion comparativa por terceros sin autorizacion expresa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara que los checkpoints no han sido evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 2B parametros totales y 280M activos, una hipotesis de trabajo seria del orden de 4-6 GB en FP16 para pesos totales, pero no hay confirmacion en la documentacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El repositorio no documenta integracion con vLLM, llama.cpp, Ollama ni TGI, y su licencia prohibe ejecutar el modelo sin acuerdo escrito.
- Latencia y throughput: no disponibles.
- Nota operativa: el repositorio ocupa 1.907,2 GB, por lo que su descarga y almacenamiento exigen infraestructura considerable, muy superior a lo esperable en una distribucion de pesos de 2B.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| joraMind 1.0 2B-A0.28B | 2B (segun nombre) | 0,28B (segun nombre) | no disponible | jinova-ai-research-restricted | Restringida, acuerdo escrito |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones verificadas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado sin finalizar: el autor declara que los pesos son incompletos, no evaluados, no alineados y no aptos para ningun uso.
- Licencia restrictiva: todos los derechos reservados; esta prohibido descargar, copiar, redistribuir, ejecutar, hacer fine-tuning, destilar, fusionar, cuantizar o evaluar los archivos sin acuerdo escrito previo de JINOVAE Labs.
- Prohibicion de modelos derivados: cualquier modelo derivado sigue sujeto a los mismos terminos y no puede presentarse como trabajo propio.
- Visibilidad publica sin licencia: el repositorio es publico en Hugging Face, pero la model card aclara que esa visibilidad no otorga ningun derecho de uso.
- Riesgo de alucinacion: no evaluable, al no existir benchmarks ni alineacion documentada.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Contexto: no disponible.
- Caveat de produccion: un checkpoint intermedio con estados de optimizador no es un artefacto de inferencia fiable; no debe integrarse en pipelines de CI/CD ni en servicios.
- Contacto para acceso: la organizacion de JINOVAE Labs en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Jinofy-corp-interne/joraMind-1.0-2B-A0.28B
- Licencia: archivo LICENSE dentro del repositorio (no se ha proporcionado URL directa)
- Repositorio de codigo, paper o demo: no disponibles en la informacion proporcionada.
