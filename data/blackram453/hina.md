# BlackRam453/hina

## Resumen

Hina Tachibana LoRAs es una coleccion de adaptadores LoRA de personaje para el modelo de generacion de imagen Krea 2, publicada por el usuario BlackRam453 en Hugging Face. Los adaptadores estan entrenados para reproducir a Hina Tachibana (橘 陽菜), personaje del videojuego *Not That, But This*, con un estilo de anime y un enfasis concreto en escenas de tipo CG de videojuego de anime.

El repositorio ocupa 0,3 GB e incluye tres versiones historicas del adaptador (v0.1.0, v0.2.0 y v0.3.0) en formato safetensors, entrenadas con OneTrainer sobre Krea 2 Raw FP8 CompactEncoder. El disparador recomendado es la palabra clave `hina`, con un peso de adaptador de 0,85 y un tratamiento de prompt de tipo Anime Game CG.

Su relevancia es limitada y de nicho: se trata de un adaptador de personaje publicado recientemente (creado y actualizado el 29 de diciembre de 2026), sin descargas ni likes, y sin informacion sobre licencia, idiomas ni benchmarks. Resulta util unicamente para quien ya disponga de un runtime de inferencia de Krea 2 compatible con el formato del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Krea 2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena sobre Krea 2 Raw FP8 CompactEncoder) |
| Idiomas soportados | no disponibles (los prompts se describen en ingles en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA, no de un modelo completo: modifican los pesos del modelo base Krea 2 mediante matrices de bajo rango. El autor indica que fueron entrenados con OneTrainer utilizando Krea 2 Raw FP8 CompactEncoder como base de entrenamiento.

El repositorio contiene tres versiones con distinto numero de imagenes de entrenamiento, epocas y pasos: la v0.1.0 se entreno con 21 imagenes, 30 epocas y 630 pasos; la v0.2.0 con 21 imagenes, 150 epocas y 3150 pasos; y la v0.3.0 con 25 imagenes, 120 epocas y 3000 pasos. La model card incluye el hash SHA-256 de cada fichero safetensors para verificacion de integridad. No se documentan datos sobre el dataset mas alla del numero de imagenes, ni sobre tecnicas de regularizacion, learning rate u otras hiperparametros.

## Capacidades

- Generacion de imagenes de anime del personaje Hina Tachibana mediante el disparador `hina`.
- Reproduccion de rasgos de personaje y estilo de anime definidos por las imagenes de entrenamiento.
- Integracion en prompts de tipo Anime Game CG, segun el flujo de trabajo descrito por el autor.
- Ajuste de intensidad del personaje mediante el peso del adaptador (valor recomendado: 0,85).
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes ni vision: es exclusivamente un adaptador de generacion de imagen.
- No se documentan capacidades multilingues ni modos especiales.

## Casos de uso

- Generacion de ilustraciones de personaje para proyectos de fan art: el adaptador permite producir imagenes coherentes de Hina Tachibana invocando `hina` en el prompt con peso 0,85 sobre un runtime de Krea 2.
- Creacion de variaciones de escena en estilo CG de videojuego de anime: aplicando el tratamiento de prompt Anime Game CG descrito por el autor se obtienen imagenes con la estetica objetivo del adaptador.
- Prototipado de material visual para proyectos derivados de *Not That, But This*: util para explorar disenos de personaje antes de producir assets definitivos.
- Comparacion de versiones del adaptador: al existir tres checkpoints (v0.1.0, v0.2.0, v0.3.0) con distinto entrenamiento, se pueden evaluar diferencias de fidelidad y sobreajuste entre ellos.
- Integracion en pipelines de generacion por lotes con Krea 2: el formato safetensors y el disparador unico facilitan la automatizacion de prompts para producir conjuntos de imagenes del personaje.
- Verificacion de integridad en produccion: los hashes SHA-256 publicados permiten validar que el fichero desplegado coincide con el publicado antes de usarlo en un pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base Krea 2 y de la precision de ejecucion; el adaptador en si ocupa una fraccion pequena del repositorio de 0,3 GB.
- GPU recomendadas: no disponible; el autor solo indica que se requiere un runtime de inferencia de Krea 2 compatible con el formato del adaptador.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje, no aplicables a este adaptador de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hina Tachibana LoRAs (BlackRam453) | LoRA de personaje sobre Krea 2 | no disponible | no aplica | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otros LoRA de personaje para Krea 2 | LoRA de personaje | no disponible | no aplica | no disponible | no disponible | no disponible |
| Modelos base Krea 2 | Modelo de generacion de imagen | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta especificada: no se puede asumir uso comercial sin consultar al autor o al repositorio del modelo base Krea 2.
- El adaptador depende por completo de Krea 2; sin un runtime compatible no es utilizable.
- El dataset de entrenamiento es muy pequeno (21 a 25 imagenes), lo que aumenta el riesgo de sobreajuste y de limitar la diversidad de poses y expresiones.
- La propia model card advierte de que la apariencia, el estilo y el mundo del personaje siguen en desarrollo: los detalles nuevos deben tratarse como propuestas hasta que el usuario los confirme.
- Riesgo de deriva estilistica si se usan pesos de adaptador distintos del 0,85 recomendado.
- No hay informacion sobre sesgos, idiomas de prompt soportados ni evaluaciones de calidad objetivas.
- El repositorio no tiene descargas ni likes, por lo que no existe validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BlackRam453/hina
- Ficheros del adaptador: https://huggingface.co/BlackRam453/hina/tree/main (hina_krea2_v0.1.0.safetensors, hina_krea2_v0.2.0.safetensors, hina_krea2_v0.3.0.safetensors)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
