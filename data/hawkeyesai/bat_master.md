# HawkEyesAI/BAT_Master

## Resumen

BAT_Master es un repositorio publicado en Hugging Face por HawkEyesAI (HawkEyes Digital Monitoring Ltd) que, segun su model card, contiene un servicio de despliegue de IA empaquetado como aplicacion FastAPI con soporte para Docker, Hypercorn y ngrok. No se trata de un modelo de lenguaje con pesos publicos en el sentido habitual: el repositorio incluye scripts de despliegue (`deploy.sh`, `reDeploy.sh`, `BAT_API.py`) y pesos en formato `.pt` (PyTorch) bajo la ruta `projectBAT/AI_Models/`, con un tamano aproximado de 3 GB segun la propia model card.

El repositorio tiene un tamano total de 9,7 GB y fue creado el 2 de enero de 2025, con una actualizacion posterior. No se especifica arquitectura, numero de parametros, longitud de contexto ni composicion del dataset de entrenamiento. La model card se centra casi exclusivamente en instrucciones de despliegue (instalacion de dependencias del sistema, clonado via git-lfs, ejecucion del servicio en el puerto 8679, publicacion en Docker Hub como imagen privada).

La relevancia de esta ficha es limitada desde el punto de vista de evaluacion de modelos: no hay informacion tecnica verificable sobre el modelo subyacente, no se han publicado benchmarks y la licencia no esta declarada. Se trata, por tanto, de un artefacto de despliegue propietario mas que de un modelo open source evaluable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `.pt`, ~3 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica codigo propietario de HawkEyes AI) |
| Formato de pesos | PyTorch (`.pt`) alojados via git-lfs en `projectBAT/AI_Models/` |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura del modelo (transformer, MoE, SSM u otra), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card no incluye ninguna seccion tecnica de entrenamiento.

El unico detalle tecnico relevante es la infraestructura de servicio: una API FastAPI (`BAT_API.py`) que puede ejecutarse con Hypercorn (2 workers por defecto), exponerse via ngrok y desplegarse en contenedor Docker con deteccion automatica de GPU mediante NVIDIA Container Toolkit. Los pesos (~3 GB) se montan como volumen y no se incluyen en la imagen Docker, que solo empaqueta el codigo de la aplicacion.

## Capacidades

- No se documentan capacidades especificas del modelo (generacion de texto, razonamiento, codigo, matematicas, vision, etc.).
- No se menciona soporte de tool calling ni function calling.
- No se menciona soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- El unico endpoint documentado es `GET /BAT-Main/Status/`, que actua como comprobacion de salud del servicio.
- La infraestructura soporta ejecucion en CPU y en GPU (via `docker-compose.gpu.yml`), pero no se especifica que tareas realiza el modelo.

## Casos de uso

- Despliegue de servicio de inferencia en contenedor: el repositorio incluye `Dockerfile` y `docker-compose.yml` listos para construir y arrancar un servicio FastAPI en el puerto 8679, con deteccion automatica de GPU. Adecuado para equipos que quieran replicar el entorno del autor sin instalar dependencias en el host.
- Publicacion controlada en registro privado: la model card indica explicitamente que, al ser codigo propietario, la imagen debe publicarse en un repositorio privado de Docker Hub. Util para distribucion interna de un servicio de IA dentro de una organizacion.
- Exposicion temporal via tunel: el comando `ngrok http --domain=market-lenz.ngrok.app 8679` permite exponer el servicio para pruebas o demos sin abrir puertos en el corto plazo.
- Monitorizacion de salud del servicio: el endpoint `/BAT-Main/Status/` permite integrar comprobaciones de disponibilidad en sistemas de orquestacion o balanceadores.
- Validacion de infraestructura GPU/CPU: los scripts `docker-run.sh` y `docker-smoke-test.sh` permiten verificar que un host con o sin GPU cumple los requisitos para ejecutar el servicio.
- Integracion en pipelines CI/CD: los scripts de lint (`lint-docker.sh`) y smoke test (`docker-smoke-test.sh`) pueden incorporarse a un pipeline para validar la imagen antes de desplegarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los pesos ocupan aproximadamente 3 GB en disco, pero se desconoce el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible. La model card solo indica que el script `docker-run.sh` detecta automaticamente una GPU NVIDIA con NVIDIA Container Toolkit y activa `docker-compose.gpu.yml`; en caso contrario, ejecuta la configuracion solo CPU.
- Cabe en GPU de consumo: no disponible (depende del modelo subyacente, no documentado).
- Opciones de despliegue: FastAPI + Hypercorn (2 workers), Docker / Docker Compose, ngrok para exposicion externa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se puede comparar con modelos de la misma categoria porque no se especifica la tarea, el tamano ni la arquitectura del modelo subyacente.

## Limitaciones y advertencias

- Ausencia total de informacion tecnica: sin arquitectura, parametros, contexto ni dataset no es posible evaluar el modelo de forma rigurosa.
- Licencia no declarada: la model card describe el codigo como propietario de HawkEyes AI y recomienda publicar imagenes en repositorios privados, pero no se especifica una licencia formal de uso, lo que impide determinar si el uso comercial esta permitido.
- Pesos no incluidos en la imagen Docker: cualquiera que descargue la imagen debe ejecutar `git lfs pull` por separado sobre el repositorio, lo que anade un paso manual y dependencia del repositorio original.
- Dependencia de servicios externos: el flujo documentado usa ngrok con un dominio concreto (`market-lenz.ngrok.app`), lo que introduce una dependencia de un tercero y de una configuracion especifica del autor.
- Riesgo de alucinacion y sesgos: no evaluable sin informacion sobre el modelo subyacente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso o validacion por parte de la comunidad.
- El DOI asociado (10.57967/hf/7062) identifica el repositorio, no una publicacion tecnica revisada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HawkEyesAI/BAT_Master
- DOI: https://doi.org/10.57967/hf/7062
- Referencia de citacion (BibTeX en la model card): HawkEyes Digital Monitoring Ltd, "BAT_Master (Revision c83273f)", 2025.
