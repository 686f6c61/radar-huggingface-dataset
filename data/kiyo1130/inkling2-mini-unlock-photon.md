# Kiyo1130/Inkling2-mini-unlock-PHOTON

## Resumen

Inkling2-mini-unlock-PHOTON es un contenedor de inferencia publicado por el usuario Kiyo1130 en Hugging Face, no un modelo entrenado desde cero. Se construye sobre el modelo base isichan-ai/Inkling-2-Mini-Unlock-GGUF, en su cuantizacion UD-Q4_K_XL, y empaqueta los pesos cuantizados originales junto con pesos de jerarquia correspondientes al paso 112 y la configuracion de ejecucion en un unico fichero con formato PHOTON v1.

El paquete esta disenado para el motor de inferencia HierGen y requiere la CLI Shino Engine junto con una compilacion de llama.cpp compatible con la arquitectura `inkling2_loop` que declara el modelo. Es, por tanto, un artefacto de distribucion orientado a un runtime concreto, no un modelo autonomo con pesos en safetensors o GGUF accesibles de forma directa.

La relevancia de esta ficha es limitada y fundamentalmente practica: el repositorio tiene muy pocas descargas, no publica licencia, idiomas ni resultados de evaluacion, y su uso queda atado a una cadena de herramientas especifica. Resulta util unicamente como referencia para quien ya trabaje con el ecosistema PHOTON/HierGen y necesite conocer el contenido y los requisitos del contenedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (segun el runtime requerido); no se detalla la estructura interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (cuantizacion del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | contenedor PHOTON v1 (incluye pesos GGUF cuantizados y pesos de jerarquia) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de la etiqueta `inkling2_loop` que el runtime debe saber cargar. El contenedor PHOTON v1 agrupa tres componentes: los pesos cuantizados heredados de isichan-ai/Inkling-2-Mini-Unlock-GGUF en formato UD-Q4_K_XL, los pesos de jerarquia correspondientes al paso 112 y la configuracion de ejecucion. La plantilla de chat va embebida en el modelo base.

No hay datos publicados sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de decodificacion. El repositorio tampoco documenta el proceso de generacion de los pesos de jerarquia ni que aporta el "unlock" del nombre al comportamiento del modelo.

## Capacidades

- Generacion de texto conversacional a traves de la CLI Shino Engine, con plantilla de chat embebida en el modelo base.
- Inferencia por lotes o interactiva segun lo permita la CLI; no se documentan modos adicionales.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion del ecosistema PHOTON/HierGen: el contenedor sirve para probar la cadena Shino Engine + llama.cpp con arquitectura `inkling2_loop` en un entorno controlado antes de adoptarla en otros flujos.
- Reproduccion de experimentos con el modelo base: quien ya use Inkling-2-Mini-Unlock-GGUF puede comparar el comportamiento con y sin los pesos de jerarquia del paso 112 usando el mismo runtime.
- Pruebas de integracion de la CLI Shino Engine: el fichero permite validar el proceso de verificacion de payloads y extraccion en cache local (unos 17,6 GB adicionales) en pipelines de despliegue internos.
- Archivo y trazabilidad de artefactos: al incluir pesos y configuracion en un unico contenedor verificable con SHA256SUMS, resulta util para conservar una instantanea reproducible de una configuracion concreta.
- Desarrollo de herramientas compatibles con PHOTON v1: sirve como caso de prueba para implementar lectores del formato o utilidades de verificacion de integridad.
- Docencia o demostracion de empaquetado de modelos: ejemplifica como se distribuye un modelo cuantizado junto a pesos auxiliares y configuracion en un solo fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tamano real del modelo base, que no se documenta. La cuantizacion Q4_K_XL sugiere un modelo de escala pequena o media, pero no hay cifras confirmadas.
- Espacio en disco: el repositorio ocupa 35,3 GB y el runtime necesita aproximadamente 17,6 GB adicionales de cache en el primer uso.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; requiere una compilacion de llama.cpp que soporte `inkling2_loop`, lo que limita las opciones.
- Opciones de despliegue: Shino Engine CLI sobre llama.cpp compatible. No se mencionan vLLM, TGI, Ollama ni otras alternativas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la informacion proporcionada, y el formato de contenedor PHOTON v1 con runtime propio dificulta cualquier comparacion directa con modelos distribuidos en GGUF o safetensors.

## Limitaciones y advertencias

- Licencia no declarada: no hay base legal explicita para uso comercial; conviene contactar con el autor antes de cualquier despliegue en produccion.
- Dependencia de un runtime propietario de facto: solo funciona con Shino Engine y una compilacion de llama.cpp que soporte `inkling2_loop`, lo que reduce la portabilidad y anade riesgo de mantenimiento.
- Repositorio privado segun la model card: el acceso puede no estar garantizado de forma estable.
- Ausencia total de evaluaciones: sin benchmarks, sin idiomas declarados y sin documentacion de sesgos, no es posible estimar calidad ni riesgo de alucinacion.
- Trazabilidad limitada del modelo base: los pesos de jerarquia del paso 112 no van acompanados de descripcion de su origen ni de su efecto.
- Consumo de disco considerable: 35,3 GB mas 17,6 GB de cache para un modelo cuya escala real no se documenta.
- Adopcion muy baja (6 descargas, 7 likes): escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kiyo1130/Inkling2-mini-unlock-PHOTON
- Modelo base: https://huggingface.co/isichan-ai/Inkling-2-Mini-Unlock-GGUF
- PHOTON Rebuilt en GitHub: https://github.com/kiyo2010/Fujitsu-Kozuchi-PHOTON-Rebuilt-Ver
