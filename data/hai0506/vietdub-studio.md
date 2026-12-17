# hai0506/vietdub-studio

## Resumen

`hai0506/vietdub-studio` no es un modelo de IA en el sentido habitual del termino, sino un repositorio de Hugging Face que empaqueta una aplicacion web full-stack para doblar y traducir video del chino al vietnamita. El proyecto combina modelos propietarios de Gemini (transcripcion, analisis multimodal y sintesis de voz) con un backend propio en Python (FastAPI/uvicorn), una base de datos SQLite para gestion de usuarios y un pipeline de mezcla de audio en NumPy. El autor es el usuario `hai0506` y el repositorio no declara licencia, idiomas ni pipeline de Hugging Face.

La relevancia del proyecto es practica mas que de investigacion: resuelve el problema de doblaje multihablante de videos largos (30-60+ minutos) mediante troceado automatico en segmentos de 4,5 minutos con checkpoints, manteniendo consistencia de voces por personaje a lo largo de toda la pieza. Incluye un panel de administracion con aprobacion de cuentas y aislamiento de datos por usuario.

Al no tratarse de un modelo de pesos abiertos, la mayoria de los campos tecnicos habituales (parametros, contexto, cuantizacion, formato de pesos) no aplican o no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (aplicacion web; no es un modelo de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende de los modelos Gemini invocados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (entrada) y vietnamita (salida) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de codigo, no de pesos) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Es una aplicacion con backend FastAPI servido con uvicorn, base de datos SQLite para autenticacion y control de cuentas, y un frontend web accesible en `http://127.0.0.1:8000`. El pipeline de doblaje se apoya en servicios externos de Gemini: `gemini-3.5-transcribe` para la transcripcion con marcas temporales en milisegundos, un modelo multimodal de Gemini para identificar personajes, genero y traducir al vietnamita ajustando la duracion, y un motor TTS denominado en la model card como "Gemini 3.8 TTS" con 30 voces de estudio (16 masculinas, 14 femeninas) mas Gemini Voice Design. Como alternativa gratuita se integra Edge TTS (voces Nam Minh y Hoai My) con ajuste local de EQ y tono.

El procesamiento de video largo se resuelve con troceado automatico en bloques de 4,5 minutos cuando el video supera los 5 minutos, conservando memoria de personajes entre bloques y guardando checkpoints para reanudar tras cortes de red. La mezcla de audio usa NumPy Streaming con "smart ducking" para atenuar la musica de fondo; la model card afirma que mezcla 30 minutos de audio en aproximadamente 1,5 segundos. El despliegue se soporta mediante Dockerfile, `.gitignore` y `.dockerignore`, con instrucciones para Hugging Face Spaces, Railway y Render.

## Capacidades

- Traduccion y doblaje de video del chino al vietnamita con distincion de personajes y genero (masculino, femenino, infantil).
- Transcripcion con marcas temporales a nivel de milisegundos.
- Analisis multimodal de video (imagen y audio) para asignar voces coherentes por personaje.
- Filtrado de letras de canciones y musica de fondo (BGM) para no doblarlas.
- Procesamiento de videos largos (30-60+ minutos) con troceado y reanudacion por checkpoints.
- Sintesis de voz con 30 voces de estudio de Gemini y alternativa gratuita con Edge TTS.
- Mezcla de audio con atenuacion automatica de fondo.
- Gestion de usuarios con registro, aprobacion por administrador, bloqueo, reseteo de contrasena y limites de proyectos por cuenta.
- Aislamiento de datos por usuario (los miembros no ven videos de otros).

## Casos de uso

- Doblaje de peliculas y series chinas al vietnamita: el pipeline trocea automaticamente videos de 30-60+ minutos en bloques de 4,5 minutos y mantiene la memoria de personajes entre bloques, lo que permite doblar contenido largo sin perder consistencia de voces.
- Localizacion de clips cortos para redes sociales: para videos de menos de 5 minutos no se activa el troceado y el flujo completo (transcripcion, traduccion, TTS y mezcla) se ejecuta en una sola pasada.
- Plataforma interna de doblaje con control de acceso: el panel de administracion con SQLite permite aprobar cuentas, asignar limites de proyectos y aislar los videos de cada miembro, adecuado para equipos o agencias.
- Despliegue publico en Hugging Face Spaces: el Dockerfile y las variables de entorno (`ADMIN_USERNAME`, `ADMIN_PASSWORD`, `GEMINI_API_KEY`) permiten levantar una instancia online gratuita en Spaces con 16 GB de RAM.
- Doblaje con presupuesto cero mediante Edge TTS: cuando no se dispone de clave de Gemini o se quiere evitar coste, la alternativa Edge TTS con ajuste local de EQ y tono cubre la sintesis de voz.
- Mezcla rapida de bandas de audio: el mezclador NumPy Streaming con smart ducking reduce la atenuacion de la musica de fondo y mezcla 30 minutos de audio en aproximadamente 1,5 segundos, util para iterar rapido sobre versiones.
- Integracion en pipelines de contenido multilingue: al exponerse como aplicacion FastAPI, puede integrarse detras de un proxy o CI/CD para procesar lotes de videos de forma programatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al no ser un modelo de pesos, no requiere VRAM para inferencia local; el coste computacional principal recae en las llamadas a la API de Gemini.
- La model card indica que el despliegue en Hugging Face Spaces funciona con el tier gratuito de 16 GB de RAM.
- Para ejecucion local en Windows, el proyecto se lanza con `run.bat` o con `.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000`.
- No se especifican GPU recomendadas ni requisitos de VRAM.
- Opciones de despliegue documentadas: ejecucion local en Windows, Hugging Face Spaces (SDK Docker), Render.com y Railway.app (ambos con Dockerfile y deteccion automatica de `$PORT`).
- La unica cifra de rendimiento publicada es la mezcla de 30 minutos de audio en aproximadamente 1,5 segundos con NumPy Streaming; no hay datos de latencia ni throughput del pipeline completo.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de pesos abiertos y la informacion proporcionada no incluye alternativas comparables con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de IA entrenado: es una aplicacion que depende de servicios propietarios de Gemini; sin `GEMINI_API_KEY` o sin conexion a esos servicios, el pipeline principal no funciona (salvo la alternativa Edge TTS).
- La licencia no esta declarada en el repositorio, lo que impide asumir permisos de uso comercial sin consultar al autor.
- Las credenciales por defecto (`admin` / `admin123`) son publicas en la model card; deben cambiarse inmediatamente tras el primer acceso, como indica el propio autor.
- La model card menciona nombres de modelos Gemini ("gemini-3.5-transcribe", "Gemini 3.8 TTS") que no se corresponden con identificadores publicos verificables; conviene validar su disponibilidad real en la API de Gemini antes de desplegar.
- El proyecto depende de una clave de API de terceros; el `.gitignore` bloquea `.env`, `.venv/`, `projects/` y `data/`, pero un mal uso de variables de entorno puede exponer la clave.
- No hay informacion sobre sesgos, tasa de alucinacion ni evaluacion de calidad de la traduccion o del doblaje.
- El soporte linguistico se limita a chino como entrada y vietnamita como salida; no se documentan otros pares de idiomas.
- No se han publicado benchmarks ni evaluaciones objetivas de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hai0506/vietdub-studio
- Hugging Face Spaces (creacion de Space con SDK Docker): https://huggingface.co/spaces
